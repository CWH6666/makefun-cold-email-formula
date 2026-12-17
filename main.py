"""Title: The 4-Line Cold Email Any Sales Team Can Send

Drafts considered:
1. Long-form template with intro paragraph, feature list, social proof block - too long, reads like a brochure.
2. "Quick question" style with only a teaser and no value - copyable but feels like a trick.
3. Problem-agitate-solve with three pain bullets - solid, but generic and hard to personalise fast.
4. Subjects + personalised opener + one proof number + one tiny CTA + bump follow-up - fits the limit, every line earns its place, works for any product via placeholders.
5. Story-led opener about a named customer - strong but not reusable across products.

Chosen: draft 4. Why: several subject variants, a fill-in opener tied to a real trigger, one clear low-friction CTA, and a short follow-up that adds value instead of "just checking in". Title echoes the 4-part structure.

Revision note: softened CTA to "Open to a 15-min look... no call needed" (lower friction, gives an easy no) and replaced cliche "floating this up" with "bumping this with something useful either way".
"""

import os
from pathlib import Path

ENTRY = """SUBJECT (pick one):
- {{firstName}}, quick idea for {{company}}
- Saw {{trigger}} - one thought
- {{pain}} at {{company}}?

Hi {{firstName}} - saw {{trigger: e.g. you just opened a second location / hired 3 reps}}. Teams at that stage usually hit {{pain: e.g. leads going cold between handoffs}}.

We help {{similar companies}} fix that with {{product in 6 words}}. {{Customer}} cut {{metric}} by {{%}} in {{timeframe}} - no new headcount.

Open to a 15-min look Thursday? If timing is off, I will send the 1-page teardown instead - no call needed.

- {{yourName}}

FOLLOW-UP (3 days later):
{{firstName}}, bumping this with something useful either way: {{link/tip that helps even if they never buy}}. Want it mapped to {{company}} in 15 mins, or should I close the loop?"""
LIMIT = 1000


def main() -> None:
    assert len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, limit is {LIMIT}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"({len(ENTRY)} chars, limit {LIMIT})")


if __name__ == "__main__":
    main()
