# Fixed R9 contact: an all-strata full-source unit certificate

2026-09-15. Evidence: AUTHOR PROOF with an exact finite polynomial certificate; independent review pending. This is a FIXED-CONTACT source-fibre theorem, NOT universal H9.
Decision: FOLLOW THROUGH on full-source propagation; the failed first-row prediction is replaced by the complete-prefix certificate below. Universal positive-contact exclusion remains the terminal mission.
Latest main refresh: 2eee20e8262c66033c8242ba76061f175d71436d. Relevant sibling tips refreshed: R10-01 b3cb17332b2afc149b41d2ab7ad94670fbe1da2f, R10-02 9ce5a2019deef4ce553d3ffaffc6530605a357f4, R10-03 e7fce1c6f4705cfe87b23a0ee20028362b301204, R10-04 38b9a82858af17c67f62757735f9e53ff6481c02; radial reviewer R10-08 52e9ea9875c6a9648180d2c5403f646516bbd07c. These newer contents are not silently imported as accepted proofs.

## 1. Exact theorem and scope

Let beta satisfy 54 beta^2-36 beta+5=0, with EITHER complex root. Put

    v=xy^4-1,
    h=z^9+z^5+beta*z,
    k=z^12+(4/3)z^8+(2/9+4 beta/3)z^4+(4 beta/9-4/81),
    C=4 beta*(4 beta/9-4/81), kappa=-C/4.

There are no P,Q in C[x,y] satisfying simultaneously:

1. supp P subset [0,12]x[0,36], supp Q subset [0,16]x[0,48];
2. the (4,-1) supporting bounds 4i-j<=12,16, with the ENTIRE prescribed faces [x(xy^4-1)^3]^3 and [x(xy^4-1)^3]^4;
3. highest-y rows exactly x^12 y^36 and x^16 y^48;
4. the strict-successor bounds j-2i<=12,16, with equality only at the respective upper vertex;
5. in x=t^16+z*t^11,y=t^-4, complete maximum radial rows F_top=h*t^3 and G_top=k*t^4, with no higher radial row;
6. the FULL equation J_xy(P,Q)=kappa.

In particular the completed source incidence for this precise sector is empty. The complete global defect is FREE, not fixed to the R9-02 control. All lower source coefficients are allowed subject only to the listed marks. Adding more actual GGV/H6/U1 marks cannot restore a solution. The theorem does not assert that this particular contact represents all actual H9 corners.

The same leading-contact condition is obtained in the translated chart x=1+t^16+z*t^11,y=t^-4: each normal source basis column below has the SAME unique leading radial/angular pair in both charts. This statement concerns the full source filtration, not equality of every individual component jet.

## 2. Why the source parametrization is complete

The basis B_(a,b,j)=x^a y^b v^j, a,b,j>=0, a=0 or b<4, is unit triangular over the native monomial basis: its highest diagonal term is x^(a+j)y^(b+4j). The inverse is j=min(i,floor(Y/4)), a=i-j,b=Y-4j.

Lower terms in a normal column decrease the native exponent pair by multiples of (1,4). The rectangle is downward closed along this direction; 4i-j is constant; j-2i decreases by 2; the pure highest-y constraint cannot be violated below that row. Hence the native support/zero conditions in 1-4 define exactly the span of the normal columns whose EVERY native term is allowed. No cancellation among omitted columns is needed or discarded. The specified (4,-1) face fixes the normal coefficient (r,0,3r) to 1 and all other coefficients on that source face to zero, for r=3,4.

The exact chart expansion is

    B_(a,b,j)=z^j*t^w*(1+z*t^-5)^a,
    w=16a-4b-5j.

At fixed j the integer 4a-b determines (a,b) uniquely under the normal-basis condition. Thus distinct columns have distinct leading pairs (w,j). The radial upper bound and complete top h,k can therefore be imposed coefficientwise, without a generic associated-graded assertion. This yields exactly the 73 and 131 source columns recorded in the checker, including their fixed top columns.

