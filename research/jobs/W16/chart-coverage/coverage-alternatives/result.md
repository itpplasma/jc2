# W16 source-to-chart coverage partition

25 September 2026. Evidence only; no graph, queue, plan, status, or promotion
change. This is conditional source admission for hypothetical actual Keller
pairs; it constructs no noninvertible pair. Inputs and digests are frozen in
[`freeze.json`](freeze.json).

## Universal one-boundary admission

Fix any hypothetical plane Keller pair and its actual finite normalization
`Y=Spec(A)` in `K_source=Frac(S)`, with `X=Spec(S)=A2` embedded as the actual
source open. Write the finite set of actual boundary components as
`Y\X = M_1 union ... union M_r`. If the boundary is nonempty, BGV
Corollary 11.4(1),(2) says, for **each** `M_i`, that `M_i ~= A1`,
`V_i=X union M_i` is an affine open in `Y`, and
`|M_i intersect Sing(Y)| <= 1`. Each `V_i` is normal and connected and has
the same actual source open `X`; no component is selected by a local K3 test.
If a singular point lies on another boundary component `M_j`, it is omitted
from `V_i`; the chart and singularity audit must be repeated for `M_j`.

Apply BGV Theorem 11.2 to this particular embedding `X -> V_i`. Its hypotheses
are connected affine normal surface and irreducible complement, not
regularity. Theorem 11.2(1) gives an `A1`-fibration with scheme-theoretic
infinity fibre `q_i M_i`; (3a),(3c) give, in characteristic zero, the
normalized Kummer base change `x_i=w_i^q_i` and a cover by affine bundle
opens obtained by retaining one infinity component at a time. The singular
chart proof and its Luna repair then give an original-source frame
`(x_i,y_i)`, integers `q_i>=1`, `e_i>=1`, `n_i=q_i+e_i`, a transition
`beta_i(w) in w C[w]`, and an actual whole-chart map
`lambda_i:A2_(c_i,u_i)->V_i` with

```text
x_i=u_i^(-q_i),   y_i=u_i^n_i(c_i-beta_i(1/u_i)),
A_i=P o lambda_i, B_i=Q o lambda_i in C[c_i,u_i],
Jac_(u_i,c_i)(A_i,B_i)=-q_i*kappa*u_i^(e_i-1).
```

This is a theorem about every hypothetical source in the class, separately
for every actual `M_i`; it is not a construction of a Keller counterexample.
The same data also give the literal source-ring map
`iota_i:S -> C[c_i,u_i,u_i^(-1)]`, with
`iota_i(1/x_i)=u_i^q_i`. Thus a later theorem proving `u_i` integral over
the literal `C[A_i,B_i]` would still contradict normality of `iota_i(S)`.
Neither the chart nor that conditional consumer identifies the cover with a
new Keller source. See the singular-chart proof §§1–4, 7 and its repaired
review §§“Exact repair,” “Generic normal direction,” and “Polynomial
pullbacks” (local files below).

## Complete partition of chart witnesses

The parameters below belong to a chosen pair `(M_i, original-source frame)`;
they are not asserted to be invariants of the source. For a fixed hypothetical
source, record these witnesses separately for every actual boundary prime and
admissible frame supplied by the theorem; no source is assigned one canonical
tuple. Each `q_i` is an arbitrary positive integer, not necessarily prime.

