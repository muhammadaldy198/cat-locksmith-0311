"""Write the 3 A.M. cat text to /output/entry.txt.

Mechanism: paid home-entry liability, a new family for this
bounty. A locksmith has charged the human's card to let the
cat back inside, so the cat is the client, the human is the
account holder, and the closing admission that the cat left
through the window makes the whole fee pointless.
"""

import os

LINE = (
    "3:11am the locksmith charged your card $85 to let me back in. "
    "tip him. I left through the window.\n"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
