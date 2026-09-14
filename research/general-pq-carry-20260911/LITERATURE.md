# Literature map for the general p,q carry programme

12 September 2026. This is a scoped prior-art list for the current
`general-pq-carry-20260911` and `next-69-remainder-20260911` work. It is not a
claim of exhaustive literature coverage and it is not, by itself, a novelty
certificate. The literature was rechecked against primary or authoritatively
indexed sources on 12 September 2026.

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

The abstract states that all degree pairs with
`max(deg(P),deg(Q))<125` are discarded except `(72,108)` and `(108,72)`.
Thus the two repository tuples `(4,5,8,12)` and `(5,7,6,9)`, whose total-degree
pair is `(72,108)`, lie inside that single residual degree frontier rather than
constituting a new global degree frontier.

13. V. Ramírez and C. Valqui,
    *The Groebner basis and solution set of a polynomial system related to the
    Jacobian conjecture*, Pro Mathematica **33**(65), 50–66; published 2025.
    DOI: https://doi.org/10.18800/promathematica.202401.003
    Preprint: https://arxiv.org/abs/2506.05697

This is a close recent published comparison for exact algebraic analysis of
special canonical polynomial systems. It does not, in the scoped search, state
the block-generating-function, differential-chain, mixed-ladder or
Euclidean-Hankel package used here.

## 3. 2026 exact-computational plane degree frontier

14. B. Helali,
    *Exact Computer-Assisted Exclusion of the (72,108) Frontier in the
    Two-Dimensional Jacobian Problem*, released 21 July 2026.
    DOI: https://doi.org/10.5281/zenodo.21479814

The public independent audit maintained at
`wstrinz/plane-jacobian-72-108` identifies this record as the first published
exact exclusion of `(72,108)`, with source/certificates at
`bilLkarkariy/jc2-72-108-exact-certificates` commit `c530fe4`. This repository
accepts that priority statement as external provenance; it has not independently
reconstructed Helali's entire proof from source.

15. W. Strinz et al.,
    `wstrinz/plane-jacobian-72-108`, 2026.
    https://github.com/wstrinz/plane-jacobian-72-108

This is an independent structural/computational treatment of the same sector.
Its README and proof notes explicitly give priority to Helali and state that the
result is conditional on the imported Guccione--Guccione--Horruitiner--Valqui
reduction/exhaustiveness. Its contribution is a structurally different proof
with exact checkers, proof inventory and provenance controls, not priority for
the `(72,108)` exclusion.

16. `Kakarottoooo/jacobian-2d-research`, public preprint/repository, August 2026.
    https://github.com/Kakarottoooo/jacobian-2d-research

The public README states exact exclusions of the two residual Newton-support
configurations and records the theorem-core snapshot/tag. It explicitly scopes
the resulting degree-125 statement as conditional on the external reduction
chain and does not claim JC2.

17. SuperMind,
    *The degree of a possible counterexample is at least 125*, 3 August 2026.
    https://supermindai.github.io/Jacobian-Conjecture/papers/04-degree-125.html

This public research essay states an exact closure of the two residual
Newton-support configurations by layer equations, a Bezout identity and a
characteristic-zero determinant, again yielding the degree-125 lower frontier
conditional on the inherited reduction. It is useful as an additional
independent comparison, not as a peer-reviewed replacement for the primary
reduction.

18. F. Santibañez-Leal,
    *A planar program for the two-variable Jacobian conjecture: a theorem
    ladder, staircase transport, and machine certificates at the (72,108)
    frontier*, Zenodo, evolving July--August 2026 record, including v0.30
    (31 July 2026), record 21730785.
    https://zenodo.org/records/21730785

This is another contemporary exact-arithmetic campaign on `(72,108)`. Earlier
versions explicitly described incomplete coverage; later versions advanced
larger chart restrictions. It is recorded as nearby work, not used here as the
priority source for the complete exclusion.

### Consequence for this repository

As of this audit, **fixed-tuple beta5/beta7 closure inside total degree
`(72,108)` is regression/example work, not theorem-level novelty in the global
JC2 degree frontier.** In particular, closing additional `s`, `a`, resonance or
jet strata for `(4,5,8,12)` or `(5,7,6,9)` can still be mathematically useful as
an independent mechanism or as a test bed, but cannot be advertised as the
first exclusion of the degree pair.

The live novelty target must therefore be family-level structure that applies
beyond the already excluded `(72,108)` degree sector: arbitrary-`p,q` tail and
digit producers, universal endpoint/order theorems, two-ended transport,
nonprimitive endpoint control, universal higher-band descent, or another
mechanism that changes the unrestricted proof graph.

## 4. Post-125 comparison frontier

19. W. Strinz,
    *Carrier degeneration at the degree-(75,125) frontier of the plane
    Jacobian problem*, draft dated 22 August 2026,
    `wstrinz/plane-jacobian-75-125`.
    https://github.com/wstrinz/plane-jacobian-75-125/blob/main/paper/MANUSCRIPT.md

