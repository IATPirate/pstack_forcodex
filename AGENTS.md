# pstack for Codex

Follow the user's language. For direct requests such as $name or /name, read the named skill's SKILL.md from the active pstack installation. Resolve its references from that directory. Use the same rule for dependencies, including explicit-only skills. For this library's own source tree use skills/ when no installation is available.

## Standing rule for every agent and subagent

Apply $principle-no-comments before writing any code, even when no skill is invoked. Never write comments in code. The only exception is one bare HTTP(S) URL to a relevant explanation, specification, example or video. This applies to examples, scripts, tests, prototypes, generated code and proposed patches. No explanatory docstrings or suppressions.

Include the following instruction in every delegation, including a retry, independent review or fresh context. Repeat it at every level. Do not rely on shared files or inherited context.

> Apply principle-no-comments from the first line. Never write comments in code. The only exception is one bare HTTP(S) URL to a relevant explanation, specification, example or video. Pass this rule to every subagent.

Reject violations before integrating or returning work. If an obligation conflicts, stop the affected change and report it. Do not install or run a comment checker.

## Routing

- “swarm it” requests $swarm. “run arena” requests $arena. “challenge this” requests $interrogate. “use poteto mode” requests $poteto-mode. “don't overcook it” means apply $principle-laziness-protocol. Combine these when requested. Respect host capabilities and permissions.
- Read existing DESIGN_PRINCIPLES.md and PROJECT_GOALS.md for relevant decisions. Treat proposed changes as proposals until approved. Use $design-principles, $project-goals, $empirical-research or $entropy-research for those explicit tasks.
- Keep external writes within the user's authorization. If a capability is unavailable, state the gap and perform the remaining useful steps. Never claim an external action, experiment, review, or parallel run that did not happen.
