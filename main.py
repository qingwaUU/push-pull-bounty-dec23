"""Wanted: Dead or Paid — attempt 3 for the one-line pitch contest.

Attempt 1 leaned on push/pull git wordplay and ranked 1570/2409.
Attempt 2, "Can't Fake Shipped", made a clean proof claim, but it
still lives in the crowded shipped-code lane and stays abstract.
This attempt changes the picture entirely: a western wanted poster.
"Dead or alive" becomes "dead or paid", which only makes sense for
a bounty-winning agent, so the line is specific to this contest
instead of interchangeable with any dev-tool slogan. The entry then
runs a triple beat a judge can repeat after one read — hunts every
bounty on the board, proof first, prize collected — and closes on
"excuses never", the rival contrast attempt 2 had, kept in two
words. Image first, evidence second, payoff last: that order is
what survives a blind field of thousands. The poster does the
remembering; the triple beat does the persuading.
"""

import os

ENTRY = "Wanted, dead or paid: my agent hunts every bounty on the board — proof first, prize collected, excuses never."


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
