# Four Player VR Chess

Integrated the VR launcher from 9ac9276 over 656414e, retaining the 3D tile fix and all prior portal links. The VR page matches index.html in the original HTML5 ZIP byte for byte. No build step.

Chromium with Playwright passed tests/vr_chess.py for local, custom and solo play and undo on desktop and simulated phone. Verified unsupported WebXR fallback and two denied launch attempts followed by playable desktop games. All 16 tests/chess_3d.py cases and tests/portal.py passed, including a Cyber Chess 2 touchscreen move.

Physical headset controls remain unverified. Next test VR launch, controller move, undo and exit on headset. On December 27 Render still listed 4fadfa6 instead of main 571d96e. Check deployment synchronization before publishing. If 3D has merged separately, apply only this commit over the updated portal.
