# A counterexample to the unbordered-factor conjecture in OEIS A225179

Dhruvik Patel with OpenAI Codex · November 27, 2026

An unbordered binary word of length 150 has exactly **22** distinct nonempty
unbordered factors. The continued-fraction minimum defining A225179 is **24**
at that length. This disproves the conjecture in the entry's comments that the
sequence gives the minimum factor count among all unbordered words of each
length. [OEIS A225179](https://oeis.org/A225179)

## The two words

A factor is a contiguous substring. A nonempty word is unbordered if every
nonempty proper prefix differs from the suffix of the same length. Count each
distinct unbordered factor once, including the entire word when it qualifies.

Begin with `0011`. Let L send 0 to 0 and 1 to 01, and let R send 0 to 01 and
1 to 1. Apply each substitution to the whole current word, reading the steps
left to right.

| Steps | Length | Distinct unbordered factors | Further check |
| --- | ---: | ---: | --- |
| L R L R R L L R | 150 | 22 | The minimum continued-fraction score is 24. |
| L R L R L | 42 | 16 | The first 21 letters contain 7 ones, the last 21 contain 9. |

For length 150, two factors occur at each of lengths 1, 2, 3, 5, 7, 12, 17,
29 and 46. One occurs at each of lengths 75, 104, 121 and 150. The three
least-scoring numerators for the OEIS formula are 53, 59 and 61, with
denominators 97, 91 and 89 respectively. [Research note and hand proof](output/pdf/A225179-counterexample.pdf)

## What has been verified

The Lean proof encodes finite words in a natural-number base and keeps the
length separately. It checks borders by comparing prefixes with suffixes and
counts distinct factors by their codes at each length. It evaluates the
canonical Euclidean quotients for every admissible numerator. If the
conjecture held, every unbordered word of length 150 would have at least 24
distinct unbordered factors. The displayed word contradicts that bound.

- `A225179.counterexample` disproves the conjectured numerical equality.
- `A225179.length150_certificate` checks admissibility, the count of 22
  and the predicted value of 24.
- `A225179.length42_certificate` checks admissibility, the count of 16
  and the two unequal half-weights.

The solutions use kernel computation. The separate exhaustive programs give
global minima of 16 at length 42 and 22 at length 150. They establish 42 as
the first length with a non-Sturmian minimizer and 150 as the first numerical
discrepancy. The search identifies words up to relabeling their alphabets and
uses the fact that extending a word preserves every factor already present.
A new unbordered terminal word contributes at least itself. The faster search
checks through length 360. [Lean proofs](Counterexample.lean) · [Auditable statements](Challenge.lean) · [Search](search.js) · [Independent numerical check through 150](search_literal.js)

Kalle Saari posed the question about every minimizer being Sturmian as
Problem 1 at the Fields Institute in 2013. Each of the two words belongs to
the family of minimal almost balanced words described by Xavier Provençal.
The lower Christoffel words that generate them have weights 8 and 44 at
lengths 21 and 75 respectively. We located no earlier report of these two
applications. Saari's original experimental listing could not be recovered.
[Workshop problem](https://www.fields.utoronto.ca/programs/scientific/12-13/words/OpenProblemList.pdf) · [Provençal, §5.1](https://www.xprov.org/articles/Provencal--MinimalNonConvexWords.pdf) · [De Luca and Fici, §§2 and 4](https://arxiv.org/html/2211.09417v3)

## Reproduce the checks

With the Lean toolchain specified in this repository, run the following
commands at the repository root. Python and Node.js need no third-party
packages. The note calls the OEIS upload copy of `search.js` `a225179.js.txt`.

```sh
lake build
python verify.py
node search_literal.js
node search.js 360
```

Dhruvik Patel selected the problem, directed the investigation and requested
public submission. OpenAI Codex found the two witnesses, developed the
argument, wrote the Lean proofs and verification programs, and drafted the
note. The published repository uses the Apache License 2.0 for code and
CC BY 4.0 for the manuscript. [Code license](LICENSE) · [Manuscript license](output/pdf/LICENSE.txt)
