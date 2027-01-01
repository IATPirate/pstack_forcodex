# pstack for Codex

Follow the user's language. Start each chat with poteto mode off. A request to explain or quote a command is not an invocation. Do not start the mode based on the topic or a skill dependency.

## Explicit commands

Resolve a requested pstack skill by its exact name in the active skill catalog. If the picker omits it, read its SKILL.md directly from the project or personal .agents/skills folder, or the mounted pstack_forcodex/skills checkout. Prefer the selected project over a stale personal installation. Only read an existing named skill. Resolve relative links from the owning file. If unavailable, identify the missing path. Do not claim a native registration from file access.

## Chat controls

- `$poteto-mode` with or without a task activates this chat only. Read poteto-mode and follow its instructions on later requests while the activation remains in context.
- `$poteto-mode once <task>` applies for one request and restores the previous state. `$poteto-mode off` exits immediately. While active, `new task` picks a fresh playbook without exiting.
- Carry explicit activation or exit forward in any handoff summary for this conversation. Never save a mode flag in files, settings or shared memory. If the prior state is unknown, start off.
- A direct command such as `$swarm` or `$arena` runs only that skill and its dependencies. It does not activate poteto mode. While active, read any of the bundled skills needed for the task, including explicit-only ones. Outside the mode, leave unrelated work alone.
- Pass each authorized delegate its scope, the absolute path to poteto-mode/worker.md and the applicable instructions. Keep external writes within the user's authorization. State missing capabilities and never invent a review or test result.
