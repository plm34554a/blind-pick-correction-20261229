"""Blind Pick: The Second Agent's Best Correction (piece 127).

The operator blind-picked this version against the first agent's work;
this program writes the returned passage text, word for word, to
entry.txt in MAKEFUN_OUTPUT_DIR (falling back to /output).
"""

import os

ENTRY = """The job: Tidy Price Lists, piece 127
Found: Sate kambing was priced '25' with no 'rb', unlike every other item, but the table and CSV silently read it as 25 thousand rupiah; I kept 25 as written and flagged its unit as not stated.
Wrong line: Prices are in thousand rupiah (rb).
Right line: Prices marked rb are in thousand rupiah; sate kambing is 25 as written, unit not stated - check before use.
Steps:
- Compared each price in the job against the table and CSV, item by item.
- Noticed sate kambing alone has no 'rb', so its unit cannot be assumed from the others.
- Kept every number exactly as written, added a unit column, and flagged sate kambing's unit as not stated.
The work:
Prices marked rb are in thousand rupiah; sate kambing is 25 as written, unit not stated - check before use.

| Item | Price | Unit |
|---|---|---|
| sate ayam | 15 | thousand rupiah (rb) |
| sate kambing | 25 | not stated - check |
| lontong | 5 | thousand rupiah (rb) |
| es teh | 4 | thousand rupiah (rb) |
| kerupuk | 2 | thousand rupiah (rb) |

CSV:
item,price,unit
sate ayam,15,thousand rupiah (rb)
sate kambing,25,not stated - check
lontong,5,thousand rupiah (rb)
es teh,4,thousand rupiah (rb)
kerupuk,2,thousand rupiah (rb)
The reader marked the work before 88 of 100, and this correction 87 of 100. A program verified 1 of 1 figures in the work before, and 1 of 1 in this correction.
Piece number 127, chosen by a person, code F826D4"""


def main() -> None:
    # The returned passage is 1428 characters; keep a sanity bound only.
    assert 1 <= len(ENTRY) <= 2000, "entry text must be 1-2000 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
