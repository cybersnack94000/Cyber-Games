# Cyber Games

Project archive — December 29, 2026.

## Project inventory

| Project | Migration status |
|---|---|
| Cyber Chess 2 / VR Offline | [Offline launcher](public/cyber-chess-2/index.html) and [migration / test record](docs/cyber-chess-2.md); baseline migrated, further export comparison pending |
| Cyber Chess / VR | Original HTML backup was located in Library history; exact current source export and version comparison pending |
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
2. **Locate and verify the requested source archive.** Search the accessible Library for `Cyber Chess VR Offline.zip`. It was not present in the current Library search results on December 29, 2026. A prior migration record says a four-file ZIP passed CRC checks and that the original backups were retained in the repository archive, but the actual ZIP artifact is not currently available to inspect in this run.
3. **Compare before importing.** Once the exact archive is available, inspect its file list, CRCs, embedded dependencies and secret/private-data exposure; compare each game file with the migrated baseline and preserve distinct versions. Do not overwrite the launcher or import unrelated files.
4. **Validate remaining runtime behavior.** Re-run the documented Node, Chromium/WebGL, offline mouse, solo-bot, undo and portal/touch tests. Native headset behavior and live streaming remain unverified and must be tested on supported hardware before being marked complete.
5. **Release gate.** Keep changes on a non-deploying branch until source provenance, migration scope, automated tests and link preservation are verified. Do not merge untested work to `main`.

## Migration status

Cyber Chess 2 offline, Four Player Chess 2D, Four Player Xiangqi Carved Wood and East King 3D are available through the portal. Cyber Chess 2's migrated baseline is preserved; the additional VR Offline archive comparison and physical-headset / streaming verification remain open. The full archive remains incomplete.
