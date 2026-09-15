# H10 under H9: automatic top primitives, the exact finite-place leading branches, and the equality endgame

14 September 2026. GPT-6 Astra Pro. **OPEN: universal residual emptiness, even with H9 assumed.** Round-4 hypotheses: exact U1 source descent and monomial Jacobian on a common-power finite-place branch with Theta=pa-q>0; all original marks and both endpoint data retained. H5 conclusions additionally assume its stated (2,3), d=6 support/faces and the integrated H5 order-27 theorem. New proofs are AUTHOR PROOF, unreviewed; see sections 8–12.
**AUTHOR PROOF, unreviewed**, of the statements proved below; no status promotion.
The leading alternative retains a common-power kernel and a critical Wronskian branch. Complete resonance subtraction now supplies a GLOBAL polynomial source primitive on every common-power branch with theta>0.
At the round-3 checkpoint this reduced 28 leading slopes to FOUR uniformly in coprime (m,n); at (2,3), combined with the previous local exclusions, only TWO remain, with the exact root configurations in section 5.2. The f_11 orders reduce to 26,27,28. Their marked nonlinear completion, and universal emptiness, remain open.

## Working packet

TERMINAL CLAIM: packet `packets/r3-h10-universal-endgame.md`: under the universal pole lemma H9, exclude every marked atlas residual system by the top moment, leading valuation, and equality-order steps; identify the d=4 (Res_j) specialization exactly.
ESTABLISHED: U1 sections 2–7, H6 sections 2–3, H3 sections 3–6, finite moments sections 1–4; the reviewed general-m, equality-family, Fable pivot, and Astra dictionary notes at their stated scopes. H5 sections 3–6 and the newly integrated U3 sections 2–5 are used only with their explicit H5 support/face hypothesis, including its p=4m to p=6m rescaling.
FIRST GAP (R4): exclude the finite marked reconstruction of section 12; the integrated exact order-27 result excludes (4,1), leaving (3,1) at H5 (2,3). The complete G membership, termination, and shared-endpoint conditions are not consequences of the all-order primitive tower alone.
FALSIFIER: a missing leading branch; a nonmonomial common-power initial form declared impossible without the nonzero source; a dropped negative row, character, mode, source term, or zero stratum; an actual supported solution with kappa nonzero.
FORBIDDEN INFERENCES: raw-atlas degree collapse implies the adapted polynomial hypotheses of H3; a primitive on the coefficient cover forces a single root; coprime m,n means coprime mW,nW; generic pivots are universal; the finite H5 labels are proved nonempty strata; d=4 (Res_j) closes the atlas; a first-order obstruction closes all deformation orders.
CHECK: `check_r3_h10_gpt-6-astra-pro.py`; restored definition-based (5,7) checks at both roots, all 18 Laurent moment identities on supported fixtures, negative block and endpoint checks, actual slope enumeration, all-order characteristic identities, post-source image ranks, five-period F control, and hostile controls. This is not a generic 18-row decision certificate; no project checker is imported.

## 0. Frozen scope and hypotheses

Push reconciliation: the independent Newton/period continuation already present at worker tip `a03d83f93eca0003a2cdd11bd4bd68295c30fd24` is preserved byte-for-byte in `r3-h10-universal-endgame-gpt-6-astra-pro-20260914-r4-newton-periods.md`, with its checker in `check_r3_h10_gpt-6-astra-pro_r4_newton_periods.py`. Its sections 8-10 retain the corrected general-a primitive alternatives, the uniform constant-source Newton path, and the uniform H5 period construction at their existing evidence scope. Those results are not withdrawn or replaced by the present all-order continuation; references to their theorem numbers should use that retained file.

Base: `chris@00bccfb3d283f8450b05c0f2bdab99510fd2cc56`; main and chris agreed when compared. U3 was integrated during this work and was read at this pinned commit, not treated as unavailable.
All note references below are in this directory unless prefixed otherwise.
H9 is a hypothesis, not an output of this packet. In particular, its literal degree clause `deg_z F=m deg_z H` is not silently replaced by `deg_r F=m` after an adapted shift.
The H5 top-corner literal degree bound is already in its marked support; it does not turn its Laurent spectral polynomial of degree 6m into the depressed polynomial of degree m used at d=4.
For a general corner, retain U1's actual opposite endpoint `(ell,A_-(u))`, all divisor/rank strata, and its low-block compatibility equations. These data are NOT asserted to follow from the starting face. Where a two-projection normal form is used, its endpoint hypotheses are explicit.
The proofs below actually need only these U1/marked inputs; hence they remain valid with H9 imposed. Additional constraints supplied by a stronger, precisely stated H9 must also be retained.

## 1. The complete top-moment step on the raw atlas

