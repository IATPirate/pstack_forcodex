from pathlib import Path
import tempfile
import subprocess
import os
import unittest

root = Path(__file__).resolve().parents[1]


class Install(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="pstack test ")
        self.addCleanup(tmp.cleanup)
        self.dest = Path(tmp.name)

    def invoke(self, action="install", personal=False, ok=True):
        args = ["--global"] if personal else ["--project", str(self.dest)]
        result = subprocess.run([root / "scripts" / action, *args], env=dict(os.environ, HOME=str(self.dest)), capture_output=True)
        self.assertEqual(result.returncode == 0, ok, result.stderr)

    def test_roundtrip(self):
        for personal in [False, True]:
            rules = self.dest / (".codex/AGENTS.md" if personal else "AGENTS.md")
            rules.parent.mkdir(exist_ok=True)
            rules.write_bytes(b"Keep me\r\n")
            self.invoke(personal=personal)
            self.invoke(personal=personal)
            self.assertEqual(rules.read_bytes().count(b"pstack-forcodex:start"), 1)
            self.assertEqual(len(list(self.dest.glob(".agents/skills/*/SKILL.md"))), 65)
            self.assertEqual(len(list(self.dest.glob(".codex/agents/*.toml"))), 2)
            with rules.open("ab") as f:
                f.write(b"Later\n")
            self.invoke("uninstall", personal)
            self.assertEqual(rules.read_bytes(), b"Keep me\r\nLater\n")
            self.assertFalse((self.dest / ".agents").exists())

    def test_preserve_edits(self):
        self.invoke()
        path = self.dest / ".agents/skills/why/SKILL.md"
        path.write_text("custom")
        self.invoke(ok=False)
        self.invoke("uninstall", ok=False)
        self.assertEqual(path.read_text(), "custom")

    def test_existing_role(self):
        path = self.dest / ".codex/agents/poteto-agent.toml"
        path.parent.mkdir(parents=True)
        path.write_text("existing")
        self.invoke(ok=False)
        self.assertFalse((self.dest / ".agents").exists())

    def test_dependencies(self):
        self.invoke()
        dep = self.dest / ".agents/skills/poteto-mode/scripts/node_modules/keep"
        dep.parent.mkdir()
        dep.write_text("kept")
        self.invoke("uninstall")
        self.invoke()
        self.assertEqual(dep.read_text(), "kept")

    def test_unmanaged_scripts(self):
        path = self.dest / ".agents/skills/poteto-mode/scripts/custom"
        path.parent.mkdir(parents=True)
        path.write_text("custom")
        self.invoke(ok=False)
        self.assertEqual(path.read_text(), "custom")

    def test_symlink(self):
        (self.dest / ".codex").symlink_to(root)
        self.invoke(ok=False)
        self.assertFalse((self.dest / ".agents").exists())


if __name__ == "__main__":
    unittest.main()
