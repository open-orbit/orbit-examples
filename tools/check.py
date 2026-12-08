"""Verify the published, redistributable dataset inventory."""

import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def main():
    manifest = json.loads((ROOT / "examples.json").read_text(encoding="utf-8"))
    files = {path.relative_to(ROOT).as_posix() for path in (ROOT / "cases").rglob("*") if path.is_file()}
    indexed = set()
    for case in manifest["cases"]:
        for relative, digest in case["files"].items():
            if relative not in files or relative in indexed or not relative.startswith(f"cases/{case['id']}/"):
                raise SystemExit(f"Unexpected case path: {relative}")
            indexed.add(relative)
            if hashlib.sha256((ROOT / relative).read_bytes()).hexdigest() != digest:
                raise SystemExit(f"Case digest mismatch: {relative}")
    if files != indexed:
        raise SystemExit(f"Unindexed case files: {sorted(files - indexed)}")
    print(f"Verified {len(manifest['cases'])} cases and {len(indexed)} files.")


if __name__ == "__main__":
    main()
