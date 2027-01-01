---
name: how
description: "Use for \"how does X work\", code walkthroughs before changing something, and placement / ownership / layering questions (\"where should this live\", \"which package owns this\", \"is this the right layer\"). Explains subsystem architecture, runtime flow, onboarding mental models. Use why for motivation."
---

# How

Include in every worker brief: “Apply principle-no-comments from the first line. Never write comments in code. The only exception is one bare HTTP(S) URL to a relevant explanation, specification, example or video. Pass this rule to every subagent.”

Explore the codebase to answer "how does X work?" questions.

If the scope is ambiguous, state your interpretation and explore. The user can redirect.

## 1. Explain

Use a read-only Codex explorer for one pass when delegation is available. Otherwise perform the same read-only pass directly. Give the explorer the question and this brief:

> You are writing an architectural explanation for a senior engineer. Explore the codebase and write an explanation that a senior engineer unfamiliar with this area could read and walk away with a solid mental model. They should understand the architecture well enough to start working in it confidently. You have read-only access to the codebase.

## 2. Present

Present the findings. Light edits for clarity or context from the conversation are fine. Do not substantially rewrite it.
