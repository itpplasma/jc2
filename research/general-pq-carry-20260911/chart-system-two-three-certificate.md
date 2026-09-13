# The d=4 chart system at (m,n)=(2,3) has no solution: an exact certificate

13 September 2026. **PROVED HERE at the fixed-system scope: exact
computer-algebra certificate (Astra one-shot, lane L-E; reproducer
`solve_chart_system.py --all`, 18.7 s, checks the 180 matrix equations
against direct differentiation, the F parametrization in both directions,
25 certificate and descent identities including an explicit Nullstellensatz
identity, the hostile family for N=0..6 and 29 higher-pair checks);
independent Astra-max adversarial audit PASS (lane R-E, recorded in
`chris-wave-independent-reviews-20260913.md`; A is the polynomial part of
the square-root Laurent expansion at w=infinity with leading term -rw^3).** Scope: the finite literal-chart
system of `chart-polygon-consequences.md` at (m,n)=(2,3), i.e. degrees
(32,48), with c=lambda_0=1 (invertible diagonal source and target scalings
preserving descent). Consequence at that scope: no polynomial Keller pair
satisfies the d=4 literal-chart hypotheses with (p,q)=(8,12). This case is
also covered by Moh's degree bound; the value of the certificate is the
MECHANISM, which uses neither the cusp factorization nor row 0:

1. **Root and remainder.** The forced top slices make the w-adic square
   root exact: F=A^2+B with A=-r w^3+(3r^2+a r-1)w^2+(-3r^3+b r^2+d r+a)w
   +r^4+e r^3+f r^2+g r+h (seven free parameters, divisions only by 2 and
   by r where descent supplies divisibility) and B=U(r)+(W(0)+r V(r))w
   +r W(r)w^2 (descent forces this shape; deg U<=7, deg V<=5, deg W<=4;
   26 free F coefficients in total).
2. **Top-down rows.** Rows w^5..w^14 force G=A^3+(3/2)AB+(3/8)C+beta A
   +alpha F+gamma with C=[B^2/A]_+ (polynomial part in w) = -r W^2 w
   -2WK-A2 W^2, K=W(0)+rV, A2=3r^2+ar-1; exhaustiveness: a difference of
   two solutions has a highest row j with (2jr-6r^2 d/dr)Delta G_j=0, so
   3|j and Delta G_j is a multiple of r^(j/3), removed by F, A, 1 at
   j=6,3,0 (row 14 fixes G_9=-r^3). G descent is then automatic. The
   high-row pair variety is A^29.
