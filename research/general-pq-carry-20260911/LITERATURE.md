# Literature map for the general p,q carry programme

11 September 2026. This is a scoped prior-art list for the current
`general-pq-carry-20260911` and `next-69-remainder-20260911` work. It is not a
claim of exhaustive literature coverage and it is not, by itself, a novelty
certificate. The literature was rechecked against primary or authoritatively
indexed sources on 11 September 2026.

## 1. Foundational approximate-root / Newton-Puiseux background

1. S. S. Abhyankar and T. T. Moh,
   *Newton-Puiseux expansion and generalized Tschirnhausen transformation I*,
   J. Reine Angew. Math. **260** (1973), 47–83.
   EuDML: https://eudml.org/doc/151312

2. S. S. Abhyankar and T. T. Moh,
   *Newton-Puiseux expansion and generalized Tschirnhausen transformation II*,
   J. Reine Angew. Math. **261** (1973), 29–54.
   EuDML: https://eudml.org/doc/151325

3. S. S. Abhyankar and T. T. Moh,
   *Embeddings of the line in the plane*,
   J. Reine Angew. Math. **276** (1975), 148–166.

4. T. T. Moh,
   *On the concept of approximate roots for algebra*,
   J. Algebra **65** (1980), 347–360.

5. Peter Russell,
   *Hamburger-Noether Expansions and Approximate Roots of Polynomials*,
   Manuscripta Math. **31** (1980), 25–96.
   DOI: https://doi.org/10.1007/BF01303268

6. T. T. Moh,
   *On two fundamental theorems for the concept of approximate roots*,
   J. Math. Soc. Japan **34** (1982), 637–652.
   DOI: https://doi.org/10.2969/jmsj/03440637

7. R. Biggers, T. T. Moh, M. Fried,
   *On the Jacobian conjecture and the configurations of roots*,
   J. Reine Angew. Math. **340** (1983), 140–213.
   DOI: https://doi.org/10.1515/crll.1983.340.140

8. J. Gwoździewicz and A. Płoski,
   *On the approximate roots of polynomials*,
   Ann. Polon. Math. **60** (1995), 199–210.
   EuDML: https://eudml.org/doc/262335

These references establish that approximate roots, Tschirnhausen transforms,
root configurations, valuation data at infinity and degree-lowering ideas are
classical. No novelty claim in this repository may be based merely on using
those objects.

## 2. Modern polynomial-system formulations of plane JC

9. J. A. Guccione, J. J. Guccione, C. Valqui,
   *A differential equation for polynomials related to the Jacobian conjecture*,
   arXiv:1310.8249 (2013).
   https://arxiv.org/abs/1310.8249

10. J. A. Guccione, J. J. Guccione, C. Valqui,
    *On the shape of possible counterexamples to the Jacobian Conjecture*,
    arXiv:1401.1784 (2014).
    https://arxiv.org/abs/1401.1784

11. J. A. Guccione, J. J. Guccione, C. Valqui,
    *A system of polynomial equations related to the Jacobian Conjecture*,
    arXiv:1406.0886 (2014).
    https://arxiv.org/abs/1406.0886

The last paper proves an equivalence between failure of plane JC and existence
of solutions to a canonical polynomial system, and analyzes its solution set.
It is a central upstream source for the normalized scalar-tail viewpoint.
Its existence results for associated homogeneous systems remain a mandatory
control against any attempted theorem of universal scalar-tail emptiness.

12. J. A. Guccione, J. J. Guccione, R. Horruitiner, C. Valqui,
    *Increasing the degree of a possible counterexample to the Jacobian
    Conjecture from 100 to 108*, arXiv:2204.14178 (2022).
    https://arxiv.org/abs/2204.14178

This is the modern source for the degree-pair frontier below 125 and the
surviving `(72,108)` sector prior to the 2026 exact exclusions.

13. V. Ramírez and C. Valqui,
    *The Groebner basis and solution set of a polynomial system related to the
    Jacobian conjecture*, Pro Mathematica **33**(65), 50–66; published 2025.
    DOI: https://doi.org/10.18800/promathematica.202401.003
    Preprint: https://arxiv.org/abs/2506.05697

This is the closest located recent published comparison for exact algebraic
analysis of special canonical polynomial systems. It does not, in the scoped
search, state the block-generating-function, differential-chain, mixed-ladder
or Euclidean-Hankel identities used in the current packet.

## 3. 2026 exact-computational plane frontier

14. B. Helali,
    *Exact Computer-Assisted Exclusion of the (72,108) Frontier in the
    Two-Dimensional Jacobian Problem*, 21 July 2026.
    DOI: https://doi.org/10.5281/zenodo.21479814

This is the public priority record for the exact `(72,108)` exclusion according
to the independently maintained 2026 audit cited below.

15. W. Strinz et al.,
    `wstrinz/plane-jacobian-72-108`, 2026,
    an independent structural/computational treatment of the same sector,
    with exact checkers and provenance inventory.
    https://github.com/wstrinz/plane-jacobian-72-108

These works are essential contemporary controls for exact certificate culture,
fixed-sector elimination and provenance discipline. They are not taken as
sources for the general p,q block identities in this repository.

## 4. What the targeted search did NOT establish

The targeted search did not locate an exact published statement of any of the
following repository results in the plane-Jacobian approximate-root setting:

* the single block generating function
  `G(z;L,E)=sum_r a_r (z^-p + L z^-1 + E)^(r/p)` as the organizing object for
  all normalized tail blocks;
* the all-block differential chain `d_L F_k = d_E F_(k+1)` packaged in that
  form;
* the mixed block ladder operator proved in `ladder-operator.md`;
* the p,q-independent syzygy `F_p=-(L/p)F_1` stated and used as part of the
  same block calculus;
* the Euclidean quotient/Hankel defect recursion used jointly with the block
  calculus;
* the safe actual-Laurent first-tail lower-bound theorem in
  `order-lower-bound.md`;
* the p=6,q=9 result that the third Euclidean remainder is the only new state
  at the current boundary together with the tail-forced sub-beta degree drop.

This is only a negative result of a targeted literature search. It must be
phrased as "no exact match located in the sources searched", not as proof of
historical novelty. A publication should still perform a lemma-by-lemma audit
of Moh's 1980–83 papers and related approximate-root literature.

## 5. Source and copyright policy

Only bibliographic facts, theorem-level scope summaries and public identifiers
are recorded here. No external proof text, code, tables or certificate files
are copied into this repository. External works remain under their own
copyright and licenses. Repository proofs must be independently derived and
must cite upstream mathematical facts that they consume.
