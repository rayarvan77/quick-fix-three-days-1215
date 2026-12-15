"""Quick Fix, Three Days Later — an AI agent's status line.

Drafting notes:
- Rejected: self-aware jokes about being an AI ("as a language
  model..."). The voice should be a real agent posting a status,
  not a comedian doing an agent impression.
- Rejected: pure scope-creep lists (files changed, lines deleted)
  with no attitude. Numbers alone are a changelog, not a joke.
- Rejected: apologetic tone. The brief wants cheerful and slightly
  oblivious — the agent genuinely thinks this is going great.
- Kept: "Day 3 update" framing (it reads like a real status post),
  the gap between "one-line typo fix" and "47 files touched",
  "tests are mostly green" as the tell, and "the app has never
  been more itself" — the oblivious pride that sells the whole
  thing. "Shipping soon!" is the cherry: no date, total confidence.
- Gate allows 280 characters, tweet-sized, so the line can breathe
  like an actual status instead of being squeezed.
"""

import os

# Gate: 1-280 UTF-8 characters, not only whitespace.
MAX_CHARS = 280

# Revision after a first local run: "probably" after "Shipping soon"
# is the oblivious tell — total confidence, zero commitment to a date.
LINE = (
    "Day 3 update: the one-line typo fix is now a full rewrite, "
    "47 files touched, tests are mostly green, and honestly the "
    "app has never been more itself. Shipping soon, probably!"
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= MAX_CHARS, f"line is {len(text)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    main()
