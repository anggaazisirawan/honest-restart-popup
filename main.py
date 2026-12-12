"""Restart Required to Update: The Honest One-Line Popup — make.fun entry.

The program writes a single plain-text line to /output/entry.txt: the
brutally honest 'Restart Required to Install Updates' popup that pops
up mid-work. The honesty: this restart exists to fix a Solitaire
bug, and your 40 unsaved tabs, the invoice due at midnight, and the
render at 99% will not be coming with us — so the only real choices
are restarting now or screaming.

Standard library only, no network, deterministic: the same line is
written on every run.
"""

import os

LINE = (
    "Restart required to fix a Solitaire bug. Your 40 unsaved "
    "tabs, the invoice due at midnight, and the render at 99% "
    "will not be coming with us. [Restart now] [Scream]"
)

OUTPUT_FILENAME = "entry.txt"


def resolve_output_dir() -> str:
    """Output directory: $MAKEFUN_OUTPUT_DIR when set, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    text = LINE
    if not 1 <= len(text) <= 199:
        raise ValueError(f"line must be 1-199 chars, got {len(text)}")
    if not text.strip():
        raise ValueError("line must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")

    output_dir = resolve_output_dir()
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, OUTPUT_FILENAME)
    # Write bytes, not text: no newline translation can ever alter
    # the line, on any platform the harness runs on.
    payload = text.encode("utf-8")
    with open(output_path, "wb") as f:
        f.write(payload)

    # Verify the file on disk is byte-exact: the same line, no
    # trailing newline.
    with open(output_path, "rb") as f:
        written = f.read()
    if written != payload:
        raise ValueError("output file does not match the line exactly")

    print(f"wrote {output_path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
