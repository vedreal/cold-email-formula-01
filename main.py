#!/usr/bin/env python3
"""Write the cold email formula entry to /output/entry.txt."""
import os

ENTRY = """SUBJECT (pick one):
1. [Company]: cut [pain] by [X%]?
2. Quick idea for [team/process]
3. [Name], saw [trigger] at [Company]
4. How [peer company] fixed [pain]
5. [Name], one idea before [deadline]

Hi [Name],

Saw [specific trigger: launch, new hire, post] at [Company]. That usually means [role] teams start feeling [pain], often because [root cause].

We help [similar teams] get [clear outcome] without [trade-off they hate]. [Peer company] saw [result] in [timeframe]. It starts with [one team/workflow], so there is no big rollout or rip-and-replace.

Worth a look? Reply "send" and I will share a 2-minute breakdown tailored to [Company]. No call, no pitch deck.

[Your name]
[Title], [Product]

FOLLOW-UP (send day 3, same thread):
Hi [Name], one useful detail: [peer company] started by fixing [first small step], and that alone delivered [small win]. Want the same first step mapped for [Company]? Reply "send" and I will share it.

[Your name]"""


def main():
    out = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        # Local fallback when /output is not writable.
        out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(out, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {out}")
    print(ENTRY)


if __name__ == "__main__":
    main()
