from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle,
)

project = Path(__file__).resolve().parents[1]
out = project / "output" / "pdf" / "A225179-counterexample.pdf"
for name, font in [("Text", "georgia"), ("TextBold", "georgiab"), ("Sans", "segoeui"),
                   ("SansBold", "segoeuib"), ("Mono", "consola")]:
    pdfmetrics.registerFont(TTFont(name, f"C:/Windows/Fonts/{font}.ttf"))
pdfmetrics.registerFontFamily("Text", normal="Text", bold="TextBold")
ink = colors.HexColor("#18242b")
accent = colors.HexColor("#165963")
gray = colors.HexColor("#52636b")
rule = colors.HexColor("#c5d2d2")
light = colors.HexColor("#f0f5f4")
doc = SimpleDocTemplate(str(out), pagesize=letter, leftMargin=51, rightMargin=51,
                        topMargin=61, bottomMargin=52, title="A counterexample to the conjecture in OEIS A225179")
styles = {
    "title": ("TextBold", 25, 31, 11, ink),
    "heading": ("TextBold", 19, 24, 10, ink),
    "section": ("SansBold", 12.4, 16, 4, accent),
    "body": ("Text", 10.1, 15.2, 8, ink),
    "small": ("Sans", 9.5, 13.4, 5, gray),
    "mono": ("Mono", 10.5, 14, 6, ink),
    "math": ("Text", 12, 18, 9, ink),
}
styles = {
    k: ParagraphStyle(k, fontName=f, fontSize=s, leading=l, spaceAfter=a,
                      textColor=c, alignment=TA_CENTER if k == "math" else 0)
    for k, (f, s, l, a, c) in styles.items()
}
story = []


def add(kind, txt):
    story.append(Paragraph(txt, styles[kind]))


