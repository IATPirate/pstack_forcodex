# pstack for Codex

A native Codex port of [Lauren Tan’s pstack 0.15.51](https://github.com/cursor/plugins/tree/6806285baa693aa11896f68bdb1b9d12d54ff779/pstack), with four research and design workflows and a stricter code-comment policy. MIT. Independent port.

## Install

Use Python 3.11+ and a POSIX shell. Clone this private repository with an authorized GitHub account. Run one of these commands from the checkout.

```sh
./scripts/install --project /path/to/your/project
```

For all projects under the standard home layout use this instead.

```sh
./scripts/install --global
```

Open a new Codex session in the target project. Start with `$setup-pstack` or `$poteto-help`. Check that you trust a project before enabling its local configuration. Codex can discover skills independently of whether it loads custom project roles. No automatic trust changes are made.

The installer copies 65 skills into `.agents/skills`, installs two roles in `.codex/agents` and adds a bounded section to the project's `AGENTS.md` or the user's `~/.codex/AGENTS.md`. It records the owned files and their checksums in `.codex/pstack-installed.json`. Project installs are portable when all these files are checked in together. Personal installs affect future work in other projects too. Avoid installing both scopes for the same project.

Run the same command after updating this checkout to upgrade. Use `./scripts/uninstall --project /path/to/your/project` or `./scripts/uninstall --global` to remove it. Conflicting or edited files stop the operation before changes. Save local customizations outside managed files before resolving conflicts. Unmanaged files and separately installed dependencies remain.

## Try it

| Example | Expected result |
|---|---|
| `$design-principles` Derive decision rules from our last two tradeoffs. | Proposed DESIGN_PRINCIPLES.md with examples and counterexamples |
| `$project-goals` Define success for search and indexing. | PROJECT_GOALS.md with baselines, targets, guardrails and measurement gaps |
| `$empirical-research` Test whether a set halves lookup time including construction. | Baseline, experiment, uncertainty and ADOPT, REJECT, ITERATE or INCONCLUSIVE |
| `$entropy-research` Explore a focus timer. | Ten excluded defaults and five working prototypes behind one switcher |
| `$poteto-mode` Fix the failing import. Swarm it, don't overcook it. | Reproduction, bounded delegation when available, repair and verification |
| `$no-comments` Review the diff. | A scoped audit with coverage and any mandatory conflicts |

Use `$name` for direct Codex invocation. Slash names are text aliases when the host passes them through. They do not install slash menu commands. The original 59 explicit-only skills use Codex invocation metadata. The shared instructions map natural phrases such as “swarm it” and “challenge this” to their procedures. [Browse all skills](skills/) or [open the guide](skills/poteto-help/SKILL.md).

## Code policy

Only a single bare HTTP(S) URL to explanatory material or a visual reference may occupy a comment. A reviewer checks relevance. The checker parses Python, JS, TS, JSX and TSX. Review other languages separately. Keep required notices outside code where permissible. Report irreducible conflicts. Never erase operational directives blindly.

Python source checking uses the standard library. For JS/TS install the parser once in a trusted location. From a consumer project with a project install, for example:

```sh
npm install --prefix .agents/skills/no-comments --no-save --ignore-scripts @babel/parser@7.29.21
python3 .agents/skills/no-comments/scripts/check.py src/example.ts
```

The CI workflow here checks this repository. Consumer projects can call the same checker in their CI. Installation does not change external branch protections or workflows.

## ChatGPT

Run `python3 scripts/chatgpt.py`. Upload `dist/pstack-chatgpt.zip` through Skills → Add → Upload from your computer where [skill uploads](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) are available. This is one skill named pstack with 65 indexed guides. Try “Use pstack, run entropy-research for a focus timer”. A single upload does not install Codex roles, grant filesystem access or create 65 menu entries. Without code execution the result may be a proposed experiment only.

## Scope and dependencies

- [22 playbooks](skills/poteto-mode/playbooks/), 25 principles including [the comment policy](skills/principle-no-comments/SKILL.md), and the [worker and reviewer](agents/) use native delegation where available. Fresh same-provider reviews are identified as such. Independent vendor checks remain inconclusive if required and unavailable.
- History access is limited to the visible or authorized project record. Logs that cannot be inspected are reported as missing. No extra inference service is required.
- The [Benny pack](automations/benny/) is optional and separate. Open its FOR_AGENTS.md for setup. It requires a trusted event or manual handoff and working Slack, issue tracker and app-control adapters. `make-bot-ui` needs a configured webhook for live operation. No external automations are enabled by installation.
- Video, formal verification and PR observation require their own tools. See [statechart](skills/statechart/SKILL.md) for TLC, Lean and runtime requirements. The PR watcher uses Bun and authenticated GitHub CLI access. Its launcher installs locked dependencies on first use. Check network and write access first.
- This port includes runtime sources and selected offline tests. The full upstream statechart test corpus, original site assets and platform-specific setup are available at the pinned source above.

## Verify the checkout

Use Node 24, Python 3.11+, Git and optionally Codex CLI. Run these commands from the library directory.

```sh
npm install --no-save --ignore-scripts @babel/parser@7.29.21
./scripts/validate
```

Validation covers links, role definitions, the ChatGPT bundle, installer round trips, conflicts, comment enforcement and offline statechart tests. With Codex installed it also probes skill discovery in a temporary project. For the optional PR watcher run `bun install --frozen-lockfile`, `bun test watch-pr` and `bun run typecheck` inside skills/poteto-mode/scripts. No test posts to a PR.
