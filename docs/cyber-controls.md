# Cyber Chess 2 controller posture

The original B action added 0.43 m to the current camera offset. After X this left the camera 0.0272 m below the seated baseline. B now applies the existing standing offset from the tracking baseline once. The original ZIP is unchanged.

No build step. Run node tests/cyber_controls.cjs from the repository root. It reproduced the fault and now passes for both hands and both tracking origins, with checks for ground view, posture, movement, both Shift keys, table clearance and A jump. Node chess.cjs and Python cyber_jump.py in tests also passed. Controller input was simulated.

Based on 1f3e993 including the jump focus fix. Render still serves a639197 with no deployment event for 4fadfa6. Verify deployment recovery and check X followed by B on a headset before releasing the controller change.
