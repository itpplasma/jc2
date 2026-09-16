# R9-04: same-global-mode order link and finite nuisance collapse

Status: **AUTHOR PROOF; independent review pending**. This note closes the possible normalization ambiguity between the finite and polar endpoints: source-free complete modes are never chosen independently.

## 1. One algebraic complete mode, two endpoint expansions

Keep the SAME original plane polynomial F. A complete source-free mode added to G is, in an algebraic extension of the function field,

    M=C F^alpha.                                          (1)

No assertion is made that M is itself a plane polynomial. The only fact used is the algebraic differential identity

    J(F,F^alpha)=0.                                       (2)

At the finite endpoint

    F=delta^(-3m) f,
    G=delta^(-3n) g.

Thus the contribution of (1) to the normalized second component is

    delta^(3n) M
      =C delta^d f^alpha,
    d:=3n-3m alpha.                                       (3)

At the polar endpoint

    F=epsilon^(-6m) fbar,
    G=epsilon^(-6n) gbar,

so the SAME algebraic mode contributes

    epsilon^(6n) M
      =C epsilon^(2d) fbar^alpha.                         (4)

Therefore

    polar complete-mode order = 2 * finite complete-mode order. (5)

The scalar C and exponent alpha are the same in (3) and (4). There is no independent endpoint resonance parameter.

Conversely, the complete polar mode of order e from the companion quotient lemma has

    alpha=(6n-e)/(6m).

If it comes from a common algebraic mode (1), then

    d=3n-3m alpha=e/2.                                    (6)

Hence every common mode has even polar order. The divisor-parity proof in the polar lemma is an independent local confirmation of the same conclusion.

## 2. Nonlinear products collapse simultaneously at both endpoints

Take m complete modes of G with finite orders `d_1,...,d_m` and corresponding exponents

    alpha_i=(3n-d_i)/(3m).

Let

    d=d_1+...+d_m.

Their contribution to `G^m` is a scalar multiple of

    delta^d f^rho_d,
    rho_d=sum_i alpha_i=n-d/(3m)                          (7)

at the finite endpoint, and of

    epsilon^(2d) fbar^rho_d                               (8)

at the polar endpoint. Thus all nonlinear products at the same total finite order d collapse to ONE complete direction at both ends, with the same aggregate scalar polynomial in the SAME original mode coefficients.

This includes nonlinear feed from arbitrarily early source-free modes. No counting argument and no independence of formal resonances is used.

## 3. The complete nuisance at the first finite source order

The first finite source order is

    E=3(m+n)-2.

At total finite order d=E, equation (7) gives

    m*rho_E
      =mn-E/3
      =K+2/3
      =p0.                                                (9)

Since `f(0,z)=H^m`, the coefficient of `delta^E` in the nuisance direction (7) is exactly

    C H^p0.                                               (10)

All products of all earlier complete modes that feed the first sourced order are absorbed into the single scalar C in (10). This is an assertion about the actual first-source coefficient, not about a truncated local ansatz.

The SAME nuisance has polar total order `2E` by (8), and is precisely the primary complete direction treated in the corrected Mobius calculation. Its selected two-row vector is

    C*(1,h3),
    h3=[z^ell3]H^p0.                                     (11)

Hence the corrected dual

    Lambda(a0,a3)=a3-h3*a0                               (12)

annihilates the entire source-free nuisance feeding the finite source order, including every nonlinear product of earlier modes.

## 4. Actual finite source coefficient without any formal subtraction claim

The source ODE note constructed one particular first-source coefficient

    H^K R,
    3R'-2(H'/H)R=kappa.                                  (13)

Equation (10) shows that the MOST GENERAL first-source coefficient compatible with arbitrary lower source-free complete modes is

    D_E(z)=H^K R + C H^p0.                               (14)

Indeed changing the lower source-free data changes only the scalar C at this associated-graded order; (7)--(10) prove this directly. No formal fractional power is being promoted to a polynomial.

Its two selected finite coordinates are therefore

    a_E(ell0)=r4+C,

    a_E(ell3)=r4*h3-kappa/9+C*h3.                        (15)

Applying (12),

    Lambda(D_E)=-kappa/9.                                (16)

Thus the `-kappa/9` value is invariant under ALL earlier homogeneous modes and all their nonlinear products. It does not depend on a choice of source-free normal form.

## 5. Next order and later orders

At finite total order `E+1`, the same common-mode rule gives polar order `2E+2` and angular exponent `K+1/3`; this is exactly the next even polar resonance. The original-plane reversal proves that it misses the selected `a_E(ell3)` coordinate by one degree. It occurs after the finite source order and cannot alter (14).

Every later common mode has polar order at least `2E+4` and top spectral degree at most `ell3-1`, so it misses both selected rows.

## Consequence

The finite and polar nuisance analyses now use the SAME original algebraic modes with the SAME scalars. The nonterminating-local-germ controls remain harmless: a complete algebraic mode need not be a polynomial, and this proof never says otherwise. Its only role is to enlarge and classify the source-free image; actual globally polynomial modes form a subset.

## Persistence decision

FOLLOW THROUGH. The possible endpoint-normalization mismatch is removed. The A/B contradiction can now be composed directly in the actual common row coordinates, with no independent formal endpoint parameters.
