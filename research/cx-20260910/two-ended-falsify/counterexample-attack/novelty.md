# Prior-art comparison: no historical novelty claim established

Checked on 10 September 2026. This is a narrow primary-source comparison,
not an exhaustive literature review.

The degree pair (72,108) is not a new search space. Guccione, Guccione,
Horruitiner and Valqui explicitly retained it (and its transpose) as the
exception below maximum degree 125 in their 2022 paper:
[arXiv:2204.14178v1](https://arxiv.org/abs/2204.14178v1).
Its identification in our repository is a consistency check, not a new
reduction of unrestricted JC2 to that single pair.

Algorithmic bounded searches of Newton corners and candidate degree pairs
also predate our work. The same authors' 2017 paper describes algorithms
for those tasks, including bounded degree-pair computation:
[arXiv:1708.07936v1](https://arxiv.org/abs/1708.07936v1).
The abstract and bibliographic record of each paper were opened directly.
Their complete theorem hypotheses have not been audited in this comparison.

The concrete sparse coefficient alphabets, exact dual certificates, local
timings, and replay implementation here are new repository artifacts.
That does not establish novelty of their mathematics or show that these
sparse subfamilies are more likely to contain a counterexample. Linearity
in Q for fixed P, gradient filtering, exact rational elimination, and
root-of-unity projection are elementary methods; their use alone is not
evidence of a research contribution.

The short all-degree exclusion of x+F(x^a y^b), the resulting arbitrary-
coefficient one-lower theorem, and the two-valuation obstruction for our
rational control are locally derived and independently reviewed. This
comparison has not established whether their statements or equivalent
stronger exclusions already occur in the literature. They should be
described as independently derived lemmas, not new theorems in the
historical sense. The same caution applies to the larger scalar-tail,
Kummer-component, and coefficient-order programme: assessing its novelty
requires a separate theorem-by-theorem comparison with Magnus and
approximate-root work, not the fact that our exact terminology is absent
from a search result.

No external code, proof text, diagrams, or formalizations were reused.

## Subsequent decisive comparison

The primary full text of Gwoździewicz's 1993
[Injectivity on one line](https://arxiv.org/html/alg-geom/9305008v1)
was subsequently read. Its Theorem 1.1 implies that a Keller map with a
component of degree at most one on a source line is an automorphism.
For a constant restriction, the Jacobian identity makes the other
component affine on that line; the nonconstant linear case is immediate.

This is stronger than a merely similar search idea. It supplies an old
theorem excluding most of the exact sparse shapes we were enumerating.
Our diagonal and mixed-support no-mate statements also follow from it:
their relevant fiber polynomial is divisible by x with a nonconstant
cofactor, whereas an automorphism coordinate minus a constant must be
irreducible. Their independent short Laurent proofs may be useful, but
their statements should not be presented as historically new exclusions.

The resulting axis gates and support lower bound are useful search
engineering and elementary consequences of existing mathematics. No
improvement of the published general JC2 degree bounds has been proved.