Every source coefficient introduced at relative drop r contributes ALL descendants binom(a,l)z^(j+l) at drop r+5l. Source coefficients are never replaced by independent jet coefficients. All later source columns remain available, and every all-row Jacobian equation remains an obligation.

## 3. Exact triangular propagation and the five necessary polynomials

Write F=sum f_i*t^(3-i), G=sum g_j*t^(4-j), f_0=h,g_0=k. The COMPLETE source equation at drop r>0 is

    sum_(i+j=r) ((4-j)f_i'*g_j-(3-i)f_i*g_j')=0.       (1)

These include negative radial source rows. At r=0 it reads C, fixing kappa=-C/4. At each successive r the newly available original source columns enter linearly through

    L_r(f,g)=4k f'-(3-r)k'f+(4-r)h'g-3hg'.             (2)

All 28 possible angular coefficient rows are retained, including zero rows with nonzero forcing. Elimination divides ONLY by nonzero constants in K=Q[beta]/(54 beta^2-36 beta+5). Every kernel parameter and every nonlinear zero-row compatibility equation is retained.

The target shear Q->Q+aP and the two target constants preserve every mark 1-5 and the source. Their corresponding free coefficients at drops 1,3,4 can be normalized to zero. This is a proved equivalence of the stated sector, not an arbitrary coefficient localization.

Up through drop 30 there are exactly three remaining free parameters:

    a=a2_4: Q coefficient of x^4*y^3*v^10, introduced at drop 2;
    b=a5_4: Q coefficient of x^3*y*v^9, introduced at drop 5;
    c=a6_4: Q coefficient of x^3*v^10, introduced at drop 6.

Let E_r in K[a,b,c] be the first nonzero zero-row compatibility polynomial produced at drop r by the explicit increasing-column Gaussian elimination in check_source_prefix.py. The five polynomials

    E14, E18, E22, E25, E30                             (3)

are necessary for every solution of 1-6, including every later completion. Their definitions are deterministic finite rational arithmetic, not unspecified ideal generators. The companion certificate reconstructs them from (1)-(2), with the complete source columns, rather than loading a Groebner output. Extra compatibility equations at other rows are NOT used in the certificate; omitting them only enlarges the set being excluded.

The first polynomial is

    E14=-(9/566)*(62 beta-25)*a^2*(3b-4).              (4)

The following argument proves 1 in the ideal generated by (3), including both zero/nonzero a strata and nilpotent thickenings. It does not rely on a field-point rank test.

## 4. The zero-a fibre gives 1=U+aH, without localization at a

Set b0=4/3. Direct exact coefficient arithmetic verifies

    E18(0,b,c)=lambda*c^3, lambda in K^*,
    E25(0,b,c)=f(b), deg f=5,
    E30(0,b,c)=g(b)+eta*c^5, deg g=6, eta in K.

Exact univariate extended Euclid yields u0,v0 in K[b] such that

    u0*f+v0*g=1.                                      (5)

The checker verifies this by multiplication, not by trusting the reported gcd. Define

    B18=-(eta/lambda)*v0*c^2, B25=u0, B30=v0,
    U=B18*E18+B25*E25+B30*E30.

Then U(0,b,c)=1 identically. Monic polynomial division gives a polynomial H with

    1=U+aH.                                          (6)

The exact multiplication identity (6) is verified over K[a,b,c]. The division is an exact quotient by the variable a, not localization of the coefficient ring or removal of a=0.

## 5. Division-free resultants give a^36 in the SAME ideal

At b=b0, use auxiliary symbols X,T. The three exact polynomials admit the identities

    E18(a,b0,c)=a^4*p18(a^5,c/a^3),
    E22(a,b0,c)=a*p22(a^5,c/a^3),
    E25(a,b0,c)=p25(a^5,c/a^3).

These are Laurent bookkeeping identities; all ensuing certificate cofactors are polynomials after the explicit denominator clearing below. They are not an assertion that a is generically nonzero on the whole incidence.

Write

    p18=A(T)X+B(T),
    pj=Cj(T)X^2+Dj(T)X+Ej(T), j=22,25.

