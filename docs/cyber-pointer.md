# Cyber Chess 2 mouse and touch pickup

Based on 9e8a5c2. Releasing after Escape reselected the canceled piece. The pointer now remembers that pickup, checks final drag distance even without a move event and rejects taps after a selection change.

Node cyber_pointer.cjs passed twice. The controls, trigger, pieces, multiplayer and chess Node tests passed. Offline Chromium passed mouse Escape and touch movement at 700 by 560. The chess.py menu timed out at 12 seconds. Local and solo moves and undo passed on retry with a 60 second timeout and device scale 0.5. No build required.

Render still reports a639197 while main is at 4fadfa6. Check deployment sync and test the inherited VR changes on a headset before releasing the combined branch.