def table(rows, widths, left=True):
    tab = Table(rows, colWidths=widths, hAlign="LEFT")
    tab.setStyle(TableStyle([
        ("FONTNAME", (0, 0), (-1, -1), "Sans"),
        ("FONTNAME", (0, 0), (0 if left else -1, 0 if not left else -1), "SansBold"),
        ("FONTSIZE", (0, 0), (-1, -1), 10), ("LEADING", (0, 0), (-1, -1), 13),
        ("TEXTCOLOR", (0, 0), (-1, -1), ink), ("ALIGN", (1, 0), (-1, -1), "CENTER"),
        ("ROWBACKGROUNDS", (0, 0), (-1, -1), [light, colors.white]),
        ("LINEABOVE", (0, 0), (-1, 0), 0.65, rule),
        ("LINEBELOW", (0, -1), (-1, -1), 0.65, rule),
        ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    story.extend([tab, Spacer(1, 10)])


def frame(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(rule)
    canvas.line(57, 744, 555, 744)
    canvas.setFont("Sans", 9)
    canvas.setFillColor(gray)
    canvas.drawString(57, 754, "COMBINATORICS ON WORDS")
    canvas.drawRightString(555, 754, "Research note  /  November 27, 2026")
    canvas.line(57, 42, 555, 42)
    canvas.drawString(57, 27, "Unbordered factors  /  OEIS A225179")
    canvas.drawRightString(555, 27, str(doc.page))
    canvas.restoreState()


add("title", "A counterexample to the conjecture in OEIS A225179")
add("body", "A binary word of length 150 has exactly 22 distinct unbordered factors. The continued-fraction formula in A225179 gives 24 at this length. This disproves the proposed interpretation of the sequence. The contradiction can be checked by hand using the two substitutions below.")
add("section", "The conjecture")
add("body", "A factor is a contiguous substring. A nonempty word is <b>unbordered</b> if no nonempty proper prefix is also a suffix. Write B(w) for the number of distinct nonempty unbordered factors of w, counting the whole word when it qualifies. Let b(n) be the minimum of B(w) over all length-n unbordered words on finite alphabets.")
add("body", "For n ≥ 3, let p + q = n, with 0 &lt; p &lt; q and gcd(p, q) = 1. Write p/q as the canonical finite continued fraction [0; c<sub>1</sub>, …, c<sub>r</sub>], with final quotient at least 2. A225179 conjectures that b(n) equals the minimum over these pairs of")
add("math", "2 + 2(c<sub>1</sub> + ··· + c<sub>r−1</sub>) + c<sub>r</sub>.")
add("section", "The witness")
add("body", "Start with 0011. Apply the following substitutions one at a time, reading the instruction string <b>LRLRRLLR</b> from left to right. At each step replace every old letter simultaneously.")
table([["Image", "0", "1"], ["L", "0", "01"], ["R", "01", "1"]], [130, 130, 130], False)
table([["Step", "seed", "L", "R", "L", "R", "R", "L", "L", "R"],
       ["Word length", 4, 6, 10, 16, 26, 36, 62, 88, 150],
       ["B(w)", 6, 8, 10, 12, 14, 16, 18, 20, 22]], [96]+[44]*9)
add("body", "The lemma on page 2 proves directly that the final word is unbordered and has at most 22 such factors. A literal substring check gives the exact count. Each of the lengths 1, 2, 3, 5, 7, 12, 17, 29 and 46 contributes two distinct factors. Each of 75, 104, 121 and 150 contributes one.")
add("body", "The smallest continued-fraction score is 24, attained when p is 53, 59 or 61. Thus b(150) ≤ 22 &lt; 24. The finite verification on page 3 further gives b(150) = 22 and establishes that 150 is the first length with a numerical discrepancy.")

story.append(PageBreak())
add("heading", "Why the substitutions work")
add("body", "<b>Lemma.</b> Let w be an unbordered binary word beginning with 0 and ending with 1. Then L(w) and R(w) are unbordered, begin with 0 and end with 1. Each image has at most B(w) + 2 distinct unbordered factors.")
add("body", "<b>Proof.</b> In L(w), every 0 begins a codeword, and every 1 ends a codeword. Any factor starting with 0 and ending with 1 therefore decodes uniquely into whole codewords from {0, 01}. In particular any border of L(w) would decode, at both ends, to the same nonempty proper border of w. This proves L(w) is unbordered.")
add("body", "Consider an unbordered factor z of L(w) of length greater than two. Its endpoints must differ. If they are 0 and 1, write z = L(t) by the unique decoding above. The word t ends in 1. If t started with 1, then z would have border 01. Also any proper border of t would lift to a proper border of z. Thus t is an unbordered factor of w starting with 0 and ending with 1.")
add("body", "For endpoints 1 and 0, put D(0) = 0 and D(1) = 10. The identity L(w)0 = 0D(w) follows by concatenation from L(x)0 = 0D(x) on letters. A factor of L(w) starting with 1 lies in D(w), where every 1 starts a codeword and every 0 ends a codeword. It decodes uniquely as D(t). If t ended in 1, then z would have border 10. A border of t would again lift. Thus t is an unbordered factor of w starting with 1 and ending with 0.")
add("body", "In each orientation the decoded factor determines z, and the two orientations give disjoint sets of decoded factors. This injects all length-greater-than-two unbordered factors into the nonsingleton unbordered factors of w. Both words contain the two letters. Only 01 and 10 can contribute extra factors, proving the bound. Reversing and interchanging the letters conjugates L to R and preserves borders and factor counts. This proves the lemma.")
add("section", "The arithmetic at length 150")
add("body", "The rows list every eligible numerator p and its score with q = 150 − p. For example, 53/97 = [0; 1, 1, 4, 1, 8], giving 2 + 2(1 + 1 + 4 + 1) + 8 = 24.")
table([["p", 1, 7, 11, 13, 17, 19, 23, 29, 31, 37],
       ["Score", 151, 49, 35, 32, 30, 34, 27, 26, 25, 46],
       ["p", 41, 43, 47, 49, 53, 59, 61, 67, 71, 73],
       ["Score", 25, 31, 26, 41, 24, 24, 24, 25, 29, 44]], [56]+[43.6]*10)
add("body", "The seed 0011 has the six unbordered factors 0, 1, 01, 001, 011 and 0011. Eight applications of the lemma give the required upper bound of 6 + 2 × 8 = 22.")
add("section", "An earlier construction of the witness family")
add("body", 'Both witnesses have the form 0P0 1P1 in Provençal’s classification of minimal almost balanced words. In that construction 0P1 is a lower Christoffel word. For the length-42 witness it has 8 ones in 21 letters. For the length-150 witness it has 44 ones in 75 letters. The counts of distinct unbordered factors give the application to Saari’s questions. See X. Provençal, <link href="https://www.xprov.org/articles/Provencal--MinimalNonConvexWords.pdf" color="#165963">Minimal non-convex words</link> (2011), §5.1, Lemma 21 in the author’s version.')

story.append(PageBreak())
add("heading", "Exact minima and the Sturmian question")
add("section", "A smaller counterexample to the structural conjecture")
add("body", "At the 2013 Fields Institute workshop, Kalle Saari conjectured that every minimizer is a finite Sturmian word. A binary word is balanced if the numbers of ones in any two equal-length factors differ by at most one. Finite Sturmian words are balanced.")
add("body", "Applying LRLRL to 0011 gives the following unbordered word, displayed as two consecutive halves of length 21.")
add("mono", "001001010010010100100  101001010010010100101")
add("body", "The halves have 7 and 9 ones, respectively. The word is therefore unbalanced. Its 16 distinct unbordered factors attain b(42) = 16. Exhaustive enumeration gives four minimizers up to renaming letters, two unbalanced. At all smaller lengths, every minimizer is balanced.")
add("body", "There is also a short check of the structural refutation without the unrestricted search. By Theorem 13 of De Luca and Fici, balanced unbordered words are precisely primitive lower and upper Christoffel words. For each k coprime to 42, 0 &lt; k &lt; 42, form the word with i-th letter floor((i+1)k/42) − floor(ik/42), for i = 0, …, 41. The 12 lower words have minimum count 16, and their reversals cover the upper words. If a balanced minimizer exists, it must attain 16, so the displayed unbalanced word ties it. Otherwise every minimizer is already unbalanced.")
add("section", "Exhaustive verification over all alphabets")
add("body", "Give each letter its index in order of first occurrence. Every word up to renaming has one such representative. Extend a prefix by any previously used letter or the next unused index. Appending letters preserves all existing factors. A longer unbordered terminal word contributes at least one additional factor, itself. These facts allow pruning once no future target count can be reached. A witness reaching or beating the proposed value was found at every tested length, so the pruning covers every possible minimizer.")
add("body", "Two implementations independently reproduce b(1) through b(150). A longer run through 360 finds only the discrepancy at 150. The file Counterexample.lean verifies the strict inequality in the Lean 4.33.1 kernel with no axiom dependencies. The separate exact-minimum and first-failure results use exhaustive enumeration.")
add("small", '<link href="https://oeis.org/A225179" color="#165963">OEIS A225179</link>. K. Saari, <link href="https://www.fields.utoronto.ca/programs/scientific/12-13/words/OpenProblemList.pdf" color="#165963">Fields Institute open problem list</link> (2013), problem 1. A. De Luca and G. Fici, <link href="https://doi.org/10.1016/j.tcs.2024.114935" color="#165963">Some results on digital segments and balanced words</link> (2024), Theorem 13.')
add("small", "The accompanying JavaScript enumerator runs with node a225179.js.txt 360. The development files also include verify.py, Counterexample.lean and search_literal.js. OpenAI Codex generated the witnesses, proof and verification programs and assisted with this note.")
doc.build(story, onFirstPage=frame, onLaterPages=frame)
