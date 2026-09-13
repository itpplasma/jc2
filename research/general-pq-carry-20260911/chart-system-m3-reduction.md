# The first m=3 systems: (3,4) reduced to 84 equations in 32 variables, (3,5) set up

14 September 2026. **AUTHOR PROOF at the reduction scope (Astra one-shot,
lane L-I; 206 exact identities and 286 provenance steps with 40 exact
Groebner or weighted-face certificates); the emptiness of the reduced
system is OPEN.** Seed of blocker H2. Content:

1. **Complete (3,4) system.** F=A^3+AB+C in the two-digit form with 57
   coefficients and every descent slice; exhaustive high-row solution
   G=P_4+lambda_3 F+lambda_2 P_2+lambda_1 A+lambda_0 with both tail
   resonances (indices 3 and 6) retained; polynomiality, descent, leading
   forms and the eight closed residual rows verified (all 24 determinant
   rows for the setup).
2. **Exact reductions.** Polynomial reductions eliminate 27 F
   coefficients and bound the digits by deg(W,Y,U,Z,X,V)<=(1,2,3,3,3,5);
   the nonzero scalar forces W(0)!=0; eliminating the two resonance
   constants and kappa by constant rational pivots leaves 84 equations in
   32 variables with the nonzero condition retained (`final_reduced_m3n4.json`,
   restartable, with the substitution history; `full_m3n4.json` is the
   unreduced system). The exact F5B/grevlex Groebner computation exceeded
   its 180 s limit without a basis; the branch y2(b z3+v5)=0 is retained.
3. **(3,5).** P_5 constructed, polynomiality and descent checked, all 24
   determinant rows verified, eight residual equations saved
   (`reduced_m3n5_formulas.json`). No exclusion claimed.

The unresolved step for H2 is exactly: prove the reduced (3,4) ideal has
no complex zero with kappa!=0, ideally by a chain like the m=2 ones (the
square-root normal form has a cube-root analogue F=(A+...)^3+E). JC2
remains OPEN.

Frozen lane files: candidate SHA256 `fdf816ba5cfd89faec4fa4ace064ae3a2df9bcab28ea175e343c1135545ad7d3`, reproducer SHA256 `5f23d4ff9614cf63c68f5e9ebdda0fbfd685d27dbdbff507315cc96830f7afaf`
(copied verbatim as `solve_chart_system_m3.py`, with the checker
`check_chart_system_m3.py` and the JSON systems under
`formal/m3/`).

The lane text follows unchanged.

---

# Bounded lane LI: complete m=3 chart systems

Started 2026-09-13 21:18 UTC; deadline 22:13 UTC. All work is confined to this scratch directory. Repository read-only. Single model, no delegation.

## Working packet — DISCOVER

TERMINAL CLAIM: Decide the normalized d=4 literal-chart system over C for (m,n)=(3,4), with kappa nonzero, all descent conditions, degree bounds and leading forms retained. Attempt (3,5) only if feasible. No unrestricted JC2 claim.
ESTABLISHED: The supplied chart system has F top H^3, G top H^n, H=r(r-w)^3, and J(F,G)=-kappa w. The uniform reduction reports 57 F parameters, all root projections polynomial and descended, residual rows 0 through 7, and resonances at negative-tail indices 3 and 6. These are inputs to rederive and check, not assumed computational conclusions.
FIRST GAP: Whether the complete eight residual rows, including both resonant constants, force kappa=0 for n=4.
FALSIFIER: An exact retained stratum violating any proposed forced identity; the descended composition control F=A^3+b must retain its nonzero index-6 resonance. A putative full solution must also verify directly in original (x,y) variables.
FORBIDDEN INFERENCES: No discarded zero strata, no division by unproved nonzero coefficients, no omitted Magnus constants, no promotion from finite computation to general m or n, no claim that a formal root is a plane polynomial without descent.
CHECK: Symbolic root/projection and descent derivation, exact residual identities checked by direct differentiation, then polynomial Euler elimination. Save the exact reduced system if the fixed-system elimination cannot be completed.

## Predictions before computation

P0: The n=4 high-row solution, modulo the Jacobian kernel C[F], has the complete form G=P4+lambda2 P2+lambda1 P1. P3=F and P0=1 account for the other kernel terms; no further free functions of r occur.
P1: The first residual equations enforce negative-tail coefficients t1=t2=0; t3 retains a constant multiple of r^(-1), and t6 retains an independent constant multiple of r^(-2). Neither resonance may be set to zero.
P2: The fixed (3,4) system is inconsistent for kappa nonzero, but a proof must arise from all retained strata. This is only a target prediction, not a result.

