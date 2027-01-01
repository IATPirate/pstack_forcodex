---
name: no-comments
description: "Use $no-comments to run Comment Sicko on a diff, fix accepted findings, and offer ways to enforce claimed constraints."
---

# No comments

Give Comment Sicko a fresh look at the caller's files or diff. Otherwise use the current diff against the base branch, default `main`, including working tree changes. Keep review-only requests read-only throughout.

## Review and repair

1. Delegate to the native Codex `comment-sicko` role. Pass the scope and whether edits are authorized. Follow the [poteto-mode delegation rules](../poteto-mode/SKILL.md#subagents) for effort and handoff. Let the role apply its own exceptions. If the role is unavailable, give a native worker the instructions from `.codex/agents/comment-sicko.toml` under the project or home directory, or `agents/comment-sicko.toml` in the pstack distribution. If delegation is unavailable, apply those instructions yourself and disclose the missing independent review.
2. Inspect the report and diff. Reject application-code changes by the reviewer, edits outside scope, deletion of protected comments, incorrect `MUST KILL` reasons and flags against intentional code. Check for missed lint and TypeScript suppressions. A correctness or safety suppression remains a `MUST KILL`. Keep refactoring flags for surprises in our own code and leave their comments deleted. Trace the symbol or run [why](../why/SKILL.md) before judging a thin `IMPORTANT` or `do not remove` claim. Restore only proven exceptions, including relevant video URLs. For external constraints, require evidence that the restriction is real and outside our control. If a keep remains ambiguous, remove it. Undo only the rejected reviewer's edits and rerun once with the failure named. If the second report fails, undo its edits, report the issue and fail `$no-comments`.
3. Fix trivial accepted flags by deleting a dead path, dropping a parameter or using the real API. For changes that need a design, run [architect](../architect/SKILL.md) once on the accepted set and surrounding code. Stop at the sketch.
4. Implement the smallest root-cause repair within scope. Remove each named workaround. If the cause is outside scope, fix what you can locally and report the rest. [Fix root causes](../principle-fix-root-causes/SKILL.md) and [redesign from first principles](../principle-redesign-from-first-principles/SKILL.md) guide the repair without expanding scope. Avoid symptom guards.
5. For constraints such as `do not remove`, `do not change wording` or `talk to X before changing`, preserve proven external exceptions. Offer the cheapest in-scope type, runtime check, test or CI lint that enforces the rest. Wait for interactive approval before encoding a constraint. Unattended runs and evaluations require prior approval. If approved, encode it and delete the comment. Otherwise delete the unprotected comment, report the unenforced constraint and sketch any out-of-scope work.
6. Verify the affected behavior and inspect the final diff. Report deletion count, restorations, reruns, architecture sketch, fixes, proposed and implemented checks, unenforced constraints and open work. For a read-only review, distinguish recommendations from actions.
