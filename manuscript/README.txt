Constant catenary degrees on progressions proving Narayan's spectrum conjecture
Haobo Ma and Wenlin Zhang
Revision 3, 23 December 2026
Creative Commons Attribution 4.0 International (CC BY 4.0)

Building the article

Run the following command in this directory with Tectonic 0.17.0.

    SOURCE_DATE_EPOCH=1797955795 tectonic note.tex

The timestamp fixes the PDF creation date for reproducibility.

Alternatively, run pdflatex note.tex twice with the packages listed in
note.tex installed. The bibliography is part of note.tex. The output is
note.pdf, a three-page article.

Mathematical scope

Theorem 1 gives the first occurrence and constant degree in the indicated
residue classes. The proof derives the interlayer distances in (3).
Corollary 2 gives the progression for Narayan's Conjecture 18.2.
NarayanCatenarySpectrumMembership.result proves the case m = 0 of
Corollary 2, including the two components at threshold t + h + d - 1.
The full progressions and distance formula have written proofs.

https://github.com/the-omega-institute/trureturing/blob/8ef5e9637e46ee5f795a07ac4da66d69d9b54f48/D5/S3/Arith/Additive/NarayanCatenarySpectrumMembership.lean#L750-L761

Finite graph calculations

Run Python 3 with assertions enabled.

    python3 verify.py

The output is

    [512, 8052, 1380, 1502, 5, 9733, 20218]

In order these counts give parameter tuples, progression fibers, cases
with the first-step correction, fibers with at least three layers, the
maximum number of layers, minimum distances in (3), and earlier nonempty
fibers. The calculation enumerates every factorization and compares all
pairs. It takes 3 <= a <= 11, 2 <= k < a, 1 <= d <= 4 with gcd(a,d) = 1,
2 <= h <= 5 and all r in Theorem 1. For a <= 8 it checks 0 <= m <= 10.
For larger a it checks m = 0. It also checks the earlier represented
elements in each of these residue classes. These are finite examples
of the general theorem.
