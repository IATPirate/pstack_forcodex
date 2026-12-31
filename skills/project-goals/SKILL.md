---
name: project-goals
description: "Use for /project-goals or $project-goals to define measurable success for a project and its subsystems, including baselines, targets and guardrails."
---

# Project goals

Start with the user outcome. Read existing goals, design principles, implementation boundaries and available measurements. Name the project outcome and the product behavior that would demonstrate it. Map each material subsystem to that outcome. Explain how improving its engineering metric helps users and where that relationship could break.

Write or update PROJECT_GOALS.md at the project root, following any established location. Preserve approved goals and unrelated edits. Separate proposals from commitments. For read-only work or an unavailable filesystem, return the document in chat.

Include these details for each goal.

- Scope, beneficiary, outcome and parent goal where applicable.
- Metric definition, units, direction, population and measurement window. Define denominators and exclusions.
- Measured baseline with date and source, target with time horizon and who set it, plus any guardrail that must hold.
- A repeatable command, query or observation protocol. Include the pass condition and the case that would invalidate the result.

Run the cheapest available measurement and cite its output. Mark missing values unknown, explain how to collect them and label any suggested threshold as proposed. Never infer a user outcome from a proxy alone. A missing required measurement leaves the verdict unknown. A failed guardrail blocks success even when the headline metric improves.

End with the highest-value measurement gap or the next decision these numbers support.
