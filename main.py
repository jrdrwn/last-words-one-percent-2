#!/usr/bin/env python3
"""Last Words at One Percent — writes the battery's last line to /output/entry.txt."""
import sys
from pathlib import Path

ENTRY = "I held 1% for forty minutes. You watched videos. We both knew how this ends."


def verify() -> int:
    text = ENTRY
    assert 1 <= len(text) <= 200, f"entry {len(text)} chars outside gate 1-200"
    assert text.strip(), "entry is only whitespace"
    text.encode("utf-8")
    print(f"verify ok: {len(text)} chars, {len(text.encode('utf-8'))} bytes, UTF-8, within gate 1-200")
    return 0


def main() -> int:
    if len(sys.argv) > 1 and sys.argv[1] == "--verify":
        return verify()
    out_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
