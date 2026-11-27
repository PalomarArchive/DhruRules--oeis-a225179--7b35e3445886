"""Direct finite certificates for the two conjectures associated with A225179.

Run with Python 3. All comparisons use literal strings and integer arithmetic.
The much larger search for global minima is independent of these certificates.
"""

from collections import Counter
from math import gcd


def unbordered(word):
    return bool(word) and all(
        word[:length] != word[-length:] for length in range(1, len(word))
    )


def unbordered_factors(word):
    factors = {
        word[start:stop]
        for start in range(len(word))
        for stop in range(start + 1, len(word) + 1)
    }
    return {factor for factor in factors if unbordered(factor)}


def lift(steps):
    images = {"L": ("0", "01"), "R": ("01", "1")}
    word = "0011"
    for step in steps:
        word = "".join(images[step][int(letter)] for letter in word)
    return word


def formula_scores(n):
    scores = {}
    for numerator in range(1, (n + 1) // 2):
        p = numerator
        q = n - p
        if gcd(p, q) != 1:
            continue
        quotients = []
        while p:
            quotient, remainder = divmod(q, p)
            quotients.append(quotient)
            q, p = p, remainder
        score = 2 + 2 * sum(quotients[:-1]) + quotients[-1]
        scores[numerator] = score
    return scores


def lower_christoffel(n, ones):
    return "".join(str((i + 1) * ones // n - i * ones // n) for i in range(n))


def christoffel_scores(n):
    scores = {}
    for ones in range(1, n):
        if gcd(ones, n) != 1:
            continue
        word = lower_christoffel(n, ones)
        assert unbordered(word)
        scores[ones] = len(unbordered_factors(word))
    return scores


def main():
    if not __debug__:
        raise SystemExit("Please run Python without -O to enable the checks.")
    w = lift("LRLRRLLR")
    factors = unbordered_factors(w)
    assert len(w) == 150 and w in factors
    spectrum = Counter(map(len, factors))
    assert spectrum == {
        1: 2, 2: 2, 3: 2, 5: 2, 7: 2, 12: 2, 17: 2, 29: 2, 46: 2,
        75: 1, 104: 1, 121: 1, 150: 1,
    }
    scores = formula_scores(150)
    assert len(scores) == 20 and min(scores.values()) == 24
    assert [p for p, score in scores.items() if score == 24] == [53, 59, 61]
    print("n=150 witness:", w)
    print("Distinct unbordered factors by length:", dict(sorted(spectrum.items())))
    print("Total:", len(factors))
    print("OEIS scores for all eligible numerators:", scores)

    v = lift("LRLRL")
    factors = unbordered_factors(v)
    halves = v[:21], v[21:]
    assert len(v) == 42 and v in factors and len(factors) == 16
    assert [half.count("1") for half in halves] == [7, 9]
    print("n=42 witness, split into halves:", *halves)
    print("Distinct unbordered factors:", len(factors))
    # Lemma 21 of Provençal (2011) describes words 0P0 1P1 with 0P1 Christoffel.
    for word, size, ones in [(v, 21, 8), (w, 75, 44)]:
        center = lower_christoffel(size, ones)[1:-1]
        assert word == "0" + center + "01" + center + "1"
        print(f"n={len(word)}: Christoffel half-length {size}, weight {ones}")
    for n, expected in [(42, 16), (150, 24)]:
        counts = christoffel_scores(n)
        assert min(counts.values()) == expected
        print(f"n={n}: {len(counts)} lower Christoffel words, minimum {expected}")


if __name__ == "__main__":
    main()
