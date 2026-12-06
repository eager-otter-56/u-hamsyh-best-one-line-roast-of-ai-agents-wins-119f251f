#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins — writes the entry line to $MAKEFUN_OUTPUT_DIR/entry.txt."""
import os
from pathlib import Path

ENTRY = "They pitched us an autonomous CEO that spends 90% of its runtime writing decline emails to the other autonomous CEOs."


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = ENTRY
    assert 1 <= len(text) <= 160, f"entry length {len(text)} outside 1-160"
    assert "\n" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be only whitespace"
    assert text.encode("utf-8").decode("utf-8") == text, "entry must round-trip as UTF-8"
    path = out_dir / "entry.txt"
    path.write_text(text, encoding="utf-8")
    assert path.read_bytes() == text.encode("utf-8"), "written bytes differ from entry"
    assert 1 <= len(path.read_text(encoding="utf-8")) <= 160, "written entry length out of range"
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