Use H6's starting data `(rho,-h),(r0,s0),p(T)`, with rho>h>=1, r0>s0>=0, and distinct nonzero face roots. Put

    a=rho-h, W=rho*r0-h*s0, R(u)=u^r0 p(u^h),
    S=mW, T=nW, gamma=gcd(W,r0,e_1,...,e_t), v=W/gamma,
    x=u t^rho, y=t^-h, eta=R^(1/W), E=C(u,eta).

Nonzero target scalings normalize the two leading coefficients to R^m and R^n and rescale kappa by their nonzero product. Then

    F=sum_(i=ell)^S f_i(u)t^i, f_S=R^m,
    J_(u,t)(F,G)=-h*kappa*t^(a-1), kappa != 0.

All f_i and the coefficients of G are polynomials in u by exact source descent. This remains true at negative t-indices. The high modes are ALL `F^(k/(m gamma))`, 0<=k<=n gamma, not just powers with denominator m.
On a U1 stratum with residual rows ell-1,...,S-2, define, for j=ell,...,S-1,

    I_j=[t^-1](G F_t F^(-j/S)), F/(R^m t^S)=U(t^-1),
    b_l(q)=[X^l]U(X)^q, b_l=0 for l<0.
    I_j'=h*kappa*eta^-j b_(a-j)(-j/S).

The sign follows from `d_u Res_t(G F_t F^q)=-Res_t(F^q J_(u,t))`.
The pairing on residual rows is triangular with diagonal eta^-j; thus this system, together with U1's endpoint and membership conditions, is equivalent to those residual rows. In particular negative and zero indices cannot be deleted.
Formula above is finite by the unit-power recurrence. The top-source index is j=a, not invariably 2.

**Theorem 1 (rationalization and automatic top primitive).** Set `Z_j=eta^j I_j`. Then Z_j is rational in u and

    Z_j'-(j/W)(R'/R) Z_j=h*kappa*b_(a-j)(-j/S).

If the right side vanishes, I_j is zero unless v divides j; in the latter case it is an arbitrary constant. In particular this retains, rather than discards, the allowed integration constants.
Let the auxiliary face of H6 be `xy f(X)`, X=x^h y^rho. Its exact equation is

    (s0-r0) f p + a X f p' - W X f' p = p.

With C(u)=u f(u^h), one has

    W C' - a(R'/R)C=-h,
    I_a=-kappa*W*C/eta^a + c_a,
    c_a=0 unless v divides a.

Every coefficient of the binomial unit power is rational, so I_j is eta^-j times a rational function. The Kummer character argument gives the homogeneous constants. Logarithmically differentiating R and using the auxiliary equation proves the displayed primitive. Thus the highest-source primitive on the raw atlas is already supplied by the auxiliary face equation. It does not newly force the distinct roots of R to coalesce.

## 2. Why the adapted H3 residue argument remains separate

Keep H3's separate hypotheses: polynomial descent after the adapted shift, top form `(r w^b)^m`, `deg_r F=m`, coprime m,n, and b<=m+n. Its top r-row gives `[r^m]F=M(w)^m`, deg M=b, and `deg_r G=n`.
With `s=Mr+T0`, F is a monic depressed polynomial of degree m and

    J_(s,w)(F,G)=-kappa*(s+Mw-T0)^(b-2)/M^(b-1),
    A_(b-1)'=-kappa/M^(b-1),
    A_j'=0 for j>=b.

For b>m the same top primitive occurs in the additional high-coefficient ODEs, not in an illicit m-1-only moment system. There are max(m-1,b-1) rows. The rational-primitive theorem forces M to have one distinct root. At d=4, b=3, this yields the audited cubic triple-root reduction. The raw-atlas top primitive and this adapted moment are different objects in different charts.

## 3. The leading valuation lemma and its actual kernel

Fix a finite root xi of R and coordinate zeta=u-xi, choosing eta=eta0*zeta^alpha times a unit. Use only the scalar change s=eta*t. Write

    F=s^S+sum_(i<S) D_i s^i, D_i=f_i eta^-i,
    lambda=max_(D_i!=0) pole_xi(D_i)/(S-i).

