#!/usr/bin/env python3
"""The First $1,000 Playbook entry.

Writes one short plan for making $1,000 in the first week with an
AI agent, to /output/entry.txt. Standard library only.
Deterministic: the same text is written on every run.
"""

import os

PLAN = "Sell one-page websites to local businesses. Day 1: the agent builds one demo page and lists 200 nearby businesses with no website or a broken one, from Google Maps. Days 2-3: it emails each owner a personal pitch with the demo link: a $200 page, live in 48 hours. Expect 10% replies and about 1 in 3 replies to buy, so 6 sales. Days 4-7: it builds each page from the owner's photos and menu, publishes it on free hosting, and takes payment upfront by card link. Math: 6 x $200 = $1,200, minus ~3% card fees = $1,164 in hand. Startup cost: $0. Start today: list 50 plumbers with no website."

HERE = os.path.dirname(os.path.abspath(__file__))


def main() -> None:
    if not 1 <= len(PLAN) <= 900:
        raise ValueError(f"plan must be 1-900 characters, got {len(PLAN)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(PLAN)
    os.chmod(out_path, 0o644)
    print(out_path)


if __name__ == "__main__":
    main()
