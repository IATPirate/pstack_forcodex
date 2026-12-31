---
name: empirical-research
description: "Use for /empirical-research or $empirical-research when deciding whether to adopt an idea through a reproducible experiment against a baseline."
---

# Empirical research

1. State the decision, falsifiable hypothesis and strongest competing explanation. Read applicable DESIGN_PRINCIPLES.md, PROJECT_GOALS.md and relevant project skills. Identify the rule, metric and guardrail that could change the decision. If missing, state provisional criteria and their limits.
2. Inspect prior implementations and primary evidence. Cite the sources actually checked. Separate published claims, local observations and assumptions. Compare the current approach with the proposal and consider a simpler alternative.
3. Before running, fix the workload, baseline, success threshold, failure conditions and measurement method. Pick the smallest reversible test that can distinguish the alternatives. Use the same inputs and conditions for both arms. For performance claims use the benchmark-checklist skill when available. For code, follow principle-no-comments.
4. Run both arms. Record versions, commands, sample size, raw results or artifact paths and confounders. Check failure cases. Repeat noisy measurements and report spread. A demo of feasibility alone cannot establish adoption or user preference.
5. Give one verdict and explain the evidence that would reverse it. ADOPT means the agreed criteria and guardrails passed. REJECT means the evidence rules out the proposal for this use. ITERATE requires a specific, testable revision. INCONCLUSIVE covers missing execution, weak evidence or an invalid comparison.

Return the verdict, baseline versus candidate, evidence, uncertainty and next action. When blocked, provide the runnable experiment and name the missing input. Never present an unrun test as a result. Keep production changes separate from the experiment.