The manuscript reports exact root-jet obstructions in a normalized `(75,125)`
Family-F2 model and a fixed-degree reduction to the initial corner `(5,20)`.
Crucially, its deeper-contact strata remain nonempty and positive-dimensional;
it does **not** claim closure of `(75,125)` or JC2. It is therefore the most
direct public stress test located for whether our universal endpoint/balance
machinery reaches beyond the already-dead `(72,108)` case.

## 5. Repository mechanisms for which no exact match was located

The 12 September 2026 scoped search did not locate an exact published/public
statement of the following combined mechanisms in the plane-Jacobian
approximate-root setting:

* the single block generating function
  `G(z;L,E)=sum_r a_r (z^-p + L z^-1 + E)^(r/p)` as the organizing object for
  all normalized tail blocks;
* the all-block differential chain `d_L F_k = d_E F_(k+1)` in that packaging;
* the mixed block ladder operator in `ladder-operator.md`;
* the p,q-independent syzygy `F_p=-(L/p)F_1` used as part of the same block
  calculus;
* the Euclidean quotient/Hankel defect recursion used jointly with that block
  calculus;
* the safe actual-Laurent first-tail lower-bound theorem in
  `order-lower-bound.md`;
* the universal primitive endpoint-order trichotomy in the present
  `(delta,a,rho)` form;
* the forced balance first integral and saturation
  `nq=6G r_eff`, `q^3=36G r_eff^2`;
* the UFD balance parametrization
  `G=DT^3, r=DS^3, q=gamma DTS^2, n=(gamma^2/6)DT^2S`;
* the finite primitive balance factor-degree lattice;
* the universal scalar-row affine convolution and two-sided defect escape;
* the componentwise spectral Kummer condition `U^2=x^rho V` used together
  with the moving spectral normalization and two-ended endpoint data;
* the two-ended nonprimitive positive-mode intersection based on
  `c_*=gcd(d,e_0,e_inf)`.

These are **negative search results, not historical novelty proofs**. The
permitted wording is: "no exact match was located in the scoped literature and
public-repository search performed on 12 September 2026." A publication still
requires a lemma-by-lemma audit against Moh/Biggers--Moh--Fried,
Guccione--Guccione--Valqui/Horruitiner, the modern standard-pair/complete-chain
literature, and the 2026 `(72,108)` / `(75,125)` work.

The earlier bullet claiming a tail-forced sub-beta degree drop in the
`p=6,q=9` R3 analysis has been removed from the novelty list: that inference was
retracted after the forced scalar row was restored. Only the corrected
R3-state/triangular-carry statements in `PROVENANCE.md` remain live.

## 6. Source and copyright policy

Only bibliographic facts, theorem-level scope summaries and public identifiers
are recorded here. No external proof text, code, tables or certificate files
are copied into this repository. External works remain under their own
copyright and licenses. Repository proofs must be independently derived and
must cite upstream mathematical facts that they consume.

## 7. Chart endgame prior art (14 September 2026, `prior-art-chart-endgame-20260914.md`)

20. S. S. Abhyankar (notes by M. van der Put, W. Heinzer, A. Sathaye),
    *Some remarks on the Jacobian question*, Proc. Indian Acad. Sci. (Math. Sci.)
    **104** (1994), 515–542, DOI 10.1007/BF02867118. Lemma 3.5 (positive
    weights: an (a,b)-homogeneous Jacobian pair has a monomial leading form)
    and Remark (1): the counterexample C = x^2 y (y+1)^3, D = x y (y+1) at
    weight (1,0). Used here as a hostile control for every "leading
    coefficient is a perfect power" step.

21. J. A. Guccione, J. J. Guccione, C. Valqui, *A differential equation for
    polynomials related to the Jacobian conjecture*, Pro Mathematica **27**
    (2013), 83–98, arXiv:1310.8249. Theorem 1 (B=16 normal form, (m,n) =
    (3j+1, 2j+1)), Theorem 2 (B=16 iff their polynomial ODE (3.8) has a
    solution with mu_0 != 0), open conjecture that only mu_2 = mu_1 = 0
    solutions exist. Translation into the chart: PLAN H2(iii), pending.

22. M. Blaszak, B. M. Szablikowski, *Classical R-matrix theory for
    bi-Hamiltonian field systems*, J. Math. Phys. **47** (2006) 092701,
    arXiv:nlin/0510068; the trace/residue identity behind the moment
    coordinates (Adler–Manin residue theorem, commutative form).

23. `dcposch/jc2-lean` (Lean 4, August 2026) and Zenodo 10.5281/zenodo.21894922:
    an unlisted (72,108)/gcd-3 artifact; not yet read. Priority read before
    any novelty wording about machine certificates.
