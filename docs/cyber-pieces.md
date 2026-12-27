# Cyber Chess 2 piece rules

Based on aabf603. The game and original archive are unchanged.

Run `node tests/cyber_pieces.cjs` from the repository root. All 108 cases passed twice. Rotated two-player positions exercise all six piece types from each seat, legal destinations, captures, pins, center pawn rules, promotion and undo. Disabling knight movement in memory triggered the expected failure.

Also passed chess.cjs, cyber_multiplayer.cjs and cyber_controls.cjs under Node. These checks exercise game logic. Browser and physical VR input were outside this change.

Render still shows a639197 while main is at 4fadfa6. Verify deployment sync and run the combined browser suite before integrating staged fixes.
