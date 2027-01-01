import argparse
import hashlib
import json
from pathlib import Path
import sys

source = Path(__file__).resolve().parents[1]
start = b"<!-- pstack-forcodex:start -->"
end = b"<!-- pstack-forcodex:end -->"


def digest(data):
    return hashlib.sha256(data).hexdigest()


def sources():
    for src, dst in (("skills", ".agents/skills"), ("agents", ".codex/agents")):
        for path in (source / src).rglob("*"):
            if not path.is_file() or {"node_modules", "__pycache__", ".DS_Store"} & set(path.relative_to(source).parts):
                continue
            if path.is_symlink():
                sys.exit(f"Unexpected symlink in source: {path}")
            yield Path(dst) / path.relative_to(source / src), path


def dependency_residue(folder):
    for entry in folder.iterdir():
        if entry.is_symlink() or not entry.is_dir():
            return False
        if entry.name == "node_modules":
            continue
        if entry.name != "scripts" or folder.name != "poteto-mode" or not dependency_residue(entry):
            return False
    return True


def manage(remove, target, personal):
    root = Path.home() if personal else Path(target).resolve(strict=True)
    if root == source:
        sys.exit("Choose a consumer project or --global, not this library.")
    manifest = root / ".codex/pstack-installed.json"
    rules = root / (".codex/AGENTS.md" if personal else "AGENTS.md")

    def safe(path):
        if not path.resolve().is_relative_to(root) or path.is_symlink():
            sys.exit(f"Refusing indirect destination: {path}")
        if path.exists() and not path.is_file():
            sys.exit(f"Not a file: {path}")
        for parent in path.relative_to(root).parents:
            if (root / parent).is_symlink() or ((root / parent).exists() and not (root / parent).is_dir()):
                sys.exit(f"Unsafe destination directory: {parent}")

    safe(manifest)
    safe(rules)
    if remove and not manifest.exists():
        print("No managed installation here.")
        return
    state = json.loads(manifest.read_text()) if manifest.exists() else {}
    if state and state.get("personal") != personal:
        sys.exit("Installation scope mismatch.")
    old = state.get("files", {})
    new = {} if remove else {str(path): src for path, src in sources()}
    if not remove and (sum(k.endswith("/SKILL.md") for k in new) != 65 or sum(k.startswith(".codex/agents/") for k in new) != 2):
        sys.exit("Incomplete library. Refusing to install.")
    for key in old.keys() | new.keys():
        rel = Path(key)
        if rel.parts[:2] not in [(".agents", "skills"), (".codex", "agents")] or ".." in rel.parts:
            sys.exit(f"Invalid managed path: {key}")
        path = root / rel
        safe(path)
        if path.exists() and (key not in old or digest(path.read_bytes()) != old[key]):
            sys.exit(f"Conflict, no files changed: {path}")
    if not remove:
        for folder in (source / "skills").iterdir():
            dst = root / ".agents/skills" / folder.name
            if dst.exists() and str(dst.relative_to(root) / "SKILL.md") not in old and not dependency_residue(dst):
                sys.exit(f"Existing skill directory: {dst}")

    before = rules.read_bytes() if rules.exists() else b""
    previous = state.get("block", "").encode()
    if previous:
        if before.count(previous) != 1:
            sys.exit(f"Managed instructions changed in {rules}. Resolve before proceeding.")
    elif start in before or end in before:
        sys.exit(f"Unmanaged pstack instructions in {rules}")
    prefix = state.get("prefix", "\n\n" if before else "")
    block = b"" if remove else prefix.encode() + start + b"\n" + (source / "AGENTS.md").read_bytes() + end + b"\n"
    after = before.replace(previous, block, 1) if previous else before + block
    had_rules = state.get("had_rules", rules.exists())
    folders = {str(parent) for key in new for parent in Path(key).parents if str(parent) != "."}
    created = set(state.get("created", [])) | {name for name in folders if not (root / name).exists()}
    files = {}
    for key, src in new.items():
        dest = root / key
        dest.parent.mkdir(parents=True, exist_ok=True)
        data = src.read_bytes()
        files[key] = digest(data)
        if not dest.exists() or dest.read_bytes() != data:
            dest.write_bytes(data)
        dest.chmod(0o755 if src.stat().st_mode & 0o111 else 0o644)
    for key in old.keys() - new.keys():
        (root / key).unlink(missing_ok=True)
    if not after and not had_rules:
        rules.unlink(missing_ok=True)
    elif after != before:
        rules.write_bytes(after)
    if remove:
        manifest.unlink()
    else:
        record = dict(created=sorted(created), personal=personal, files=files, had_rules=had_rules, prefix=prefix, block=block.decode())
        manifest.write_text(json.dumps(record, sort_keys=True, indent=2) + "\n")
    for folder in sorted({p for key in old for p in (root / key).parents if p != root and root in p.parents}, key=lambda x: -len(x.parts)):
        if str(folder.relative_to(root)) in created and folder.is_dir() and not any(folder.iterdir()):
            folder.rmdir()
    print("Removed managed pstack files." if remove else f"Installed {sum(k.endswith('/SKILL.md') for k in files)} skills and 2 roles under {root}.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["install", "uninstall"])
    scope = parser.add_mutually_exclusive_group(required=True)
    scope.add_argument("--project", metavar="PATH")
    scope.add_argument("--global", dest="personal", action="store_true")
    args = parser.parse_args()
    manage(args.action == "uninstall", args.project, args.personal)