| Chart witness | Normalizer and field | What the reviewed scope gives |
|---|---|---|
| `q_chart=1, e=2, beta(w)=w` (`n=3`) | `g=1`; `K_cover=K_source`; the marked source/chart fields coincide. | This is the selected cell of the exact-J key-form audit. It gives the selected intersection and legal-shear reduction, but the terminal coprime, nondividing key-form case is open. No actual Keller pair in this cell is asserted to exist. |
| `q=1`, outside that selected cell | `n=1+e`, with any `e>=1` and `beta in w C[w]`; still `K_cover=K_source`. | The two-chart pilot proves its same-field intersection/Hasse criterion for every such `q=1` chart. That is broader chart algebra, not a universal exact-J integrality or exclusion theorem. |
| `q>1`, `g=1` | `K_cover=K_source(w_i)`, `[K_cover:K_source]=q_i`; the Kummer map is ramified on the retained source line `w_i=0`. The stabilizer is trivial and the chart-boundary map has degree one. | This is the smooth-`V_i` branch already covered by the older admission theorem, which permits arbitrary `q,e` and unrestricted-degree `beta` subject, for `q>1`, to its `g=1` separatedness condition. The `q=1` same-field intersection audit does not transfer. |
| `q>1`, `g>=2` | Again the degree-`q` Kummer extension. The partial normalizer `V_i` has one isolated cyclic quotient point of type `1/g(1,-e)`; `g|q`, `gcd(g,e)=1`, and `e>=g+1`. The boundary chart map has tangential degree `g` and can ramify at that point. | This is the singular-normalizer extension beyond the smooth source-admission theorem. The chart is smooth upstairs; its quotient point remains downstairs and does not make the cover the source. |

Here, if `beta=sum b_k w^k`,
`g=gcd(q,{n-k : b_k != 0})`. BGV gives at most one singular point on each
`V_i`; the singular-chart review refines its cyclic stabilizer and the
`g>=2` bound. The chart theorem also forces some coefficient
`b_k != 0` with `1<=k<=n-1`; there is no upper bound on `deg(beta)`. For
`q=1`, `g=1`. For `q>1`, both stabilizer cases must be kept: BGV Theorem
11.2(2) makes `q=1` smooth, but `q>1` alone does not assert that `V_i` is
singular. The boundary residue degree `f_i=[C(M_i):C(pi(M_i))]` may be
arbitrary and is not the stabilizer/tangential degree `g_i`.

The `q>1` field distinction is exact. With `w_i^q_i=x_i` and `u_i=1/w_i`,
`K_cover=K_source(w_i)=K_source(u_i)`, whereas only
`u_i^q_i=1/x_i` is guaranteed in `K_source`. The map over the retained plane
is `(w_i,y_i)->(w_i^q_i,y_i)` with Jacobian `q_i w_i^(q_i-1)`, so it is
ramified at the retained line for `q_i>1`. The valid literal-ring argument
uses this power `u_i^q_i`; it does not descend a chart inverse or identify
the fields. The cover-coordinate change that can simplify `beta_i` is not
an allowed arbitrary source change. An original-source shear changes
`beta_i` only by a term in `w_i^n_i C[w_i^q_i]`.

## Relation to the nearest reviewed admission result

The nearest predecessor is the Luna-reviewed `W16-SOURCE-ADMISSION` packet,
whose frozen scope is recorded in its review: PASS WITH SCOPE for an actual
selected `V_i=X union M_i` that is connected affine normal, has `M_i=A1`,
and is smooth along `M_i`; it constructs the same-source chart for arbitrary
`q>=1`, `e>=1`, residue degree, and unrestricted-degree `beta`, subject for
`q>1` to its necessary `g=1` separatedness condition. In particular, `q>1`
by itself is not new coverage. Its source-coordinate
separatedness condition `g=1` expresses precisely why it has no singular
quotient point. The singular adapter is **not** a restatement on that smooth
stratum: it removes the smoothness hypothesis on `V_i` and admits `g>=2`,
where the chart boundary maps to `M_i` with degree `g` (the old smooth theorem
had degree-one boundary map). The older review
explicitly excluded a singular selected partial open; the newer review
repairs the pole-coordinate bridge and checks the singular quotient case.