The exact degrees are deg_X p18=1 and deg_X p22=deg_X p25=2. Define

    Rj=A^2*Ej-A*B*Dj+B^2*Cj.

Then direct multiplication gives the DIVISION-FREE identities

    Rj=A^2*pj-(A*Cj*X+A*Dj-B*Cj)*p18.                (7)

No leading coefficient A(T), root discriminant, or parameter is inverted. R22 and R25 both have degree 6. Extended Euclid in K[T], followed by independent exact multiplication, supplies u,v with

    u*R22+v*R25=1.                                   (8)

Equations (7)-(8) give explicit polynomial cofactors L18,L22,L25 in K[X,T] with sum Lr*pr=1. Let rho18=4,rho22=1,rho25=0 and choose

    M=max(0, rho_r+3j-5i over monomials X^i T^j in Lr)=34.

Then each

    Dr(a,c)=a^(M-rho_r)*Lr(a^5,c/a^3)

is a POLYNOMIAL: every a exponent M-rho_r+5i-3j is nonnegative, verified term by term. Therefore a^34-sum Dr*E_r is divisible by b-b0, with a polynomial quotient D; zero remainder and multiplication are checked exactly.

Put u14=-(27/566)*(62 beta-25), so E14=u14*a^2*(b-b0). It is a nonzero element of the fixed quadratic field. We obtain the GLOBAL polynomial membership identity

    a^36=(D/u14)*E14 + sum_(r=18,22,25) a^2*Dr*E_r. (9)

The companion checker verifies (9) by full exact expansion in K[a,b,c]. The respective cofactor monomial counts are 116,23,12,12; no huge opaque computed ideal is needed.

## 6. Explicit all-strata unit certificate

Let Q_r denote the four cofactors in (9), with Q30=0. Let B_r denote the three cofactors defining U, with the others zero. Combining (6) and (9) gives the straight-line polynomial identity

    1 = sum_r [ B_r*sum_(j=0)^35 (1-U)^j + H^36*Q_r ]*E_r. (10)

Indeed the right side is U*sum_(j=0)^35(1-U)^j+H^36*a^36
=1-(1-U)^36+(aH)^36=1 by (6). Thus (10) is a finite polynomial certificate, not a radical-only case split. It remains valid after either embedding of K into C and over arbitrary K-algebras, including nonreduced ones.

Each E_r is a necessary exact source-row compatibility after unit-pivot substitution. Hence their unit certificate contradicts the existence of ANY complete original source pair in 1-6. A contradictory prefix is sufficient for exclusion; a merely surviving prefix would not be sufficient for existence. The remaining rows through the complete finite bound 111 cannot repair an inconsistent earlier row because later source columns have strictly larger relative drop. This proves the stated fixed-contact theorem at author-proof/certificate scope.

## 7. Controls, novelty boundary and next action

This does not repeat R10-01's fixed-defect exclusion. The defect varies freely throughout, and the genuine drop-2 mode and first-row repair of 002 are retained. The three-parameter twelve-row family of 003 is accepted by the earlier rows and excluded only by later compatibility. The source graph remains complete, so the R10-02 projected-image zero-stratum trap does not occur. Equation (10) explicitly retains a=0 and b=b0; no generic-rank implication is used. All negative source rows through the used drops are included.

The exact certificate arithmetic was executed locally on the frozen finite system and its polynomial identities passed. Independent review, an independent native-bracket audit of the five reduced compatibility generators, and replay of the cleaned committed checkers remain quality gates; no repository-wide gate or reviewer acceptance is claimed here.

FIRST GAP for the universal mission: extend the source-column propagation and its forced incompatible compatibility ideal to ARBITRARY actual positive-contact data and composite adapters, or prove an equally strong replacement. The finite values (3,4,E=3,D=1), this single-centre chart and these rectangles are not substituted for that quantifier. A radial boundary theorem, even if accepted, does not turn this fixed-contact certificate into UniversalCollapse.

NEXT ACTION: persist/replay the certificate generator and independently verify its input row functionals against the full native bracket; then attack a parameter-uniform source-row obstruction rather than enumerating more isolated corners.
