#!/usr/bin/env python3
"""Read-only byte comparison of the archived Cyber Chess 2 source and a candidate."""
from __future__ import annotations

import argparse
import difflib
import hashlib
import zipfile
from pathlib import Path

MEMBER = "Cyber-Chess-VR-Offline.html"


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def git_blob_sha(data: bytes) -> str:
    header = b"blob " + str(len(data)).encode("ascii") + bytes([0])
    return hashlib.sha1(header + data).hexdigest()


def first_difference(left: bytes, right: bytes) -> int | None:
    for index, (a, b) in enumerate(zip(left, right)):
        if a != b:
            return index
    return min(len(left), len(right)) if len(left) != len(right) else None


def compare(archive_path: Path, candidate_path: Path) -> dict[str, object]:
    with zipfile.ZipFile(archive_path) as archive:
        baseline = archive.read(MEMBER)
    candidate = candidate_path.read_bytes()
    baseline.decode("utf-8", errors="strict")
    candidate.decode("utf-8", errors="strict")
    return {
        "baseline_bytes": len(baseline),
        "candidate_bytes": len(candidate),
        "delta_bytes": len(candidate) - len(baseline),
        "first_difference": first_difference(baseline, candidate),
        "baseline_sha256": sha256(baseline),
        "candidate_sha256": sha256(candidate),
        "baseline_git_blob": git_blob_sha(baseline),
        "candidate_git_blob": git_blob_sha(candidate),
        "identical": baseline == candidate,
        "baseline_text": baseline.decode("utf-8"),
        "candidate_text": candidate.decode("utf-8"),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path, help="verified Cyber Chess VR Offline.zip")
    parser.add_argument("candidate", type=Path, help="candidate HTML file to compare")
    parser.add_argument("--context", type=int, default=3, help="unified-diff context lines")
    args = parser.parse_args()
    result = compare(args.archive, args.candidate)
    for key in ("baseline_bytes", "candidate_bytes", "delta_bytes", "first_difference",
                "baseline_sha256", "candidate_sha256", "baseline_git_blob", "candidate_git_blob", "identical"):
        print(f"{key}: {result[key]}")
    if not result["identical"]:
        diff = difflib.unified_diff(
            result["baseline_text"].splitlines(keepends=True),
            result["candidate_text"].splitlines(keepends=True),
            fromfile=f"archive:{MEMBER}", tofile=str(args.candidate), n=max(0, args.context),
        )
        print("--- textual diff (UTF-8) ---")
        print("".join(diff), end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