The selected exact-J audit is much narrower than either admission theorem:
`q_chart=1,e=2,n=3,beta=w`. In a fixed `q=1,e=2` frame, a source shear changes
`beta` by `w^3 C[w]`; after scalar normalization, `beta=w` therefore requires
the low coefficients `b_1 != 0` and `b_2=0`. The reviewed pilot's general
`q=1` result covers arbitrary `e,beta` algebraically, while q>1 remains a
different-field consumer. No reviewed theorem gives a legal original-source
frame change that forces a source into the selected cell. Nor do these
per-prime charts
prove `r=1`, produce one simultaneous frame for all `M_i`, or promote a
one-component local K3 exclusion to a theorem for the complete boundary.

## First remaining bridge and no-go finding

The singular-chart packet's original first gap—existence of a polynomial
source coordinate with a pole on `M_i`—is repaired in its Luna review by
`O(V_i)->O(X)=S`: if both original coordinates extended, then `O(V_i)=S`,
forcing affine `V_i=X` despite the nonempty missing prime. The current first
unsupported application bridge is instead

```text
for every hypothetical source and every actual M_i:
  exists an admitted source-frame chart (q_i>=1, e_i>=1, beta_i arbitrary)
does not imply:
  exists i and a legal original-source frame with q_i=1, e_i=2, beta_i(w)=w.
```

The exact missing map/predicate is a source-wide selector of a boundary prime
and legal frame satisfying that selected-cell predicate, or a reviewed
consumer valid for all `q,e,beta` that respects `K_source` versus
`K_cover`, all possible isolated quotient points, and every actual missing
prime. Equivalently, the selected-cell route needs a theorem proving
`exists i, exists permitted frame: q_i=1, e_i=2, beta_i(w)=w` for every
hypothetical source to which it is applied. The source-admission proofs supply
no such selector. A fixed-frame audit, a `q_chart=1` selected-cell key-form theorem,
or a local K3 exclusion cannot fill it. Even after source admission, the
selected exact-J terminal key-form case remains open, so this packet supplies
no universal W16 exclusion.

## Evidence references

- Primary source: [Borisov–Gabber–Vasiu, arXiv:2609.05746v1](https://arxiv.org/pdf/2609.05746v1), Theorem 11.2(1)–(3) and proof
  pp. 51–53; Corollary 11.4 and proof p. 54. Theorem 11.2 assumes connected,
  affine, normal surface with open `A2` and irreducible complement; (3c) is
  the characteristic-zero Kummer base change, and the proof of (3a) constructs
  the retained-component bundle opens. Corollary 11.4 supplies the affine
  one-prime open separately for every actual boundary component.
- [Singular-source chart proof](../../../../autonomous-20260922/singular-chart/01-singular-source-retained-chart.md:8)
  and [Luna review](../../../../autonomous-20260922/singular-chart/review-luna/review.md:49),
  especially review lines 67–90, 125–169, 171–205, and 239–278. Its frozen
  author proof SHA-256 is in `freeze.json`.
- Nearest predecessor: `W16-SOURCE-ADMISSION` review, source commit
  `2fe2dca8281ace8e30327e7a5cc9634962337cf3`, lines 24–51 and 269–302;
  it records its frozen author base, proof blob, and patch digest in
  `freeze.json`. Its explicit limits are smooth selected `V_i`, no
  multi-prime selection theorem, and no degree-class exclusion.
- [Two-chart q=1 pilot](../../../../coord-20260924/queue/w16/two-chart-algebra-pilot/result.md:4)
  and [Luna max review](../../../../coord-20260924/queue/w16/two-chart-algebra-pilot/review-luna-max/result.md:33),
  especially pilot lines 22–26 and 58–65 for arbitrary `q=1` versus `q>1`.
- [Exact-J key-form result](../../../../coord-20260924/queue/w16/exact-jacobian-keyform/result.md:1)
  and [Luna review](../../../../coord-20260924/queue/w16/exact-jacobian-keyform/review-luna-max/result.md:33),
  which freeze the selected `q=1,e=2,n=3,beta=w` cell and retain the terminal
  case as open.

No repository status, graph, queue, plan, or promotion state was changed.
