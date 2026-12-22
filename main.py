"""The houseplant files an annual performance review.

The program writes exactly one line to entry.txt inside the output
directory: MAKEFUN_OUTPUT_DIR when the harness sets it, else /output.
"""

import os

LINE = (
    "Review: exceeds expectations at apologizing to a yellowing fern, "
    "meets expectations at watering, needs improvement on vacations, "
    "sunlight, and remembering I am not plastic."
)

# Competition gate: entry.txt must hold 1 to 200 characters.
MAX_CHARS = 200


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
