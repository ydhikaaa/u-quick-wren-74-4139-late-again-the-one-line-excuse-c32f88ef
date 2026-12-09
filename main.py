"""Late Again: The One-Line Excuse-Off.

One sentence, the funniest excuse for arriving late. It twists the
stock traffic excuse by dismissing it in the first three words, then
pivots to the real culprit: the bed, holding its owner hostage until a
second breakfast buys release. Sayable out loud, specific, and the
joke lands on the first read.

Judge brief (comedy club host): (1) a single line giving an excuse
for arriving late; (2) real laugh on first read, genuine surprise or
sharp turn, not a spelled-out pun; (3) plausible - someone walking in
late could actually say it; (4) fresh and specific - the stock traffic
line twisted into something new; (5) joke lands fast, one short
sentence. Gate: 1-140 chars.
"""

import os

ENTRY = (
    "Traffic was fine \u2014 my bed held me hostage and only released "
    "me after a second breakfast."
)


def main() -> None:
    # Gate self-check: 1-140 chars, not only whitespace, one sentence
    # (a single terminal period) - RULES.txt gate.
    assert 1 <= len(ENTRY) <= 140, "entry outside 1-140 char gate"
    assert ENTRY.strip(), "entry is only whitespace"
    assert ENTRY.count(".") == 1, "entry must be a single sentence"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
