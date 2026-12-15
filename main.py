"""One Line, Real Pain: Deploying on a Friday.

Brief order: (1) one line about deploying code on a Friday,
(2) genuinely funny for people who deploy, (3) original, not
a familiar deployment joke, (4) instantly recognisable,
(5) concise inside the cap. Gate: 1-140 characters.
"""

import os

LIMIT = 140

CANDIDATES = [
    "Deploying Friday is just scheduling your weekend in a "
    "language only the error logs speak.",
    "I deployed on Friday so the bug could enjoy two quiet "
    "days of building a fanbase and a FAQ.",
    "Friday deploy: because nothing says 'weekend' like 300 "
    "strangers QA-testing your confidence.",
    "We shipped on Friday; by Monday the bug had users, a "
    "nickname, and a support thread.",
    "Deploying on Friday turns 'see you Monday' into a "
    "threat the pager makes personally.",
]

# Deployment furniture a shipper recognises (criterion 4).
SHIP = ("deploy", "shipped", "bug", "pager", "error logs",
        "qa-testing", "support thread")
# The weekend consequence is the pain (criteria 1 and 2).
WEEKEND = ("friday", "monday", "weekend", "two quiet days")
STOCK = ("works on my machine", "rollback is one click",
         "monday-me", "never deploy on friday",
         "what could go wrong")


def score(line):
    low = line.lower()
    total = 0
    total += 6 * min(2, sum(s in low for s in SHIP))
    total += 6 * min(2, sum(w in low for w in WEEKEND))
    # Escalation in threes, ending on the most human detail.
    total += 8 if low.count(",") >= 2 and \
        low.rstrip(".").endswith("support thread") else 0
    total += 5 if "nickname" in low else 0
    total -= 15 * sum(s in low for s in STOCK)
    total -= abs(len(line) - 90) // 15
    if len(line) + 1 > LIMIT:
        total -= 200
    return total


def pick():
    return sorted(CANDIDATES, key=lambda c: (-score(c), c))[0]


def main():
    line = pick()
    assert 1 <= len(line) + 1 <= LIMIT
    assert "\n" not in line
    payload = line + "\n"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w",
                  encoding="utf-8") as fh:
            fh.write(payload)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(payload)
    print(line)


if __name__ == "__main__":
    main()
