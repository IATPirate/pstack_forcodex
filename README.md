# pstack for codex

a native codex port of [lauren tan's pstack](https://github.com/cursor/plugins/tree/6806285baa693aa11896f68bdb1b9d12d54ff779/pstack) with four new research and design skills and a strict no-comments principle.

65 skills, 25 principles, 22 playbooks and two agent roles. mit license.

## install

requires python 3.11+ and a posix shell.

### local

clone this repository and run the commands below from its root.

for one project:

```sh
./scripts/install --project /path/to/your/project
```

for all projects:

```sh
./scripts/install --global
```

open a new codex session and run `$setup-pstack`.

to update, pull the latest changes and rerun the installer. to uninstall, replace `install` with `uninstall` in the same command.

### codex cloud

local skills don't sync to the cloud. to use pstack across projects in one [cloud environment](https://learn.chatgpt.com/docs/environments/cloud-environments):

1. open settings → codex cloud → environments. create an environment or edit an existing one.
2. add this repository alongside your project. your connected github account needs read access.
3. paste this into the setup chat:

   > find the pstack_forcodex checkout, run `./scripts/install --global` from its root and confirm that all 65 skills and both agent roles were installed.

4. publish or republish the environment. start a new task in it and run `$setup-pstack`.

for a whole team, run `./scripts/install --project /path/to/your/project` locally instead. review and commit the installed skills, agent roles, manifest and project instructions in the target project. include a copy of the mit license. cloud tasks that check out that revision get the skills without separate environment setup.

## usage

start with `$poteto-mode` and describe what you want. it picks a playbook and calls the other skills as needed.

you can also invoke any skill directly.

| skill | use it when |
|---|---|
| `$poteto-mode` | you're starting a task that requires rigor and want the agent to figure out how to approach it. |
| `$swarm` | you have independent pieces of work that can run in parallel. |
| `$arena` | you want several independent attempts at the same problem and the best parts of each. |
| `$interrogate` | you think something works and want someone to prove you wrong. |
| `$architect` | you're about to write code and haven't settled on the right shape for it yet. |
| `$reframe` | you know what you're trying to build but don't know what people who build these things call it. |
| `$sharpen` | you want a deeper version of your request without making it bigger. |
| `$correct` | you keep correcting the agent for the same mistake and want to make it impossible to repeat. |
| `$poteto-help` | you're not sure which skill to use. |

[browse all skills](skills/) · [browse playbooks](skills/poteto-mode/playbooks/) · [original pstack usage](https://github.com/cursor/plugins/blob/6806285baa693aa11896f68bdb1b9d12d54ff779/pstack/README.md#usage)

## new skills

| skill | use it when |
|---|---|
| [`$design-principles`](skills/design-principles/) | you keep making the same kinds of decisions and want a durable set of principles to make them consistently. |
| [`$project-goals`](skills/project-goals/) | you know what you're building but haven't figured out how to tell whether the project and each of its subsystems are succeeding. |
| [`$empirical-research`](skills/empirical-research/) | you have an idea that sounds good on paper and want to know whether it actually works, how it fits your principles and what you'd give up by adopting it. |
| [`$entropy-research`](skills/entropy-research/) | you want to explore the parts of the design space it would normally ignore. |

### examples

<details>
<summary>all the examples</summary>

```
design principles: $design-principles we've redesigned this editor three
                   times and i keep asking you to remove things you added.
                   go through our decisions and figure out what i actually
                   care about. what principles would have saved us those
                   three redesigns?

project goals:     $project-goals i want to build a working game engine.
                   right now we have a renderer, physics and a bunch of
                   demos. what would have to be true for me to sit down
                   and actually make a game with it? how do we measure
                   that for each subsystem?

empirical research:
                   $empirical-research take a sample of real queries we
                   struggle with and try it. does it find anything we're
                   missing? what gets worse? is it worth the complexity?

entropy research:  $entropy-research list the 10 most common ways people
                   design a game engine and ignore all of them. build 5 rough
                   throwaway prototypes as far from those defaults and
                   from each other as possible, behind one switcher,
                   so i can mine the weird ones and refine what works.
```

</details>

## new principle

| principle | group | rule |
|---|---|---|
| [no-comments](skills/principle-no-comments/) | verification | never write comments in code. if you feel the need to explain something, reconsider the names, types, structure or tests. if the explanation still matters, put it in the documentation. the only exception is a bare url pointing to an explanation, specification or video reference. apply this before writing any code and pass it to every subagent. |

## limitations

- parallel execution requires subagent support.
- cross-provider reviews require access to multiple model providers.
- the optional [benny automation pack](automations/benny/) requires slack, an issue tracker and an app-control adapter.
- formal verification and pr monitoring require additional tooling.
