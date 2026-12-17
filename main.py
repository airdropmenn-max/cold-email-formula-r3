import os

TEXT = """RULE: Fill brackets with specific facts, or cut the line. Never send brackets; keep subjects under 40 chars.
SUBJECT (pick 1):
1. [Company] after [trigger]
2. What does [pain] cost weekly?
3. 2-min teardown for [Company]
EMAIL:
Hi [Name] - saw [trigger] at [Company] (e.g. "new hub, 14 roles open"). Then [pain] starts costing paid hours weekly.
We [fix] (e.g. "automate the handoff") without a rebuild: [proof] ("Acme: 6 hrs/week to 40 min, same team"). Pilot: one team, 2 weeks; if no [result], stop and keep the notes.
Reply YES and I'll send [Company]'s 1-page plan - 2-min read, no call unless you ask.
- [You]
P.S. It names the first fix, cost, and stop rule - judge it without a meeting.
DAY 3: [Name], if [pain] depends on one person's memory, fix that first - it is the cheapest win after [trigger]. Want it mapped for [Company]? Reply MAP.
DAY 7: Should I close your file, [Name]? Reply LATER for next quarter, or name the right owner. Either way, I stop here. - [You]"""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
