# References, exact imports and novelty boundary

21 September 2026. These are primary-source imports, not newly established
literature results. No copied long quotation is included.

## O86: actual polynomial boundary chain

S. Yu. Orevkov, On three-sheeted polynomial mappings of C2.
Original: Izvestiya AN SSSR, Ser. Mat. 50 (1986), 1231--1240;
English: Math. USSR-Izvestiya 29 (1987), 587--596.
Author-hosted PDF: https://www.math.univ-toulouse.fr/~orevkov/jc86.pdf

Read Section 2, especially Lemma 2.1 (PDF p.2), its proof (p.4), and the
preceding polynomial pole/zero argument. Pages 2 and 4 were also visually
inspected. The imported statement is the finite-boundary linear-chain
structure with its sole dicritical at the endpoint next to infinity.
It is degree-independent; the separate degree-three theorem is NOT used
as an all-degree assertion. The composition with the actual smooth finite
normalizer is the author argument in boundary-reduction.md.

## S: factorization of smooth surface birational morphisms

The Stacks Project, Lemma 54.17.1, tag 0C5R.
https://stacks.math.columbia.edu/tag/0C5R
The statement and proof were opened and read. It factors a proper birational
morphism of regular integral Noetherian surfaces into point blowups. The
endpoint/transversality induction for the marked curve is supplied in the
paper, not silently included in that imported statement.

## DO98: one-dicritical degree-four endpoint

A. V. Domrina and S. Yu. Orevkov, On four-sheeted polynomial mappings of C2.
I. The case of an irreducible ramification curve.
Mathematical Notes 64 (1998), 732--744. DOI: 10.1007/BF02313031.
Author-hosted PDF: https://www.math.univ-toulouse.fr/~orevkov/do.pdf

Theorem 0.2 and its introductory scope on PDF p.1 were read and visually
inspected. It excludes a four-sheeted locally invertible polynomial plane
map with one dicritical. The full proof was not reconstructed in this
continuation. Its use is explicitly CLASSICAL-IMPORTED, with the one-
dicritical hypothesis checked from the actual finite normalization.

## RH: retained normalization genus

The Stacks Project, Section 53.12, tag 0C1B, and Lemma 53.12.2, tag 0C1D.
https://stacks.math.columbia.edu/tag/0C1B
https://stacks.math.columbia.edu/tag/0C1D
The characteristic-zero Riemann--Hurwitz formula was read. The paper
supplies the actual degree-e covering curve and every finite ramification
contribution before applying it. The genus conclusion is not extrapolated
from finite permutation enumeration.

## Repository sources and current novelty status

The exact parent proof/normalizer and review blob identifiers are in
`dependencies.json`. The H_e polynomial, equality mu=2e, residue degree one,
and original finite-germ identifications are credited to those parent
files. The incoming `../global-line-reduction.md` was read at a13ab3ab and
already supplies v=1 by another route; this packet does not claim that
parameter elimination as additional progress beyond the incoming main.

Searches for relevant boundary literature surfaced other public research
notes on six-sheeted maps. None of their proofs or status labels is used as
an input here; the mathematical imports were checked in primary sources.
The stronger classical missing-line theorem cited in the incoming packet
is not needed for the Orevkov alternative here, and its cited 2026 proof
has not been independently read or checked in this continuation.

The retained-cover irreducibility/branch census and opposite actual
node-cycle classes are AUTHOR deductions from explicit dependencies.
Their novelty is UNRESOLVED. Elementary permutation parity, factorization
of polynomials, cyclic degree-three field theory and Riemann--Hurwitz are
classical ingredients. No claim of a new general theorem of affine-surface
classification, universal Keller surjectivity or unrestricted JC2 is made.
