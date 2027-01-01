---
name: poteto-help
description: Guides users through pstack setup, $poteto-mode, and picking the skill, playbook, or principle for a task. Type $poteto-help with a question.
---

# Poteto help

Answer the user's question about pstack, hand them a prompt they can send, and link the file the answer came from. For a help question, don't start the work. The user asked how, and a pstack run spends real tokens, so let them send the prompt.

Answering help never activates the mode. For an explicit task invocation, use the requested skill. For help, inspect the linked local files, installed roles and current project instructions before recommending a command. Give only the relevant part of this guide.

## Get set up

Confirm pstack is installed in .agents/skills at the project or home level. Missing entries may need a new session. Use [$setup-pstack](../setup-pstack/SKILL.md) to review delegation, model preferences, missing roles and costs. Defaults inherit platform settings. Panels and repeated trials can multiply cost. No setup step grants external access.

## Start a task

Invoke `$poteto-mode` to enable it for this chat while the instruction remains in context. Include the goal and a check for success, or give the task in the next message.

- `$poteto-mode once <task>` runs the mode for this request only and restores the previous setting.
- `new task <goal>` selects another playbook while keeping an active mode.
- `$poteto-mode off` exits immediately.
- `$reframe <idea>` and other direct skills work even when the mode is off. They load their own dependencies on demand.

A fresh chat starts with the mode off. If activation has fallen out of context, invoke it again. Ask directly for subagents when needed. See [prompting](references/prompting.md) and [examples](references/recipes.md). In ChatGPT, use the installed skill picker or name the skill in a message. Absent tools or roles limit execution.

## Pick a skill

The default answer is `$poteto-mode`, which runs most of the others when its steps need them. Name a skill directly when the user wants more or less of something than the playbook gives. Read the skill before you recommend it, and give one example prompt.

| The user wants to | Skill |
|---|---|
| Do any non-trivial task with rigor | [`$poteto-mode`](../poteto-mode/SKILL.md) |
| Check that the agent understood their goal and the problem before it starts | [`$in-your-own-words`](../in-your-own-words/SKILL.md) |
| Get a prompt rewritten deeper, not bigger, before sending it: what a top professional would add, their raw material and methods, and an outside check. It returns the prompt and doesn't do the task | [`$sharpen`](../sharpen/SKILL.md) |
| Learn the expert words for what they're building, including words borrowed from neighboring fields, with every cited source checked, and get their description rewritten with them | [`$reframe`](../reframe/SKILL.md) |
| Know how code works now, or where new code should live | [`$how`](../how/SKILL.md) |
| Know why code is shaped this way, or where a number came from | [`$why`](../why/SKILL.md) |
| Understand a change or subsystem, explained plainly | [`$teach`](../teach/SKILL.md) |
| Catch up on their own recent work on a topic | [`$recall`](../recall/SKILL.md) |
| Catch up on what changed in this chat since their last message, in plain words and small visuals, with every item waiting on them listed and decidable from the reply alone | [`$ketchup`](../ketchup/SKILL.md) |
| Catch up like `$ketchup`, in a short subtitled video of slides, with the waiting calls as text under it | [`$ketchup-video`](../ketchup-video/SKILL.md) |
| Know what a small diff could break outside itself | [`$blast-radius`](../blast-radius/SKILL.md) |
| Settle types and module shape before code that crosses a function boundary | [`$architect`](../architect/SKILL.md) |
| Get several attempts at one brief, merged into the best one | [`$arena`](../arena/SKILL.md) |
| Run parallel checks over slices, or race workers, using Codex delegates | [`$swarm`](../swarm/SKILL.md) |
| Have independent agents review a diff and try to break it | [`$interrogate`](../interrogate/SKILL.md) |
| Fix a bug test-first when a cheap local test exists | [`$tdd`](../tdd/SKILL.md) |
| Apply TypeScript rules to `.ts` or `.tsx` work | [`$typescript-best-practices`](../typescript-best-practices/SKILL.md) |
| Review comments on a scoped diff before code review, preserving justified exceptions | [`$no-comments`](../no-comments/SKILL.md) |
| Clean AI tells out of prose | [`$unslop`](../unslop/SKILL.md) |
| Write docs, an RFC, a README, a PR description, or a commit message to a standard | [`$technical-writing`](../technical-writing/SKILL.md) |
| Hear the last reply again in plain words | [`$bro`](../bro/SKILL.md) |
| Give agents a scripted way to drive the app and prove behavior | [`$create-verification-skill`](../create-verification-skill/SKILL.md) |
| Bring a verification skill and its feature map back in line with the app | [`$maintain-verification-skill`](../maintain-verification-skill/SKILL.md) |
| Formally verify a race, invariant, or other property that tests rarely reach | [`$create-formal-verification-skill`](../create-formal-verification-skill/SKILL.md) |
| Bring a formal verification back in line after the code it covers changed, and learn whether a failure is drift or a bug | [`$maintain-formal-verification-skill`](../maintain-formal-verification-skill/SKILL.md) |
| Show a TLA+ model or a Lean 4 proof as Mermaid charts, with the shortest path to each rule break or unproven gap | [`$statechart`](../statechart/SKILL.md) |
| Vet a performance number before reporting or acting on it | [`$benchmark-checklist`](../benchmark-checklist/SKILL.md) |
| Run a large or cross-cutting change, or one to review after stepping away | [`$figure-it-out`](../figure-it-out/SKILL.md) |
| Keep a decision log during a run, and review it afterward | [`$show-me-your-work`](../show-me-your-work/SKILL.md) |
| Pick a model for each role and a reasoning budget | [`$setup-pstack`](../setup-pstack/SKILL.md) |
| Turn their own working habits into a personal mode skill | [`$automate-me`](../automate-me/SKILL.md) |
| Turn what a finished task taught into skill edits | [`$reflect`](../reflect/SKILL.md) |
| Stop agents from repeating the same mistakes in this repo | [`$correct`](../correct/SKILL.md) |
| Audit agent-facing prose, replace enforceable rules with code and checks, and prune the rest by blinded ablation | [`$no-prose`](../no-prose/SKILL.md) |
| Build a page whose buttons trigger a configured webhook | [`$make-bot-ui`](../make-bot-ui/SKILL.md) |
| Establish durable design decisions | [$design-principles](../design-principles/SKILL.md) |
| Define project and subsystem success criteria | [$project-goals](../project-goals/SKILL.md) |
| Test a proposal empirically | [$empirical-research](../empirical-research/SKILL.md) |
| Explore five prototypes beyond ten default approaches | [$entropy-research](../entropy-research/SKILL.md) |
| Find their way around pstack | `$poteto-help` |