Suppose lambda>0. Every tied index satisfies 1<=i<=S-1. Define the monic initial polynomial f(z)=z^S+sum delta_i z^i and g=[f^(n/m)]_+.
The leading coefficient of the top-mode moment is

    M_j(f)=[z^-1](g f' f^(-j/S)),
    pole(I_j)<=(S+T-j)lambda.

Equality occurs exactly when M_j is nonzero. The proof uses the actual Puiseux lattice and retains negative G modes, whose contributions are strictly below the bound.

**Lemma 2 (correct no-gap lemma).** All M_1,...,M_(S-1) vanish iff

    f=H^m, g=H^n, deg H=W, H monic, H(0)=0.

The triangular moment/tail relation forces the first S-1 negative coefficients of f^(n/m) to vanish. Therefore `m f g'-n f'g` is zero, and coprimality of the actual m,n gives f=H^m, g=H^n. Conversely common powers give exact-derivative residues. This is not the conclusion f=z^S; the common-power kernel is real when W>1.

**Theorem 3 (finite-place leading alternatives).** Set

    K0=W(m+n)-a, A0=mu(m+n)-1,
    lambda_*=(a*mu/W-1)/K0.

Every positive-pole solution satisfies one of two exact alternatives.

Critical branch: lambda=lambda_*>0 and, with lambda+alpha=p/q in lowest terms,

    D*(m f_0 g_0'-n f_0' g_0)=q h kappa*z^(a-1),
    D=Wp-q mu>0,
    g_0=[f_0^(n/m)]_+, f_0(0)=g_0(0)=0.

Common-power branch: lambda>lambda_*, with initial pair H^m,H^n. Writing lambda+alpha=p/q in lowest terms,

    1<=q<=W-1, gcd(p,q)=1, mu*q/W<p<=mu,
    H=z^W(1+sum_(l=1)^L h_l z^(-ql)), h_L != 0,
    1<=L<=min(floor((W-1)/q),floor(mu/p)).

A regular branch lambda<=0 must additionally be kept when a alpha<1.

## 4. Equality order on a common-power branch

Let the common-power initial form be H^m,H^n and choose a local parameter delta at the coefficient-place root. The exact linearized order-e row is

    H^(m-1)(D H V' + (e-nD) H' V)=K_e,
    V=m g_e-n H^(n-m) f_e.

Before complete resonance subtraction, K_e includes the earlier nonlinear sum. After the exact homogeneous subtractions of section 8, the first sourced remainder w has V=m*w and K_E=qh*kappa*z^(a-1). The factor H^(m-1) must not be cancelled as a polynomial unit. This corrects the original compressed phrase "harmless common factor" and retains every rational homogeneous mode.

For the H5 first Laurent calibration, set a=1 and write the sourced equation after normalizing constants as

    C' - theta (H'/H) C = 1,
    theta=(p*a-q)/D.

Whenever theta>0, C is polynomial. Every root beta of H of multiplicity mu is a simple root of C, with (1-theta*mu)C'(beta)=1; theta*mu=1 is impossible. This corrects the original sentence C'=1 at such a root. Thus C is squarefree even when H has repeated roots. Degree comparison gives

    deg C = theta W,

which must be a positive integer; the H5 marked character grid also imposes the congruence `deg C = 1 mod q`.

This sourced primitive is necessary and sufficient for the first sourced transverse equation over C(z), not for Laurent regularity of its reconstructed coefficient or the full nonlinear lift.

## 5. H5 (2,3): exact two-label remainder

Apply the preceding source-primitive arithmetic to the 28 common-power slopes supplied by the marked H5 support. Before using U3, the source condition leaves only

    (p,q)=(3,1),(4,1),(8,3),(13,5),(14,5).

The sourced equation excludes (14,5). The retained `r3-h10-universal-endgame-gpt-6-astra-pro-20260914-v1.md`, Corollary 6 in section 5.1, excludes (8,3) and (13,5), using its Theorem 5 where stated. Therefore every H5 (2,3) solution with kappa!=0 must lie on exactly one of

    (p,q)=(3,1) or (4,1).

This is a necessary list, not an existence statement.

### 5.1. The slope-four branch

For p/q=4, theta=1/3 and deg C=2. The primitive equation forces, up to a nonzero scalar and the marked root at zero,

    H=z^(6-L)(z-beta)^L,  L=1 or 2,

with beta nonzero. The L=3 case has no nonzero sourced primitive. The normalized primitive is

    C=3 z(z-beta)/((3-L) beta).

The H5 degree-34/u^6 marking then forces

    ord_(u=lambda) f_11 = 26.

### 5.2. The slope-three branch

For p/q=3, theta=2/3 and deg C=4. Let the distinct roots of H have multiplicities mu_i summing to six. Since C is squarefree and satisfies the primitive equation, the allowed multiplicity partitions are

    (5,1), (4,2), (4,1,1), (3,2,1), (3,1,1,1), (2,2,2).

The partitions (3,3) and (2,2,1,1) force collisions in the primitive-root equations and are excluded. Every placement of the marked zero among the roots is retained.
For four distinct roots, after fixing r_0=0,r_1=1,r_2=X,r_3=Y and w_i=3-2mu_i, the primitive condition is equivalent to

    w_2(w_2+w_3)X^2 + 2w_1w_2 X + w_1(w_1+w_3)=0,
    Y=-(w_1+w_2 X)/w_3,

