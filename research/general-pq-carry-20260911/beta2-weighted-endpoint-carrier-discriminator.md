# Weighted beta-two endpoint scalar-carrier discriminator

12 September 2026. AUTHOR PROOF; exact SymPy replay; independent review
pending. Original unrestricted JC2 remains OPEN. This is a finite weighted
coefficient-chart obstruction, not a Keller pair and not a terminal proof.

## 1. Scope and endpoint chart

This packet tests one completely retained mode calibration at

    p=3, q=5, beta=2,
    (a_-2,a_-1,a_1,a_2,a_4,a_5)=(2,3,5,7,11,13).

At the proper-power endpoint use the depressed polynomial hatted chart

    Dhat=w^2+delta(x),
    Chat_1=a(x)w+b(x),
    Chat_0=c(x)w+e(x),

where all four displayed coefficient series vanish at x=0. No regularity of
the corresponding unscaled z-coefficients is assumed: `delta,a,b,c,e` are
arbitrary polynomial hatted jets. Put `u=w^(-1)` and

    Ahat=Dhat^3+Chat_1*Dhat+Chat_0,
    Shat=sum_r a_r*x^(5-r)*Ahat^(r/3).

The exact replay retains all six displayed Magnus columns and expands at
`w=infinity` through the `x^8` row. It does not set any later tail to zero.

## 2. Hatted row meaning

For a beta-two D-adic tail,

    Shat_- = Rhat_1*Dhat^(-1)+Rhat_2*Dhat^(-2)+Rhat_3*Dhat^(-3)+...,

with `deg_w Rhat_k<2`. The first four negative Laurent coefficients are the
two coefficients of `Rhat_1` and the two coefficients of `Rhat_2`. Thus the
pre-scalar equations are the vanishing of the `u^1,...,u^4` coefficients.

The source-weighted scalar boundary is

    Rhat_3=x^8*(eta*w+rho),

so the `u^5` and `u^6` coefficients vanish in every x-row below x^8. At
`x^8`, the `u^5` coefficient is exactly `eta`, because the earlier two D-adic
rows vanish and the later rows begin at `u^7`.

## 3. Exact triangular elimination

Write `L_(i,j)` for the coefficient of `x^i*u^j` in `Shat_-`. The sparse
Laurent expansion gives, in the indicated order, the following consequences
of the pre-scalar and below-boundary rows:

1. `L_(2,2)=65*e_1^2/9`, hence `e_1=0`.

2. With `e_1=0`, `L_(3,5)=-65*c_1^3/81`, hence `c_1=0`. Then
   `L_(3,2)=-65*b_1^3/81`, hence `b_1=0`.

3. After these vanishings, the two relevant rows are

       L_(4,2) = 65/243*(a_1^4-9*a_1^2*e_2+27*e_2^2),

       L_(5,5) = -13/729*a_1*
                 (7*a_1^4-60*a_1^2*e_2+135*e_2^2).

   If `a_1!=0`, set `y=e_2/a_1^2`. The resultant of

       1-9*y+27*y^2,
       7-60*y+135*y^2

   is `1701`, so this case is impossible. Therefore `a_1=0`; the first row
   then gives `e_2=0`.

4. The next below-boundary scalar row is

       L_(6,5)=-65*c_2^3/81,

   so `c_2=0`.

Set `d=delta_1`, `b=b_2`, and `e=e_3`. The even pre-scalar rows at the next
orders reduce to

    F=65*b^3-396*b*e-135*b-585*e^2-378*e-243=0,

    G=d*F+G0=0,

where

    G0=-44*b^3-195*b^2*e-63*b^2+198*e^2+135*e+162.

The odd rows at the same stage are a homogeneous system for
`(a_2,c_3)` with matrix entries

    m11=65*b^2-132*e-45,
    m12=-132*b-390*e-126,

    m21=65*b^2*d-44*b^2-130*b*e-42*b-132*d*e-45*d,
    m22=-65*b^2-132*b*d-390*d*e-126*d+132*e+45.

Its determinant is

    -4225*b^4-5808*b^3-17160*b^2*e-5238*b^2
    -50700*b*e^2-32760*b*e-5292*b
    -17424*e^2-11880*e-2025.

An exact Groebner replay gives

    <F,G0,det(m)> = <1> in C[b,e].

Consequently the determinant is nonzero at every common zero of the even
rows, and therefore `a_2=c_3=0`.

Finally the only possible surviving contribution to the candidate scalar
slope is

    L_(8,5)=(a_2*H_a+c_3*H_c)/243,

where

    H_a=260*b^3-585*b^2*d^2+792*b^2*d+2340*b*d*e+756*b*d
        -792*b*e-270*b+1188*d^2*e+405*d^2-585*e^2-378*e-243,

    H_c=1170*b^2*d-396*b^2+1188*b*d^2-1170*b*e-378*b
        +3510*d^2*e+1134*d^2-2376*d*e-810*d.

Thus `L_(8,5)=0`, so this calibration cannot realize a nonzero hatted scalar
slope `eta` at the primitive cube endpoint.

The exact replay is
`check_beta2_weighted_endpoint_carrier.py`.

An independent exact audit now supplies a certificate rather than relying on
the reported Groebner unit ideal.  The companion
`check_beta2_weighted_endpoint_carrier_certificate.py` re-extracts every
needed row with arbitrary hatted jets, verifies the branch-free power identity

    7*a1^7 = a1*(70*a1^2-225*e2)*P
               +(45*e2-9*a1^2)*Q,

and verifies a degree-seven Macaulay/Bezout identity

    U*F + V*G0 + W*Delta = K,   K != 0,

over `Q`.  It also checks the resulting scalar-membership identity, so the
candidate slope belongs to the radical of the finite row ideal over `C`
without saturation.  The certificate is still a finite fixed-mode result and
does not change the global JC2 status.

## 4. Boundary of the result

This is a mode-vector-specific endpoint discriminator. It is useful evidence
that the fully weighted hatted system can reject the local coefficient-field
countercontrol once polynomial hatted endpoint data are imposed, but it is not
a universal p,q producer. It does not cover other fixed Magnus zero strata,
nonprimitive endpoints, arbitrary beta, the opposite endpoint, source-root
identification, or original-plane polynomial descent. In particular it must
not be promoted to a terminal JC2 argument or used to restore the retracted
ordinary endpoint-tangent detector.
