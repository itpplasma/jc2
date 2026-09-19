# Prior-art and geometric-degree scope audit

20 September 2026. This is a source-reading record, not a new mathematical
proof or independent review of notes 01--04. Here N always denotes
[C(x,y):C(P,Q)], not total polynomial degree, the gcd of component degrees,
a source-coordinate pole order, or a Puiseux denominator.

## 1. Cubic field degree is already excluded in the literature

S. Yu. Orevkov, *On three-sheeted polynomial mappings of C^2*,
Mathematics of the USSR-Izvestiya 29(3) (1987), 587--596,
DOI 10.1070/IM1987v029n03ABEH000984.
The Russian original is dated 1986; the English translation is 1987.

Read depth in this run: the journal's Math-Net article record and abstract,
including the explicit theorem statement that a three-sheeted polynomial
map C^2 -> C^2 cannot have constant Jacobian. The proof PDF was not read or
reconstructed in this run.

Primary record:
https://www.mathnet.ru/eng/im1571
https://doi.org/10.1070/IM1987v029n03ABEH000984

Consequence for research allocation: the earlier conversation/Fable
suggestion that excluding the Galois quadratic case leaves N=3 as the
first live target omitted this classical result. The N=3 consequence in
note04 is a CONSISTENCY/CALIBRATION consequence of the new weighted budget,
not a new cubic exclusion and not a reason to start a cubic search.

## 2. A primary research paper explicitly reports N>=6

Leonid Makar-Limanov, *On the Newton polytope of a Jacobian pair*,
arXiv:2106.06869v1, 12 June 2021.

The full primary HTML text was inspected, including the counterexample
hypothesis in the Introduction, the section 'The face Phi_a', and the
bibliography. After identifying geometric field degree with the degree in
x of the dependence polynomial, that section states the known lower
bound N>=6 for a counterexample, citing [D1], [D2], [DO], [Or], [S], [Zo].
The counterexample hypothesis is essential: automorphisms of course have
N=1 and are not subject to this lower bound.

https://arxiv.org/html/2106.06869
https://arxiv.org/abs/2106.06869

The cited low-sheet literature includes Domrina's four-sheet papers,
Domrina--Orevkov, Orevkov's three-sheet theorem, Sigray's thesis, and
Zoladek's 2008 Topology paper. Zoladek's bibliographic reference is
Topology 47 (2008), 431--469, DOI 10.1016/j.top.2008.04.001.

Evidence class: CHECKED PRIMARY-TEXT REPORT of an existing bound, not an
independent reconstruction of every cited low-sheet theorem. None of
notes01--04 relies on N>=6 for its proof. Before making the bound an
independently reviewed live graph input, the exact underlying theorem and
its application should receive the normal literature-interface audit.
No claim about component-degree gcd bounds is imported from those papers
by this note. In particular, do not conflate several results merely because
they appear in the same paper or abstract.

## 3. The rational root chart has geometric-basis prior art

Ronen Peretz, *Picard theorems for Keller mappings in dimension two and the
phantom curve*, arXiv:1208.6108v3, sections 2 and 3.1, was inspected in the
primary HTML text.

https://arxiv.org/html/1208.6108v3

Its rational maps of the form

    R=(X^(-alpha), X^beta Y+X^(-alpha)Phi(X))

and polynomial extensions F composed with R are closely related to the
polynomialization in note02. The monomial Jacobian calculation is likewise
part of that established vocabulary. Therefore the basic rational-chart
idea must not be advertised as a newly discovered mechanism.

The proofs in note02 explicitly derive their original-source, root-field,
normalizer and special-point statements. No phantom-curve disjointness
or surjectivity theorem from this reference is silently used to close the
remaining positive-jet gap. Any further import needs its own exact-hypothesis
and proof audit.

Makar-Limanov's 'Lemma on y' also illustrates the polynomial one-variable
normalization/Luroth argument and its use with the Jacobian condition.
The horizontal calculation in note03 adapts that type of argument to the
root chart and keeps its finite-field symmetry conditions explicit; no
novelty claim is made for polynomial Luroth normalization itself.

## 4. What this changes, and what it does not

Do not allocate frontier work to excluding N=2 or N=3 from scratch.
The simultaneous budget in note04 is formulated for arbitrary N and
retains that scope; its cubic illustration is not the research destination.
The exact source-global positive-jet problem, including the g=n=1 survivor,
is not resolved by any of these literature checks.

This record is additive. It does not alter a prior review, validate every
claim in a cited paper, or promote the new normalizer-cover theorems. The
canonical literature/graph maintainer should merge the exact statements
with these read-depth qualifications, rather than importing an entire
paper as a theorem.
