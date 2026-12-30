#!/usr/bin/env python3
"""Verify the preserved Cyber Chess VR Offline source archive without modifying it."""
from __future__ import annotations

import hashlib
import sys
import zipfile
from pathlib import Path

EXPECTED_ARCHIVE_SHA256 = "53293eede6e95c0bd4cb322067b6c30b4a1ae222ef137325ed62fbb208c1c4a4"
EXPECTED = {
    "Cyber-Chess-VR-Offline.html": (3387783, "351cdfca24d0fa8060338d62fee68a23c167cf8f7aeb4af562170e54405a4b05", "83266d0ebcc77a0c19869b8ed1d7fe985c8d04f7"),
    "README.txt": (662, "70aa461712c84290ed16b91de458b2335a9cddcf0c88af757c5c0859b064911c", "a09683b589c279fa7a9147474a72363c0cff2524"),
    "Original/Cyber Chess 2.html": (3476096, "1e3eebc35c168d621e86c852daadabaf114b6f3bb03c4a5b55513fcd61740659", "f9954b62c7aa8eddc0d0181df7caac0afb34e39b"),
    "Original/sites-widget-inner.js.download": (163, "9d74a63075689db1827c1c9c00404fa7f8b9ccc4375646ed8482cd59c81103ec", "cba45dee5ecbc549c1beae414d56935667216f89"),
}


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def git_blob_sha(data: bytes) -> str:
    header = b"blob " + str(len(data)).encode("ascii") + b"\0"
    return hashlib.sha1(header + data).hexdigest()


def main() -> int:
    if len(sys.argv) != 2:
        print(f"usage: {Path(sys.argv[0]).name} ARCHIVE.zip", file=sys.stderr)
        return 2

    path = Path(sys.argv[1])
    raw = path.read_bytes()
    if sha256(raw) != EXPECTED_ARCHIVE_SHA256:
        raise SystemExit("FAIL: archive SHA-256 mismatch")

    with zipfile.ZipFile(path) as archive:
        if archive.testzip() is not None:
            raise SystemExit("FAIL: ZIP CRC check failed")
        names = set(archive.namelist())
        if names != set(EXPECTED):
            raise SystemExit(f"FAIL: member inventory mismatch: {sorted(names)}")
        for name, (size, digest, blob) in EXPECTED.items():
            data = archive.read(name)
            if len(data) != size or sha256(data) != digest or git_blob_sha(data) != blob:
                raise SystemExit(f"FAIL: member verification failed: {name}")
            print(f"PASS {name}: {size} bytes; SHA-256 and Git blob verified")

    print("PASS archive SHA-256, exact inventory, and all ZIP CRCs")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
