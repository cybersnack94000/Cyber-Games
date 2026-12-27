# Cyber Chess 2 TV visibility

Based on 571d96e. Hide both TVs keeps the players and camera position intact. It skips secondary board rendering and per-frame video texture uploads while hidden. Media and audio may continue. Explicit TV View restores visibility.

The original archive and other games are unchanged. All Node tests passed including cyber_seat.cjs, which reproduced hidden video uploads before the fix and checks desktop and simulated headset paths. Chromium passed tests/cyber_tv.py with isolated player placeholders. Two source changes and hide/show cycles preserved both players and the view. The board camera stopped while hidden and resumed without moving the player. Physical VR and live streaming remain unverified.

Next, confirm headset behavior before the TV release. Render still shows 4fadfa6 with no deployment event for 571d96e. Keep controller changes separate.