## P3: compact projections and a lawful target translation (before replay)

Write B=B1=rW*w^2+K*w+U and C=B0=rZ*w^2+L*w+V, with K(0)=W(0), L(0)=Z(0). With A=-rw^3+A2*w^2+A1*w+A0, exact division predicts

    Q=[BC/A]_+=-rWZ*w-WL-ZK-A2*WZ,
    R=[B^3/A^2]_+=rW^3,
    P1=A,
    P2=A^2+(2/3)B,
    P4=A^4+(4/3)A^2 B+(4/3)AC+(2/9)B^2+(4/9)Q-(4/81)R.

The target translation Fnew=F+3lambda1/4 removes lambda1*A from G=P4+lambda2*P2+lambda1*A exactly and bijectively: it changes only C's constant coefficient, leaves P2 fixed, and changes P4 by lambda1*A. Thus lambda2 remains arbitrary, including zero. This removes a parameter by an invertible translation, not by restricting its zero stratum.

The polynomial coefficients A2,A1,A0,W,K,U,Z,L,V and all their derivative jets will first be independent in the determinant replay. Descent restrictions will be used only when explicitly stated.

## P4: polynomial tail numerator reduction (before computation)

Let T=sum t_i w^(-i) be the retained tail with lambda1 translated away, and put N_i=[w^(6-i)]A^2 T (1<=i<=8). The exact Euler solution predicts that all residual rows are equivalent to the existence of constants nu1,nu2 with

    N1=N2=0, N3=-r*nu1, N4=A2*nu1,
    N5=A1*nu1, N6=A0*nu1+nu2,
    N7=nu1*W/3+kappa/3,
    N8=nu1*(K+A2*W)/(3r)+kappa*(2r/5+a/6).

Here A2=3r^2+ar-1 in the literal chart. The new variables Y=(K+A2W)/r and X=(L+A2Z)/r are polynomial by descent, including W=0 and Z=0. I predict that the displayed numerator equations have no coefficient-parameter denominators, and will check that assertion exactly.

P4 outcome: all eight N_i are polynomials after K=rY-A2W and L=rX-A2Z, with denominators dividing 729. Both independent resonances remain explicit. The full generic determinant/tail replay passed all rows 0 through 20 with nine independent coefficient functions and their nine independent derivative jets.

## P5: shear and coefficient elimination (before computation)

Use w_old=w+r, an invertible chart shear, only as an algebraic simplification. The determinant is then -kappa*(w+r), so row 0 MUST retain -kappa*r. Relabel the seven A parameters so that

    A=-rw^3+(ar-1)w^2+(br^2+dr+a)w+er^3+fr^2+gr+h.

The quadratic digits remain exactly B=rWw^2+(rY-A2W)w+U and C=rZw^2+(rX-A2Z)w+V, with degrees (W,Y,U,Z,X,V)<=(4,5,7,8,9,11); these changes are triangular polynomial bijections of all 57 coefficients. The first seven numerator equations are unchanged. The eighth becomes

    N8=nu1*Y/3+kappa*(r/15+a/6).

I predict that coefficientwise polynomial elimination will reduce some highest-degree digit coefficients before a nonlinear obstruction remains. No generic coefficient is to be inverted; only constant nonzero rational pivots will be eliminated without a stratum split.

## Complete system and normalization (exact scope)

All scalar coefficients lie in C. For F set a_(j,i)=[r^i w^j]F, 0<=j<=9, 0<=i<=12-j; for G set b_(j,i) with 0<=j<=3n, 0<=i<=4n-j. Coefficients outside these sets are zero. Set

    a_(j,12-j)=(-1)^j binom(9,j),
    b_(j,4n-j)=(-1)^j binom(3n,j).

For each component H and every h=1,...,deg_w H impose

    sum_i binom(i,l)(-1)^(i-l) [r^i w^(i+h)]H=0,
    l=0,...,ceil(h/2)-1.

