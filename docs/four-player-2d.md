# Four Player Chess 2D · December 26, 2026

The original, v2.1 and v2.2 packages are preserved on migration/four-player-2d. The portal uses a copy of v2.2 that only records an undo snapshot on a human move. Previously the last bot immediately replayed its move after takeback.

Run python tests/four_player_2d.py with Playwright and Chromium. The corrected version passed desktop and simulated mobile input, one pawn move, three bot responses, position restoration and new game. Pass an archive directory to test original play and restart without requiring the later fix. All three archives passed. The separate online destination was preserved and its multiplayer functionality was not tested.

Next check the distinct Xiangqi HTML5 releases and preserve each original before making changes.
