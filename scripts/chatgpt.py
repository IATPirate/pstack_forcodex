import re
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from manage import source, sources

target = source / "dist/pstack-chatgpt.zip"
target.parent.mkdir(exist_ok=True)
index = """---
name: pstack
description: "Use pstack when the user explicitly requests one of its named skills or $poteto-mode."
---

# pstack

Match a requested name, $name or /name to the index. Read references/skills/<name>/GUIDE.md and follow it. Nested pstack calls use that same index. For general pstack help use poteto-help. Start poteto-mode only on an explicit $poteto-mode request. Resolve each playbook, script and reference relative to its guide. Use the actual capabilities of this chat. Read role briefs from references/agents/<role>.toml. Roles are briefs for available delegates, not newly installed tools. If delegation is unavailable, work sequentially and mark missing independent review. Without writable files return proposed changes. Give runnable tests when execution is unavailable and mark results unverified. For Codex-specific installation questions explain that this archive supplies one ChatGPT skill. Never treat a zip upload as permission to install software, modify settings or publish.
"""
with ZipFile(target, "w", ZIP_DEFLATED) as z:
    names = []
    for rel, src in sorted(sources()):
        dest = Path("pstack/references", *rel.parts[1:])
        if src.name == "SKILL.md":
            names.append(src.parent.name)
            dest = dest.with_name("GUIDE.md")
        if src.name == "openai.yaml" or src.name.endswith(".test.ts"):
            continue
        if src.suffix in {".md", ".toml"}:
            text = re.sub(r"(\.\./[\w<>-]+/)SKILL\.md", r"\1GUIDE.md", src.read_text())
            if src.name in {"poteto-agent.toml", "worker.md", "patterns.md"} or src == source / "skills/poteto-mode/SKILL.md":
                text = text.replace("SKILL.md", "GUIDE.md")
            z.writestr(str(dest), text)
        else:
            z.write(src, str(dest))
    z.write(source / "LICENSE", "pstack/LICENSE")
    z.writestr("pstack/SKILL.md", index + "\n## Chat controls" + (source / "AGENTS.md").read_text().split("## Chat controls", 1)[1] + "\n## Index\n\n" + ", ".join(sorted(names)) + "\n")
print(target)
