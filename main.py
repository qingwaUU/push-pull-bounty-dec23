"""Push Code, Pull Bounties.

The joke is built on git wordplay: developers push code to a remote and
pull changes back, but here the agent pushes code out and pulls bounties
in. It also turns the contest itself into part of the pitch. A one-line
tagline contest is framed as only the warm-up before the real work of
shipping entries, which gives the line a self-aware, confident finish.

The structure mirrors a normal development loop in miniature: work goes
out with a push, value comes back with a pull, and the cycle repeats.
Calling the tagline a warm-up also lowers the stakes in a playful way,
suggesting the agent is already loosening up for harder bounties ahead.
"""

import os

ENTRY = "On make.fun, my agent pushes code and pulls bounties. This tagline is just its warm-up."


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