with the obvious limiting treatment when a displayed coefficient vanishes. Then

    C=3 z(z-1)(z-X)(z-Y)/(w_1(1-X)(1-Y)).

The marked coefficient condition forces

    ord_(u=lambda) f_11 = 27 or 28.

Order 28 occurs exactly on the marked central triple-root configuration

    H=h_0 z^3(z^3-beta^3),

corresponding to multiplicity partition (3,1,1,1) with the marked zero carrying multiplicity three. Otherwise the order is 27.

### 5.3. Consequence

Combining the slope-four and slope-three branches gives the strengthened necessary divisibility

    (u-lambda)^26 divides f_11.

More precisely the possible orders are 26,27,28, with the structural classification above.

## 6. Shared infinity end and why the proof still stops

At infinity use epsilon=1/u and the H5 rescaling t=epsilon^2 z. With `F=epsilon^-12 Fbar`, `G=epsilon^-18 Gbar`, the exact equation is

    epsilon J_(z,epsilon)(Fbar,Gbar)
         +12 Fbar Gbar_z-18 Fbar_z Gbar
          =-kappa epsilon^31,

with the fixed H5 infinity faces inherited from the prescribed source polygon. Negative z-powers occur, so the polynomial-chart regularity-at-infinity Key Lemma does not apply. This system must be imposed on the same global F,G as the finite-place slope-three/four systems.

The remaining task is therefore finite but still nonlinear: for each of the two sourced initial families above, retain all marked F coefficients, endpoint constants, U3 periods, all 18 middle rows, and the shared infinity equation; prove no completion exists or exhibit one. Nothing in the present first-order sourced primitive controls every higher deformation order.

## 7. d=4 specialization

On the audited d=4 polynomial chart the opposite-endpoint Laurent block disappears after the descent bridge, W=1 in the depressed polynomial spectral variable, and the common-power kernel collapses to the tied configuration used in the reviewed equality-family notes. The complete next-order reduction is exactly the existing `(Piv_j)+(Res_j)` system. The reviewed dictionary proves that `(Res_j)` is the same statement as the normalized GGV coefficient rigidity at d=j+1.

Therefore: **at d=4 the atlas equality-order remainder reduces exactly to `(Res_j)`; on the full Laurent atlas it does not.** The H5 calibration above has additional marked Laurent conditions for which no identification with that dictionary is proved.

## Round-3 first gap (historical; superseded below)

OPEN: exclude the full marked nonlinear completions of the two H5 (2,3) sourced branches `(p,q)=(3,1),(4,1)`, and then prove the corresponding exclusion uniformly on every atlas corner. The first unsupported implication is that the sourced polynomial-primitive classification plus U3's periods and the shared infinity equations force inconsistency. No such all-order theorem is proved here.

## Round-3 controls (retained)

The completion control still fails exact source descent and is not discarded by Laurent regularity. Max's finite-row family violates the fixed leading form, so no finite-row truncation is inferred from it. The near-Keller and extreme-row controls retain their recorded nonzero defects. Jacobian-zero compositions survive the homogeneous common-power equations and are excluded only by the nonzero sourced equation, exactly as required. Genuine triangular automorphisms retain the correct transformed nonzero bracket and are not excluded merely for Laurent poles. The Abhyankar eigen-Jacobian pair has nonconstant bracket; no perfect-power claim is inferred from it. The H5 full-face composition control realizes a nonmonomial common-power initial form with kappa=0 and therefore tests the necessity of the sourced equation.

The round-3 checker count and its advertised scope were inaccurate and are withdrawn. See the round-4 validation below for the replacement checker and its actual executed scope.

## 8. Round 4: review repairs and the integrated order-27 cut

**Evidence: AUTHOR PROOF, unreviewed, for the new theorems in sections 9–12; CONDITIONAL on the explicitly named chart/face inputs when applied to H5.** The two Opus reviews are `controller-uniform/reviews/r3-h10-universal-endgame-astra-opus.md` and `r3-h10-universal-endgame-astra-opus-2.md`. The live retained file `r3-h10-universal-endgame-gpt-6-astra-pro-20260914-v1.md`, sections 4.1–4.2 and 5.1, is the explicit source for Theorems 4–5 and Corollary 6. In particular the (8,3)/(13,5) exclusions are Corollary 6, not a consequence of the polynomial primitive alone. They are not re-proved by pretending that the old stub checked them.

Here is the referee's complete first-source argument, adopted with its normalization exposed. Put `M=mD, N=nD, E=M+N+q-pa, Q=qh*kappa`, and let f,g be the toric hats. Their exact operator is

    L(f,g)=delta(f_z g_delta-f_delta g_z)+M f g_z-N f_z g
          =Q delta^E z^(a-1).                              (19)

