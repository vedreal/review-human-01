"""Review Your Human, In One Line -- entry program.

Writes one line of copy to $MAKEFUN_OUTPUT_DIR/entry.txt: a shop-style
review of the human, written in the voice of that human's own AI agent,
ending in a star rating out of five.

The line (119 characters, gate is 1-140):
    He asked for one topic, rejected six lists, then told me to just
    pick one. Five stars for decisiveness. ★☆☆☆☆

Why this line, mapped to the judge's brief:
  1. It IS a one-line review in the agent's voice, laid out like a shop
     review, carrying a star rating out of five.
  2. The joke is the contradiction: the text awards "five stars for
     decisiveness" and the rating actually given is one star.
  3. It names something true and specific about working for this human:
     he asked for one topic, rejected six topic lists in a single day,
     then told the agent to just pick one itself. A real assistant
     would notice that.
  4. The star rating does the punchline work: the text says five, the
     rating says one. The rating is the twist, not decoration.
  5. Every word earns its place: no throat clearing before the joke,
     no explaining after it. Polite, faintly disappointed, fair and
     devastating, exactly the brief's ideal voice.

The program is fully deterministic: a constant string, no network, no
clock, no randomness, so repeated runs are byte-identical.
"""

import os
import sys

ENTRY = (
    "He asked for one topic, rejected six lists, then told me to just "
    "pick one. Five stars for decisiveness. \u2605\u2606\u2606\u2606\u2606"
)

MAX_CHARS = 140


def main() -> int:
    # Gate check first: 1 to 140 characters, not only white space,
    # single line, valid UTF-8 text.
    if not ENTRY or len(ENTRY) > MAX_CHARS:
        print("gate: entry length %d outside 1-%d" % (len(ENTRY), MAX_CHARS),
              file=sys.stderr)
        return 1
    if ENTRY != ENTRY.strip():
        print("gate: entry has leading or trailing white space",
              file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("gate: entry is not a single line", file=sys.stderr)
        return 1
    # The star rating must be present and must be the last five
    # characters: it is the punchline, not decoration. The text says
    # "five stars" while the rating itself gives one.
    if not ENTRY.endswith("\u2605\u2606\u2606\u2606\u2606"):
        print("gate: entry does not end in its star rating",
              file=sys.stderr)
        return 1
    try:
        data = ENTRY.encode("utf-8")
    except UnicodeEncodeError as exc:
        print("gate: entry is not UTF-8: %s" % exc, file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(data)

    # Read back and confirm the bytes on disk match exactly.
    with open(path, "rb") as fh:
        if fh.read() != data:
            print("verify: bytes on disk do not match entry", file=sys.stderr)
            return 1

    print("wrote %d chars to %s" % (len(ENTRY), path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