These are precisely all descent conditions: the weight -h slice w^h phi_h(rw) has (1+rw)^ceil(h/2) as a factor. In particular the weight -6 slice of F is -w^6(1+rw)^3, forcing F9=-r^3, [r^2]F8=-3, [r]F7=-3, F6(0)=-1. The corresponding G slice is (-1)^n w^(2n)(1+rw)^n, so [r^i]G_(2n+i)=(-1)^n binom(n,i).

Impose every scalar coefficient of

    J_s=sum_(i+j=s+1)(j F_i'G_j-i F_i G_j')=-kappa*[s=1],
    0<=s<=3n+8,

with degree_r J_s<=4n+10-s. Equivalently the scalar equation is

    sum_(i+j=s+1;u+v=d+1)(ju-iv)a_(i,u)b_(j,v)
       +kappa*[s=1,d=0]=0.

For n=4 there are 85+143 raw component coefficients and 357 determinant slots; for n=5 there are 85+216 raw coefficients and 468 determinant slots. Redundant zero slots remain part of the definition. Nonzero kappa is encoded only by eta*kappa-1=0.

Normalization: for original c,lambda0 nonzero choose alpha,beta nonzero with alpha*beta=c and lambda0*beta/alpha=1. Substitute r=alpha R,w=beta W and scale F,G by alpha^(-12),alpha^(-4n). Then c=lambda0=1 and kappa_new=kappa*alpha^(1-12-4n)*beta^2 remains nonzero. The original-plane map is the invertible diagonal change x=alpha*beta^3 X, y=Y/beta. Thus descent and every coefficient-zero stratum are preserved.

The root is the Laurent cube root at w=infinity with leading term -rw^3. Its polynomial part is

    A=-rw^3+(3r^2+ar-1)w^2+(-3r^3+br^2+dr+a)w
      +r^4+er^3+fr^2+gr+h.

The exhaustive remainder is F=A^3+AB+C, with B and C as above, and degree bounds (U,W,Y)<=(7,4,5), (V,Z,X)<=(11,8,9). This retains exactly 7+19+31=57 F coefficients. Polynomial division reconstructs B from E=F-A^3: B2=-E5/r, B1=-(E4-A2 B2)/r, B0=-(E3-A2 B1-A1 B2)/r. Descent supplies each r-divisibility, including E5 in r^2 C[r], E4 in r C[r], and E3(0)=[r^2]E5. The remainder C descends and has w-degree<=2. No coefficient parameter is inverted.

