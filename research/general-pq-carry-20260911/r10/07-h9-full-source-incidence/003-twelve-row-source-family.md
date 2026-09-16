# A three-parameter descended source family passes the first twelve rows

2026-09-15. Evidence: EXACT FINITE IDENTITIES over Q[beta]/(54 beta^2-36 beta+5), independent review pending. No H9 exclusion is claimed.
Decision: FOLLOW THROUGH with the complete finite source recurrence. The first-row mechanism failed, but the full source system has not been replaced by its prefix.

## Exact input and output

The source supports, complete starting faces, strict-successor and highest-y marks, and fixed contact are exactly 001-002. All 73+131 retained normal-basis columns remain available; only their order of entry is used. After the legal target gauges Q -> Q+aP and separate target constants, the complete source equations through relative drop 12 have a polynomial solution family with three independent parameters:

    A2 = coefficient of x^4*y^3*v^10 in Q (drop 2),
    A5 = coefficient of x^3*y*v^9 in Q (drop 5),
    A6 = coefficient of x^3*v^10 in Q (drop 6),
    v=xy^4-1.

The last source column description is verified by the normal-basis enumeration in the checker; parameters are named a2_4,a5_4,a6_4 there. Every coefficient is a polynomial over the exact quadratic field in these three parameters. No parameter was inverted or specialized. The two complex embeddings of beta remain.

At drops 1..12, the numbers of available new columns are

    5,5,4,5,5,5,4,5,5,5,4,5.

After the three target gauges, new kernel parameters occur only at drops 2,5,6. There are ZERO nontrivial compatibility equations through drop 12. This was not predicted as a universal property and is not extrapolated.

## How the family is specified without losing completions

Write F=sum f_i(z)t^(3-i), G=sum g_j(z)t^(4-j), with f_0=h,g_0=k. Each original basis coefficient of x^a y^b v^j enters at r=3-(16a-4b-5j) or r=4-(16a-4b-5j) and ALSO contributes every forced later binomial row

    binom(a,ell)*z^(j+ell) at relative drop r+5ell,
    0<=ell<=a.

All those descendants are inserted immediately when their source coefficient is assigned. At drop r the WHOLE residual is

    sum_(i+j=r) ((4-j)*f_i'*g_j-(3-i)*f_i*g_j').

The new columns enter linearly through L_r of 002. Gaussian elimination uses only nonzero elements of the FIXED quadratic field; its zero rows are retained as compatibility polynomials. Every kernel parameter is retained except the three proved legal target gauges. Thus the construction gives actual polynomials P,Q in the original source ring with the stated marks, not unrelated compatible jets or a projected image closure.

The target gauges preserve the complete starting faces because P has strictly lower starting weight than Q, preserve the contact top because its radial degree is 3 rather than 4, and preserve the larger Q rectangle, strict strip and highest-y face. Separate constants preserve all positive faces and the Jacobian. They can therefore be normalized before the recurrence, without excluding any member of this specified source sector.

## Independent native-source verification

A second calculation did NOT use the L_r row matrices. It differentiated source basis monomials directly, using the exact identity

    {x^a y^b v^j, x^c y^e v^k}
    =(ae-bc)x^(a+c-1)y^(b+e-1)v^(j+k)
     +[k(4a-b)-j(4c-e)]x^(a+c)y^(b+e+3)v^(j+k-1),

then reduced xy^4=1+v by finite binomial expansion. In that exact native basis the constructed prefix polynomials use 21 nonzero P columns and 31 nonzero Q columns, with coefficients in K[A2,A5,A6].

After subtracting kappa, EVERY source basis coefficient with radial weight at least -12 vanishes identically in this THREE-PARAMETER polynomial ring. The remaining full source residual has 71 nonzero normal-basis rows; its highest radial weight is -13. Thus it begins at chart degree 6-13=-7. It is not a full Keller solution, and the 71 residual polynomials remain obligations.

The identity verification is a finite exact certificate for this constructed prefix family only. It neither counts all complete solutions nor proves the full ideal empty. The elimination construction retains all possible earlier source coefficients, so it is also a parametrization of the prefix at the specified fixed-contact scope, subject to the stated target gauges.

## Correction of the shift explanation in 002

The conclusion that x=1+t^16+z*t^11 has the same first-five-row test is correct, but the explanation must include the cancellation inside v. In fact

    x=t^16(1+z*t^-5+t^-16),
    v=z*t^-5+t^-16.

A constant selected in a v factor gives relative drop 11, NOT 16. A constant selected in an x factor gives relative drop 16. Both exceed 5, proving the asserted first-five-row statement. Do not extrapolate equality of the COMPONENT jets through drop 12.

Nevertheless the native source-residual prefix just verified remains valid after this shift: every normal source basis element has the same leading weight and leading coefficient z^j, and all additional terms have smaller radial degree. A native residual whose every nonzero basis term has weight <=-13 still has chart source residual of degree <=-7 after the shifted substitution. This is a statement about the FULL native residual, not equality of individual shifted component rows.

## Next full-support experiment: prediction frozen before execution

Continue the SAME recurrence, with all kernel parameters and nonlinear compatibility polynomials, to the complete finite support bound. The enumeration gives lowest possible component weights -44 and -60, hence maximal relative component drops 47 and 64. All Jacobian rows must be imposed through drop 47+64=111; beyond 111 they vanish by exact finite support. Rows past drop 64 have no new source columns and remain full nonlinear tail equations.

No outcome of this complete calculation is predicted. If a unit ideal is found, obtain and independently verify a certificate for precisely this fixed-contact source sector. If surviving solutions or obstructions to an auxiliary elimination appear, preserve them and continue toward the universal target. In particular zero equations through drop 12 do not authorize dropping ANY of the later 99 rows or replacing their incidence by a projected closure.
