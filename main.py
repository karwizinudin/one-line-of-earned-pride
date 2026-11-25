"""One Line of Earned Pride — @karwizinudin.

Writes one line (1-240 chars) to /output/entry.txt: a quiet, earned
moment of pride for someone in a scene. The line is chosen by scoring a
shortlist against the judge's own criteria, most important first:
1. genuine, earned pride (a small person doing something hard, a long
   effort finally landing); 2. a concrete scene with a real person;
3. pride earned inside the line by effort the reader can feel, never
   asserted or explained; 4. lands in one read; 5. freshness (no stock
   trophy, podium or graduation).
"""

CANDIDATES = [
    # A: bakery — forty burned loaves, the fiftieth golden, silent
    # recognition from the master. Concrete, effort felt, pride arrives
    # in the last clause, fresh image.
    "The apprentice burned the first forty loaves; at dawn the fiftieth "
    "came out golden, and the baker broke it open without a word and "
    "handed him half.",
    # B: night-shift nurse, 2 a.m., a hand squeeze as thanks.
    "At 2 a.m. the night-shift nurse finally got the old man's breathing "
    "steady, and he squeezed her hand once, like a thank-you he could not say.",
    # C: the boy who carried bricks and finally sees his own wall.
    "After six months of carrying bricks up three flights, the boy laid "
    "the last one himself, stepped back, and finally saw a wall that was his.",
    # D: driving test, four failures, one perfect park, father's nod.
    "She had failed the driving test four times; today she parked the old "
    "truck perfectly on the first try, and her father just nodded, like he "
    "had known all along.",
]

# Scores per criterion, most important first: earned pride, concrete
# scene, effort felt in the line, lands in one read, freshness.
SCORES = {
    0: (5, 5, 5, 5, 5),  # A: effort counted in loaves, dawn payoff,
    #                    # pride handed over, not announced
    1: (5, 5, 4, 5, 4),  # B: strong scene, effort implied not counted
    2: (4, 5, 4, 4, 4),  # C: good, but "finally saw a wall" is summary-ish
    3: (4, 4, 4, 4, 3),  # D: solid, but the nod is a familiar beat
}


def pick(candidates, scores):
    """Pick the highest total; ties break to the earlier candidate."""
    best = max(range(len(candidates)), key=lambda i: (sum(scores[i]), -i))
    return candidates[best]


def validate(line):
    """Gate: 1-240 chars, single line, not only whitespace."""
    assert isinstance(line, str) and line.strip(), "empty line"
    assert "\n" not in line and "\r" not in line, "must be one line"
    assert 1 <= len(line) <= 240, f"length {len(line)} outside 1-240"
    return line


def main():
    line = validate(pick(CANDIDATES, SCORES))
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == line, "read-back mismatch"
    print(f"wrote {len(line)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
