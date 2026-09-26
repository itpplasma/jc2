# Independent review: W16 q-one chart admission

25 September 2026. Fresh reconstruction against base
`e9e7c47435aab547c6377a7af2ab6795c1bb414e`. This review does not promote
the claim or alter shared authority.

## Verdict

**PASS WITH EXACT SCOPE.** I found no omitted predicate, invalid source or
target automorphism, coordinate/sign error, or source-wide exclusion in the
admission table. It correctly states only a fixed-frame entrance criterion
for the selected `q=1, e=2, n=3, beta mod w^3 C[w] = b1*w` cell.

## Frozen-input check

I read every listed input from the exact base commit in `freeze.json` and
recomputed SHA-256. All six hashes match:

| Input | Result |
|---|---|
| `docs/queue/w16.yaml` | match |
| `docs/proof-graph.yaml` | match |
| `research/autonomous-20260922/singular-chart/01-singular-source-retained-chart.md` | match |
| `research/autonomous-20260922/singular-chart/review-luna/review.md` | match |
| `research/coord-20260924/queue/w16/two-chart-algebra-pilot/result.md` | match |
| `research/coord-20260924/queue/w16/two-chart-algebra-pilot/review-luna-max/result.md` | match |

## Predicate reconstruction

The source-admission adapter starts from an actual Keller pair, its actual
finite normalization, and an actual missing prime `M`; it requires
`V=X union M` connected, affine, normal, and `M_red ~= A1`, but not smooth.
For an original source coordinate `x` with `q=-v_M(x)>=1`, normal ramification
index `e>=1`, and `n=q+e`, its whole-chart morphism has

```text
x=u^(-q),  y=u^n(c-beta(u^(-1))),  beta in w*C[w],
A=P o lambda, B=Q o lambda in C[c,u],
J_(u,c)(A,B)=-q*kappa*u^(e-1).
```

The separate q=1 algebra review applies in the same function field only when
`q=1`; then `u=1/x` and the q=1 intersection criterion is available for
arbitrary `n>=2` and arbitrary allowed beta. The selected explicit consumer
specializes further to `e=2`, hence `n=3`, and to low beta class
`b1*w+b2*w^2` with `b1!=0`, `b2=0`.

At `q=1,n=3`, an original-source shear `y -> y+H(x)` changes beta by
`-w^3 H(w)` in the displayed transition convention. It removes precisely the
terms in `w^3 C[w]`; it cannot change either low coefficient. Scaling the
source `y` coordinate and the affine-line chart coordinate by the same
nonzero constant scales beta and can set `b1=1`, preserving both zero/nonzero
statuses. These are lawful source/chart reparametrizations. They do not
remove `b2` when it is nonzero or create `b1` when it is zero. In particular,
the table's statement for `b1=b2=0` uses the adapter's affine-chart
contradiction after the legal source shear; it is not a remaining source
class under those hypotheses.

For the normalized selected chart,
`s=u^(-1)`, `t=u^3*c-u^2`, and `c=s^3*t+s`. Direct differentiation gives
`J_(c,u)(s,t)=u`, so composition with the actual source Keller identity gives
`J_(c,u)(A,B)=kappa*u`. Reversing the coordinate order gives
`J_(u,c)=-kappa*u`, matching the adapter. The residue degree is not used as
`q`, `e`, or the tangential stabilizer. The stabilizer formula gives `g=1`
when `q=1`; for `q>1` the adapter retains the possible quotient point and
does not turn its Kummer chart into a source plane. No same-field intersection
or selected-cell conclusion has been transferred to q>1.

## Scope boundary

The result correctly limits non-entry to failure of this marked
frame's predicates. It does not assert that another missing prime or another
permitted source coordinate frame cannot meet them. Nor does it classify how
all source polynomial automorphisms or marked chart changes affect the low
beta class. The requested first gap—source-wide existence of an admissible
frame in this cell—remains explicit. The selected chart algebra and exact
Jacobian do not themselves prove a source exclusion, integrality of `u`, or
any JC2 conclusion.

No first-level escalation is needed: the fixed-frame claims checked here are
resolved by the frozen adapter and q=1 review. The alternative-frame
classification remains the stated separate open task.
