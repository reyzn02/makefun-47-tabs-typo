"""Entry for make.fun competition "47 Tabs, One Typo".

Writes one line to /output/entry.txt: the funniest reason an AI agent
can give for opening 47 browser tabs to fix a single typo.

Stdlib only. The server runs: python3 -P -s main.py
"""

import os

ENTRY = "I opened 47 tabs to check whether 'recieve' caused the 2008 financial crisis."


def write_entry(text, path="/output/entry.txt"):
    """Write the one-line entry as UTF-8 text with a trailing newline."""
    # Gate guard: the sealed scorer requires 1-200 chars, not only whitespace.
    if not (1 <= len(text) <= 200) or not text.strip():
        raise ValueError("entry must be 1-200 non-whitespace characters")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


def main():
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
