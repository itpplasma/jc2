# Collision array: fixed-prefix order-six obstruction

**Disposition:** a new repair-stable obstruction for one exact resonant collision prefix. The same colliding line jet extends through the complete power-support rows (s^0,ldots,s^5) and Jacobian rows (s^0,ldots,s^4), with literal membership in the source intersection ring and the prescribed terminal degrees. For this fixed prefix, no degree-compatible order-six correction can satisfy both the next Jacobian row and every forbidden power row. This is not a uniform exclusion of the resonant branch or of other lower jets.

## Exact collision prefix

Use the selected carrier (c=s+s^3t) and (I=mathbb C[t,st,s^2t,c]), with (a=0), (d=6,h=2,k=3,w=8). The unchanged line pair is

```text
p=t^4+t^3-t+31/64,
q=t^6+(3/2)t^5+(3/8)t^4-(25/16)t^3+t/16.
```

It has the collision (p(1)=p(-1)=95/64), (q(1)=q(-1)=11/8). Set

```text
r=-4(876t^2+1713t+1052)/2641,
v=-3(7008t^4+17208t^3+14392t^2-571t-3872)/10564.
```

Then (rq'-p'v=1) identically. Exact rational polynomials (U,V,A,B,C,D,E,F), fixed reproducibly by the verifier's linear systems with free parameters set to zero, give the single pair

```text
P=p+c*r+s^6*t^12+c^2*U+c^3*A+c^4*C+c^5*E,
Q=q+c*v+s^9*t^18+c^2*V+c^3*B+c^4*D+c^5*F.
```

The verifier checks ([s^i](J-1)=0) for (0\le i\le4), and ([s^i](Q^2-P^3)) has (t)-degree at most (8) for (0\le i\le5). It also checks (deg_t(P,Q)=(12,18)), with top coefficients (s^6,s^9), respectively. Every membership row holds exactly: coefficients (p,q,U,V,A,B,C,D,E,F) lie in (mathbb C[t]); all terms containing (c) lie in ((c)); and (s^6t^{12}=(s^2t)^3t^9), (s^9t^{18}=(s^2t)^4(st)t^{13}).

## Repair-stable obstruction at the next order

Hold the displayed lower jets fixed. Write an arbitrary order-six repair as

```text
[s^6]P=t^2*U+4*t*C+G+t^12,   deg(G)<=11,
[s^6]Q=t^2*V+4*t*D+H,         deg(H)<=17.
```

These bounds include every coefficient repair preserving the terminal profile: the (t^{12}) coefficient of (P) is already fixed to (1), while the (t^{18}) coefficient of (Q) is prescribed to start at order (s^9). The unrestricted (G,H) ansatz is larger than the set of repairs that also satisfy literal (I)-membership.

The next Jacobian equation is the complete coefficient row ([s^5](J-1)=0). The power system requires ([s^6t^j](Q^2-P^3)=0) for every (9\le j\le23); degree (23) is the maximum in this row under the stated bounds. These are 36 exact linear equations in the 30 coefficients of (G,H). Their rational coefficient matrix has rank (27), while the augmented matrix has rank (28). Thus no such order-six repair exists, even before imposing its additional membership constraints.

This obstruction is conditional on the displayed lower jets and the fixed leading coefficient. It does not exclude another collision jet or the full resonant source profile. The full same-pair system and source admission remain open.

## Verification

Run `python3 research/jobs/W16_REFILL/resonant-line-thickenings/collision-full-support-control/verify_repair.py`. It uses exact SymPy rational arithmetic; it verifies the endpoints, exact line Jacobian, all stated finite power/J rows, terminal degrees, membership certificates, and the exact order-six rank obstruction.

## Correction to the earlier second-jet representative

The earlier packet `research/jobs/W16/delta-one-survivor-lifts/simple-root/resonant-offline-compat-20260925/result.md`
displays second jets `U,V` that satisfy `J1` but whose claimed extension does
not pass the full `W2` power-support row. Exact expansion gives

```text
[s^2*t^9](Q^2-P^3) = -754224614190/18420660721,
[s^2*t^10](Q^2-P^3) = -107639447832/18420660721.
```

