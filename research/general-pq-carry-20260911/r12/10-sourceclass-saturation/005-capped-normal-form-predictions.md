# Predictions before the capped-response normal-form checker

Date: 2026-09-16. Branch: `worker/r12-10-sourceclass-saturation-20260916`.
Status: predictions only; no computation below is evidence until executed.

This checkpoint consumes only the literal contact identities already used in this
packet and independently rederives the finite response formulas needed to carry
source caps and marks.  Universal H9/H10 remain OPEN unless a later theorem
actually supplies the surviving marked certificate.

## Frozen predictions

P1. For every tested unit-leading polynomial `B` of degree `d`, an explicit
Bezout inverse `I` of `B' mod B` gives an all-ring coefficient-coordinate
isomorphism

    e = B*q + rem_B(B'*u),   deg u < d,

with inverse `u=rem_B(I*e)` and
`q=quo(e-rem_B(B'*u),B)`.  Reconstruction is exact without a root selector or
discriminant localization.

P2. Holding `q` fixed, variation of the normalized current source under `u`
is exactly

    H_theta(u)=u'-(theta/d)*quo(B'*u,B),
    theta=d*(S-j)/M.

Constants in `u` lie in its kernel.  On the nonconstant coefficient block the
Toeplitz matrices built from the finite coefficients of
`C(X)^(theta/d)`, where `B/b_d=z^d C(1/z)`, satisfy

    P*W=W*P=1,
    H_theta*P=P*diag(1-theta,...,d-1-theta).

P3. At a nonresonant row every diagonal factor is a nonzero rational unit and
literal substitution eliminates the corresponding low defect coordinate from
ALL later polynomial equations.  At a resonant row `theta=k` exactly one scalar
source equation survives and exactly one nonconstant low coordinate remains
free, in addition to the always-free constant coordinate.

P4. The resonance arithmetic is exactly

    j=S-r*(M/g),   k=r*(d/g),   g=gcd(M,d),

with `1<=k<=d-1` and `j>=1`; no source resonance occurs at `j=S` in this capped
response block.

P5. Direct coefficient calculations for `d=2..6`, several symbolic/interior
coefficient choices and both resonant/nonresonant rational `theta` agree with
the diagonalization.  A dual-number specialization `theta=k+eps`, `eps^2=0`,
retains the nonzero nilpotent determinant factor rather than replacing it by
its reduced value.

P6. A finite two-row nonlinear toy system with row-2 forcing depending on the
row-1 low coordinates has exactly the same quotient ideal before and after
successive nonresonant unit substitutions.  Tail/mark equations included in
the toy system are substituted, not dropped.  A deliberately retained
resonant coordinate is not eliminated.

P7. The checker will make no assertion that the transformed surviving ideal is
empty, radical, reduced, or equal to a raw H10 cokernel.  Passing the checker
will establish only exact regressions of the written cap-preserving algebra.
