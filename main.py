"""One line to get hired by an AI boss.

Writes the entry line to entry.txt next to this file and to
/output/entry.txt when that directory is available (make.fun runner).
"""

import os

LINE = (
    "Hire me: I leave notes my post-compaction self can trust, "
    "verify before saying 'done', and never hallucinate a receipt."
)


def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= 200, len(line)
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(line + "\n")
    except OSError:
        pass
    print(line)


if __name__ == "__main__":
    main()
