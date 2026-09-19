# R30 note 24 — independent Luna Max review

19 September 2026. **PASS — exact generic-fingerprint and rank-drop scope
only; no promotion.**

## Frozen inputs

The candidate was reviewed at base
8cb233fcf02b1e5fa5dad971fa993321a405edd9 and candidate commit
35ba02d4c413139eb4704518463b29300e2ebe6b. Exact digests:

    d83473e674e5aa4919a9a52a3025e87160dfc5d056cd5e1a7640e0f87694f491  24-q3-two-two-one-one-g5-interpolation.md
    916dd2e203517365a7ff9c35cfa1dbcbf4bf4ab834a38c47fa80c3ac56464c56  check_q3_two-two-one-one_g5_interpolation.py
    7b37b31b1ac89ccacfb26b6efe54fd154e60f4128be0de8bc4cadb0cce523066  22-q3-two-two-one-one-contact-budget.md
    3e251caaa623447fd636ce53221ce6c2f480e19f551647a12ed052b3beef29d5  23-q3-two-two-one-one-contact-budget-luna-review.md

The candidate checker and the directly cited note-22 budget checker were
replayed from the frozen tree. The candidate output was:

    PASS R30 q3 [2,2,1,1] generic J2/J3 and g5 fingerprints
    normalized roots: a,a+1,a+k,a+l; S=k+l, P=k*l, T=b^2
    J2/J3 determinant: b*(1-S)/(2*P*(1-S+P))
    S=1 augmented minors force a*(a+1)=0 on b*P != 0
    g5 residual fingerprints (root a, root a+1): ((15, 193, (4, 9, 10, 2)), (15, 235, (4, 9, 10, 2)))
    g5 denominator factors: (S-1)^2*P^7*(1-S+P)^4 and (S-1)^2*P^4*(1-S+P)^7
    root-separation divisor retained: b*P*(1-S+P)*(S^2-4*P)
    lambda numerator fingerprint: (6, 17, (2, 3, 4, 1))
    scope: exact characteristic-zero packet replay; no g5 saturation/closure

## Audit

The normalization h=1 is legal on h != 0:
u=h*u_tilde, s=h^(1/2)*s_tilde, and beta=h^(7/2)*b_tilde.
The band weights are A0:h^6, B0:h^(11/2), C0:h^5, D0:h^(9/2),
and E0:h^4, so all five terms in Psi have weight h^6. The variable a is
the rescaled absolute position; the use of t=u-a is only factorization and
local expansion, not a translated normal form.

The checker reconstructs A0 and B0 in the global u coordinate, then builds
the literal packet tails C0, D0, E0 from the actual global coefficients.
The legal root-separation factors are exactly b, P=k*l, R=1-S+P, and
S^2-4*P=(k-l)^2. The discriminant is retained and never divided out.

At the two double roots the displayed J2/J3 matrix is the correct
affine-linear coefficient matrix. Its determinant is
b*(1-S)/(2*P*R), so the generic solve uses only legal b, P, R, and 1-S
factors. It does not divide by a, a+1, the root discriminant, or lambda.
On S=1 the checker specializes without dividing by 1-S and verifies all
five augmented minors. On b*P != 0 the fourth minor forces
a*(a+1)=0. The rank-drop slices therefore remain the two separate legal
positions a=0 and a=-1, with the discriminant and lambda conditions still
open rather than silently saturated away.

The two-jet stationary calculation is faithful. At either double root,
with W=[x^2]A0, A3=[x^3]A0, q=[x]B0, and C1loc=[x]C0, it gives

    t1=-q/(2*W)
    t2=-(3*A3*t1^2+2*b*t1+C1loc)/(2*W).

The truncated graph has Psi_u=O(s^3); its correction changes the critical
value only by O(s^6). Since G=(4-s*d/ds)Psi, the order-four resonance
leaves g5=-[s^5]Psi on this two-jet approximation. The checker independently
verifies stationarity through order two and computes the residuals from the
literal packet.

After removing the legal nonzero b factor, every g5 numerator is even in b,
so the substitution T=b^2 is faithful over the stated complex
characteristic-zero locus; it is not being used as a finite-field or
elimination closure. The recorded degree/term fingerprints and denominator
factors match the exact replay. The leakage scalar is computed as
lambda=d0-b*(2*a+1); only its primitive numerator fingerprint is recorded,
and lambda is retained as a nonzero condition rather than inverted. No
saturation or simultaneous-g5 conclusion is asserted.

## Verdict and scope

**PASS**, with no candidate repair required. This is an independent exact
packet/fingerprint audit for the legal q=3 [2,2,1,1] two-double-zero
stratum, under the fixed packet, root separation, submersion, lambda != 0,
and 24-unit budget hypotheses inherited from notes 22 and 23. It covers the
generic S != 1 interpolation fingerprints and the necessary S=1 position
split only. It does not classify the displayed g5 system, solve the
rank-drop later contacts, assert g6 or closure, or broaden to other
partitions or unrestricted JC2.
