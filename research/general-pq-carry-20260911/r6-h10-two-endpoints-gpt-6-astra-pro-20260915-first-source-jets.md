# R6-4: the two first-source jets already force the whole Jacobian

15 September 2026. GPT-6 Astra Pro. **AUTHOR PROOF; not independently refereed.**
Hypotheses: characteristic zero and the literal global polynomial descent, marked H5 support, two prescribed faces and slope-three finite Newton condition of r6-h10-two-endpoints-gpt-6-astra-pro-20260915.md. All coefficients belong to the SAME pair F,G. The sought pair has c*kappa!=0; no H9 coverage, exhaustive local classification or exceptional-family exclusion is asserted. Theorems 1 and 2 are in the main note and its -global-source.md addendum.

## 3. Global degree conservation gives a smaller exact stopping bound

Put s=m+n, E=3s-2 and I=6s+1. Retain the full operators O_delta and O_inf defined in (6) of the global-source addendum. The following strengthens its full-degree stopping bounds.

**Theorem 3 (AUTHOR PROOF).** The homogeneous equations

    [delta^r] O_delta=0 for 0<=r<E,
    [epsilon^r] O_inf=0 for 0<=r<I                         (13)

as identities in the entire Laurent variable z hold if and only if J_(x,y)(F,G) is constant. Every negative, zero and positive z coefficient is included. Once (13) holds, imposing the single coefficient

    [delta^E z^0] O_delta=kappa                          (14)

forces the COMPLETE Keller identity J_(x,y)(F,G)=kappa. Equivalently one can impose [epsilon^I z^0] O_inf=-kappa. Keeping both entire first sourced orders is a redundant but exact cross-chart check.

*Proof.* Since F,G descend to polynomials, their Jacobian does also. In the original toric coordinates write the finite Laurent polynomial

    J_(x,y)(F,G)(u*t^2,t^-1)=sum_ell R_ell(u)t^ell,
    R_ell in C[u].                                      (15)

The chain rules already proved in (9) of the global-source addendum, now applied to J rather than J-kappa, give the coefficient of z^ell in the two operators as

    delta^(E-3ell) R_ell(1+delta),
    -epsilon^(I+2ell) R_ell(1/epsilon).                  (16)

The operators are polynomials in delta and epsilon by the hypotheses and Theorem 1, even though the uncollected expression (16) permits signed exponents. Equation (13) is therefore equivalent to

    ord_{u=1} R_ell >= 3ell,
    deg_u R_ell <= 2ell                                 (17)

for every nonzero R_ell. There are no cancellations between different ell, since z is a free Laurent variable. If ell<0, the second inequality makes a nonzero polynomial impossible. If ell>0, the first inequality exceeds the degree bound and again makes it impossible. For ell=0 the second inequality says precisely that R_0 is a constant. This proves the forward implication. A constant Jacobian gives O_delta=J*delta^E and O_inf=-J*epsilon^I, proving the converse and (14). No coefficient-dependent pivot or repeated-root assumption was used. QED.

Thus the global obstruction sought by R6-4, if present, is already detectable in the two windows through the FIRST sourced orders. Independent formal local lifts need not belong to the common polynomial row space, but there is no additional higher-order obstruction once these two windows are matched within that row space.

### Exact controller system, now shortened without losing a row

Use every row parameter of Theorem 1, both full prescribed faces, the same H for F and G, and the same c. Append the coefficients

    [delta^r z^ell](O_delta-kappa*delta^E)=0, 0<=r<=E,
    [epsilon^r z^ell](O_inf+kappa*epsilon^I)=0, 0<=r<=I,
    -3(m+n)<=ell<=6(m+n)-2,
    w*c*kappa-1=0.                                     (18)

This retains the entire G, every zero stratum, all residual Laurent rows and the infinity condition. Theorem 3 proves equivalence with the complete sourced system of Theorem 2, not just necessity or a truncation heuristic. In a minimal implementation, (13), (14) and saturation suffice; (18) is preferable as a redundant independent sign/transfer check.

For (m,n)=(2,7), only orders 0..25 at the finite end and 0..55 at infinity are needed; all defect coefficients through orders 106 and 133 then vanish automatically. For (3,7), the corresponding exact windows are 0..28 and 0..61, in place of the full defect bounds 118 and 148. The size-h coefficient caps 12h and 15h remain part of polynomial descent; no infinite tail is added.

On n=4m-1, the exact windows end at 15m-5 and 30m-5. On 2n=5m-1, they end at (21m-7)/2 and 21m-2. These statements follow for all m from the proof, not from either calibration.

## Why global polynomial descent is essential

The rational defect

    R(u,t)=(u-1)^4*t/u^7 != 0

becomes delta*z/(1+delta)^7 at the finite end and epsilon^5*(1-epsilon)^4*z at infinity. Consequently its contributions multiplied by delta^E and -epsilon^I are invisible through BOTH first sourced orders. It violates descent at u=0. Thus formal regularity at the two endpoints alone does NOT justify Theorem 3. This is an explicit hostile control against weakening (15) to R_ell in C(u).

Likewise the theorem does not say that the constant J must be zero. The elementary pair F=x+y^2, G=y+F^3 has J=1 and satisfies the chain-rule source tests, but has the wrong marked faces. The unresolved assertion is that the specific marked coefficient systems (18) have no point with c*kappa!=0 on either requested degree family. No contradiction proving that assertion has been derived here.

## Validation and integration boundary

The shared checker check_r6_h10_two_endpoints_gpt_6_astra_pro.py ran 108 exact checks in 0.403 s. It constructs independent finite and infinity jet matrices for the polynomial defects and verifies that their joint homogeneous kernel is exactly the constant row. It also verifies the rational non-descent control. These finite tests audit the formulas; the universal proof is (15)-(17).

CONTROLLER-COPY PROGRESS NOTE: R6-4 / AUTHOR PROOF. Global polynomial descent plus both homogeneous endpoint windows forces a constant Jacobian; one sourced scalar then forces the whole Keller equation. Hence two complete source windows (25,55) at (2,7), and (28,61) at (3,7), are exactly sufficient, with all later rows automatic. The nonlinear common-coefficient source compatibility on the two exceptional families remains OPEN; this note does not claim empty systems or a JC2 proof.
