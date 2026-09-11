# Root-support reduction for the beta5,s14 balance a=6

11 September 2026. AUTHOR PROOF; independent review pending. Original
unrestricted JC2 remains OPEN.

In the balance `a=6,rho=2`, the low-balance saturation theorem gives

    G=T^3D, deg T=6, deg D=2, D|r^2,
    n^2=Gq, q^3=36Gr^2, n=q^2/(6r),
    deg(r,q,n)=(2,8,14).

We prove

    **rad(T)|r.**

Write the first relative jets as

    Hhat=G+xh+...,
    Nhat=x^2(n+xs+x^2s2+...),
    Qhat=x^4(q+xv+x^2v2+...),
    Rhat=x^6(r+xr1+...).

The first two relative coefficients of the square equation are

    2ns=Gv+hq,                                           (1)
    s^2+2ns2=Gv2+hv+h2q+r.                              (2)

Fix an irreducible factor `pi|T` of multiplicity `M` and suppose `pi` does
not divide `r`. Since `D|r^2`, it does not divide `D`. The saturated divisor
identity gives

    ord_pi(G,q,n,r)=(3M,M,2M,0).

Equation (2) forces `ord_pi(s)=0`: otherwise its left side and every term on
the right except possibly `hv` vanish at `pi`; but `hv` cannot be a unit,
because (1) would then have the uniquely lowest term `hq` of order `M`.
Equation (1) now forces `ord_pi(h)=M` and, at leading coefficient level,

    h0*q0=2*n0*s0.                                      (3)

At total x-order seven in the weighted bracket, the uniquely lowest
`pi`-order is `M-1`. Only the `(s,q)` and `(h,r)` pairs contribute there.
Their coefficients, including the factor `-2` on the H,R bracket, are

    -5 M s0 q0,
    -20 M h0 r0.

Using (3) and `n0*r0=q0^2/6`, their sum is

    **-(35/3) M s0 q0**,                                (4)

which is nonzero. This contradicts the vanishing of every bracket coefficient
below scalar order twenty. Therefore every factor of T divides r.

Since `deg r=2`, T has at most two distinct roots. This is a sharp finite
root-support reduction, not yet a closure: with a general marked root
`kappa`, depressed two-root configurations are not excluded by (4) alone.
