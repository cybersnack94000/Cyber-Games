# Four Player Chess 3D v2.2

The portal uses the tested play.html from migration/four-player-3d-v2-2 and the original ZIP backdrop. The archive still contains the original index.html. No build step.

With Python Playwright and Chromium on PATH, tests/chess_3d.py passed all four seats with clockwise mouse input and counterclockwise simulated phone taps. Each case checked three bot replies and exact board restoration after undo. The portal, east_king, four_player_2d and xiangqi_wood Python regression scripts also passed.

Hold for deployment verification. On December 26 Render had no events for main 4fadfa6 and still served a639197 despite commit auto-deploy being enabled. Verify East King on Render before merging this branch. Recheck main for concurrent work, then verify /four-player-3d/ and its backdrop after release.
