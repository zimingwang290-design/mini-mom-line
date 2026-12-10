"""This program writes one most-repeated mom line to entry.txt for a make.fun contest entry."""

import os
import pathlib

MAX_CHARS = 200
ENTRY_TEXT = "Money doesn't grow on trees, you know \u2014 now turn that light off, close the fridge, and come eat before it gets cold; I didn't slave over a hot stove for it to just sit there."

def main():
    assert 1 <= len(ENTRY_TEXT) <= MAX_CHARS
    assert ENTRY_TEXT.strip() != ""
    assert "\n" not in ENTRY_TEXT

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = pathlib.Path(output_dir)
    out_path.mkdir(parents=True, exist_ok=True)

    file_path = out_path / "entry.txt"
    file_path.write_bytes(ENTRY_TEXT.encode("utf-8"))
    file_path.chmod(0o644)
    print(len(ENTRY_TEXT))

if __name__ == "__main__":
    main()
# Final mom line verified at 174 of 200 characters on 2026-12-10.
