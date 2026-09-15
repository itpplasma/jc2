# H5: the corrected row dual is not an unmarked de Rham class

Decision: PIVOT from ordinary cohomology to marked primitives.
Status: AUTHOR PROOF of the identities below; external H5 coverage and polar
image assertions remain conditional on review of R9-04. No H9/H10 promotion.

## Pinned input

R9-04 terminal note:
`r9/04-h5-repair/r9-04-terminal-h5-ab-exclusion-gpt-5-6-sol-20260915.md`,
blob `ce105bb86915d079a2c8569f9aefe1e300198104`.
Its regression checker has blob `92b0195bf5d1b8077eb75a51967e3a4dbac093f0`.
These are live-worker author proofs, not silently promoted results.

We independently reconstruct the source and residue calculations. Let

    K=mn-m-n, l0=6K+4, l3=l0-3, p0=K+2/3,
    H monic of degree 6,
    3R'-2(H'/H)R=kappa,
    V=H^K R,
    h3=[z^(l3)] H^(K+2/3),

where the fractional power is the monic formal expansion at infinity.
The selected coordinates are a0=[z^l0]V and a3=[z^l3]V.

## 1. Exact cyclic-cover falsifier

Let X be the normalization and smooth completion of the function field
obtained by adjoining v with v^3=H(z). In characteristic zero,

    d(R/v^2)=(R'-(2/3)(H'/H)R) dz/v^2
             =(kappa/3) dz/v^2.                         (1)

Consequently the Keller source differential dz/v^2 is EXACT wherever its
primitive R/v^2 is allowed. Its ordinary meromorphic de Rham obstruction
vanishes. This is an actual identity in the algebraic function field, not a
local series or an assumption about genus.

The following exact H5 controls satisfy the source ODE:

A, both roots of 2b^2-5b+5=0:

    H=z(z-1)^4(z-b),
    R=(kappa/10) z(z-1)(2b z(z-1)-7z^2+15z-10).

B:

    H=z(z-1)^5,
    R=-(kappa/14) z(z-1)(14-21z+9z^2).

Independent symbolic verification multiplies the ODE by H. In A, its
polynomial remainder modulo 2b^2-5b+5 is zero (hence both roots, without
numerical approximation); in B the numerator is identically zero.

There is even a positive-genus calibration here: the A cubic cover has
three fully ramified finite points 0,1,b, and three unramified points over
infinity. Riemann-Hurwitz gives 2g-2=3*(-2)+3*(3-1)=0, so g=1.
In B there are two fully ramified finite points and none at infinity,
so 2g-2=-6+4=-2 and g=0. The A roots are distinct from 0 and 1.
Thus exactness of this particular source form does not force genus zero,
even on the exact H5 leading-source calibrations.

Scope: these are H5 SOURCE configurations, not full marked polynomial
Keller pairs. They rule out a purported obstruction depending only on this
unmarked source differential. They do not refute an obstruction using the
opposite endpoint and full plane descent.

## 2. Source discrepancy from the differential equation

Assume R is polynomial of degree at most 4. Write r4=[z^4]R and
T=R-r4 H^(2/3) on the monic formal branch. The order-3, order-2 and
order-1 comparison in

    3T'-2(H'/H)T=kappa

first eliminates z^3 and z^2 in T and then gives

    T=-(kappa/9)z+O(1).                                  (2)

Indeed H'/H=6/z+O(z^-2), so the coefficient for c*z^j is
(3j-12)c*z^(j-1). This is nonzero at j=3,2,1. Multiplication by H^K yields

    a0=r4,
    a3=r4*h3-kappa/9.                                    (3)

An arbitrary aggregate homogeneous addition C H^(K+2/3) changes these
coordinates by C(1,h3). Thus

    Lambda(a0,a3)=a3-h3*a0=-kappa/9                       (4)

annihilates the full one-dimensional homogeneous image at these two slots.
This is a universal calculation under the stated source ODE and degree
bound, not extrapolation from the two fixed pairs.

## 3. A literal residue realization, including the compensating pole

On the z-line define the MEROMORPHIC differential

    omega_H=(z^(-l3-1)-h3*z^(-l0-1)) dz.

For any polynomial V,

    -Res_infinity(V*omega_H)=a3-h3*a0.                    (5)

This follows by z=1/w, dz=-w^-2 dw. In the source case the value is
-kappa/9. The same functional vanishes on the homogeneous formal vector
(1,h3).

But omega_H is not a holomorphic Serre-dual differential. It has a pole at
z=0, and

    Res_0(V*omega_H)=a3-h3*a0,
    Res_0(V*omega_H)+Res_infinity(V*omega_H)=0.            (6)

Therefore the nonzero selected residue does NOT violate the global residue
theorem. Promoting (5) to a nonzero sum over every place would be false.
The coordinate-invariant object is the differential V*omega_H with its
transported marked test differential; an untransported coefficient slot is
not coordinate invariant.

## 4. What the corrected H5 contradiction actually needs

R9-04 claims that the SAME two original-plane coordinates computed from the
complete polar image are C0(1,h3). Conditional on that independently
reviewed image assertion, (4) gives a genuine obstruction: finite image has
Lambda=-kappa/9, polar image has Lambda=0.

Our residue construction does not prove that image assertion. It identifies
the correct object once the image assertion is supplied:

    k^2 / span{(1,h3)},
    source class [(0,-kappa/9)].                          (7)

It is a marked coefficient/principal-parts quotient, not H^1(O_X), and not
the ordinary de Rham class of dz/v^2. In particular it keeps the common
original-row restriction which ordinary cohomology forgets.

## 5. Independent exact replay

Predictions in 00-working-packet.md: the corrected discrepancy is a row
cokernel functional, not an ordinary H^1(O) class. Before calculation the
predicted ODE numerator and corrected discrepancy residual were zero.
Independent SymPy calculation returned:

    A source ODE remainder: 0
    B source ODE numerator: 0
    A [z^31]H^5 R - h3[z^34]H^5 R + kappa/9: 0
    B [z^67]H^11 R - h3[z^70]H^11 R + kappa/9: 0

The fractional-power coefficient was computed independently from

    [w^3](1+h1*w+h2*w^2+h3raw*w^3+...)^p
    =p*h3raw+p(p-1)h1*h2+p(p-1)(p-2)h1^3/6,

rather than importing R9-04's series checker. A standalone replay file will
be committed with the combined calibrations. Neither those checks nor this
note independently establish every inherited H5 global-mode assertion.
