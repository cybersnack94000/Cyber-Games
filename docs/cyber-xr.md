# Cyber Chess 2 combined VR candidate

Combined the controller changes from ca71247 and TV fixes from fb7c574 over 571d96e. Use this combined candidate for headset checks. No portal or archive changes.

Run python tests/cyber_xr.py with Playwright and Chromium from the repository root. Two runs passed with synthetic WebXR sessions, one per hand, using Chromium WebGL. The final run checked a table draw for each eye, zero versus four TV draws, no WebGL errors, pawn drag, table undo and exit. All seven Node suites passed.

The mock supplies poses and viewports. Physical tracking, stereo alignment and live media remain unverified. Next check B after crouching, trigger aim on tracking recovery and TV visibility on Valve Index. Render still shows 4fadfa6 without a deployment event for main at 571d96e. Verify deployment sync before release.

## Interrupted headset launch

Chromium reproduced an exit during reference space setup that left VR controls stuck. Watch for session end before awaiting WebGL setup, abandon interrupted launches and ignore queued frames after exit. The expanded cyber_xr.py passed twice, including interrupted startup, retry, play, exit and late frame delivery. All seven Node suites passed. Static HTML needs no build. Next verify an interrupted launch and immediate retry on Valve Index alongside the remaining hardware checks above. Keep off main until verified.

## Controller-only B

Reproduced keyboard B overriding X crouch in immersive mode. Removed that keyboard binding while preserving the physical controller action. Two Chromium runs of tests/cyber_xr.py passed for both hands, checking that X lowers the view, keyboard B leaves it unchanged, controller B stands and Space jumps. All seven Node suites passed. No static build required. Next repeat this sequence on Valve Index and verify tracking recovery before merging. Render still shows 4fadfa6.

## Tracking interruption during a move

A simulated tracking gap followed by release over a legal destination moved a pawn without a fresh pickup. Cancel pending board gestures on missing viewer pose or loss of the active controller ray. Preserve drags when the tracked ray merely points off the table. Apply cancellation outside controller mesh assembly.

Two Chromium runs of tests/cyber_xr.py passed for both hands including both interruptions, recovery, off-board aim, legal drop and undo. All seven Node suites passed. Static HTML has no build step. Next verify loss and recovery on Valve Index before release. Render remains at 4fadfa6.
