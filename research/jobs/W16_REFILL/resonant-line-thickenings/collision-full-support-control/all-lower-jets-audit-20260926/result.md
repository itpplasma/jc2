# Collision lower-jet discriminator: exact remaining fiber

26 September 2026. Consumer `W16_INTEGRALITY`. Disposition: **scoped
residual-array narrowing; the all-lower-jets discriminator remains open.**
This packet records the strongest fixed-source control and the precise
quantifier gap. It does not claim a full-array exclusion.

## Fixed same-source control

Keep the exact line pair, carrier, and source intersection ring from the
capsule's `result.md`:

```text
p=t^4+t^3-t+31/64
q=t^6+(3/2)t^5+(3/8)t^4-(25/16)t^3+t/16
c=s+s^3*t,  I=C[t,st,s^2*t,c]
p(1)=p(-1)=95/64, q(1)=q(-1)=11/8, kappa=1.
```

For each of the seven tested tangent parameters
`lambda=0,1/7,1/3,1,t,1+t`, the existing exact construction keeps both
endpoint equalities, literal `I` membership, power rows `s^0..s^5`, Jacobian
rows `s^0..s^4`, and terminal degrees `(12,18)`. With those lower jets fixed,
the unrestricted degree-compatible order-six correction system has ranks
`(27,28)` (coefficient and augmented), so no order-six continuation exists
on each of those seven fixed lower-jet fibers. The additional samples
`lambda=t^2,1+t^2` have no second jet in the script's `deg(U),deg(V)<=7`
ansatz: the coupled second-order system has ranks `(13,14)` there.

The complete power/J/membership/endpoints conditions through those rows are
genuine hostile controls on the claimed obstruction. They do not falsify a
full-array exclusion, because the seven passing prefixes stop before the
first failed full-system row, while the two other samples stop in a bounded
second-jet ansatz.

## Exact missing implication

At the first transverse order, the exact equation is
`r*q' - p'*v = 1`. For this displayed `p,q`, the derivatives are coprime:
after clearing the denominator of `q'`, their reductions modulo 5 are
`4t^3+3t^2+4` and `t^5+4t^3+1`, whose Euclidean gcd is 1. Therefore every
polynomial first jet is exactly
`(r,v)=(r0+lambda*p',v0+lambda*q')` for one polynomial `lambda`, where
`r0,v0` are the displayed particular solution. Since `[s]P=r` and `[s]Q=v`
and the terminal t-degrees are 12 and 18, respectively, `deg(lambda)<=9`.
Thus the source-compatible first-jet family is finite-dimensional and
explicitly parameterized.

The two off-diagonal collision endpoints must be allowed to move. Write
`t1(s)=1+tau1*s+O(s^2)` and `t2(s)=-1+tau2*s+O(s^2)`. Their exact first-order
equal-value equations are

```text
r(1)-r(-1) + p'(1)*tau1 - p'(-1)*tau2 = 0
v(1)-v(-1) + q'(1)*tau1 - q'(-1)*tau2 = 0.
```

These are the endpoint constraints to couple to lambda. They do not imply
`r(1)=r(-1)` and `v(1)=v(-1)` unless both endpoint velocities vanish, which
has not been established. The collision-scheme motion packet shows that the
velocity system can be solved uniquely only on the `D!=0` locus; the `D=0`
ramified/singular locus must retain its equations without division. The
existing fixed-line prefix verifier checks endpoint equality for `p,q` at
`s=0`, not these all-order moving-endpoint equations.

This does not parameterize the complete lower-jet fiber. At second order the
power coefficient contains `r^2` and the unknowns `U,V`; its equations are
nonlinear in the coefficients of lambda and couple to later jets. The
existing `verify_jet_variants.py` fixes lambda and solves particular bounded
second-through-fifth jets. Its `U,V` degree cap of 7 is not proved necessary
for every source-admissible collision jet, and no stratification of the
coupled polynomial equations in lambda and all lower jets is supplied.

Thus the first missing implication is one of the following exact statements:

1. derive from actual source admission and terminal degree/membership data a
   complete degree bound for every coefficient jet, then prove that every
   endpoint-compatible solution of all coupled power and Jacobian rows has
   an inconsistent next repair row; or
2. give one polynomially terminating same-pair array satisfying every power,
   Jacobian, membership and endpoint row with `kappa!=0`.

Neither statement follows from the sampled rank defects. In particular, the
rank computation fixes the preceding jets before testing order six; it does
not eliminate the union of all such fibers.

## Classification and next falsifier

This is a **residual-array exclusion only on the seven fixed lower-jet
fibers**, not literal-ring integrality and not a singleton/multiple-prime
split. No q=1 result transfers to q>1. The strongest hostile same-source
falsifier remains the exact passing prefix above, especially `lambda=1+t`,
which survives all displayed power/J/membership rows and both endpoint
constraints before the order-six rank defect. A decisive next falsifier must
vary the full degree-compatible lower jets jointly, enforce both endpoints
and every membership, power and Jacobian row on the same `(P,Q)`, and either
produce a terminated nonzero-J array or prove the all-parameter repair ideal
empty. The existing bounded `lambda=t^2` failure is not such a falsifier.

No computation was rerun in this worker environment: `/usr/bin/python3`
lacks SymPy, and the capsule verifier depends on exact SymPy linear algebra.
The numerical rank statements above are transcribed from the existing
capsule result and scripts, whose hashes are frozen below; they are not new
independent verification.
