"""Write the blind-pick passage returned by the site to /output/entry.txt.

The passage is filled in once the operator has made the blind pick and the
site has returned the_whole_passage; until then this holds a placeholder.
"""

import os

# Replaced verbatim with the_whole_passage after the blind pick.
ENTRY = "Awaiting the operator's blind pick."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
