# TR-Keller packet 04 — corrected both-polar leading-layer audit

20 September 2026. **AUTHOR-AUDIT / CORRECTED CONTROL.**
Base synchronized to `main@e5355175736e2c4b1ea1d7725b718d6064a48369` before
review. This packet does not
prove TR-Keller, JC2, or a counterexample.

The proposed both-polar shortcut claimed that cancellation of the highest
weighted Jacobian layer forces a pole in the full Jacobian. The exact control
below shows why a *local branchwise* cancellation statement is insufficient:
lower weighted terms can restore valuation zero. The control is deliberately
non-Keller, so it does not refute the stronger implication that uses the global
identity `J(P,Q)=kappa`.

## 1. Safe weighted statement

Let a divisorial valuation have

```text
v(x)=-a<0, v(y)=-b<0, a,b>0,
```

and give `x^i*y^j` weight `a*i+b*j`. If `P_d` and `Q_e` are the highest
weighted pieces of source polynomials regular at the valuation, then their
values at the torus residue direction must vanish whenever the corresponding
positive pole would otherwise survive. Under the additional global hypothesis
`J(P,Q)=kappa` in `C*`, every positive-weight layer of the full Jacobian
vanishes. The case `d+e>a+b` therefore gives the polynomial identity

```text
J(P_d,Q_e)=0.
```

This is a reduction to a common-power/algebraic-dependence face, not a
contradiction. At the boundary `d+e=a+b`, the top Jacobian is weighted
homogeneous of degree zero and therefore constant; weighted Euler vanishing at
the actual torus residue direction consequently gives the global identity
`J(P_d,Q_e)=0`. The full constant-Jacobian hypothesis is needed for the
positive-degree layer argument and for the subsequent lower-layer chain, not
for this degree-zero inference.

## 2. Corrected exact control

Use the both-polar chart

```text
x = z^(-2),
y = z^(-3) + z + z^6*w,
```

and the polynomial source pair

```text
H = y^2 - x^3 - 2*x,
W = y*H^2.
```

Direct substitution gives `v(H)=2` and `v(W)=1`, so both source polynomials
are regular at this valuation. Their highest pieces for weights `(2,3)` are

```text
H_top = y^2 - x^3,
W_top = y*(y^2-x^3)^2.
```

Both top pieces vanish at the residue direction `(X0,Y0)=(1,1)`. The
polynomial highest-form Jacobian is not zero:

```text
J(H_top,W_top) = -3*x^2*(x^3-y^2)^2.
```

However it vanishes at `(1,1)`, which is the only branchwise fact used by the
local cancellation shortcut. The full exact Jacobian is

```text
J(H,W) = -(3*x^2+2)*H^2,
```

and substitution has constant coefficient `-3`, hence `v(J(H,W))=0`.
The exact checker also verifies the two source valuations, the displayed
highest-form Jacobian, its residue-direction value, the full Jacobian formula,
and the nonzero substituted constant term.

Thus the implication

```text
top forms vanish on the branch
  and the top Jacobian vanishes on the branch
  => v(J(P,Q))<0
```

is false without the global Keller identity. The earlier stronger wording
`J(H_top,W_top)=0` was an algebraic error and is removed here.

## 3. Frontier consequence

The control does not exclude a both-polar missing place for a Keller pair. It
does establish a precise stop condition: a valid both-polar proof must use the
full constant-Jacobian cancellation chain (or another source-global input),
not only the residue-direction values of the highest forms. The existing
coprime low-index monic-key theorem remains separate and does not cover all
both-polar valuations.

## 4. Verification and evidence class

```text
PYTHONDONTWRITEBYTECODE=1 python3 \
  research/r30-general-polar-rules/frontier-tr-keller-20260920/check_both_polar_leading_form.py
```

This is a corrected exact control, not a TR-Keller theorem. The remaining
classes are the common-power face, `W<0` cancellation and all genuinely
both-polar Keller source adapters.
