# R9-04: finite source column from the original H5 source equation

Status: **AUTHOR PROOF; independent review pending** on the permitted H5 families A and B, at the literal marked-support/common-H scope. No family-specific Omega formula is used.

## 1. Original finite chart and the source face

Let `F,G` be the SAME original plane pair and put

    s=m+n,       E=3s-2.

Use the finite H5 chart

    x=(1+delta)delta^(-6)z^2,
    y=delta^3/z,

and normalize

    f=delta^(3m)F,
    g=delta^(3n)G.

A direct Jacobian calculation gives

    (3m f-delta f_delta)g_z
      -(3n g-delta g_delta)f_z
       =kappa delta^E.                                    (1)

For completeness, the chart determinant is `-delta^(-3)`, and substituting `F=delta^(-3m)f`, `G=delta^(-3n)g` into the ordinary plane Jacobian gives (1) exactly.

Now set

    tau=delta^(-1),
    P=tau^(3m) f(tau^(-1),z),
    Q=tau^(3n) g(tau^(-1),z).

These are simply the original plane polynomials expressed in `(tau,z)`. Equation (1) becomes

    J_(tau,z)(P,Q)=kappa tau.                              (2)

Equivalently, with the variable order `(z,tau)`,

    J_(z,tau)(P,Q)=-kappa tau.                            (3)

The marked finite face is

    P=H(z)^m tau^(3m)+lower,
    Q=H(z)^n tau^(3n)+lower.                              (4)

No endpoint is chosen independently: (1)--(4) are identities of the same original `F,G`.

## 2. Complete source-free normalization is only formal bookkeeping

Fix `P`. Above the source exponent, any first nonzero coefficient `phi(z)tau^q` of a remainder in `Q` has zero leading bracket with the top term in (4). Hence

    3m H^m phi' - q*m H^(m-1)H' phi=0.                   (5)

Its rational solutions are complete powers of the leading common factor; subtracting the corresponding COMPLETE formal power of `P` removes that upper coefficient. Repeating this triangularly removes every source-free upper coefficient.

This subtraction is performed in the completed coefficient field. It is not asserted to descend to a plane polynomial. For the exclusion argument this is safe: it enlarges the nuisance space, exactly as in the companion complete-mode quotient lemma.

If the first nonhomogeneous remainder occurs at exponent q, its bracket with the top `P` term has tau degree

    3m+q-1.

Equation (3) has its only source at tau degree one, so necessarily

    q=2-3m.                                                (6)

Let `phi(z)` be that remainder coefficient. Comparing the tau coefficient in (3) gives

    3m H^m phi' -(2-3m)m H^(m-1)H' phi=kappa.            (7)

Define

    R=m H^m phi.                                          (8)

Then (7) is exactly

    3R' - 2(H'/H)R = kappa.                              (9)

Thus the finite source ODE is derived directly from the original plane source equation; it is not imported from the disputed terminal proof.

## 3. The normalized binomial-defect source is `H^K R`

Put

    K=mn-m-n.

Before the nonhomogeneous remainder, the normalized `Q` is the complete common power of `P`; therefore at the first source order the linear term in

    Q^m-P^n

is

    m*(H^n tau^(3n))^(m-1)
      *phi tau^(2-3m)
      =H^K R * tau^(3K+2).                                (10)

Multiplying the original defect by `delta^(3mn)=tau^(-3mn)` gives its finite normalized form. Since

    3K+2-3mn=-(3m+3n-2)=-E,

(10) becomes precisely

    delta^E H^K R.                                        (11)

Hence the coefficient `H^K R` is the actual first source column in the normalized defect quotient. All source-free complete modes have been placed in the enlarged nuisance space; no global fractional-power descent is assumed.

## 4. Rationality forces R to be a quartic polynomial on A and B

The coefficient `phi` in the finite Laurent normalization is rational in z, so R is rational. Equation (9) itself rules out every finite pole of R:

- at a point where H is nonzero, a pole of order p produces an uncancelled order `p+1` derivative pole;
- at a zero of H of multiplicity e, a pole of order p has leading coefficient proportional to `-(3p+2e)`, again nonzero.

Therefore R has no finite poles and is a polynomial.

Moreover, regularity of (9) at a zero of H forces R to vanish at every distinct root of H. On the permitted families

    B: H=z(z-beta)^5,                    beta!=0,

    A: H=z(z-beta)^4(z-b beta),
       2b^2-5b+5=0,                      beta!=0,          (12)

so R is divisible by the radical of H. Both roots of the A quadratic are retained; neither is 0 or 1.

Let d=deg R and let r_d be its leading coefficient. Since H is monic degree six,

    H'/H=6/z+O(z^-2),

and the leading term of the left side of (9) is

    (3d-12) r_d z^(d-1).                                 (13)

A nonzero constant right side permits no degree d=2 or d=3 polynomial. The radical divisibility excludes d<=1, and d>4 is impossible by (13). Therefore

    deg R=4.                                              (14)

This proves the quartic degree without using the explicit A/B formulas.

## 5. First inhomogeneous coefficient: `-kappa/9`

At infinity take the unique monic formal branch

    U=H^(2/3)=z^4+O(z^3).                                 (15)

It solves the homogeneous equation

    3U'-2(H'/H)U=0.                                       (16)

Write `r4` for the leading coefficient of R and set

    P=R-r4 U.

Then

    3P'-2(H'/H)P=kappa.                                   (17)

For a Laurent monomial below degree four,

    [3 d/dz-2H'/H](z^j)
      =(3j-12)z^(j-1)+O(z^(j-2)).                        (18)

Descending from degree three, the zero coefficients on the right of (17) force the degree-three and degree-two coefficients of P to vanish. At j=1 the constant source appears, and (18) gives

    -9 [z]P=kappa.

Therefore

    R-r4 H^(2/3)=-(kappa/9)z+O(1).                       (19)

This is also independently replayed from the polynomial identity

    3R'H-2H'R=kappa H

by `check_r9_04_h5_repair_original_plane.py`.

## 6. The two finite source coordinates

Define

    ell0=6K+4,
    ell3=6K+1,
    p0=K+2/3,
    h3=[z^ell3]H^p0.                                     (20)

Multiplying (19) by the monic polynomial H^K gives

    [z^ell0] H^K R = r4,                                  (21)

    [z^ell3] H^K R = r4*h3-kappa/9.                       (22)

At both rows the finite H5 row has base zero, and the source first occurs at `delta^E`. Thus the coefficient of `delta^E z^ell` is exactly the source contribution to the recovered common row coordinate `a_E`: multiplication by `(1+delta)^(-q)` cannot mix a lower source order into it because no source order below E exists.

Hence in the two selected common coordinates of the companion dual lemma, the finite source column is exactly

    (a_E(ell0), a_E(ell3))
      =(r4, r4*h3-kappa/9).                               (23)

For the corrected dual

    Lambda(a0,a3)=a3-h3*a0,

one obtains

    Lambda(source)=-kappa/9.                              (24)

No `r4`, `A1`, beta, b, root difference, or pivot is divided by. In particular all zero strata of those auxiliary coefficients and both family-A roots are retained.

## Persistence decision

FOLLOW THROUGH. The finite source column is now independently derived from the original plane Jacobian and gives the predicted nonzero dual value. Combining (24) with the polar annihilation theorem yields the terminal A/B contradiction whenever `kappa!=0`; that composition is written separately with the exact scope and family-C integration.
