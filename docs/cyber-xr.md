# Cyber Chess 2 combined VR candidate

Combined the controller changes from ca71247 and TV fixes from fb7c574 over 571d96e. Use this combined candidate for headset checks. No portal or archive changes.

Run python tests/cyber_xr.py with Playwright and Chromium from the repository root. Two runs passed with synthetic WebXR sessions, one per hand, using Chromium WebGL. The final run checked a table draw for each eye, zero versus four TV draws, no WebGL errors, pawn drag, table undo and exit. All seven Node suites passed.

The mock supplies poses and viewports. Physical tracking, stereo alignment and live media remain unverified. Next check B after crouching, trigger aim on tracking recovery and TV visibility on Valve Index. Render still shows 4fadfa6 without a deployment event for main at 571d96e. Verify deployment sync before release.
