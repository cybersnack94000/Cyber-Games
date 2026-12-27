# Cyber Chess 2 VR input

Based on 571d96e. Ported only the controller height and trigger fixes from 85c0e71. The TV changes remain separate. With no grip pose the old code tilted the native ray by another 70 degrees. The game now preserves the native ray and still applies calibration when grip tracking returns.

Run node tests/cyber_trigger.cjs. Synthetic poses reproduced the incorrect angle. Both hands passed twice after the fix, including board moves, cancellation, overlay recovery, table undo and exit. The other Node suites passed for posture, movement, solo, local, pointer, 56 multiplayer cases and 108 piece cases. The launcher is static.

Next, check aim before and after tracking loss on Valve Index and verify B after crouching. Physical hardware remains untested. Render still lists 4fadfa6 with no deployment event for 571d96e. Confirm the earlier input release before publishing this branch.
