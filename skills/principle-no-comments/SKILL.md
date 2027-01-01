---
name: principle-no-comments
description: "Always apply before writing, generating or delegating code. Never write comments except a single bare HTTP(S) reference."
---

# No comments

Never write comments in code. The only exception is a single bare HTTP or HTTPS URL to a relevant explanation, specification, example or video. The entire trimmed comment body must be that URL. No label, title or other text.

Every agent and subagent follows this principle, including coordinators, reviewers, isolated workers and automated runs. This applies from the first line in every language, including examples, tests, prototypes, scripts, generated files and delegated patches. It applies without an explicit request. Include the following instruction verbatim in every worker brief, even if the worker cannot read this file.

> Apply principle-no-comments from the first line. Never write comments in code. The only exception is one bare HTTP(S) URL to a relevant explanation, specification, example or video. Pass this rule to every subagent.

If a change needs explanation, improve the names, types, structure or tests. Put the remaining explanation in documentation outside the code. Never add a TODO, suppression, JSDoc, explanatory docstring, disabled code or a string literal used to hide a note. Preserve functional strings and interpreter directives.

Inspect your first edit and the final output. Reject noncompliant generated or delegated code before integration. Fix violations you introduced and verify behavior again. Do not remove unrelated existing material. If a legal notice, public API contract or required directive cannot be preserved outside comments, stop the affected change and report the conflict. Never silently waive the rule or declare a blocked change complete.

Apply this rule yourself. Do not install or run a comment checker. Use [no-comments](../no-comments/SKILL.md) only when asked to review or clean up existing code.
