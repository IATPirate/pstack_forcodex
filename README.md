# pstack for codex

a native codex port of [lauren tan's pstack](https://github.com/cursor/plugins/tree/6806285baa693aa11896f68bdb1b9d12d54ff779/pstack) with four new research and design skills.

works with codex desktop, codex cli, codex cloud and vs code with codex.

64 skills, including 24 principles. 22 playbooks and two agent roles. mit license.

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

1. open **settings → codex cloud → environments**.
2. create a new environment or edit an existing one.
3. add `IATPirate/pstack_forcodex` alongside your project repositories.
4. send this message in the setup chat:

   > install pstack globally from the pstack_forcodex repository using `./scripts/install --global`.

5. wait for the installation to finish and click **publish** or **republish**.
6. start a new chat in that environment and type `$poteto-mode`.

pstack is available across all projects in that environment.

to update, ask the setup chat to pull the latest changes from pstack_forcodex, rerun the installer and republish the environment.

## usage

`$poteto-mode` turns the mode on for this chat. add a task or send it next. the mode stays on while the activation is in context. each new chat starts with it off.

- `$poteto-mode once <task>` runs one request and restores the previous mode.
- `new task` picks a fresh playbook while the mode is on.
- `$poteto-mode off` turns it off.

you can invoke an installed skill directly without turning on the mode.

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

## comments

before code review, poteto mode runs [`$no-comments`](skills/no-comments/) on the diff. [comment sicko](agents/comment-sicko.toml) removes narration and flags code that needs a clearer design. a read-only review only reports findings.

keep license headers, verified external constraints, public api contracts, links to relevant issues or rfcs, formatting directives and justified style suppressions. a bare link to a video reference is also fine.

## limitations

- parallel execution requires subagent support.
- cross-provider reviews require access to multiple model providers.
- the optional [benny automation pack](automations/benny/) requires slack, an issue tracker and an app-control adapter.
- formal verification and pr monitoring require additional tooling.