If a skill directory next to this one is missing from the table, read its frontmatter and route by its description. The `principle-*` directories are covered under principles below.

Close calls:

- `$how` explains what the code does. `$why` explains the reasons. `$teach` runs one or both and explains the result plainly.
- `$arena` gives every worker the same brief and merges the best parts. `$swarm` splits work into slices or a race and returns one report.
- `$interrogate` reviews the diff. `$blast-radius` looks for breakage outside the diff and proves the one fact that makes the change safe.
- `$recall` rebuilds context across recent chats. `$ketchup` covers only this chat since the user's last message. Resuming one specific chat or branch is the Session pickup playbook.
- `$figure-it-out` designs one rigorous run. The Autonomous run playbook drives one task to a finish condition.
- `$correct` starts from recurring agent mistakes and encodes fixes. `$no-prose` audits existing docs, rules, and skills top-down and deletes prose that fails blinded ablation.

For project checks use the project’s own commands, browser tools or test harness. An integration is available only if exposed in this session.

## Playbooks and principles

Playbooks are step lists inside `$poteto-mode`, not skills, so they have no slash command. Inside `$poteto-mode`, describing the task picks one, and these phrases name one directly:

- "babysit this pr" or "check on pr 123" runs Babysit. It drives the PR to merge-ready and stops there. It doesn't merge unless the user asks to merge, land, or ship.
- "land the stack" runs Shipping.
- "take over this branch" runs Session pickup.
- "pause safely" runs Pause safely.
- "full autopilot on this queue" runs Autopilot-full. "autopilot, don't merge" runs Autopilot-stack.
- "run the eval playbook" runs Eval.

For a plan without implementation use [Multi-phase plan](../poteto-mode/playbooks/multi-phase-plan.md). For prototype questions use [Prototype](../poteto-mode/playbooks/prototype.md) or `$architect`. Principles are one-rule skills indexed inside [poteto-mode](../poteto-mode/SKILL.md). Use `$principle-<name>` to invoke one directly.

## Fix a run that went wrong

- If agents overlap writes, assign disjoint paths or isolated worktrees and verify integration.
- If a role is missing, use the matching brief and report which isolation or model constraints it cannot satisfy.
- For drift, use [prompting](references/prompting.md) to restate a testable goal. Require evidence on the real surface.

## Make pstack my own

- [`$automate-me`](../automate-me/SKILL.md) drafts a personal mode skill from the user's own history, to use alongside `$poteto-mode`.
- [`$reflect`](../reflect/SKILL.md) after a session turns its lessons into skill edits the user approves.
- `$poteto-mode write a skill for <workflow>` runs the authoring playbook. The eval playbook tests a skill change blind.
- Fix a misbehaving skill in its own PR, not inside the feature work where it went wrong.


## Reply

Lead with the answer. Give at most one example prompt in a code block, adapted from [`references/recipes.md`](references/recipes.md) when one fits, then the link to that file. Keep it short unless the user asked for the whole map.