The verifier in this capsule instead solves `J1` jointly with every forbidden
`W2[t^j]` row, `j=9..18`, before continuing to higher jets. Thus the corrected
prefix above does not rely on the earlier second-jet claim.

## First-jet variation control

I varied the first transverse collision jet in the exact tangent-syzygy family

```text
r_lambda = r + lambda(t) p',   v_lambda = v + lambda(t) q'.
```

For every polynomial `lambda`, the line Jacobian remains exactly
`r_lambda*q' - p'*v_lambda = 1`; the unchanged `p,q` retain both endpoint
collisions. For `lambda=1/7, 1/3, 1, t`, the exact verifier re-solves the
second through fifth transverse jets against all corresponding Jacobian and
forbidden power-support rows, realizes each passing prefix in the same literal
ring `I=C[t,st,s^2*t,c]`, and redoes the unrestricted degree-compatible
order-six repair calculation. Each case again has matrix ranks `(27,28)` and
no order-six repair. The base case `lambda=0` is included as a control. Re-run
with `python3 research/jobs/W16_REFILL/resonant-line-thickenings/collision-full-support-control/verify_jet_variants.py`.

This is a narrowing across five exact first-jet choices, not a uniform
obstruction for all `lambda`, all admissible lower jets, or the resonant
source profile. In particular, it does not show that the order-six obstruction
is invariant under arbitrary changes of the higher collision jets. The next
falsifier is to retain the full degree-compatible freedom in the lower jets
(including polynomial `lambda` beyond this sample), impose each power row and
exact Jacobian row jointly with literal membership, and determine whether the
augmented rank defect persists on the resulting parameter strata or a complete
array appears. Both endpoints, the unchanged line pair, and `kappa=1` must be
retained.

## Higher-degree tangent samples

I extended the exact sample to `lambda=1+t`, `t^2`, and `1+t^2`, keeping the
same `p,q`, both collision points, and `kappa=1`. For `lambda=1+t`, the
verifier again constructs a literal-`I` prefix through power rows `s^0..s^5`
and Jacobian rows `s^0..s^4`, and the unrestricted order-six repair matrix
again has ranks `(27,28)`. For `lambda=t^2` and `1+t^2`, the coupled `J1` plus
all forbidden `W2[t^j]`, `j=9..18`, equations have coefficient/augmented
ranks `(13,14)` in the verifier's `deg(U),deg(V)<=7` ansatz, so no second jet
exists in that bounded ansatz. The exact check is in
`verify_jet_variants.py`.

This split is useful evidence that the order-six rank defect does not extend
uniformly over even these tangent samples: some pass the full displayed prefix,
while others fail earlier. The `(13,14)` result is only for the stated
degree-bounded ansatz; I have not shown that every source-admissible second jet
has this bound, nor classified the rank strata for general polynomial
`lambda`. The first missing implication is to derive the applicable degree
bounds from actual chart admission (or solve the uncapped polynomial system),
then stratify all lower collision jets while imposing each exact Jacobian,
power-support, and membership row. A full compatible array or a uniform
obstruction remains open.

## Twelve-parameter lower-jet probe

The exact lower-stage systems in `verify_repair.py` each have three free
coefficients: `v5,v6,v7` for the second jet, `b5,b6,b7` for the third,
`h5,h6,h7` for the fourth, and `f5,f6,f7` for the fifth. I added
`verify_lower_jet_variants.py`, which assigns these parameters before proceeding
sequentially through the same exact Jacobian and all forbidden power-support
rows. Each resulting prefix is represented in the same literal ring `I` by
the verifier's unchanged construction, and retains the same endpoints, line
pair, and `kappa=1`.

The base point, each of the twelve coordinate directions at value `1`, and two
mixed integer points were checked. All 15 prefixes satisfy the full displayed
rows and have order-six repair ranks `(27,28)` in the unrestricted degree-
compatible repair ansatz. This verifies the defect along those points and
directions of the 12-parameter affine lower-jet family. It does not prove the
rank defect on every parameter stratum: rank can drop on special loci, and the
two mixed points do not classify them. The remaining bridge is an exact
stratification or a parameter-independent compatibility certificate for the
order-six system over the whole family, while preserving literal membership.
No uniform resonant-branch exclusion follows from these probes.
