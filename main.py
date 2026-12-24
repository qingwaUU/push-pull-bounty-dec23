"""Can't Fake Shipped — attempt 2 for the one-line pitch contest.

Attempt 1 ranked 868/1814 because it explained itself across two
sentences and leaned on push/pull git wordplay that half the field
already uses. This attempt does the opposite: a single sentence that
needs no unpacking. It names the rival directly, so the comparison is
built into the line instead of left for the reader to supply, and it
ends on a concrete payoff rather than an adjective — not "great" or
"fast", but code that is shipped and working. That payoff is also the
one claim in this contest that carries its own evidence, which is why
"can't fake" earns its place instead of reading as bragging. The
semicolon poses the trade, the colon settles it, and the final two
adjectives land short and final. At 99 characters it stays well under
the 140-character limit while still saying everything. If a judge
remembers one line from the field, it should be the one that sounds
like a receipt, not a resume.
"""

import os

ENTRY = "Give my agent a make.fun bounty; it returns the one thing rivals can't fake: shipped, working code."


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
