---
name: design-principles
description: "Use for /design-principles or $design-principles to derive durable project decision rules from real tradeoffs, or to revisit an existing principle."
---

# Design principles

Read the project's DESIGN_PRINCIPLES.md and PROJECT_GOALS.md if present. Inspect user corrections, actual product behavior, design decisions and alternatives the team rejected. Distinguish an explicit commitment from a pattern inferred from code. Cite the decision, file or observation behind each rule.

Keep the smallest set that resolves recurring choices. Give each principle a stable name and cover these points.

- The decision rule in the form “When A competes with B, prefer A because…”
- Its scope, rationale and cost.
- A concrete choice it changes and a plausible counterexample where applying it would be wrong.
- The evidence or change in circumstances that would justify revisiting it.

Try the rules on a real open decision. Drop slogans that allow every option. If two principles disagree, show the tradeoff and propose which wins in this case. Flag unresolved preferences for the owner.

Write or update DESIGN_PRINCIPLES.md at the project root unless the project already uses another location. Keep approved wording and decisions intact until the owner approves a change. Mark inferred rules and amendments as proposals, preserving unrelated material. If the task is read-only or has no writable project, return the proposed text in chat. Report the decision the rules changed.
