---
name: principle-no-comments
description: "Apply before writing, generating, delegating or reviewing any code. Ban comments except a single bare HTTP(S) link to a relevant explanation or visual reference."
---

# No comments in code

Write code that carries its own intent through names, structure, types and tests. Put explanations in documentation. Pass this rule to every worker.

The entire trimmed body of a comment may contain **one bare HTTP or HTTPS URL** to a relevant explanation, specification, example or video. No labels, prose, TODOs, commented-out code, JSDoc, suppression comments or decorative separators. A URL inside a string is data. Never invent a link or hide a note inside a string.

Check the first change and the final diff with [no-comments](../no-comments/SKILL.md). If a mandatory notice or directive cannot be represented elsewhere without breaking an obligation or the build, report the exact conflict as unresolved. Never silently delete it or count it as a pass.