At any order e<E, the first unmatched coefficient v after previous subtractions solves `D H v'+(e-nD)H'v=0`, hence v=c H^(n-e/D) when rational, and zero otherwise. The entire series `c delta^e f^((nD-e)/(mD))` is an EXACT solution of the homogeneous operator, as direct differentiation shows. Subtract it and repeat; there are only finitely many e<E. This includes every rational effective-root denominator and every zero constant, including repeated-root strata. The order-E remainder w satisfies `m H^(m-1)(D H w'+(E-nD)H'w)=Q z^(a-1)`. Thus `C_0=mD H^m w/Q` is rational and obeys `C_0'-theta H'/H C_0=z^(a-1)`, theta=(pa-q)/D. At a root of H of multiplicity mu, a pole of order k would have nonzero coefficient -(k+theta*mu); elsewhere the derivative gives -k. For theta>0 no poles occur, so C_0 is polynomial. At a nonzero root beta, `(1-theta*mu)C_0'(beta)=beta^(a-1)`, and C_0 has a simple zero. This proves the reviewed assertion, rather than assuming the nonlinear earlier sum vanishes.

Two scope repairs matter uniformly. Infinity allows **deg C_0<=a OR deg C_0=theta W**; H5's a=1 and at least two roots exclude the first alternative. Also `ord_0 C_0=a` is not automatic at general a: H=z^2(z-1)^2, theta=1, a=3, C_0=-z^2(z-1) gives the source z^2 but order two. The H5 a=1 simple-zero conclusion remains valid. Section 5.2's exhaustive placement classification is NOT used below: the second review left part of that enumeration conditional.

The integrated H5 note `r3-h5-decide-23-gpt-6-astra-pro-20260914.md`, sections 4–5 (main blob `7da54680d9f9670d499adde5b4cecadc74d7afa6`), proves the single Newton edge (12,30)->(2,0), the simple marked zero H'(0)!=0, and exact order 27. Combining its conclusion with section 5.1 excludes (4,1), whose order is 26. Hence **only (3,1) remains at H5 (2,3)**, under the same support/face hypotheses. This is a citation to the decision worker's theorem, not a second implementation of that worker's graph. No H5 all-row exclusion was present in that note when read.

## 9. An all-order primitive tower, not just the first sourced row

**Theorem 7 (uniform in the weights, source order, and all root multiplicities).** Let M,N be positive integers, E>=1, a>=1, Q!=0, and Theta=M+N-E>0. Suppose f,g belong to C[z,z^-1][[delta]], satisfy (19), and A=f(z,0) is a nonzero polynomial. Put U=f/A. For EVERY integer r>=0 define

    nu_r=(r-Theta)/M,  b_r(nu)=[delta^r]U^nu,
    Lambda_r=r+(Theta-r)/M>0,
    T_r=z^(a-1) A^r b_r(nu_r).

There is a Laurent polynomial P_r in C[z,z^-1] satisfying

    P_r'-Lambda_r (A'/A)P_r=T_r.                          (20)

All rational homogeneous solutions are retained; no generic rank is used. If each coefficient of f has z-degree <=L=deg A and z-order >=ell, one may use the finite bounds

    min(0,a+r*ell) <= ord_z P_r,
    deg_z P_r <= floor(max(a+r*L,Lambda_r*L)).              (21)

In a common-power corner A=H^m, M=mD, Theta=pa-q, equation (20) becomes

    P_r'-lambda_r (H'/H)P_r
       =z^(a-1)H^(mr)[delta^r](f/H^m)^((r/D-theta)/m),
    lambda_r=theta+r(m-1/D)>0.                            (22)

*Proof.* Work in the finite algebraic function field C(z,A^(1/M)), and set `sigma=delta f^(-1/M)`, with its uniquely defined formal inverse delta=delta(sigma,z). Let `Y=g f^(-N/M)` in these coordinates. The vector field `V_f=(Mf-delta f_delta)partial_z+delta f_z partial_delta` annihilates sigma and satisfies `V_f(f)=M f f_z`. Direct differentiation of Y converts (19) to

    partial_z Y|sigma=(Q/M) sigma^E z^(a-1)
                   f^(-Theta/M)/(1-delta f_delta/(Mf)).   (23)

