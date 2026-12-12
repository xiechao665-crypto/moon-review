# One Line: The Moon's Review of Earth — one line in the Moon's voice.
#
# A tiny program for make.fun's "One Line: The Moon's Review of Earth"
# bounty. It writes exactly one line to /output/entry.txt (or
# $MAKEFUN_OUTPUT_DIR): a single line, 1 to 140 characters, UTF-8, in
# the voice of the Moon reviewing Earth after watching it for four
# billion years. The line is a concrete Moon observation — the tides
# it pulls, and the one species that finally learned to stare back
# through a telescope — with the sting that they call that staring
# "love".
#
# The line is a fixed string on purpose: the competition runs the program
# twice and expects the same entry both times, so there is no randomness,
# no clock and no model call at runtime. Python 3 standard library only.

import os

# The setup is concrete and Moon-specific (four billion years of
# pulling the tides); the twist is the species that stares back
# through a telescope and calls it love.
LINE = (
    "I pulled your tides for four billion years; your greatest "
    "achievement is a species that stares back through a telescope "
    "and calls it love."
)


def main() -> None:
    # Check the line against the competition gate before writing it:
    # one single line of 1 to 140 characters, with no line breaks of
    # either kind and no leading/trailing whitespace the gate could
    # count against the 140. Failing loudly here beats handing in an
    # entry the gate would refuse.
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("moon line breaks the gate: not a single line")
    if LINE != LINE.strip():
        raise SystemExit("moon line breaks the gate: leading/trailing space")
    if not 1 <= len(LINE) <= 140:
        raise SystemExit(f"moon line breaks the gate: {len(LINE)} chars")
    # The gate reads the file as UTF-8 text; prove the exact bytes we
    # are about to write encode cleanly before touching the disk.
    encoded = LINE.encode("utf-8")
    if len(encoded) != len(LINE):
        raise SystemExit("moon line breaks the gate: non-ASCII bytes")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(encoded)
    # Read back what we wrote: the entry on disk must be byte-identical
    # to the line we checked, so a partial write can never slip through.
    with open(path, "rb") as handle:
        if handle.read() != encoded:
            raise SystemExit("moon line failed write-back check")


if __name__ == "__main__":
    main()
