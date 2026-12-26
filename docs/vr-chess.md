# Four Player VR Chess

Staged on top of Four Player Chess 3D commit 7b5fba5. The self-contained page matches the HTML5 ZIP and migration/four-player-vr-html5 byte for byte. The existing online link remains intact. No build step.

Python Playwright with Chromium passed tests/vr_chess.py on desktop and simulated phone. All three modes completed a round and restored the board after undo, including with simulated unsupported WebXR and denied session access. The portal, chess_3d, east_king, four_player_2d and xiangqi_wood tests passed. Physical headset and controller input remain unverified.

On December 26 Render still served a639197 with no event for 4fadfa6. Check Render's GitHub integration and verify East King first. Once 3D is merged, compare this branch with main and apply only the VR changes if the earlier release was squashed.