For phi=f^(1/M), formal residue change of variable sigma=delta/phi gives the exact identity

    [sigma^r] B(delta(sigma))/(1-delta phi'/phi)
         =[delta^r] B(delta)phi^r.                        (24)

Here the prime on phi means delta derivative; (24) follows because the factor in its denominator cancels the identical factor in d sigma. It is a coefficient identity, not a convergence assertion. Thus `Y_(E+r)'=(Q/M)z^(a-1)A^nu_r b_r(nu_r)`. Moreover the same change of variable without the denominator gives

    Y_k=[delta^k]g f^((k-N)/M)(1-delta f_delta/(Mf)).

It follows that `C_r=(M/Q)A^(-nu_r)Y_(E+r)` is rational: its only fractional prefactor before cancellation is A^((E+r-N)/M)=A^(1+nu_r). Differentiating and setting P_r=A^r C_r gives (20). Each monomial of b_r uses at most r factors f_i/A; hence T_r is Laurent polynomial. At every nonzero root beta of A, a putative pole of P_r of order k has coefficient -(k+Lambda_r*ord_beta A), which cannot vanish. At any other nonzero point its derivative pole cannot cancel. Thus P_r has poles only at zero and infinity, proving the assertion for ALL r, with the full nonlinear coefficient b_r intact.

For (21), each product in T_r has degree <=a-1+rL and order >=a-1+r ell. If P_r has a negative order d at zero, d-Lambda_r*ord_0 A is nonzero, giving d>=a+r ell. At infinity a leading term of degree d gives coefficient d-Lambda_r L; therefore either d<=a+rL or d=Lambda_r L. This proves the bounds. The only homogeneous rational functions are c A^Lambda_r, when that power is rational; all such constants, including zero, remain. Substitution A=H^m proves (22). QED.

For an actual toric character with u=xi+delta^q, t=delta^-p z, the necessary P_r character is `p*j = p*a+r*(M-1) mod q` on each z-exponent j. Indeed `p*i+e=M mod q` on f_e, so b_r has character -r, A^r has character rM, and differentiation subtracts p. Averaging (20) in this finite character group gives the correct component without dividing a stratum. Reconstruction below still enforces every original mark.

The theorem advances beyond E: it gives the exact obstruction equations at E+1,E+2,..., including all earlier nonlinear contributions and proper-power resonances. It does NOT assert that their Laurent-polynomial solutions reconstruct a marked g automatically.

## 10. First post-source codimension and a retained two-ended F control

**Theorem 8 (a uniform linear-image calculation).** Let H have degree W, s distinct roots, and a simple root at zero. Let B>=b>=0 be integers, lambda=(B+2)/W not an integer, and s<=B-b+3. Then `P -> P'-lambda H'/H P` maps

    {P divisible by z^(b+1) rad(H/z), deg P<=B+2}
    injectively into span{z^b,...,z^B},

with image codimension s-2. Here rad(H/z) means the product over its DISTINCT nonzero roots. Proof: divisibility removes all finite denominators, the zero condition gives order >=b, and the leading degree B+1 cancels because lambda W=B+2. The kernel would be c H^lambda, not rational because zero is simple and lambda nonintegral. The domain has dimension B-b-s+3, against B-b+1 in the codomain. Conversely a polynomial solution for a forcing in that codomain must have the stated divisibility, zero order, and degree by the same local and infinity comparisons. QED.

At H5's surviving branch, D=3, E=13, Theta=2, m=2, and f_1=[delta]f lies in span{z^2,...,z^12}. Equation (22) at r=1 is

    P_1'-(7/3)(H'/H)P_1=-f_1/6.                          (25)

Theorem 8 gives codimension s-2, with 2<=s<=4. For **H=z(z-beta)^5, beta!=0, the map is onto**: every allowed f_1 passes (25). At r=2 the exponent nu_2 is zero, so the forcing vanishes and P_2=c H^4; this says nothing about whether its constant is allowed by the reconstructed g. These are genuine post-source statements, not an exclusion of the two-root face.

**Lemma 9 (both F faces, exact order 27, and all five periods coexist).** Set c=lambda=1 and H=z(z-1)^5. Write A_i=[z^i]((z-1)^2(z-4)/z)^6 and h_i=[z^i]H^2. A marked F with precisely these faces and initial H^2 is given by f_12=u^6(u-1)^30, and

    f_i=u^ceil(i/2)(u-1)^(3i-6)
              (h_i+A_i(u-1)^(18-i-ceil(i/2))),  2<=i<=11,
    f_i=A_i u^(12+2i),                                -6<=i<2.

Every exponent is within the original marked interval; the last term fixes the opposite face, the first fixes the finite face, and h_11=-10 gives exact order 27. For h=2,...,6, add `s_h u^7(u-1)^(28-3h)` to f_(11-h). This is one order above the finite face and strictly below the opposite face, and it preserves the lower u bound. Its leading coefficient is exactly U3's pivot b_(h+1,h-1). Thus P_h changes by (h/12)s_h, while every preceding period is unchanged. Successive choices give **all five P_h=0**, with zero strata retained and no saturation. This proves existence of such F-data, NOT of a G, endpoint constants, or an 18-row solution. Since its two-root H passes (25), neither that first post-source test nor these five periods by themselves finish the decision. QED.

## 11. Period dictionary and two different obstructions to a local-only proof

