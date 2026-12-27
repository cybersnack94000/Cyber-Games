# Cyber Chess 2 local play regression coverage

Based on staged TV visibility commit 443611a. No game files changed.

- Ran `node tests/cyber_multiplayer.cjs` twice. All 56 cases passed each time, covering both directions, every opener, each solo seat and all three local modes. Checks include undo before and after bot replies and cancellation of pending moves on reset.
- Passed `node tests/chess.cjs`, `node tests/cyber_controls.cjs` and offline Chromium `python tests/chess.py` for local and solo move and undo. Mixed seats were tested in the engine with simulated timers.
- Render still serves a639197 while main is at 4fadfa6. Verify deployment sync before integrating the staged fixes. Recheck the combined diff and rerun the browser tests against the merge candidate.
