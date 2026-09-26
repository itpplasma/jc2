# Repeated-root affine-slope operator on the unchanged source

**Disposition: narrowed; the next local-operator discriminator does not yet
exclude the repeated-root branch.** The full-array identity and the same
source pair give an exact polynomial eigenfunction problem. At a repeated
root its leading coefficient equation is compatible with nonconstant
polynomials, so the simple-root Newton obstruction cannot be transferred.
No replacement full-array obstruction is established here.

## Exact same-pair operator

Keep the source pair `P,Q in C[s,t]`, its exact nonzero constant Jacobian
`J(P,Q)=kappa`, and its actual source degrees and all literal membership
rows/endpoints/missing primes as specified by the dispatched W16 source
capsule. Assume the complete identity

```text
K = k*P_t*Q-h*P*Q_t = A(s)*t+B(s),   gcd(h,k)=1, h,k>=2.
```

For this same pair, the weighted Euler pullback is the polynomial derivation

```text
D(P)=hP,  D(Q)=kQ,
U=(h*P*Q_t-k*Q*P_t)/kappa=-K/kappa,
V=(k*Q*P_s-h*P*Q_s)/kappa,
D=U*partial_s+V*partial_t,
U_s+V_t=H=h+k.
```

Let `a` be a root of `A` of multiplicity `m>=2`, put `x=s-a`, and write
`U=F(x)t+G(x)`, where `F=-A(a+x)/kappa` and `G=-B(a+x)/kappa`.
Integrating the exact divergence in `t` gives a polynomial `C(x)` and

```text
D=(F*t+G)*partial_x
  +(-F'/2*t^2+(H-G')*t+C)*partial_t.                 (1)
```

This uses the unchanged pair, not independently selected transverse germs.
Since `ord_0 F=m`, the top `t`-coefficient of any nonconstant polynomial
eigenfunction `R=sum c_j(x)t^j`, `D(R)=ell R`, must satisfy

```text
F*c_r'-(r/2)*F'*c_r=0,   hence c_r = const * F^(r/2).
```

Thus `r` must be even, but for even `r` the forced leading coefficient has
the polynomial vanishing order `mr/2`. This is admissible. The decisive
simple-root step `ord_0(c_r)=r/2` followed by a positive-weight term is not
available: the repeated root changes that order to `mr/2`, and the earlier
simple-root proof's grading/resonance calculation assumes `F'(0)!=0`.

## Test and boundary

The exact repeated-root leading equation is therefore a compatibility
condition, not a contradiction. It does not test or alter any source degree,
membership row, endpoint, or missing-prime condition, and it preserves
`J=kappa!=0` throughout. No polynomial pair satisfying the full repeated-root
arrays has been constructed, and no general operator theorem for (1) has
been proved. The remaining discriminator is to use the lower `t`-rows of
`D(P)=hP` and `D(Q)=kQ`, together with their same-pair Jacobian and all-array
constraints, to decide whether this admissible leading coefficient can
extend to both actual source polynomials.

This is a scoped unresolved block/narrowing, not evidence of existence, a
source counterexample, or an exclusion. It does not repeat the simple-root
second-neighbourhood computation.
