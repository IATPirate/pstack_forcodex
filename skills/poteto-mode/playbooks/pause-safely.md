### Pause safely

**You own a clean stop. Leave a checkpoint a cold-start agent can resume from.** Use when requested or at an imminent hard resource limit. A recoverable interruption only needs a checkpoint, then continue.

1. Stop at a safe boundary. Finish the current atomic step or back out of it. Start nothing new, and cancel any nested subagents.
2. Take no irreversible action to pause. No PR or push without authority.
3. Make the work durable. If permitted, commit only your own scoped paths in a clear `wip:` commit. Otherwise preserve local edits and identify them in the handoff. If the tree is broken, say so in the commit body in one line.
4. Write the resume note off-context. Capture intent, what you were doing, progress and what's verified, current state, next steps, key files, and gotchas. Choose a durable workspace location and exclude secrets. If a show-me-your-work trail exists, point at it instead of duplicating it.

**Reply:** where you are in the loop, what's on disk versus still in your head (paths, no diff dumps), the commits you made and whether the tree is clean, and the first action on resume. This is a pause, not a final report.
