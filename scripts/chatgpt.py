import re
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from manage import source, sources

target = source / "dist/pstack-chatgpt.zip"
target.parent.mkdir(exist_ok=True)
index = """---
name: pstack
description: "Use pstack, poteto mode, or one of its named research, engineering or review workflows when requested."
---

# pstack

Match a requested name, $name or /name to the index. Read references/skills/<name>/GUIDE.md and follow it. Nested pstack calls use that same index. For a general pstack task start with poteto-mode. Resolve each playbook, script and reference relative to its guide. Use the actual capabilities of this chat. Roles are briefs for available delegates, not newly installed tools. If delegation is unavailable, work sequentially and mark missing independent review. Without writable files return proposed changes. Give runnable tests when execution is unavailable and mark results unverified. For Codex-specific installation questions explain that this archive supplies one ChatGPT skill. Never treat a zip upload as permission to install software, modify settings or publish.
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
    z.writestr("pstack/SKILL.md", index + "\n" + (source / "AGENTS.md").read_text().split("installation is available.")[-1] + "\n## Index\n\n" + ", ".join(sorted(names)) + "\n")
print(target)
