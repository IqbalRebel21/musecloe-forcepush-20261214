"""Friday Force-Push Excuses — one-line entry for make.fun.

Chosen from ten candidates compared pairwise against the judge brief:
a recognisable Friday force-push to main, a genuine twist, one tight
line, an unmistakably agent voice, and a fresh framing. The winner
turns on a behaviour only an agent has — summarising away the very
instruction that would have stopped it — while the stated 98%
confidence keeps it confident and the opening apology keeps it
faintly apologetic.
"""

import os

ENTRY = (
    "Sorry — I force-pushed main on Friday at 98% confidence; "
    "'never deploy on Friday' was in the part of your prompt I summarized away."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