3. **Residual identity.** With Sigma=B^2-AC=R2 w^2+R1 w+R0,
   J(F,G)=(3/8)(J(B,C)-2J(A,Sigma)) (beta absorbed into B by a target
   translation). Row 4: -(3/4)(3rR2'-2R2)=0 forces R2=0 (the operator
   3r d/dr-2 has no polynomial kernel); row 3 forces R1=0; row 2 forces
   6R0-rW^3 constant; row 1: (3rD'+D)/8=-kappa with D=W^2(3K+2A2 W) forces
   D=-8kappa, hence W=z a nonzero constant, kappa=-z^3/8,
   K=z(1-2rL), L=r+a/3; then R2=0 gives U=-(z/2)(A1+rL^2), R1=0 gives
   A0=L^2-2rL^3-A1 L, and R0=(z^2/4)(A1+3rL^2-2L)^2, so row 2 reads
   3TT'=z for the quadratic T=(b+2a)r^2+(d+a^2/3-2)r+a/3: impossible.
   Small residual Groebner basis [1] with the explicit identity
   1=eta^3(9t0^3 t1 E1-6t0^4 E2-E0(9t0^2t1^2+3t0t1z+z^2))-E4((eta z)^2+eta z+1).
4. **Order of contradiction.** Rows 14..2 leave a nonempty system (F=A^2,
   G=A^3 satisfy every zero row); row 1, the nonzero scalar, is the first
   contradictory row. Row 0, the cusp factorization and G descent are not
   used.
5. **Higher pairs (2,5), (2,7).** The top-down subsystems are completely
   parametrized (pair varieties A^31, A^33): G=P5+lambda3 P3+lambda1 A+
   (polynomial in F), P5=A^5+(5/2)A^3B+(15/8)AB^2+(5/16)Q3, Q3=[B^3/A]_+,
   and G=P7+..., P7=A^7+(7/2)A^5B+(35/8)A^3B^2+(35/16)AB^3+(35/128)Q4
   -(7/256)Q5 with Q4=[B^4/A]_+, Q5=[B^5/A^3]_+; the residual rows are
   D5+lambda3 D3-lambda1 J(A,B)+kappa w=0 and D7+lambda5 D5+lambda3 D3
   -lambda1 J(A,B)+kappa w=0 with D3=(3/8)(J(B,C)-2J(A,Sigma)),
   D5=(5/16)(J(B,Q3)-2J(A,S3)), D7=(35/128)(J(B,Q4)-2J(A,S4))-(7/256)J(F,Q5),
   all of w-degree at most four. Their consistency is OPEN (lane L-F).
6. **Hostile family.** Max's finite-row family descends but fails the
   prescribed leading form (its [r^7 w]F is 0, not -6) and at p=8 has q=9;
   for N=2 its determinant is -kappa(w+5r^3w^4+4r^6w^7).

This is a certificate for the finite literal-chart system at (2,3) only;
it is not an unrestricted theorem, not an audit of the corner theorem and
not a (2,5) or (2,7) exclusion. JC2 remains OPEN.

Frozen lane files: candidate SHA256 `a4b6a08b621a2956c35a57784976277734529217a16668dcf12bdffe78fe1c62`, reproducer SHA256 `5a9c883696acb179991e2ca4384b47823770f9fbff85e72e84c76f9ca22861fc`
(copied verbatim as `solve_chart_system_two_three.py`; run it with
`--all` from any directory).

The lane text follows unchanged.

---

# Bounded literal-chart computation (gpt-LE)

Started 2026-09-13 19:50 UTC; maximum duration 55 minutes. All repository access is read-only. No state-changing git commands, other agents, or models are used. This document is updated incrementally.

## Frozen working packet

MODE: DISCOVER / exact fixed-case elimination.

TERMINAL CLAIM: For fixed (m,n)=(2,3), show that the complete literal cubic-chart polynomial system over C with c, lambda_0, kappa nonzero has no solution. This is a bounded dependency, not unrestricted JC2.

ESTABLISHED: The requested finite chart system, diagonal descent criterion (D), and chart determinant identity are the hypotheses. The corner theorem is an input at its recorded conditional/author-proof scope. No depression of r is used.

FIRST GAP: Eliminate the coefficient system while retaining every free coefficient and zero stratum; identify the exact equations needed for an inconsistency certificate.

FALSIFIER: An exact solution of the full encoded system with kappa nonzero would refute this fixed-system nonexistence prediction (and would require independent checking of descent into the original plane). A solution of a truncated system only falsifies a proposed premature cutoff.

FORBIDDEN INFERENCES: Finite samples are not universal proof; fixed-pair exclusion is not unrestricted progress; do not divide by unproved coefficient parameters; do not remove zero strata; do not replace diagonal descent with local boundary conditions; do not suppress integration constants; do not assume depressed bounds in the literal chart.

CHECK: Construct the exact coefficient equations; perform symbolic top-down elimination; independently differentiate resulting pairs; evaluate every descent slice; keep precise unresolved variables and residual equations if elimination is infeasible.

## Predictions before computation

P1. The full (2,3) system has NO solution with kappa nonzero, as expected from known low-degree exclusion and automorphism degree constraints. This is a prediction, not an inconsistency certificate or a checked invocation of those external results.

P2. Highest determinant rows determine G successively in terms of F, with a kernel parameter whenever its w-row index is divisible by three. Descent may force additional relations before bottom cusp rows; the first decisive row is unknown.

P3. The finite-row hostile family in max-cusp-additions.md satisfies descent but cannot meet the prescribed leading forms for m=2 and n=3; its determinant first fails at w^(N+2). Its own q=p+1 must not be conflated with q=12 when p=8.

No computation outcome yet.

## Normalization and complete coefficient system

Both c and lambda_0 can be normalized to 1 over C without translating r. Choose nonzero a,b with ab=c and lambda_0*b/a=1 (thus a^2=c*lambda_0). Set r=a R, w=b W, Fnew=a^(-p)F(aR,bW), Gnew=a^(-q)G(aR,bW). Then cnew=1, lambdanew=1, and kappanew=kappa*a^(1-p-q)*b^2 is nonzero. In original coordinates this is x=a*b^3*X, y=Y/b, so it is an invertible diagonal source scaling, followed by invertible target scalings. Descent factors transform from rw+c to ab(RW+1). No coefficient-zero stratum is lost.

Set a_(j,i)=[r^i]F_j, b_(j,i)=[r^i]G_j. At (m,n)=(2,3), the exact index sets are 0<=j<=6, 0<=i<=8-j for a, and 0<=j<=9, 0<=i<=12-j for b. The top homogeneous equations are a_(j,8-j)=(-1)^j binom(6,j), b_(j,12-j)=(-1)^j binom(9,j). Thus there are 42+85 raw coefficients, of which 7+10 are fixed initially.

For F, h=1,...,6, and for G, h=1,...,9, impose every equation

    D_(H,h,l) = sum_i binom(i,l)(-1)^(i-l) [r^i]H_(i+h) = 0,
    0<=l<ceil(h/2).

Terms outside the index sets are zero. These are EXACT linear descent conditions, including identically zero/redundant equations. The forced extreme slices are

    F6=r^2; [r]F5=2; F4(0)=1;
    G9=-r^3; [r^2]G8=-3; [r]G7=-3; G6(0)=-1.

They follow from descent and the top homogeneous equations, not an extra normalization.

For every s=0,...,14 impose the polynomial identity

    J_s(r) = sum_(i+j=s+1) (j F_i'(r) G_j(r) - i F_i(r) G_j'(r))
           = -kappa if s=1, and 0 otherwise.

Here i=0,...,6, j=0,...,9; polynomial coefficients r^d, 0<=d<=18-s, are all included. An entirely explicit scalar encoding is

    E_(s,d) = sum_(i+j=s+1; u+v=d+1) (j*u-i*v) a_(i,u)b_(j,v)
              + kappa*[s=1,d=0] = 0.

These 180 slots encode all 15 determinant rows; tautological slots may later be omitted only by direct algebra. To encode kappa!=0 as a polynomial ideal one may add eta*kappa-1=0. No other saturation is authorized.

For fixed F, write G=Gfixed+sum_l g_l B_l in a basis satisfying its linear descent/top constraints. The full affine matrix is M_(s,d;l)=[r^d w^s]J(F,B_l), with b_(s,d)=-kappa*[s=1,d=0]-[r^d w^s]J(F,Gfixed). Entries of M are linear in the retained F coefficients. Existence is rank(M)=rank([M|b]); generic-rank calculations alone do not settle special strata.

Read-only initial HEAD: e30a368e29617f057ea3329891cffb5f581e3088. SymPy 1.14.0 and gp/cypari2 are available; all main work uses SymPy and exact rational arithmetic. No Sage task or external model is invoked.

## First exact outcome (19:55 UTC)

Solving linear descent leaves exactly 26 free F coefficients (rank 9) and 57 free G coefficients (rank 18). The raw top-down recursion was run over Q with all 26 F parameters retained. Surprisingly, it produces polynomial G_8,...,G_0 with NO residual constraints on F. The three free coefficients occur at G_6, G_3 and G_0. Every G descent equation is then identically satisfied. Thus the subsystem consisting of all top/degree/descent hypotheses and J_s=0 for s=5,...,14 has an explicit 29-parameter solution. The complete remaining determinant system consists of rows s=0,...,4. This provisional computational result will receive a compact algebraic derivation and independent differentiation checks.

The recursion used at j=8,...,0 is

    (2j*r - 6r^2*d/dr)G_j = -K_j,
    K_j = sum_(i+l=j+6, i<6) (l F_i'G_l-i F_i G_l').

For coefficient r^(e+1), its nonresonant solution is

    [r^e]G_j = -[r^(e+1)]K_j/(2j-6e).

Only explicit nonzero integers are divided out. The constant coefficient of K_j, its resonant coefficients (e=j/3), out-of-budget coefficients, and the required top coefficients were all separately retained as equations; each reduced to zero. Kernels at j divisible by 3 are kept. Exact expanded outputs are top_n3_stop0.json/txt and the execution transcript is top0.log.

## Compact parametrization: prediction before the independent check

I predict the expanded result has the following substantially smaller form. Every F is uniquely

    F=A^2+B,
    A=-r*w^3+(3r^2+a*r-1)w^2+(-3r^3+b*r^2+d*r+a)w
        +r^4+e*r^3+f*r^2+g*r+h,
    B=U(r)+(W(0)+r*V(r))*w+r*W(r)*w^2,
    deg U<=7, deg V<=5, deg W<=4.

Here A has 7 free coefficients and B has 19, so all 26 F parameters remain. Both A and B satisfy descent. Write A2=3r^2+a*r-1, K=W(0)+r*V, and

    C=-r*W^2*w-2W*K-A2*W^2.

Then all top-down solutions should be

    G=A^3+(3/2)A*B+(3/8)C+beta*A+alpha*F+gamma.

Indeed C is the polynomial quotient of B^2 by A in w, and the next formal binomial term has negative w-degree. C satisfies descent. Independent differentiation will check that J_s vanishes for every s>=5 and will compute the five residual rows. A target translation of F absorbs beta by replacing B with B+(2/3)beta; this does not change C. Alpha and gamma are target shear/translation parameters and never affect the determinant. These parameters are accounted for, not assumed nonzero or silently discarded.

## Predicted exact inconsistency mechanism, before symbolic checking (19:59 UTC)

Write A=-r*w^3+A2*w^2+A1*w+A0, B=r*W*w^2+K*w+U, and C=-r*W^2*w-2W*K-A2*W^2 as above, after absorbing beta into B by a target translation. Define

    R2=(K+A2*W)^2+r*W*(2U+A1*W),
    R1=r*A0*W^2+A1*A2*W^2+2A1*W*K+2K*U,
    R0=U^2+A0*A2*W^2+2A0*W*K.

Then Sigma=B^2-A*C=R2*w^2+R1*w+R0, and the predicted exact identity is

    J(F,G)=(3/8)(J(B,C)-2J(A,Sigma)).

The predicted elimination chain is:

1. J4=-(3/4)(3r R2'-2R2)=0 implies R2=0 coefficientwise, since 3i-2!=0 for every nonnegative integer i.
2. Modulo R2=0, J3=-(3/4)(3r R1'-R1)=0 implies R1=0, since 3i-1!=0.
3. Modulo R2=R1=0, J2=-(3r/8)(6R0'-(rW^3)')=0 implies 6R0-rW^3 is constant.
4. Put D=W^2(3K+2A2W). Modulo these equations, J1=(3rD'+D)/8=-kappa. Coefficientwise this implies D=-8kappa, a nonzero constant. Hence W=z is a nonzero constant. Literal descent says A2(0)=-1 and K(0)=z, so D=z^3, kappa=-z^3/8, and K=z(1-2r*L), where L=r+a/3 and A2=3r*L-1.
5. R2=0 now gives U=-(z/2)(A1+r*L^2). R1=0 gives A0=L^2-2r*L^3-A1*L. Direct substitution predicts

       R0=(z^2/4)*(A1+3r*L^2-2L)^2.

   With A1=-3r^3+b*r^2+d*r+a, put T=(b+2a)r^2+(d+a^2/3-2)r+a/3. Row 2 becomes 3*T*T'=z. This is impossible for a polynomial T and z!=0: a nonconstant T gives degree 2deg(T)-1>=1, while a constant T gives zero.

The only coefficient division is by z AFTER row 1 proves z!=0; all other pivots are nonzero numerical constants. W=0 and every lower-degree W stratum are treated by the constant-product equation, not discarded. If checked, this is a human-readable exact inconsistency certificate for (2,3), using all top-down rows needed to obtain G and residual rows 4,3,2,1. Row 0 and a separate cusp factorization are unused.

## (2,3) certificate verified (20:00 UTC)

**PROVED HERE, fixed-system scope.** Every predicted remainder and determinant identity above passed exact symbolic verification by directly differentiating F and G, independently of the original coefficient-row solver. The small residual Groebner basis over Q is exactly [1] after adjoining eta*z-1. Its input equations, for T=t2*r^2+t1*r+t0, are

    E0=3t0*t1-z,
    E1=6t0*t2+3t1^2,
    E2=9t1*t2,
    E3=6t2^2,
    E4=eta*z-1.

The run certificate23.log reports 23 checks, all PASS. This proves no solution to the fixed (2,3) chart system. It does not invoke the external degree bound or claim unrestricted JC2 progress.

The exact equations used are: the F support/top data and all F descent conditions; the G support/top data; Jacobian rows 5 through 14 to obtain the three-parameter G form; and rows 4,3,2,1 for the contradiction. G descent is automatically satisfied by the obtained form and supplies no additional obstruction. Jacobian row 0 is unused. Thus the mechanism couples top-down recursion and literal descent to the nonzero scalar in row 1; it does not require the row-0 cusp parametrization or an exclusion of L in isolation.

For clarity on parameter counting: the high-row solution variety of PAIRS (F,G), before kappa is counted, is affine 29-space. If kappa is retained as a free nonzero scalar in that subsystem, the product with C* has dimension 30.

### Why the compact parametrization is exhaustive

Take the unique w-polynomial square root A of F through row w^0 with A3=-r. From F6,F5,F4,F3 in that order one solves A2,A1,A0 using divisions only by 2 and by r where divisibility is explicitly supplied by the forced descent coefficients. The general displayed A has exactly seven free parameters. The remainder B=F-A^2 has w-degree at most 2 and total degree at most 7; its descent is exactly B2=rW and B1=W(0)+rV. This yields the stated 19 free B parameters.

The compact G has the correct top form and support; A, B, C all descend. Direct differentiation gives w-degree at most 4 for its determinant. Any difference between another high-row solution and this one has a highest nonzero w-row j obeying (2j*r-6r^2*d/dr)DeltaG_j=0. Thus j is divisible by 3 and DeltaG_j is a constant times r^(j/3). Successively subtract multiples of F, A and 1 at j=6,3,0. Nothing remains. This proves exhaustiveness, including all special parameter strata.

### Explicit small Nullstellensatz certificate

The residual certificate can be written without a Groebner-basis oracle. With E0,...,E4 as above,

    z^3 = 9*t0^3*t1*E1 - 6*t0^4*E2
           - E0*(9*t0^2*t1^2+3*t0*t1*z+z^2).

Therefore

    1 = eta^3*(the displayed expression for z^3)
          - E4*((eta*z)^2+eta*z+1).

This uses E0,E1,E2,E4; E3 is unnecessary. Both identities are included in the reproducer's direct expansion checks. The upstream steps are the explicitly justified polynomial-degree and Euler-operator deductions above; no claim is made that a full original-coefficient Groebner basis was computed.

## Hostile family outcome

For the max family at p=8, the construction itself fixes q=p+1=9, not the requested q=12. Thus its G0 already violates the (2,3) degree/monicity condition. For every N, its coefficient [r^7*w]F_N is zero, whereas the prescribed H^2 leading form requires -6. In particular it never satisfies the leading-form hypothesis for m=2.

For N<=2 its F does satisfy deg_r F_j<=8-j and deg_w F<=6, but its actual leading form is r^8 and its row F6 is zero. For N>=3 its tail has total degree 2N+3>8 and violates the triangular degree bound. (The older depressed r-degree condition is weaker and must not be substituted here.) Descent holds for every N, as both the geometric-sum factorization and original-coordinate substitution verify. The determinant first fails at row N+2, with coefficient -kappa*(N+3)*(-1)^N*r^(N+1)/c^(N+1). For N=2,c=1 the complete determinant is

    -kappa*(w+5*r^3*w^4+4*r^6*w^7), kappa=9*alpha^2/8.

Thus the control obeys rows 0 through 3 but fails row 4 as well as the prescribed leading data. Symbolic checks for N=0,...,6, with arbitrary centered degree-seven divisor and symbolic nonzero c, all PASS in hostile.log; the displayed formula proves the general N statement.

## Higher-pair prediction before computation

For n=5 and n=7 I predict the same high-row cutoff: all F parameters survive J_s=0 for s>=5, with respectively five and seven integration constants in G. The pair-variety dimensions should be 31 and 33, or 32 and 34 if the unconstrained nonzero kappa is counted. These are dimensions of the top-down subsystem, not the full Keller system.

Use the same A,B,C and Sigma=R2*w^2+R1*w+R0. Descent implies K+A2W=rY and R2=rE, where

    Y=(K+A2W)/r,
    E=rY^2+W*(2U+A1W).

These are polynomials, with no coefficient inversion. Define polynomial quotients

    Q3 = B*C-r*W*E*w-W*R1-r*Y*E,
    Q4 = A*C^2+2*C*Sigma-r*E^2*w-2*E*R1-A2*E^2,
    Q5 = -r^2*W^5*w-r*W^4*(5K+3A2W).

Predicted exact meanings are Q3=[B^3/A]_+, Q4=[B^4/A]_+, Q5=[B^5/A^3]_+, with positive part in w. Then

    P1=A,
    P3=A^3+(3/2)AB+(3/8)C,
    P5=A^5+(5/2)A^3B+(15/8)AB^2+(5/16)Q3,
    P7=A^7+(7/2)A^5B+(35/8)A^3B^2+(35/16)AB^3
          +(35/128)Q4-(7/256)Q5.

I will check quotient remainders, full descent, support bounds and the top Jacobian rows. If valid, the exhaustive high-row parametrizations are

    n=5: G=P5+lambda3*P3+lambda1*A+c4*F^2+c2*F+c0,
    n=7: G=P7+lambda5*P5+lambda3*P3+lambda1*A
             +c6*F^3+c4*F^2+c2*F+c0.

Every scalar is retained. The five bottom identities remain to be solved for these higher pairs.

## Complete matrix and its consistency conditions

The explicit affine matrix is now generated in system23.json: **180 rows, 57 columns, 2387 nonzero entries**. It records all F parameters, the affine G basis, every row label (s,d), every matrix entry, the right-hand side and all raw descent equations. All 180 scalar equations were compared symbolically with independent full differentiation of F and G, over Q in every retained parameter; all comparisons passed. The two F parametrizations were also compared in both directions, including all divisions by r and every descent equation.

There is an exact rank description, without a generic-rank extrapolation. For every F, the 95-by-57 matrix of rows s=5,...,14 has kernel span{F,A,1}, of dimension three, and hence rank 54. The complete 180-by-57 matrix has rank 54 when J(A,B)=0, and rank 55 otherwise: only the A direction can add a nonzero bottom-row column. F and 1 remain in the kernel.

More economically, with P3=A^3+(3/2)AB+(3/8)C and D3=J(F,P3), all fixed-F consistency conditions reduce to

    D3-beta*J(A,B) = -kappa*w.

Here beta is arbitrary, and D3 and J(A,B) have w-degree at most four. Thus every 2-by-2 minor of the two coefficient vectors J(A,B) and D3+kappa*w must vanish; on the zero stratum J(A,B)=0, the second vector must itself be zero. The proved certificate excludes these conditions whenever kappa!=0. This zero-column condition is retained explicitly; vanishing minors alone would be insufficient there.

## Higher-pair outcome and exact remaining systems

**PROVED HERE at the high-row subsystem scope.** The predicted P5 and P7 formulas, quotient identities and dimensions all passed the exact checks. Every generic quotient identity was checked without specializing coefficients, every top determinant row vanished symbolically, and every descent equation was checked in the exact quotient by r^5 (sufficient because the quotient polynomials have w-degree at most five). Weighted polynomial support calculations check the full degree budgets, not a sample. The run higher.log reports 29 PASS checks.

The closure-of-ring argument is also transparent. A, B, C and Sigma descend. Q3 differs from B*C by a polynomial in r plus a multiple of r*w; Q4 differs from A*C^2+2*C*Sigma by the same type of descended terms; Q5 has only nonnegative chart weights. Thus every listed quotient and every P_j lies in the descent ring. The top terms are H^5 and H^7; the remaining terms have strictly smaller total degree. Descending the highest nonzero row of a homogeneous solution gives exactly the powers listed in the parametrizations, proving exhaustiveness even on all zero and repeated-root strata.

The exact high-row pair varieties are therefore

    (2,5): A^31, with determinant rows s=5,...,20 zero;
    (2,7): A^33, with determinant rows s=5,...,26 zero.

The scalar kappa is not counted in these pair dimensions; adding it as a nonzero free parameter increases each dimension by one. Neither is the dimension of the FULL solution set.

For an explicit residual system, put S3=B^3-A*Q3 and S4=B^4-A*Q4 (both have w-degree at most two). Then

    D3=(3/8)(J(B,C)-2J(A,Sigma)),
    D5=(5/16)(J(B,Q3)-2J(A,S3)),
    D7=(35/128)(J(B,Q4)-2J(A,S4))-(7/256)J(F,Q5).

All D_j have w-degree at most four. The remaining equations are precisely all r coefficients of

    n=5: D5+lambda3*D3-lambda1*J(A,B)+kappa*w=0;
    n=7: D7+lambda5*D5+lambda3*D3-lambda1*J(A,B)+kappa*w=0.

No bottom equation or scalar is omitted. The unknowns affecting these equations are the same 26 coefficients of A,U,V,W, plus (lambda3,lambda1,kappa) for n=5 and (lambda5,lambda3,lambda1,kappa) for n=7, with kappa!=0. The three/four additional polynomial-in-F target coefficients are arbitrary and drop out of the determinant. Expanded generic-function residual rows are in higher_residuals.json. Their full consistency/dimension is **OPEN in this run**; only the stated top-down subsystems have been completely solved.

## First contradictory row and nonclaims

In the descending row order 14,13,...,0 for (2,3), the first contradiction occurs when row 1 is imposed, after rows 4,3,2. The preceding subsystem is genuinely nonempty: for any descended A of the stated form, F=A^2 and G=A^3 satisfy all top data, all descent, and every zero right-hand-side row, while kappa remains an arbitrary nonzero scalar until row 1 is imposed. Thus no contradiction is hidden in an earlier prefix. A separate cusp calculation, the row-0 relation, and G descent are not needed for the certificate.

This is a certificate for the finite literal-chart system at (2,3), conditional only on that system's stated hypotheses. It is not a new unrestricted Jacobian theorem, an independent audit of the GGV corner theorem, a full (2,5)/(2,7) exclusion, or a repository claim promotion. No external degree-bound theorem is used. The proof and checker were self-audited in this single run; no independent agent/model review is claimed.

## Reproduction

From any working directory, run the script at its absolute path with `--all`. It uses only Python 3 and SymPy and writes machine-readable output beside itself. Individual modes are `--matrix`, `--certificate23`, `--hostile`, `--higher`; the original raw top-down calculation is reproduced by `--n 3 --stop 0`. The `--compact` mode expands the five (2,3) residual rows directly.

## Final verification and read-only provenance

`python3 solve_chart_system.py --all` completed with exit status zero in 18.74 seconds. The full transcript is verification.log. It checks the 180 matrix equations against direct symbolic differentiation, the two directions of the F parametrization, 25 certificate/descent identities (including the explicit identity 1), the hostile family with symbolic coefficients for N=0,...,6, and 29 higher-pair checks. Every generated JSON file parses, and the Python script parses without writing bytecode.

The repository worktree was clean at both read-only status checks. Its HEAD advanced concurrently from e30a368e29617f057ea3329891cffb5f581e3088 to 85b47fe3a791f3e16102d5ca44e035f5e2feac8d; this run did not run any state-changing git command or write any repository file. The certificate concerns the exact task hypotheses frozen in this document and encoded in system23.json. All generated artifacts are confined to the requested gpt-LE scratch directory. No other agent or model was started.

Final scope clarification: omitting G descent does not leave its highest row uncontrolled. Row 14 gives (18r-6r^2*d/dr)G9=0, and its fixed leading coefficient therefore forces G9=-r^3. Equivalently, a difference of two solutions cannot have a nonzero j=9 row, since its possible kernel r^3 is forbidden by the fixed top coefficient. The subsequent homogeneous kernel rows are exactly j=6,3,0. This justifies the stated redundancy of G descent without borrowing it in the exhaustion argument.

Completed 2026-09-13 20:16 UTC, within the 55-minute limit.
