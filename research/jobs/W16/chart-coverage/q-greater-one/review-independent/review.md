# Independent audit: W16 q>1 source/chart intersection

25 September 2026. Fresh reconstruction of the frozen q>1 theorem only. No candidate, graph, or queue edits.

## Frozen inputs

- Candidate: `research/lane-depth/W16/chart-coverage/q-greater-one/result.md`
- Candidate SHA-256: `9bd946c8066b04d02f05dfb144f32cbc7a27d44f72f0910d8166a34d573d1e9c` (matches supplied freeze)
- Candidate freeze records base `a3342a3e4f415bdecdd76a2ff0a1a4e62521eaea` and untracked patch SHA-256 `4f49b19eb496adbdec5e2becc36c45b5d1704e8fe8af13fe8fbe53879607e02e`.
- Adapter cross-check: `research/autonomous-20260922/singular-chart/review-luna/review.md`, whose repairs (negative-valuation source coordinate; interior beta term before defining g; restrict e>=g+1 to g>1) are retained in this candidate.
- Primary literature: Borisov–Gabber–Vasiu, *On endomorphisms of affine spaces and the Jacobian problem*, local `literature/borisov-gabber-vasiu-2026-endomorphisms.pdf`, SHA-256 `814c3f2572f660a47778663384077d6357e9947f1585c1e16372f6cdbe138425`. Theorem 11.2 and proof, printed pp. 52–54 (Theorem statement p. 52; retained-component opens p. 53; cyclic q-cover and quotient discussion p. 54).

## Verdict

**VERDICT: PASS WITH SCOPE.** The q>1 algebraic identities and quotient conclusions are correct under the candidate’s stated admitted-chart hypotheses. The BGV source adapter applies under its stated conditional assumptions: connected affine normal surface V, open A2 with irreducible reduced A1 complement, and characteristic zero. This does not establish that the hypotheses hold for every proposed source beyond the adapter evidence already stated, and it supplies no W16 coverage or JC2 conclusion.

## Reconstruction

Write `S_cover=C[w,y]`, `T=C[w^-1,c]`, with `c=w^n y+beta(w)`. For `G=sum_j p_j(w^-1)c^j`, substitution and the binomial theorem give the unique y-expansion with coefficients

`a_l=w^(nl) sum_(j>=l) binom(j,l) p_j(w^-1) beta^(j-l)`.

Membership in `S_cover` is therefore exactly `a_l in C[w]` for every l. This is a same-field criterion on `K_cover=C(w,y)=C(u,c)`; uniqueness of the polynomial-in-y expansion proves both directions.

The original source embeds by `X->w^q`, `Y->w^-n(c-beta)`. Its image in `S_cover` is exactly the `mu_q`-invariant source subring `C[w^q,y]`; thus the source/chart intersection is the cover intersection further intersected with this image. No action on all of T is presumed. For `F=sum_j f_j(X)Y^j`, expansion gives coefficient of `c^l` equal to `w^-nd J_l,F`, with the displayed J polynomial. A Laurent polynomial in w belongs to `C[w^-1]` iff its largest w exponent is nonpositive, so the all-l criterion `deg_w J_l,F<=nd` is necessary and sufficient. Zero coefficients are harmless under the stated degree convention. In particular this does not transfer a q=1 formula. The example `u^q=1/x` correctly shows why `T intersect K_source` alone is too large.

For signs, `x=u^-q`, `y=u^n(c-beta(1/u))` yields `dx wedge dy=-q u^(n-q-1)du wedge dc=-q u^(e-1)du wedge dc`. Hence `(u,c)` order gives `-q kappa u^(e-1)`, while reversed `(c,u)` order gives `+q kappa u^(e-1)`. Independently, the cover map `(w,y)->(x=w^q,y)` has determinant `q w^(q-1)`; the chart-to-cover determinant in `(u,c)` is `-u^(n-2)`. Their product is `-q u^(e-1)`. Thus source-line ramification at w=0 (outside the retained chart) is not confused with the retained-boundary different. Since P,Q pull back regularly on the whole admitted chart, A,B lie in T; they also lie in the source image, so they satisfy the exact source criterion.

For the stabilizer, an interior nonzero beta coefficient exists by the repaired adapter input. The retained-component stabilizer is the subgroup satisfying `zeta^(n-k)=1` for all nonzero beta coefficients, so its order is the stated gcd g. Generic normal etaleness excludes a nontrivial element fixing the component pointwise, giving `gcd(g,n)=1`; since `g|q` and `n=q+e`, also `gcd(g,e)=1`. The action `(u,c)->(epsilon u,epsilon^-e c)` then has no fixed point for any nonidentity epsilon except `(0,0)`, so for g>1 the quotient singular point is isolated with type `1/g(1,-e mod g)`. The retained line map has tangential degree g; the argument does not discard its possible ramification at c=0.

Finally, the c^0 coefficient of the nonzero Jacobian comes from at least one pair of monomials with c-degrees 0 and 1. The u-derivative forces the pure-u exponent r to be positive; invariance gives `g|r`, hence `r>=g`. For the linear-c monomial, invariance gives `r' == e (mod g)`; coprimality makes `r'>0`. Its determinant term has exponent `r+r'-1=e-1`, so `e>=g+1`. This claim is correctly restricted to g>1 (and is not asserted for trivial stabilizer g=1).

BGV Theorem 11.2 assumes a connected affine normal surface with an open A2 embedding and irreducible complement; it does not assume smoothness. Part (3.a) gives the affine open cover of the normalized base change by line bundles; its proof on p. 53 constructs the opens by retaining one reduced infinity component and deleting the others. Part (3.c), in characteristic zero, is the cyclic base change of degree q. The application here matches those hypotheses as explicitly stated. The cited local theorem supports the whole retained chart, not merely a formal neighborhood. The prior singular-chart review independently records the adapter’s small repairs and the generic different argument.

## Required record

VERDICT: PASS WITH SCOPE
REVIEWED SCOPE: exact q>1 cover/source intersections; both Jacobian signs and ramification factors; stabilizer, isolated quotient point, and e>=g+1 for g>1; BGV retained-chart adapter under its explicit hypotheses.
FIRST BAD BRIDGE: none within the stated conditional scope.
EVIDENCE: direct binomial expansions and coefficient uniqueness; determinant calculations above; invariant monomial congruences; BGV Theorem 11.2(1),(3.a),(3.c), proof pp. 52–54; prior scoped Luna adapter review.
REPLACEMENT ARGUMENT: none needed.
CONDITIONAL SUFFIX THAT SURVIVES: exact predicates and Jacobian identity on an admitted chart; any later literal-integrality consumer must independently prove integrality over C[A,B].
UNNECESSARY DEPENDENCIES: q=1 membership results, smoothness of V, residue-degree-one assumptions, or descent of the Kummer chart as the original source.
NON-CLAIMS: source-wide q>1 chart coverage; u-integrality; inverse identities; W16 promotion; JC2 progress.
REOPENING CONDITION: a changed BGV version or adapter hypothesis, or a claimed extension of these identities to source-wide coverage/integrality.

## Novelty

Correctness and novelty are separate. This audit verifies the stated q>1 algebra and its scoped source adapter; it is not an exhaustive literature search and makes no priority claim. The chart construction is explicitly sourced to BGV, while the all-coefficient intersection predicates are direct expansions. No claim of a new theorem beyond this scoped formulation is certified here.
