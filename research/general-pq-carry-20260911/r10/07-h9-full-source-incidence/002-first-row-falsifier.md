# The first extra source row CAN be cancelled by legal completions

2026-09-15. Evidence: AUTHOR PROOF of the explicit identities below; independent review pending. The finite full-support enumeration is an EXACT COMPUTATION, not a universal H9 proof.
Decision: PIVOT TO FALLBACK A with the full nonlinear propagation retained. Predictions P2 (drop 2 has no freedom) and P3 (drop 5 is immediately obstructed) of 001 were REFUTED. The target is unchanged.

## 1. Same source and exact coefficient field

Use 001's full source rectangles and explicit source-face, strict-successor, highest-y and contact marks. Put

    v=xy^4-1, 54 beta^2-36 beta+5=0,
    c=4/3, d=2/9+4 beta/3, e=4 beta/9-4/81,
    h=z^9+z^5+beta*z, k=z^12+c*z^8+d*z^4+e,
    C=4 beta e, kappa=-beta e.

The coefficient ring K=Q[beta]/(54 beta^2-36 beta+5) is a quadratic field. Arithmetic used beta^2=(2/3)beta-5/54 exactly. Both complex embeddings are retained; no numerical root was selected. Inverting a+b beta is justified by its nonzero rational norm a^2+(2/3)ab+(5/54)b^2, not by an unproved generic coefficient assumption.

R9-02's SAME descended control is

    P0=x^3 v^9+x^2 y v^5+beta*x*y^2*v,
    Q0=x^4 v^12+c*x^3*y*v^8+d*x^2*y^2*v^4+e*x*y^3.

Its whole native source is J(P0,Q0)=kappa*(1+v). It is not Keller.

## 2. Complete available source columns at drops 1 through 5

The normal source basis is B_(a,b,j)=x^a y^b v^j, a,b,j>=0, a=0 or b<4. The derivation is elementary: repeatedly replace xy^4 by 1+v. Its expansion has unique highest diagonal monomial x^(a+j)y^(b+4j), so the inverse is triangular with diagonal one. The entire source rectangles are spanned, not a chosen contact jet.

In x=t^16+z*t^11,y=t^-4,

    B_(a,b,j)=z^j*t^(16a-4b-5j)*(1+z*t^-5)^a.

Distinct triples have distinct leading pairs (radial degree, angular degree). The source restrictions in 001 were checked on EVERY native monomial in every basis column, before fixing the entire source faces and contact tops. The resulting filtered source modules have 73 and 131 retained basis columns, including fixed top columns. Those counts alone prove no emptiness.

The NEW free columns at the indicated relative drops are exactly the following. Notation lists (a,b,j), in the stated order within each component.

    r=1: F (1,1,2),(2,0,6);
         G (1,2,1),(2,1,5),(3,0,9).
    r=2: F (1,0,3),(3,3,7);
         G (1,1,2),(2,0,6),(4,3,10).
    r=3: F (0,0,0),(2,3,4);
         G (1,0,3),(3,3,7).
    r=4: F (1,3,1),(2,2,5);
         G (0,0,0),(2,3,4),(3,2,8).
    r=5: F (1,2,2),(2,1,6);
         G (1,3,1),(2,2,5),(3,1,9).

This is only the beginning of the FULL source basis; every later column remains available in the continuing calculation. The leading Jacobian correction is

    L_r(f,g)=4*k*f'-(3-r)*k'*f+(4-r)*h'*g-3*h*g'.

The finite matrices have ranks 4,4,3,4,4 respectively. Rank is computed over the exact quadratic field and concerns these fixed contact matrices only.

At r=1 the kernel is G+=a*F, as predicted. At r=3 and r=4 the kernels are the separate target constants. But at r=2 there is a genuine additional kernel vector, in the column order above:

    (5/12-3 beta/8, 3/4, 1/6+beta/6, 37/36-beta/2, 1).

Thus a deformation with

    f_2=(5/12-3 beta/8)z^3+(3/4)z^7,
    g_2=(1/6+beta/6)z^2+(37/36-beta/2)z^6+z^10

has L_2(f_2,g_2)=0. Each entry lifts to the actual source monomial in the table. This mode is NOT proved to integrate to a full Keller completion; its quadratic products must be retained. It cannot be removed by pretending the only free modes are target shears/constants.

## 3. Explicit repair of the first offending row, with variable defect

Set A=5/3-5 beta. Define the genuine source-polynomial corrections

    dP=A*x*y^2*v^2,
    dQ=(4A/9)*x*y^3*v+(4A/3)*x^2*y^2*v^5.       (1)

All their monomials lie in 001's original rectangles, obey the strict successor inequalities, lie strictly below the fixed starting face, and leave the entire highest-y faces unchanged. Their contact radial deficits are 5; they do not change h,k.

Their leading rows are

    f_5=A*z^2,
    g_5=(4A/9)*z+(4A/3)*z^5.

Direct polynomial expansion modulo 54 beta^2-36 beta+5 gives

    L_5(f_5,g_5)=-C*z.                              (2)

The residual of P0,Q0 at t^1, relative drop 5 from the source t^6, is +C*z. Hence (P0+dP,Q0+dQ) cancels it EXACTLY. Products of the two new corrections have relative drop at least 10 and cannot affect (2). Their own later binomial descendants are likewise retained, not set to zero.

There are no new corrections at drops 1..4 in this particular example. Thus all source rows from the contact through drop 5 now match the constant-source equation. The defect is allowed to change: this does not contradict R10-01's fixed-COMPLETE-defect repair obstruction.

The shifted actual chart x=1+t^16+z*t^11,y=t^-4 has the same calculation through drop 5: selecting a constant in any x-factor loses radial degree 16. Its other extra source rows, including the original negative row, have not been asserted to vanish.

The repaired pair is STILL NOT KELLER. Both components in (1) and both P0,Q0 are divisible by x. Therefore P_y and Q_y vanish at x=0 and J(P,Q)|_(x=0)=0, incompatible with kappa!=0. This is a rigorous diagnostic of this explicit control, not an assertion that arbitrary later source completions remain divisible by x: the complete source basis includes pure y-polynomials and they must be kept.

## 4. What failed and what follows

The first additional source row detects R9-02's original non-Keller lift but is NOT a universal obstruction even on this same full support-marked contact sector. All its permitted columns and both quadratic roots have been kept, and (1)-(2) are actual polynomial-source corrections, not formal fractional modes or projected-image closure points.

The next task is the exact NONLINEAR recurrence. The drop-2 free mode, all later source columns, both directions of source rows, and the tails forced by (1+z*t^-5)^a must remain. A terminal result requires either an eventual contradiction with an explicit well-founded finite-support argument, or a full incidence certificate. Neither is established by this note.

## Next experiment frozen before execution

Construct the exact recurrence through relative drop 12 (or stop at an explicitly certified contradiction), allowing every source coefficient in the table and every later column from the same COMPLETE source basis. Use only constant-field unit pivots, retain every kernel parameter and every nonlinear compatibility equation. The legal target shear and target constants may be fixed only after proving they preserve all specified marks. No emptiness is predicted. Every source equation outside the tested prefix remains an obligation until the full finite support bound is reached.
