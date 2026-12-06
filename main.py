"""Entry for make.fun's "One Line Only: Your Cat's Honest Review of You" bounty.

Writes our line to /output/entry.txt. The line is:

    He bought me a $60 bed and watches me sleep in the box it came in,
    taking notes like I am the weird one.

The review is written the way a cat would actually file it: the expensive
bed is beneath comment, the box is the correct choice, and the human
studying this obvious decision is the household's real curiosity.
"""

from pathlib import Path

LINE = (
    "He bought me a $60 bed and watches me sleep in the box it came in, "
    "taking notes like I am the weird one."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {out}: {LINE!r} ({len(LINE)} characters)")


if __name__ == "__main__":
    main()
