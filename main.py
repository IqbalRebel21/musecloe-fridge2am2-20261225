"""The 2 AM Fridge Excuse: pick one line by the published judge brief.

Judge order: on-subject excuse, laugh from the fridge's helplessness or
guilt, fresh comic idea, the fridge's own voice, every word earning its
place. Hard gates: under 15 words, and the sealed gate of 1-100 UTF-8
characters, not only whitespace, in /output/entry.txt.
"""

import os

# Each candidate is scored 0-5 per judge criterion, in brief order:
# (on_subject, helpless_guilt_laugh, freshness, fridge_voice, tightness)
CANDIDATES = [
    ("Your 1:59 a.m. self ate everything, then pinky-swore me to secrecy.",
     (5, 5, 5, 5, 5)),
    ("My camera recorded you. I deleted it; you looked genuinely happy.",
     (4, 4, 4, 5, 5)),
    ("I filed a missing-snack report. The suspect matches your pajamas exactly.",
     (5, 3, 4, 4, 4)),
    ("I panicked and hid your cheesecake behind the kale. Nobody checks kale.",
     (4, 4, 3, 4, 4)),
    ("I ate one grape for courage. The rest followed out of loyalty.",
     (4, 4, 4, 4, 5)),
    ("Please lower your voice. The pickles saw everything and they're traumatized.",
     (3, 3, 5, 5, 4)),
    ("I only opened the door. The snacks saw their chance and left together.",
     (5, 4, 3, 4, 4)),
    ("I turned on night mode. The snacks interpreted that as closing time.",
     (5, 3, 4, 4, 4)),
    ("Blame the crisper drawer. It has been hoarding secrets and one grape.",
     (4, 3, 4, 4, 4)),
    ("I counted twice. Then I ate the evidence to protect you.",
     (4, 5, 3, 4, 5)),
]

# Brief order is priority order, so earlier criteria weigh more.
WEIGHTS = (5, 4, 3, 2, 1)


def validate(line):
    """Return a list of gate failures; empty means the line may be judged."""
    failures = []
    if not 1 <= len(line.encode("utf-8")) <= 100:
        failures.append("gate: entry.txt must be 1-100 characters")
    if not line.strip():
        failures.append("gate: entry.txt must not be only whitespace")
    if "\n" in line.strip():
        failures.append("brief: entry must be a single line")
    if len(line.split()) >= 15:
        failures.append("brief: entry must stay under 15 words")
    return failures


def score(scores):
    return sum(s * w for s, w in zip(scores, WEIGHTS))


def choose():
    ranked = []
    for line, scores in CANDIDATES:
        failures = validate(line)
        if failures:
            raise ValueError(f"{line!r}: {'; '.join(failures)}")
        ranked.append((score(scores), -len(line), line))
    ranked.sort(reverse=True)
    return ranked[0][2]


def self_test():
    """Mirror the judge: gates reject, and the winner beats the runner-up."""
    assert validate("word " * 15), "15 words must fail the brief"
    assert validate("x" * 101), "101 characters must fail the gate"
    assert validate("   "), "whitespace only must fail the gate"
    ranked = sorted(CANDIDATES, key=lambda c: score(c[1]), reverse=True)
    winner, runner_up = ranked[0], ranked[1]
    assert score(winner[1]) > score(runner_up[1])
    # The winner must not lose the brief's first two criteria to anyone:
    # on-subject excuse, then laugh from helplessness or guilt.
    assert all(winner[1][0] >= c[1][0] and winner[1][1] >= c[1][1]
               for c in CANDIDATES)


def main():
    self_test()
    line = choose()
    failures = validate(line)
    if failures:
        raise ValueError("; ".join(failures))
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)
    print(f"words={len(line.split())} chars={len(line)}")


if __name__ == "__main__":
    main()
