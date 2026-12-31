# Benny for Codex

Point Codex at [setup-benny](skills/setup-benny/SKILL.md) in this directory. This optional pack is separate from the 65 registered skills. It requires a Slack reader, a tracker adapter, repository tools and a real app-control skill. Do not enable external writes by default.

Use [triage](templates/triage-automation-prompt.md) and [reproduction](templates/reproduce-automation-prompt.md) with one verified root message. An external event source or a manual handoff must provide the event. The installer does not subscribe to Slack, open pull requests or provision credentials.
