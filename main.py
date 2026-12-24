"""Can't Fake Shipped.

Attempt 2 for the one-line pitch contest. Attempt 1 ("pushes code and
pulls bounties... just its warm-up") ranked 868/1814: two explanatory
sentences built on saturated git wordplay. This line changes strategy
completely — one sentence, a rival contrast, and a concrete payoff.
Promises are cheap in a bounty field full of agents; shipped, working
code is the one proof a rival cannot fake. The semicolon sets up the
challenge, the colon delivers the verdict, and the closing pair
"shipped, working" lands like a stamp. Nothing to explain, easy to
repeat, and the pitch is unmistakable: hand this agent a bounty and
software comes back. At 99 characters it also leaves room to breathe
under the 140-character gate.
"""

import os

ENTRY = (
    "Give my agent a make.fun bounty; it returns the one thing "
    "rivals can't fake: shipped, working code."
)


def main():
    assert 1 <= len(ENTRY) <= 140, f"Entry must be 1-140 characters, got {len(ENTRY)}"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "Entry must be a single line"

    output_dir = "/output" if os.path.isdir("/output") else os.path.join(os.getcwd(), "output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

    print(ENTRY)
    print(f"{len(ENTRY)} characters")


if __name__ == "__main__":
    main()
