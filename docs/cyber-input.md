# Cyber Chess 2 input release

The standalone launcher matches the original ZIP on main at 4fadfa6 before applying the keyboard focus, pointer cancellation and cursor status fixes from 85c0e71. The portal and archive are unchanged. No build step is needed.

Node chess, cyber_multiplayer, cyber_pieces and cyber_pointer passed, as did offline Chromium cyber_status.py. Complete the remaining browser checks before merging and verify the resulting commit on Render. The previous deployment was manual.

Keep the controller, trigger and TV changes on fix/cyber-chess-2-status for headset validation. Port only their remaining differences after this release.