The high rows s>=8 are exhaustive: a highest difference row g_k obeys 3r^2(3r g_k'-k g_k)=0. Its polynomial kernel is C*r^(k/3) exactly when 3 divides k. Subtract P_(k/3) and continue downward. For n=4 every solution is P4+lambda3*F+lambda2*P2+lambda1*A+lambda0. For n=5 every solution is P5+lambda4*P4+lambda3*F+lambda2*P2+lambda1*A+lambda0. All constants are retained before explicit determinant-zero target shears or bijective translations.

P5 outcome: pure-power equations successively force v11=x9=z8=u7=y5=v10=0, without a branch assumption. The first non-monomial top obstruction is

    E=5w4^4+36w4^2*x8+54x8^2=0,
    H=2w4^5+15w4^3*x8+27w4*x8^2=0.

P6 (before replay): these force w4=x8=0. Set L=w4*E-2H=w4^3(w4^2+6x8). The predicted exact certificate is

    w4^10=4w4^5 H-3L^2-4w4^5 L.

Consequently no w4!=0 stratum survives, and x8=0 follows from E. I will continue the same exact top-coefficient reduction, recording each nontrivial polynomial ideal certificate separately from any proposed extrapolation.

P6 outcome: the exact two-generator Groebner basis contains x8^4 and reduces w4^7 to zero; both coefficients vanish. Then N2_r16 forces z7=0. The next top block contains u6*v9=0 and -2u6^3+9v9^2+18e*u6*v9=0. P7 (before replay): reducing the second equation by the retained product relation forces both u6 and v9 to vanish, with neither branch dropped. Further monomial ideal reductions will be used only as polynomial consequences, never as permission to set every factor to zero.

P7 outcome: exact ideal membership gives u6^4=v9^3=0, then x7=0. The next block has E=-y4*(9e*z6+y4^2) and H=36e*y4^2*z6+5y4^4; H+4y4*E=y4^4. P8 (before replay): y4=0 follows without dividing e or z6. Then z6*(z6-2e*w3)=0 and e^2*w3*z6=0 force z6^3=0 (multiply the first relation twice), so z6=0 in every stratum. This will be replayed as a small three-variable exact ideal calculation.

P8 outcome: y4=z6=0 in all strata. P9 (before replay): the next block forces v8=0 and the PRODUCT e*w3=0, not either factor separately. With E1=-w3*v8, E3=-2e*w3^3-9e*w3*x6-9u5*v8, E6=2e^2*w3^3+18e^2*w3*x6+18e*u5*v8+9v8^2, E7=5e*w3^4+18e*w3^2*x6, the combination e*E7+2e*w3*E3 reduces modulo E1 to e^2*w3^4. Thus e*w3=0 over C. Then E6+2e*E3=9v8^2-2e^2*w3^3 forces v8=0. Keeping the product e*w3=0 explicitly retains both e=0 and w3=0 strata.

## P10: material change of mechanism — weighted face (before replay)

The zero/product elimination now proves e*w3=0 and v8=0, with W<=3,Y<=3,U<=5,Z<=5,X<=6,V<=7. A blind Groebner calculation of only two residual polynomials in (b,w3,u5,x6) produced a large positive-dimensional basis, not a contradiction. The complete weighted face uses additional rows.

Prediction: the w3!=0 branch is impossible. It forces e=0. Give r weight 2 and w weight 1, so A has weight<=5, B<=10, C<=15, F<=15, G<=20. Their leading forms, after r=s^2,w=s*v, are s^15*f(v), s^20*g(v), with

    f(v)=M(v)^3+M(v)*(w3*v^2+u5)+x6*v,
    M(v)=-v^3+b*v, deg f=9, deg g=12.

The full determinant, whose right side is only -kappa*(w+r), forces 3f*g'-4f'*g=0. Hence g^3=c*f^4, and root multiplicities force f to be a polynomial cube. Since f-M^3 has degree<=5, comparison at v^8,v^7,v^6 makes its monic-normalized cube root exactly M. The v^5 coefficient then forces w3=0, contradiction. This is a written all-stratum algebraic face proof, to be checked by exact support and coefficient identities; it does not assume an unproved Newton-polygon theorem.

P10 outcome: all four weighted support bounds and all five coefficient/Jacobian identities passed. Thus w3=0 is proved using the full determinant and the stated current degree bounds.

## P11: nonzero scalar and the W(0) stratum (before independent identity replay)

A direct boundary-row exploration found a factor in the scalar. The prediction to verify exactly is the following, with all letters evaluated at r=0, A2=-1,A1=a,A0=h. Let

    E=18UZ+18VW+2W^3+18aWZ+27lambda2*Z.

The first numerator equation forces E=0, the fourth gives nu1=-N4(0), and the seventh gives kappa=3N7(0)-nu1*W. I predict the polynomial identity

    81*(3N7(0)+N4(0)*W)
      =W*(W^2*(4U+2aW+3lambda2)-18Z^2)+(2U+4aW)*E.

Consequently kappa!=0 forces W(0)!=0, with no assumption on Z(0), U(0), lambda2 or either resonance. The W(0)=0 stratum is excluded by a used scalar equation, not by arbitrary saturation.

P11 outcome: the exact boundary identity passed, proving w0!=0. Continued top elimination gives x6=u5=z5=0. All branches of e*w3=0 were retained until the weighted face closed w3!=0.

P12 (before replay): at the next stage the product equations y3*x5=y3*v7=w2*v7=0 are retained. Multiplying N3_r12 by y3 and reducing by these products leaves -(y3^4+9e*y3^2*z4). Combining this with N8_r14=5y3^4+36e*y3^2*z4 gives y3^4=0. With y3=0, N3_r12 and N6_r14 then force v7^2=0. Multiplication-and-remainder steps will be recorded as exact polynomial consequences; no product factor is discarded.

P12 outcome: the exact sparse ideal reductions continued through y3=v7=x5=z4=u4=v6=w2=x4=0. In total 27 F coefficients are proved zero. The surviving digit budgets are

    deg(W,Y,U,Z,X,V)<=(1,2,3,3,3,5).

The retained system currently has 35 variables including lambda2, nu1, nu2, kappa and eta, and 90 equations including derived product equations (some duplicates). The first unresolved block couples y2,z3,v5,u3,x3 with e,b,f,w1; in particular y2*(b*z3+v5)=0 is a product relation and does NOT justify dropping either branch.

P13 (before exact final reduction / bounded Groebner attempt): nu1, nu2 and kappa can be eliminated by rational constant pivots in their defining boundary coefficients, with kappa equivalently given by the checked nonzero scalar factor. Deduplication and these substitutions should produce a smaller EXACT equivalent system, still with eta*kappa-1 and all zero strata. I will then give the full characteristic-zero Groebner calculation a declared 180-second budget; failure to finish will be reported as a computational limit, not as mathematical evidence of consistency or inconsistency.

## P14: feasible (3,5) setup, without an exclusion claim (before computation)

Put Qcc=[C^2/A]_+=-rZ^2*w-2ZL-A2Z^2. Let Qbb=[B^2/A]_+, Sigma=B^2-A*Qbb, E=[w^2]Sigma/r, and R1=[w]Sigma. Descent makes E polynomial. Define Q3=B*Qbb-rW*E*w-W*R1-rY*E=[B^3/A]_+. I predict

    P5=A^5+(5/3)(A^3B+A^2C)+(5/9)AB^2+(10/9)BC
       +(5/9)Qcc-(5/81)Q3-(5/27)rW^2Z.

Its complete high-row form is the one already stated. Translation Fnew=F+3lambda2/5 replaces P5 by P5+lambda2*P2 and P4 by P4+(4lambda2/5)A, so the essential remaining modes are lambda4*P4+lambda1new*A, with lambda1new=lambda1-4lambda4*lambda2/5. The residual rows are again exactly 0,...,7. The planned checks are exact quotient comparison, polynomiality/descent, translation identity, and all 24 direct determinant rows. This does not predict that the n=4 coefficient elimination applies unchanged.

P13 outcome: constant-pivot elimination and deduplication produce exactly **84 equations in 32 variables, 9234 monomial terms**. The full exact-Q F5B/grevlex computation did not finish within the declared 180-second budget and was terminated by timeout. No basis, inconsistency certificate or solution was obtained. The complete system, all 27 zero substitutions, all three exact linear substitutions, and the reduction provenance are saved in `final_reduced_m3n4.json` (with the preceding full and intermediate systems also retained).

The exact first unsupported implication is now: the retained 84-equation ideal, including eta*kappa_expression-1, is the unit ideal (or at least has no complex zero). No such implication is claimed. In particular y2*(b*z3+v5)=0 remains a union of branches; neither y2 nor b*z3+v5 is set to zero globally.

## Polynomiality and descent of every projection used (written proof)

These are finite polynomial identities, not claims about an inverse. In the literal chart, A's only negative-weight slices are -w^2(1+rw) and a*w(1+rw), so A descends. The quadratic digits B and C have their only possible negative-weight slice equal to W(0)*w(1+rw) and Z(0)*w(1+rw). Hence all three lie in the descent ring. It is a ring, as seen either in the original-plane intersection description or directly from the slice divisibility.

The quotients Q=[BC/A]_+, Qbb=[B^2/A]_+ and Qcc=[C^2/A]_+ are linear in w with w-coefficient divisible by r, and polynomial in r; hence they also descend. R=rW^3 is a polynomial in r. For Q3=[B^3/A]_+, descent supplies K+A2W=rY and

    E=rY^2+W*(2U+A1W),
    R1=r*A0*W^2+A1*A2*W^2+2A1*W*K+2K*U,
    Q3=B*Qbb-rW*E*w-W*R1-rY*E.

Every term on the right descends. Thus P0=1, P1=A, P2=A^2+2B/3, P3=F, and the displayed P4,P5 are all polynomial and descended for every one of the 57 coefficient parameters, including all their zero strata.

The literal total-degree bounds are deg A=4, deg B<=7, deg C<=11, deg Q,Qbb,Qcc<=(14,10,18), deg R<=13, and deg Q3<=17. Every correction to A^j in Pj has total degree below 4j, while its w-degree is below 3j. Therefore Pj has precisely leading homogeneous form H^j, w-degree 3j and total degree 4j, and each row obeys deg_r(Pj)_k<=4j-k. This verifies all support and top-form requirements, not just polynomiality in the coefficient field.

## Closed residual formula and equivalence (written proof)

For n=4 use S=F^(4/3)+lambda2*F^(2/3)+lambda1*F^(1/3), and for n=5 use the complete analogous mode sum before its stated translation. Let T=S-S_+=sum_(ell>=1)t_ell w^(-ell). Writing F=sum f_i w^i, the eight closed rows are

    J_s=sum_(i=s+2)^9 ((i-s-1)*f_i'*t_(i-s-1)+i*f_i*t_(i-s-1)'),
    s=0,...,7.

Every higher row is zero identically. To compute each t_ell, use the finite sum over k,l>=0 with 4k+7l<=3n+ell and e=n-2k-3l<0:

    binom(n/3,k+l)*binom(k+l,k)*[w^(-ell)] A^e B^k C^l.

Terms with e>=0 have no negative powers. Expand A^e=(-r)^e*w^(3e)*(1-A2/(rw)-A1/(rw^2)-A0/(rw^3))^e. This is a closed finite multinomial formula; the script implements it literally. The complete n4 and n5 residual rows are saved in `generic_m3n4.json` and `reduced_m3n5_formulas.json`.

The homogeneous leading Euler operator at tail index ell is -3r^2*(3r*d/dr+ell); its rational kernel is zero unless 3 divides ell. At ell=3 and 6 subtract respectively nu1*F^(-1/3) and nu2*F^(-2/3), with both constants arbitrary. Rows 1 and 0 then force the particular tail. In the shifted coordinates this is

    T=nu1*F^(-1/3)+nu2*F^(-2/3)
      +kappa/(3r^2)*w^(-7)
      +kappa/(3r^2)*(r/5+5a/2-2/r)*w^(-8)+O(w^(-9)).

Multiplication by A^2 gives exactly the eight N equations in P5 above. Its leading coefficient r^2 is invertible in C(r), so this triangular conversion is an equivalence of rational identities; after the proved polynomial cancellations it is an equivalence of the full polynomial coefficient system. No r=0 equation is lost, since a polynomial identity that holds in C(r) holds identically, including at r=0.

## Evidence scope at the stopping point

PROVED HERE: the exhaustive fixed-system encoding; all used root projections and descent; the complete eight-row reductions; the boundary scalar factor forcing W(0)!=0; and the 27 coefficient vanishings and exact 84-equation residual system. No external model audit is claimed.

OPEN: emptiness of the remaining (3,4) ideal with nonzero kappa, and emptiness of the (3,5) ideal. The n5 setup passed all 24 direct/tail determinant identities and all eight polynomial-numerator checks; its coefficient elimination was not attempted.

The provenance replay caught a logging alias: a recorded list of already-reduced equations was later extended when new Groebner consequences were added. The arithmetic equations were unaffected. The recorder now freezes that list by copying it, and the solver and independent replay are rerun from their exact inputs. Only the verified final rerun will support the final report.


## Final provenance verification

The independent replay passed all **286 recorded reduction steps**, including **40 exact Groebner or weighted-face certificates**, all **27 zero substitutions**, and the **three constant rational pivots**. It checks each certificate against its actually available premises and verifies the final equation set up to nonzero rational units and duplicate equations. A multiply/remainder step is checked as an ideal implication even when additional previously proved monomial relations make its current remainder shorter than the generator's frozen intermediate form. Thus the saved reduction's arithmetic provenance is verified, not merely its agreement with a patch.

The final n4 solver replay completed successfully in 39.83 seconds using the previously checked compact numerator identities. The n5 setup completed successfully in 251.30 seconds. The generic n4 determinant replay passed all 21 rows; n5 passed all 24 rows. The full-system Groebner timeout is retained as a computational limit with exit status 124, and supplies no mathematical conclusion.

Reproduction: `python3 -B solve_m3.py --all` regenerates the complete n4 reduction and n5 setup from exact formulas. `python3 -B solve_m3.py --eliminate` replays n4 from the supplied numerator JSON. `python3 -B check_candidate.py` independently checks raw F reconstruction, Euler equations, controls, the original-coordinate control identity, and every saved reduction implication. No repository imports, external models, network or subprocesses are used by these deliverable scripts.

The final output is an **OPEN fixed-system computation with a verified reduced system**, not an inconsistency certificate and not a Keller solution. No boundary parametrization or gcd(f',g') is asserted for a solution, since no solution was obtained.

Final standalone verification: `python3 -B check_candidate.py` passed **206 exact identities** and the full **286-step provenance replay**, exit status 0, in 37.55 seconds. SymPy 1.14.0. All final evidence scopes above are now verified at their stated fixed-system/reduction scopes.