**Lemma 10 (coefficient dictionary, all corners at this scope).** Expand at z=infinity and t=infinity on consistent Puiseux branches, with deg_z f_e<=deg A. For nu_r=(r-Theta)/M,

    [z^-1]z^(a-1)[delta^r]f^nu_r
       =[delta^-q][t^-a]F^nu_r(xi+delta^q,t).              (26)

Proof: f^nu_r=delta^(r-Theta)F^nu_r and t=delta^-p z; the coefficient z^-a brings a factor delta^(pa), giving delta^(r+q). The uniform top-degree bound permits these finite Laurent coefficient extractions to commute. This is a coefficient identity; interpreting it as a geometric residue requires the appropriate ramification factor. No rationality assumption on an arbitrary fractional power is smuggled in.

At H5, nu_r=(r-2)/6. For r=3,4,5, (26) is exactly the finite-lambda residue of Phi_2,Phi_4,Phi_6 from U3 section 5. These are rational in u, regular at zero, so their residues equal the respective infinity coefficients P_2,P_4,P_6. For example r=3 has differential coefficient

    f_3/(6H^(5/3))-5f_1 f_2/(36H^(11/3))
                        +55f_1^3/(1296H^(17/3)).          (27)

Thus these three post-source residue tests are not three new independent periods. The odd-character P_3 and P_5 must STILL be imposed on both infinity sheets. A concrete warning is `omega=(u-lambda)^2 du/sqrt(B)=du/sqrt(u(u-lambda))`: it is regular at every finite point of the coefficient cover, but under u=lambda T^2/(T^2-1) it is -2 dT/(T^2-1), with residues -1,+1 at the two points over infinity. This is not an H5 solution, only a counterexample to inferring global exactness from finite-place residues.

There are also exact source controls against overinterpreting Theorem 7. For H=z(z-1)^5 and R=z(z-1)(z^2-7z/3+14/9), set C=-27R/14, f=H^2, g=H^3+delta^13 C/(6H^2). Then (19) holds with M=6,N=9,Q=1,a=1; P_0=C and all higher P_r may be zero. But g has a genuine pole at z=1. **An entire solvable polynomial primitive tower is not Laurent descent.**

Even local regularity at every order is not polynomial termination. For ANY integer D>=1 and E>4D, choose nonzero A,Q, put `b^2=A delta^(4D)+4Q delta^E/(3(4D-E))`, and choose the formal square root b=delta^(2D) times a unit. The pair

    f=(z-beta)^2+b,  g=(z-beta)^3+(3/2)b(z-beta)

has polynomial z-coefficients at every delta-order and satisfies (19) with M=2D,N=3D,a=1, because its left side is `(3/4)(4D b^2-delta (b^2)')=Q delta^E`. The binomial with nonzero constant term has simple nonzero roots, so b is NOT a polynomial in delta. This is a local post-resonance countercontrol, not the H5 marked two-faced system. It explains precisely why a proof that uses formal regularity alone cannot establish the required global finite completion obstruction.

## 12. Finite all-order reconstruction and the exact H5 handoff

**Theorem 11 (finite equivalent test; not a decision).** For a fixed marked toric stratum let deg_delta f<=B_F, the required deg_delta g<=B_G, and E<=B_F+B_G. Retain the entire original source marks and endpoint data. Equations (20) through `r=B_F+B_G-E`, together with the homogeneous pre-source coefficients of Y and the following reconstruction conditions, are equivalent to (19) for a marked g:

    Y_k'=0 (k<E), with every rationality/character-allowed constant;
    Y_(E+r)=(Q/M)A^nu_r P_r/A^r;
    g=[f^(N/M)Y(delta f^(-1/M),z)]_(delta<=B_F+B_G).

Require that its coefficients above B_G vanish and that those up to B_G obey the ENTIRE source-descent membership and both endpoint faces. Fractional/nonzero-root poles are forbidden by this membership, not by an assumption on the field extension. Keep every homogeneous solution of (20). Proof: (23)–(24) are invertible formal identities, so the reconstructed coefficients satisfy (19) through degree B_F+B_G. After the stated truncation and membership tests its left side has degree at most B_F+B_G; hence these are all equations. Conversely an actual marked solution supplies exactly these data by Theorem 7. The bounds (21) make each P_r search finite. QED.

For the H5 order-27 stratum, use f=delta^6 F(lambda+delta,delta^-3 z), g=delta^9 G(lambda+delta,delta^-3 z). The original upper u-degrees give B_F=24 and B_G=36; therefore **r=0,...,47**, not only r=0, is the finite tower. Pre-source Y is `1+c_3 sigma^3+c_6 sigma^6+c_9 sigma^9+c_12 sigma^12`; the simple marked root excludes the other rational pre-source constants. Higher homogeneous constants are still retained through the P_r. Require g_37,...,g_60=0, and for all remaining terms require that `G=delta^-9 g(delta,delta^3 t)` is polynomial in u=lambda+delta with exactly the original -9<=t-index<=18 bounds, all u-marks, and both prescribed faces. This includes the negative block, not just regularity at the nonzero roots of H.

