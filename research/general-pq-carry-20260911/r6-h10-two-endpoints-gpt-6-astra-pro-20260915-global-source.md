# R6-4 addendum: complete global source rows

15 September 2026. GPT-6 Astra Pro. **AUTHOR PROOF; not independently refereed.** Hypotheses and notation are exactly those of r6-h10-two-endpoints-gpt-6-astra-pro-20260915.md: characteristic zero, the literal H5 marked support, both entire prescribed faces, and the common finite slope-three initial H^m,H^n. A sought pair has c*kappa!=0. No H9/H6 coverage or exceptional-family emptiness is claimed. The original atlas note h6-uniform-coverage-astra-20260914.md has now also been read directly; its general Laurent cone is not substituted for the H5 polygon.

Put s=m+n, E=3s-2, I=6s+1. Neither exceptional-family classification nor a particular local lift is imported in this addendum.

## 2. Complete sourced compatibility: a proved finite stopping bound

**Theorem 2 (AUTHOR PROOF).** Form f=f_m, g=f_n and B=B_m, C=B_n from the SAME coefficients in (1)-(2) of the main note. Define

    O_delta=delta*(f_z*g_delta-f_delta*g_z)
                +3m*f*g_z-3n*f_z*g,
    O_inf=epsilon*(B_z*C_epsilon-B_epsilon*C_z)
                +6m*B*C_z-6n*B_z*C.                     (6)

The exact Keller equation in the original plane is equivalent to either of the following COMPLETE sets of coefficient equations, together with (1), (4), (5) of the main note:

    [delta^r z^ell](O_delta-kappa*delta^E)=0,
       0<=r<=12s-2, -3s<=ell<=6s-2;                     (7)
    [epsilon^r z^ell](O_inf+kappa*epsilon^I)=0,
       0<=r<=15s-2, -3s<=ell<=6s-2.                     (8)

All zero and negative spectral rows occur in these ranges. No part of G is replaced by its positive part. Equations (7) and (8) are the same global equation in two charts, not two systems with independently selectable coefficients.

*Proof.* Write R_*=J_(x,y)(F,G)-kappa. Direct chain rules give

    O_delta-kappa*delta^E
        =delta^E R_*((1+delta)delta^-6 z^2,delta^3/z),
    O_inf+kappa*epsilon^I
        =-epsilon^I R_*(epsilon^3 z^2,epsilon^-2/z).     (9)

For clarity, J_(u,t)(x,y)=-1, while J_(epsilon,z)(x,y)=+1. These determine both source signs, including the minus sign between the two expressions in (9).

Before leading cancellation a Jacobian monomial x^i y^j satisfies 2i-j<=6s-1 and 2j-3i<=6s+1. At the first face the initials are powers of the same polynomial; at the second they are also powers of the same polynomial. Their leading brackets vanish identically. Since both weights are integral, the entire residual R_* therefore has support in

    i,j>=0, 2i-j<=6s-2, 2j-3i<=6s.                    (10)

The constant source also lies in this region. Set ell=2i-j. Then -3s<=ell<=6s-2 and max(0,ceil(ell/2))<=i<=6s+2ell. The finite substitution in (9) sends a monomial to

    delta^(E-3ell)(1+delta)^i z^ell,

whose largest delta exponent is at most E-3ell+i<=12s-2. No negative delta power survives in the total expression, because (6) is polynomial in delta by Theorem 1. At infinity the exponent is I+2ell-i<=15s-2 and is nonnegative by (10). This proves the stated finite bounds. Both coordinate substitutions are injective on the original rational function field. Consequently vanishing of every displayed coefficient is equivalent to R_*=0, proving both directions. QED.

This bound is for the entire defect, not just the first sourced order. In particular a formal construction through order E is not a polynomial solution unless ALL subsequent rows through the proved bound vanish after transfer to the same finite coefficient vector.

## Exact systems for the controller

For each h=m,n take every variable a_{h,ell,r} in (1), fix its last value by (4), fix its first value by (5) when ell>=h, and identify the single overlapping monic value at ell=6h. Retain all remaining variables including zero. Keep c as a variable. Append either all rows (7) or all rows (8), and, for a redundant cross-chart replay, append both using (2). Enforce c*kappa!=0 by one new variable w and

    w*c*kappa-1=0.                                     (11)

This is an exact finite polynomial system, with the entire G-block and both marked faces. No rational Groebner basis was run. Extra local lift equations must be appended only after their equivalence or necessity has been checked.

For fixed H and c, the unfixed linear coefficient count for size h is

    N_h=(69h^2-13h)/2.                                 (12)

Indeed before (4)-(5), summing D+1 gives (69h^2+15h+2)/2: the raw support count is 72h^2+15h+1, and the finite vanishing conditions remove 3*(5h)*(5h+1)/2 coefficients. The infinity face fixes 9h+1 parameters; the finite initial form fixes 5h additional parameters. The only overlap is the same monic top value. This proves (12) for every h, including every coefficient-zero specialization.

| (m,n) | f/g delta caps | B/C epsilon caps | finite source E | infinity source I | full defect caps (delta,epsilon) | free coefficients, fixed H,c |
|---|---|---|---:|---:|---|---:|
| (2,7) | (24,84) | (30,105) | 25 | 55 | (106,133) | 1770 |
| (3,7) | (36,84) | (45,105) | 28 | 61 | (118,148) | 1936 |

Add c, kappa and w to these coefficient counts; add the parameters specifying H if H is not fixed. No degree-8 experiment or modular result is used in these bounds.

On n=4m-1, E=15m-5, I=30m-5, and the defect caps are 60m-14, 75m-17. On 2n=5m-1 they are E=(21m-7)/2, I=21m-2, and caps 42m-8, (105m-19)/2. These are substitutions in a proved all-m,n bound, not finite-case extrapolation.

## Validation and scope

The shared checker check_r6_h10_two_endpoints_gpt_6_astra_pro.py now runs 88 exact checks in 0.363 s. Besides the transfer tests it directly verifies both source signs using a genuine polynomial automorphism with J=1, tests the negative-mode contribution to the constant spectral row, checks the full support bounds from integer points and the coefficient counts, and keeps both requested calibrations. The all-degree proofs are the derivations above.

CONTROLLER-COPY PROGRESS NOTE: R6-4 / AUTHOR PROOF. The entire two-endpoint sourced defect has proved bounds 12(m+n)-2 and 15(m+n)-2, with all Laurent rows -3(m+n),...,6(m+n)-2 and c*kappa saturation retained. Exact systems and calibration counts supplied. No inconsistency proof or empty-sector computation has been obtained.
