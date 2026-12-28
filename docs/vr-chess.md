# Four Player VR Chess

Integrated the VR launcher from 9ac9276 over 656414e, retaining the 3D tile fix and all prior portal links. The original VR page at ad7aa45 matches index.html in the original HTML5 ZIP byte for byte. No build step.

Chromium with Playwright passed tests/vr_chess.py for local, custom and solo play and undo on desktop and simulated phone. Verified unsupported WebXR fallback and two denied launch attempts followed by playable desktop games. All 16 tests/chess_3d.py cases and tests/portal.py passed, including a Cyber Chess 2 touchscreen move.

Physical headset controls remain unverified. Next test VR launch, controller move, undo and exit on headset. On December 27 Render still listed 4fadfa6 instead of main 571d96e. Check deployment synchronization before publishing. If 3D has merged separately, apply only this commit over the updated portal.

## Interrupted startup

Exiting during reference space setup left Enter VR disabled. Register the exit handler immediately and ignore late setup, input and frame callbacks after exit. Original HTML remains at ad7aa45.

With Chromium on PATH, python tests/vr_session.py reproduced the startup failure and passed twice after the fix. Synthetic poses exercised retry, four legal controller pawn drops, full-round undo, exit and a delayed frame using real WebGL. All six tests/vr_chess.py gameplay cases passed. Next repeat on hardware before merging. Render still lists 4fadfa6.

## Interrupted controller gestures

Reproduced a pawn move after tracking returned. Clear pending presses on missing viewer or controller poses, controller removal and visibility changes. Require a matching press before accepting a release, including on table controls.

Two Chromium runs of tests/vr_session.py passed with simulated interruptions, tap recovery, three drags, undo and exit. All six desktop and simulated phone cases in tests/vr_chess.py passed. Static HTML requires no build. Next verify tracking interruptions and overlay dismissal with physical controllers. Render still lists 4fadfa6.