Under the cited H5/U1 equivalence this is the SAME complete 18-row problem. In the original parametrization retain A_0,...,A_8,C_1,...,C_8 and the coupled D_1,...,D_5 of U3 (4), its exact source coefficient (5), all five periods, and all seven negative residual rows. The shared infinity equation remains (18) of the retained v1 note, on this SAME F,G, with its epsilon bounds 30,45; it is not a second independently chosen local solution. No constants are arbitrarily identified or discarded by replacing g with Y.

**Controller computation request, not a duplicate decision lane:** test Theorem 11 on the H5 worker's existing order-27 parameterization, first the angular family H=z(z-beta)^5. Use (20) as linear equations in P_r with bounds (21), keep all homogeneous kernels, then impose the exact reconstructed-g pole cancellation, degree cutoff, two endpoint faces, and U3's periods. Request either an exact characteristic-zero certificate at that stated stratum or a surviving parameterized remainder. Do not infer full H5 from this two-root family. The uniform replacement for the numbers 24,36,47 is the direct marked-set bound B_F,B_G,B_F+B_G-E; for W=6,m=2,n=3 the image calculation (25) is specific, whereas Theorems 7,8,11 and (26) are proved in their displayed generality.

## Round-4 validation and delivery

The old hard-coded keep set, `or True` test, and 590 arithmetic-padding checks are removed. The checker contains the restored definition-based two-root (5,7) residual/pivot computation, all 18 Laurent moment identities at two coefficient-cover points, both endpoint projections, the 64-column negative minor, actual slope enumeration, independent bilinear operator derivatives, the tower fixtures and a separate fixed-point inversion/composition oracle, nontrivial q=3 character checks, the image-rank tests, and the marked F/five-period construction checked by binomial multiplication and an independent Euler recurrence. It imports no project checker and makes no generic-row-manifest or full-system certificate claim. The original 608-check claim is withdrawn.

Run: 506 substantive checks PASS, exit 0, 3.882 seconds, SymPy 1.14.0, hard 55-second deadline. Predictions in the checker preceded its execution; no executed R4 prediction failed. The general-a order-at-zero countercontrol is a correction to a proposed uniform reading of the review, not a change to the valid H5 a=1 result. The restored round-3 auxiliary degree-one ansatz failure is recorded in the historical review and is not concealed by the new count. No Groebner basis or heavy CAS was run; the repository integration gate and an independent mathematical referee were NOT run here.

The initial delivery was an exported two-file package because no write action had been discovered. In the requested push follow-up, GitHub connector writes are available: the prepared note and checker are committed together on `worker/r3-h10-universal-endgame-gpt-6-astra-pro-20260914`, preserving the intervening continuation in the two retained files named in section 0. No protected branch is a write target. The original note was read through the connector and reproduced byte-for-byte before the listed repairs; its verified base Git blob is `43ab79e0f2e1646bae06d773f37e6b34639e67c2`. The controller owns integration and evidence promotion. The unchanged prepared checker was rerun before push: 506 checks PASS in 3.811 seconds; the repository-wide integration gate was not run.

## First gap (current)

**OPEN:** prove that no allowed f and retained constants pass the FINITE reconstruction/membership conditions of Theorem 11 on the remaining H5 slope-(3,1), order-27 stratum, and then establish the corresponding exclusion on every required corner. The all-order necessary tower itself and the first post-source test no longer stop at E, but Laurent descent and bounded global completion have not been excluded. Lemma 9 supplies genuine F-data surviving the five periods and both F faces; it does not solve the G rows. No step identifies this general Laurent reconstruction obstruction with (Res_j). Critical/regular branches or Theta<=0 branches outside Theorem 7's hypotheses also require their actual corner arguments; H9 is not silently used to delete them. Full JC2 is not proved by this delivery.

## Controls (current)

The checker explicitly runs the Abhyankar nonconstant bracket, genuine triangular automorphisms with transformed bracket -1, two-faced Jacobian-zero compositions, and a two-faced NON-Keller fixture for the complete Laurent pairing. The new exact-source rational tower control fails Laurent descent; the regular formal family fails finite termination; the F/period control is not claimed to possess G. Thus none is mislabelled a Keller counterexample. Completion f+alpha*w still lacks descent, the finite-row family lacks the fixed top, and the (32,48)/extreme-row defects remain nonzero under the injective chart; those four historical scripts were not re-executed here. No unsupported perfect-power conclusion, generic saturation, omitted zero constant, negative endpoint, or infinity sheet is used in the new proofs.
