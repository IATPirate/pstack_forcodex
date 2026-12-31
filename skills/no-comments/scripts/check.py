import argparse
import ast
import json
import re
import subprocess
import sys
import tokenize
from pathlib import Path
from urllib.parse import urlsplit


def reference(body):
    url = body.strip()
    if not re.fullmatch(r'https?://[^\s<>"\\\x00-\x1f\x7f]+', url, re.I):
        return False
    try:
        parts = urlsplit(url)
        return bool(parts.hostname and parts.username is None and parts.port != 0)
    except ValueError:
        return False


def python_comments(path):
    with tokenize.open(path) as source:
        ast.parse(source.read(), filename=str(path))
        source.seek(0)
        for token in tokenize.generate_tokens(source.readline):
            if token.type == tokenize.COMMENT:
                if token.start == (1, 0) and token.string.startswith("#!/"):
                    continue
                yield path, token.start[0], token.string[1:]


def check(paths):
    js = []
    comments = []
    incomplete = False
    for path in paths:
        try:
            if path.suffix.lower() in {".py", ".pyi"}:
                comments.extend(python_comments(path))
            elif path.suffix.lower() in {".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs", ".mts", ".cts"}:
                js.append(str(path))
            else:
                raise ValueError("unsupported file type")
        except (OSError, SyntaxError, UnicodeError, ValueError, tokenize.TokenError) as error:
            print(f"{path}: {error}", file=sys.stderr)
            incomplete = True
    if js:
        try:
            script = Path(__file__).with_name("comments.cjs")
            result = subprocess.run(["node", str(script), *js], stdout=subprocess.PIPE, encoding="utf-8")
            comments.extend(json.loads(row) for row in result.stdout.split("\n") if row)
            incomplete |= result.returncode != 0
        except (OSError, ValueError) as error:
            print(error, file=sys.stderr)
            incomplete = True
    violations = 0
    for path, line, body in comments:
        if not reference(body):
            print(f"{path}:{line}: forbidden comment; only one bare HTTP(S) reference allowed")
            violations += 1
    return 2 if incomplete else int(violations > 0)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Check source comments for bare HTTP(S) links.")
    parser.add_argument("files", nargs="+", type=Path)
    sys.exit(check(parser.parse_args().files))
