import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


CHECK = Path(__file__).resolve().parents[1] / "skills/no-comments/scripts/check.py"


class Comments(unittest.TestCase):
    def run_check(self, files, status):
        with tempfile.TemporaryDirectory() as folder:
            for name, body in files.items():
                (Path(folder) / name).write_text(body, encoding="utf-8")
            result = subprocess.run(
                [sys.executable, str(CHECK), *files], cwd=folder, capture_output=True, text=True
            )
            self.assertEqual(result.returncode, status, result.stdout + result.stderr)
            return result.stdout + result.stderr

    def test_python(self):
        self.run_check({"a.py": 's = "# flag"\n# https://example.com/doc?id=1#heading\n'}, 0)
        out = self.run_check({"a.pyi": 'x: str  # type: ignore\n# https://a.org https://b.org'}, 1)
        self.assertIn("a.pyi:1:", out)
        self.assertIn("a.pyi:2:", out)

    def test_javascript_literals_and_references(self):
        self.run_check({
            "a file.js": r'const rx = /\/\//; const v = `/* text */`; // http://example.com',
            "a.ts": 'const url: string = "https://example.com"; /* https://youtu.be/example */',
            "a.tsx": 'const el = <div>// literal{/* https://example.org */}</div>',
            "a.mjs": 'export const x = `https://example.org/${1}`',
        }, 0)

    def test_javascript_violations(self):
        out = self.run_check({
            "a.ts": '/** API */\n// @ts-ignore\nconst x: number = 1',
            "b.tsx": 'const el = <span>{/* why https://example.org */}</span>',
            "c.js": 'const x = `a${1 /* TODO */}`',
            "d.jsx": '/* https://example.org\nextra */',
        }, 1)
        self.assertEqual(out.count("forbidden comment"), 5)

    def test_invalid_urls(self):
        out = self.run_check({"urls.py": "\n".join(f"# {url}" for url in [
            "https://", "ftp://example.org", "https://host:bad", "see https://example.org",
            "https://host explanation", "https://[", "https://user:pass@host"
        ])}, 1)
        self.assertEqual(out.count("forbidden comment"), 7)

    def test_incomplete(self):
        for name, body in [("a.rs", ""), ("a.py", "if :"), ("a.ts", "const =")]:
            with self.subTest(name=name):
                self.assertIn(name, self.run_check({name: body}, 2))


if __name__ == "__main__":
    unittest.main()
