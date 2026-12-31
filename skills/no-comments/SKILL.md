---
name: no-comments
description: "Audit code for comments, enforce the URL-only exception, and remove violations when edits are requested. Use for $no-comments or a comment cleanup."
---

# No comments

Apply [principle-no-comments](../principle-no-comments/SKILL.md) before generating code. Use the specified files or diff. Otherwise inspect changes since the merge base with the target branch, including staged, unstaged and relevant new files. Report pre-existing violations outside the requested lines separately. Stay read-only for a review.

1. When delegation is authorized and available, give the scope and this skill's location to the read-only `comment-sicko` agent. Otherwise audit directly. Inspect the actual source and every proposed exception. Accept one bare HTTP(S) reference per comment only if it explains the surrounding code. Never send source or automatically open arbitrary links to validate them.
2. Run `python3 <skill-directory>/scripts/check.py FILE ...` with explicit Python or JavaScript/TypeScript paths. The checker reads whole files, validates comment syntax and URL shape, and makes no edits. It cannot certify relevance. Review unsupported languages with their native parser or by hand, and disclose any gaps.
3. For an authorized cleanup, remove narration and dead comments. Trace non-obvious constraints through callers and history (use `$why` where needed). Prefer a local rename, type, invariant, test or config to prose. Fix the cause of suppressions. Use `$architect` if a redesign is needed. Do not silently drop mandatory notices or directives, expand scope or change behavior. Flag unresolved conflicts.
4. Rerun the checker and affected behavioral checks. Report removed comments, retained references, violations by file and line, blocked checks and any remaining design issues.

Python 3.10+ handles `.py` and `.pyi` directly. For `.js .jsx .cjs .mjs .ts .tsx .cts .mts`, use Node 18+ with `@babel/parser` 7.29.x available to the checker. For a standalone install, run `npm install --prefix <skill-directory> --no-save --ignore-scripts @babel/parser@7.29.21` or set `NODE_PATH` to a trusted existing node_modules directory. Missing parsers, unsupported paths and syntax errors fail closed. Exit statuses are 0 for no violations, 1 for violations, 2 for incomplete checks.
