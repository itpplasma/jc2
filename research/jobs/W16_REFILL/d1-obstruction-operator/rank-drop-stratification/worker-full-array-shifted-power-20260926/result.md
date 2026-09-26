# Shifted-power insertion and pivot-free scalar elimination

26 September 2026. **Genuine exact narrowing; full-array nonzero obstruction not established.**
Consumer: W16_INTEGRALITY. Scope: the unchanged selected `q_chart=1`,
`n=3`, `beta(s)=s` source carrier and the same finite arrays in the reviewed
square-resonance handoff. This result inserts the actual `G2` coefficient
into the exact second-layer normal form and eliminates its scalar without
choosing a minor. It does not claim that the resulting full-array ideal is
inconsistent.

## Same-array equations

Use the notation and hypotheses of
`research/jobs/W16_REFILL/d1-obstruction-operator/rank-drop-stratification/astra-xhigh-20260926T013522Z/result.md`:

```text
p=dh, q=dk, D=d(h+k)-2, w=d(hk-h-k)+2,
a=A0, b=B0, g=G0, x=A1, y=A2, j=G1, lambda=beta^h/alpha^k.
A=sum(i=0..p) Ai*z^i, B=sum(i=0..q) Bi*z^i,
G=sum(i=0..w) Gi*z^i,
B^h-lambda*A^k=z^D*G.
```

All `R_m` and `J_m` equations for these arrays, all literal membership rows
`H^P_i,H^Q_i,H^W_i` (including those not used at layer two), and the actual
ordinary-`t` low endpoint are retained. The endpoint equations include
`a_0'*b_1-a_1*b_0'=kappa`. The actual high array endpoint remains
`B_q^h-lambda*A_p^k=G_w` and
`A_p'*G_(w-1)-A_(p-1)*G_w'=h*kappa*B_q^(h-1)`. Keep
`alpha*beta*gamma*kappa != 0`; on root-distinct strata retain their root
differences, while collisions use the actual multiplicities. No generic
minor or root difference is inverted.

Since `D+2=d(h+k) <= d*h*k=min(h*q,k*p)` in the retained coprime range, the coefficient
is an actual finite array expression:

```text
S_(D+2) = sum_{i1+...+ih=D+2} B_i1 ... B_ih
           - lambda*sum_{i1+...+ik=D+2} A_i1 ... A_ik.
```
The sums are over ordered tuples with each index in its array range. From
`B^h-lambda*A^k=z^D G`, this gives the exact same-array identity
`G2=S_(D+2)`, with no free `G2` left.

## Eliminate C on every rank stratum

The corrected J2 normal form (equation (2) in the cited rank-stratification
result) now becomes

```text
Phi = 2*p^2*C*Psi,
Psi = a^2*r^L,
Phi = 2*p^2*a^2*S_(D+2) - 2*p*w*a*g*y
      - 2*p*(w-1)*a*x*j + w*(w+p-2)*g*x^2.
```
This is an equality of polynomials in the marked source coordinate `s`.
Because `a=alpha*r^h` with `alpha!=0` and monic `r`, `Psi` is nonzero at
every admissible specialization. Expand `Phi=sum Phi_i*s^i` and
`Psi=sum Psi_i*s^i`, padding through the maximum degree allowed by the
literal membership rows. Eliminating the one scalar `C` is exactly the
finite family

```text
Phi_i*Psi_j - Phi_j*Psi_i = 0       for every i<j.
```
Indeed, since the vector `(Psi_i)` is nonzero, these minors hold iff the
coefficient vectors are proportional, which is equivalent to a unique
scalar `C` satisfying the displayed identity (including `Phi=0`, where
`C=0`). The formulation has no pivot and is valid where any chosen
coefficient or maximal minor vanishes. It also avoids an unjustified
rational primitive or a division by `x`, `j`, a resonance constant, or a
root difference.

Combining these minors with the exact R/J/H equations and the two endpoints
is an explicit, pivot-free full-array elimination target. A nonzero
obstruction would require proving that this saturated system has no
admissible complex point (or deriving a nonzero element of its saturated
ideal). The coefficient identity alone does not prove this: the intervening
power/Jacobian rows and the remaining literal membership rows still couple
`S_(D+2)` to all other coefficients.

## Result and precise block

This eliminates the sole auxiliary scalar from the actual shifted `G2`
coefficient while retaining every full-array row, the original marked
coordinate, and the low/high endpoints. It is a finite algebraic
reformulation, not a second rootwise residue test or a rank calculation on
`A1`.

**Unresolved:** no computation or proof here shows that the saturated
full-array ideal is the unit ideal, and no nonzero-kappa array satisfying
all rows is exhibited. Thus no retained square-resonance profile or value
of `C` is excluded at full-array level. The requested nonzero obstruction
remains blocked at the global elimination step; the exact equations above
specify that step without losing any rank-drop stratum.

Source inputs: the capsule's `job` context and the cited
`continuation-full-array-20260925/result.md` and
`rank-stratification/.../result.md`. No project state, proof graph, queue,
shared scripts, or parent output was changed.
