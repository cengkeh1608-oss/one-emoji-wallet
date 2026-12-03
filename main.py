"""One Emoji for Your Wallet Today.

Writes exactly one emoji to entry.txt in MAKEFUN_OUTPUT_DIR.
The wallet was swept clean, so the emoji is a broom.
"""

import os
import sys
import unicodedata

EMOJI = "\U0001F9F9"  # BROOM


def check_one_emoji(text):
    # Exactly one codepoint, an emoji symbol, nothing else:
    # no letters, digits, punctuation, whitespace, or a second emoji.
    if len(text) != 1:
        return False
    if unicodedata.category(text) != "So":
        return False
    if text.isspace() or text.isalnum():
        return False
    # A single-codepoint emoji encodes to 4 UTF-8 bytes here;
    # reject anything that would smuggle in extra characters.
    if len(text.encode("utf-8")) != 4:
        return False
    return True


def check_gate(content):
    # Sealed scorer gate: UTF-8 text of 1 to 280 characters,
    # not only white space.
    if not (1 <= len(content) <= 280):
        return False
    if not content.strip():
        return False
    return True


def main():
    if not check_one_emoji(EMOJI):
        print("self-check failed: entry is not exactly one emoji", file=sys.stderr)
        return 1
    content = EMOJI + "\n"
    if not check_gate(content):
        print("self-check failed: entry breaks the gate", file=sys.stderr)
        return 1
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    # Read back and verify the file holds exactly the one emoji,
    # byte for byte, so a silent write problem cannot slip through.
    with open(path, "rb") as f:
        raw = f.read()
    if raw != content.encode("utf-8"):
        print("self-check failed: entry.txt does not match the entry", file=sys.stderr)
        return 1
    if raw.decode("utf-8").strip() != EMOJI:
        print("self-check failed: entry.txt is not the one emoji", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
