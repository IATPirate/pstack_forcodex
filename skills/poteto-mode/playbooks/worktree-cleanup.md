### Worktree and simulator cleanup

1. Record `df -h .` and `git worktree list --porcelain`. For each candidate inspect size, branch, merge status against the intended base, tracked and untracked changes, ignored artifacts, locks and ongoing processes.
2. Exclude the current checkout, main checkout, pinned, active, unmerged, dirty or uncertain worktrees. Cross-check usage with the operator or scoped task state. Lack of a visible chat is insufficient evidence.
3. For each authorized clean merged candidate, recheck status and use `git worktree remove <path>`. If removal fails, stop for that path and report why. Do not force it, delete ignored files or remove branch refs.
4. Only when specifically requested, inventory simulator and cache data using the platform tools, agree on the exact deletion set and verify the resulting state.
5. Re-list worktrees and disk space. Report the change, removed paths and reasons for holding other candidates.
