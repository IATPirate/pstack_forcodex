---
name: no-comments
description: "Review a diff for unwanted comments or clean up specific files when asked. The no-comments principle always applies, even without this skill."
---

# No comments

Follow [principle-no-comments](../principle-no-comments/SKILL.md) before writing any code. Never write code comments except a single bare HTTP(S) URL to a relevant explanation, specification, example or video.

For a requested review, read the specified files or current diff yourself. Distinguish comments from functional strings, data and interpreter directives. Report violations by file and line. Do not edit during a review.

For a requested cleanup, replace explanations with clear names, types, structure or tests. Move essential context to documentation. Fix the underlying cause of a suppression. Preserve behavior and stay within scope. If a legal notice or operational directive cannot be preserved outside a comment, stop that change and report the conflict.

No comment checker, parser, hook or package installation is required. Never add one to enforce this rule.
