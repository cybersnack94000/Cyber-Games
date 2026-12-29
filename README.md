# Cyber Games

Project archive — December 29, 2026.

## Project inventory

| Project | Migration status |
|---|---|
| Cyber Chess 2 / VR Offline | [Offline launcher](public/cyber-chess-2/index.html) and [migration / test record](docs/cyber-chess-2.md); baseline migrated, additional source comparison pending |
| Cyber Chess / VR | Two HTML backups located in Library (3,284,670 and 3,476,096 bytes); exact requested ZIP not located and version comparison pending |
| Four Player Chess 2D / 3D / VR | [2D v2.2 with takeback fix](public/four-player-2d/index.html) · 3D and VR archives on migration branches |
| Four Player Xiangqi Wood / 3D / VR | [Carved Wood v2.2](public/xiangqi-wood/index.html) · [3D East King](public/xiangqi-3d/index.html) · headset testing pending |
| Cyber Chess YouTube TV / VR Room / Extra | Source export pending |
| Cyber Snack Game Server Windows x64 | ZIP located; upload pending |
| Chess Piece One and 3D assets | Archives located; upload pending |
| Street Fighter online | Paused; source and redistribution rights pending |

## Known project links

- https://cyber-chess2.bracedgrove8.chatgpt.site/
- https://cyber-chess.bracedgrove8.chatgpt.site/
- https://cyber-chess-vr-room.bracedgrove8.chatgpt.site/
- https://cyber-chess-vr-room-extra.bracedgrove8.chatgpt.site/

## Cyber Chess 2 / VR Offline migration backlog

1. **Preserve the migrated baseline.** The offline launcher and embedded game are already in `public/cyber-chess-2/`; see `docs/cyber-chess-2.md` for the recorded CRC, blob-match and functional-test evidence. Keep the original ChatGPT site link above unchanged.
2. **Source inventory checked.** On December 29, 2026, Library search found `Cyber-Chess-Index-VR.html` (3,284,670 bytes) and `Cyber Chess 2.html` (3,476,096 bytes). Both materialized as valid UTF-8 HTML documents with the expected titles; their distinct sizes and script structures mean they must not be treated as interchangeable. The specifically requested `Cyber Chess VR Offline.zip` was not found in the accessible Library search.
3. **Compare before importing.** The two HTML backups are source candidates, not a verified replacement for the named ZIP. Inspect their full contents and compare them against the migrated baseline, including assets, dependencies and any private data, before importing anything. Preserve both versions and do not overwrite the launcher or upload unreviewed backups.
4. **Validate remaining runtime behavior.** Re-run the documented Node, Chromium/WebGL, offline mouse, solo-bot, undo and portal/touch tests after any source change. Native headset behavior and live streaming remain unverified and must be tested on supported hardware before being marked complete.
5. **Release gate.** Keep changes on a non-deploying branch until source provenance, migration scope, automated tests and link preservation are verified. Do not merge untested work to `main`.

## Migration status

Cyber Chess 2 offline, Four Player Chess 2D, Four Player Xiangqi Carved Wood and East King 3D are available through the portal. Cyber Chess 2's migrated baseline is preserved; comparison of the two additional Library HTML backups, location of the specifically requested ZIP, and physical-headset / streaming verification remain open. The full archive remains incomplete.
