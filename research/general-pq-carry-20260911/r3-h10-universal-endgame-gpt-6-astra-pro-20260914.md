# H10 under H9: automatic top primitives, the exact finite-place leading branches, and the equality operator

14 September 2026. GPT-6 Astra Pro. **OPEN: universal residual emptiness, even with H9 assumed.**
**AUTHOR PROOF, unreviewed**, of the statements proved below; no status promotion.
The new finite-place alternative is a common-power branch or an explicit critical Wronskian branch, not the polynomial-chart Key Lemma with its kernel suppressed.
At the H5 corner this gives 28 possible pole slopes for all coprime (m,n), and 27 necessary slope labels at (2,3) after the integrated U3 cut. Their equality systems are not excluded here.

## Working packet

TERMINAL CLAIM: packet `packets/r3-h10-universal-endgame.md`: under the universal pole lemma H9, exclude every marked atlas residual system by the top moment, leading valuation, and equality-order steps; identify the d=4 (Res_j) specialization exactly.
ESTABLISHED: U1 sections 2–7, H6 sections 2–3, H3 sections 3–6, finite moments sections 1–4; the reviewed general-m, equality-family, Fable pivot, and Astra dictionary notes at their stated scopes. H5 sections 3–6 and the newly integrated U3 sections 2–5 are used only with their explicit H5 support/face hypothesis, including its p=4m to p=6m rescaling.
FIRST GAP: exclude the rank-stratified equality equations (15) on every branch of Theorem 3, with both endpoint data and all marked coefficients retained. Already at H5 (2,3), the 27 labels in (17), the U3 conditions, and the Laurent infinity equation (18) have not been shown inconsistent.
FALSIFIER: a missing leading branch; a nonmonomial common-power initial form declared impossible without the nonzero source; a dropped negative row, character, mode, source term, or zero stratum; an actual supported solution with kappa nonzero.
FORBIDDEN INFERENCES: raw-atlas degree collapse implies the adapted polynomial hypotheses of H3; a primitive on the coefficient cover forces a single root; coprime m,n means coprime mW,nW; generic pivots are universal; the 27 labels are 27 proved nonempty strata; d=4 (Res_j) closes the atlas; a first-order obstruction closes all deformation orders.
CHECK: `check_r3_h10_gpt-6-astra-pro.py`; independent source derivatives, finite-binomial and recurrence powers, all 18 Laurent moments, both (5,7) roots with every surviving constraint, exact slope enumeration, the equality operator, and hostile controls. No project checker is imported.

## 0. Frozen scope and hypotheses

Base: `chris@00bccfb3d283f8450b05c0f2bdab99510fd2cc56`; main and chris agreed when compared. U3 was integrated during this work and was read at this pinned commit, not treated as unavailable.
All note references below are in this directory unless prefixed otherwise.
H9 is a hypothesis, not an output of this packet. In particular, its literal degree clause `deg_z F=m deg_z H` is not silently replaced by `deg_r F=m` after an adapted shift.
The H5 top-corner literal degree bound is already in its marked support; it does not turn its Laurent spectral polynomial of degree 6m into the depressed polynomial of degree m used at d=4.
For a general corner, retain U1's actual opposite endpoint `(ell,A_-(u))`, all divisor/rank strata, and its low-block compatibility equations. These data are NOT asserted to follow from the starting face. Where a two-projection normal form is used, its endpoint hypotheses are explicit.
The proofs in sections 1–4 actually need only these U1/marked inputs; hence they remain valid with H9 imposed. Additional constraints supplied by a stronger, precisely stated H9 must also be retained in (15).

## 1. The complete top-moment step on the raw atlas

Use H6's starting data `(rho,-h),(r0,s0),p(T)`, with rho>h>=1, r0>s0>=0, and distinct nonzero face roots. Put

    a=rho-h, W=rho*r0-h*s0, R(u)=u^r0 p(u^h),
    S=mW, T=nW, gamma=gcd(W,r0,e_1,...,e_t), v=W/gamma,
    x=u t^rho, y=t^-h, eta=R^(1/W), E=C(u,eta).             (1)

Here `T=nW` is a degree; the dummy argument of p will be denoted X below. Nonzero target scalings normalize the two leading coefficients to R^m and R^n and rescale kappa by their nonzero product. Then

    F=sum_(i=ell)^S f_i(u)t^i, f_S=R^m,
    J_(u,t)(F,G)=-h*kappa*t^(a-1), kappa != 0.              (2)

All f_i and the coefficients of G are polynomials in u by exact source descent. This remains true at negative t-indices. The high modes are ALL `F^(k/(m gamma))`, 0<=k<=n gamma, not just powers with denominator m.
On a U1 stratum with residual rows ell-1,...,S-2, define, for j=ell,...,S-1,

    I_j=[t^-1](G F_t F^(-j/S)), F/(R^m t^S)=U(t^-1),
    b_l(q)=[X^l]U(X)^q, b_l=0 for l<0.
    I_j'=h*kappa*eta^-j b_(a-j)(-j/S).                    (3)

The sign follows from `d_u Res_t(G F_t F^q)=-Res_t(F^q J_(u,t))`.
The pairing on residual rows is triangular with diagonal eta^-j; thus (3), together with U1's endpoint and membership conditions, is equivalent to those residual rows. In particular negative and zero indices cannot be deleted.
Formula (3) is finite: `l b_l=sum_(i=1)^l ((q+1)i-l)U_i b_(l-i)` and b_0=1. The top-source index is j=a, not invariably 2.

**Theorem 1 (rationalization and automatic top primitive).** Set `Z_j=eta^j I_j`. Then Z_j is rational in u and

    Z_j'-(j/W)(R'/R) Z_j=h*kappa*b_(a-j)(-j/S).             (4)

If the right side vanishes, I_j is zero unless v divides j; in the latter case it is an arbitrary constant. In particular this retains, rather than discards, the allowed integration constants.
Let the auxiliary face of H6 be `xy f(X)`, X=x^h y^rho. Its exact equation is

    (s0-r0) f p + a X f p' - W X f' p = p.                 (5)

With C(u)=u f(u^h), one has

    W C' - a(R'/R)C=-h,
    I_a=-kappa*W*C/eta^a + c_a,
    c_a=0 unless v divides a.                             (6)

*Proof.* Every coefficient of the binomial unit power is rational, so I_j is eta^-j times a rational function. Differentiating gives (4). The extension has degree v: after removing the common divisor gamma of the divisor orders, its Kummer equation is irreducible. Its automorphism eta -> zeta_v eta acts on I_j by zeta_v^-j. Its field of differential constants is C. This proves the assertion about homogeneous constants.
For (6), logarithmically differentiate R and compute
`W(f+hXf')-a(r0+hXp'/p)f=-h` using (5). Substitution in (4) at j=a proves the displayed primitive, including its sign. This is an identity in the full face parameters, not an extrapolation from two examples. QED.

Thus the highest-source primitive on the **raw atlas is already supplied by the auxiliary face equation**. It does not newly force the distinct roots of R to coalesce.
Equation (5) is the input furnished by H6 section 2 from the GGV auxiliary eigenpolynomial; the implication (5)->(6) is proved here, so no new literature hypothesis is concealed.
At any finite root xi of R, put mu=ord_xi R and alpha=mu/W. The polynomial C has a simple zero there. Indeed a pole of R'/R requires C(xi)=0, and a zero of order greater than one would make the left side of (6) vanish there.
Consequently `a alpha != 1`. If a alpha>1, I_a has the exact pole order `p_*=a alpha-1` and a nonzero coefficient. If a alpha<1, this primitive is regular on the cover. This is a useful pole statement, but not emptiness.

## 2. Why the adapted H3 residue argument remains correct

Keep H3's SEPARATE hypotheses: polynomial descent after the adapted shift, top form `(r w^b)^m`, `deg_r F=m`, coprime m,n, and b<=m+n. Its top r-row gives `[r^m]F=M(w)^m`, deg M=b, and `deg_r G=n`.
With `s=Mr+T0`, F is a monic depressed polynomial of degree m and

    J_(s,w)(F,G)=-kappa*(s+Mw-T0)^(b-2)/M^(b-1),
    A_(b-1)'=-kappa/M^(b-1),
    A_j'=0 for j>=b.                                      (7)

These follow by extracting r^-1 from `F^(-j/m)(r+w)^(b-2)`; at j=b-1 only its leading term contributes. For b>m the same top primitive occurs in the additional high-coefficient ODEs, not in an illicit m-1-only moment system. There are max(m-1,b-1) rows, including b-m high ODEs when b>m.
For completeness, if a nonconstant polynomial M and integer q>=1 have a rational primitive V of M^-q, then M has one distinct root. The case q deg M=1 has a nonzero simple residue and no primitive. Otherwise normalize V(infinity)=0. A root with qe=1 would itself have a nonzero simple residue and is impossible; otherwise its primitive has pole order qe-1; `V M^q` is a polynomial of degree one with a zero at every distinct root. Hence there is only one.
Applying this with q=b-1 proves `M=c(w-alpha0)^b` at H3's scope. The integer rational denominator in (7) is indispensable: (6) has neither that spectral variable nor that denominator in general.
At d=4, b=3, this gives `I_2=kappa/(5v^5)+constant`, v=w-alpha0, M=-v^3. The highest raw-atlas source at the same starting corner is I_3. These are different moments in different charts, not inconsistent formulas.

## 3. The leading valuation lemma and its actual kernel

Fix a finite root xi of R and the coordinate zeta=u-xi, choosing eta=eta0*zeta^alpha times a unit. Use ONLY the scalar change s=eta*t. This preserves the full Laurent projections and residues of U1; no polynomial-only Laurent-in-s equivalence is invoked.
Write

    F=s^S+sum_(i<S) D_i s^i, D_i=f_i eta^-i,
    lambda=max_(D_i!=0) pole_xi(D_i)/(S-i).                 (8)

Suppose lambda>0. Since f_i is regular and alpha>0, every tied index satisfies 1<=i<=S-1; negative indices and index zero are not tied. Define the monic initial polynomial f(z)=z^S+sum delta_i z^i and g=[f^(n/m)]_+.
The leading coefficient of the top-mode moment is

    M_j(f)=[z^-1](g f' f^(-j/S)),
    pole(I_j)<=(S+T-j)lambda.                              (9)

Equality at the bound occurs exactly when M_j is nonzero. This uses the actual Puiseux lattice, not integral pole orders in u: a tied coefficient has `pole(D_i)=alpha*i-k_i`, k_i=ord_xi f_i an integer >=0.
*Proof of the bound.* Assign weight S-i to D_i. A finite coefficient in the top-mode moment is homogeneous of weight S+T-j. Its top coefficient is obtained by retaining exactly the tied D_i. A lower high mode has strictly smaller weight because lambda>0.
For a negative G term `g_-k eta^k s^-k`, regularity of g_-k bounds its contribution by `(S-j-k)lambda-alpha*k`, strictly below (S+T-j)lambda; if S-j-k<0 that contribution is zero. Thus no negative mode was assumed absent. Integer exponents on a common ramified parameter give the integrality bridge. Original regularity of the constant G coefficient also forces g(0)=0. QED.

**Lemma 2 (correct no-gap lemma).** All M_1,...,M_(S-1) vanish iff

    f=H^m, g=H^n, deg H=W, H monic, H(0)=0.                (10)

*Proof.* The triangular moment/tail relation forces the first S-1 negative coefficients of f^(n/m) to vanish. Therefore the polynomial `m f g'-n f'g`, whose possible degree is at most S-2, is zero. Hence g^m=f^n. Coprimality of the ACTUAL m,n implies f=H^m and g=H^n. Conversely these powers give every displayed moment as a residue of an exact derivative; its possible logarithmic exponent is outside j<=S-1. Since f(0)=0, H(0)=0. QED.
This is NOT the conclusion f=z^S. Here gcd(S,T)=W. In the depressed degree-m polynomial chart W=1 and depression removes the linear translation; that special kernel argument cannot be imported at W>1.

**Theorem 3 (finite-place leading alternatives).** Set

    K0=W(m+n)-a, A0=mu(m+n)-1,
    lambda_*=(a*mu/W-1)/K0.                                (11)

Every positive-pole solution satisfies one of the following exact alternatives for its leading equations, with all leading marked conditions retained.

**Critical branch.** It has lambda=lambda_*>0 and `lambda+alpha=p/q=A0/K0` in lowest terms. The nonzero tied deficits S-i must be multiples of q. In the unnormalized toric variable of section 4 its initial polynomials satisfy

    D*(m f_0 g_0'-n f_0' g_0)=q h kappa*z^(a-1),
    D=Wp-q mu>0,
    g_0=[f_0^(n/m)]_+, f_0(0)=g_0(0)=0.                  (12)

Thus q>S-1 excludes this branch. Also ord_0 f_0+ord_0 g_0<=a; in particular a=1 excludes it. The equation includes ALL its coefficients, not merely one necessary quadratic.

**Common-power branch.** It has lambda>lambda_*, with the initial pair (10). Writing `lambda+alpha=p/q` in lowest terms, its possible labels and shapes are FINITE:

    1<=q<=W-1, gcd(p,q)=1, mu*q/W<p<=mu,
    H=z^W(1+sum_(l=1)^L h_l z^(-ql)), h_L != 0,
    1<=L<=min(floor((W-1)/q),floor(mu/p)).                  (13)

The remaining coefficient/face restrictions are imposed on this displayed initial pair, not discarded. A regular branch lambda<=0 must additionally be kept when a alpha<1; it is not an exclusion.

*Proof.* The source bound from (3), after s=eta t, is `a alpha+(a-j)lambda` for j<=a and zero for j>a. A nonzero leading M_j has derivative pole `(S+T-j)lambda+1`. If lambda>lambda_*, every such leading coefficient must vanish, giving (10). If p_*>0, the exact I_a pole gives lambda>=lambda_* and forces a nonzero M_a at equality. The exact toric substitution below gives (12), including its sufficiency for the initial equation, not for a lift.
For a tie with deficit d=S-i, regularity says `k_i=m mu-d(lambda+alpha)>=0`. Thus d is a multiple of q. The monic m-th root in (10) has the same deficit grid. Because H(0)=0, qL<=W-1. Its last coefficient produces a nonzero coefficient of H^m at deficit mqL, for which `k=m(mu-pL)>=0`. Hence pL<=mu, proving (13). Conversely (10), (13), and these leading marked bounds solve the homogeneous leading equations; they do NOT assert a lift through the sourced or subsequent rows. QED.

This is the exact positive finite-place leading alternative, rather than a numerical enumeration of all realizable corners. A complete atlas residual emptiness theorem, or a proof that every remaining label is realizable, is not claimed.

## 4. The equality-order step as an exact finite operator

For either label p/q of Theorem 3, put

    u=xi+delta^q, t=delta^-p z, D=Wp-q mu,
    F=delta^(-mD) Fhat(z,delta), G=delta^(-nD) Ghat(z,delta),
    E0=(m+n)D+q-pa=pK0-qA0.                                (14)

The hats are finite polynomials in delta with Laurent-polynomial coefficients in z. Their nonnegative delta degrees follow from (8), the complete high-mode bound, and regularity of the negative G coefficients. Negative z-indices at positive delta degrees remain present.
The leading coefficient of H in this unnormalized toric variable is the leading unit of R at xi, not necessarily one; this is just the constant rescaling of the monic H in (13). No untracked kappa normalization is made.
The determinant `d(u,t)/d(z,delta)=-q delta^(q-p-1)` gives EXACTLY

    delta J_(z,delta)(Fhat,Ghat)
      +D(m Fhat Ghat_z-n Fhat_z Ghat)
       =q h kappa delta^E0 z^(a-1).

Writing `Fhat=sum f_e(z)delta^e`, `Ghat=sum g_e(z)delta^e` gives every row

    sum_(b+c=e) [(c-nD) f_b' g_c+(mD-b) f_b g_c']
       =q h kappa [e=E0] z^(a-1).                         (15)

This is the requested equality-order system, not a polynomial-only approximation. Apply it to the SAME U1 parameterization, all endpoint constants, the H9 hypothesis, and all original marked coefficients. Keep every allowed e, including e>E0. The finite bounds are obtained directly from `mD+q deg f_i-pi` and `nD+q deg g_i-pi`.
All these rows together are equivalent to the original bracket on that marked stratum: the toric substitution is injective on the function field, and its displayed nonzero determinant gives the converse. It neither establishes polynomial descent nor replaces U1's membership equations; those are retained separately.
At order e the new unknowns f_e,g_e occur in the explicit linear operator

    L_e=(e-nD) f_0' g_e+mD f_0 g_e'
             -nD f_e' g_0+(mD-e) f_e g_0'.               (16)

All other summands of (15) involve strictly earlier orders. Ranks/minors of (16) must be stratified over H and the face parameters. No generic inverse, zero coefficient, resonant constant, or lower mode is removed.
On the common-power branch f_0=H^m,g_0=H^n, the image of this linear operator is divisible by H^(m-1). Since H is nonmonomial and has a nonzero root, the monomial forcing at e=E0 is not divisible by that factor. But the earlier-order nonlinear sum in (15) need not be divisible by it. Proving that its residue vanishes is the missing equality assertion, not a consequence of the linear divisibility.
The same warning follows from the direct identity `delta J=H^(m-1) J(H,m delta G-n H^(n-m) delta F)` at a pure common-power pair. It proves a first-order statement ONLY.
For fixed face parameters, the moment version is `delta I_j=Res_s(delta G F_s F^(-j/S)-delta F G_s F^(-j/S))`. Integration by parts proves it with the entire Laurent series retained. It supplies equivalent columns for the complete U1 pairing, including negative j; no Fable pivot formula is inferred from it on the atlas.

## 5. The H5 (3,5), d=6 calibration

H5's spectral variable v is called t here; v in (1) denotes the coefficient-cover degree. Here the corner label (3,5) is NOT the degree ratio: this section uses (m,n)=(2,3), with its H5 support/face hypothesis. In (1), rho=2,h=1,a=1,W=6, `R=B^3`, `B=u(u-lambda0)^5`, eta=sqrt(B), gamma=3, v=2, ell=-6,S=12,T=18.
Retain all nine lower/high constants A_0,...,A_8 and all eight negative-end constants C_1,...,C_8 in H5 (12). Its residual rows are -7,...,10 and its moments -6,...,11. The extra coupled constants D_1,...,D_5 of U3 are determined by, not independent of, those same endpoint data.
Formula (6) gives the UNIQUE allowed top moment

    I_1=kappa*N/sqrt(B),
    N=2u(u-lambda0)(2u-3lambda0)/(3lambda0^2).

There is no additive constant in this odd character. Also I_3,I_5,I_7,I_9,I_11 are zero; I_0,I_2,I_4,I_6,I_8,I_10 retain their constants. The six negative-index sources are retained. These statements do not contradict the existence of the displayed primitive.
At u=0 the lower u-exponent bound ceil(i/2) makes every D_i regular. At u=lambda0, mu=15, alpha=5/2, and p_*=3/2 forces a positive pole. The critical branch is impossible both by a=1 in (12) and by
`K0=6(m+n)-1`, `A0=15(m+n)-1`, `gcd(K0,A0)=1`, so q=K0>S-1. Indeed `5K0-2A0=-3` and K0=-1 modulo 3. This argument is uniform in coprime m,n, not just (2,3).
Therefore every positive finite-pole initial pair here is a common m-th/n-th power with the 28 possible labels `q<=5, gcd(p,q)=1, 5q/2<p<=15`. Its monic root is `H=z^6(1+sum h_l z^(-ql))` with `qL<=5, pL<=15`.
At (2,3), U3's reviewed strict cut is `ord_lambda0 f_11>=16`. It removes (p,q)=(15,1): the root cap would give H=z^6+h_1 z^5, h_1!=0, hence ord f_11=30-15=15. The remaining necessary labels are

    q=1: p=3,4,...,14;  q=2: p=7,9,11,13,15;
    q=3: p=8,10,11,13,14;  q=4: p=11,13,15;
    q=5: p=13,14.                                         (17)

There are 27. For each, `lambda=p/q-5/2`, `D=6p-15q`, and `E0=29p-74q>0`. The smallest E0 is 7 at (13,5); the largest is 332 at (14,1). These are exact integer labels, not a claim that every label survives the full period, support, or H9 equations.
U3 also requires its five periods P_2,...,P_6 and all remaining seven negative Jacobian rows. Its first sourced coefficient is `[t^-11]S_U3=-kappa*N/(12B^6)`, of pole order 29 at lambda0. Formula (15) must still account for precisely that source with those same constants. Nothing here replaces U3's nonunit-b problem by a unit-b argument.
At infinity, use epsilon=1/u and t=epsilon^2 z. The determinant is +1. With `F=epsilon^-12 Fbar`, `G=epsilon^-18 Gbar`, the second EXACT equality system is

    epsilon J_(z,epsilon)(Fbar,Gbar)
         +12 Fbar Gbar_z-18 Fbar_z Gbar
          =-kappa epsilon^31,
    Fbar(z,0)=[(z-c)^2(z-4c)/z]^6,
    Gbar(z,0)=[(z-c)^2(z-4c)/z]^9.                         (18)

The negative z-powers really occur. The polynomial-chart regularity-at-infinity Key Lemma therefore does not apply. At this end the marked upper epsilon degrees are 30 and 45 respectively, so all its coefficient equations are finite. They are imposed on the SAME global F,G as (15), not on independent local solutions.
A useful control is `K=L^3+t^6(B^3-u^18)`, `L=t^-1(u^2t-c)^2(u^2t-4c)`. Its source expression has both full prescribed faces. The pair F=K^2,G=K^3 has J=0 and `f_11=-36c u^19(u-lambda0)^15`; its finite initial pair is a nonmonomial common power and its infinity face is exactly (18). It satisfies the literal H5 degree clause, but not kappa!=0. Only the sourced equations, not an unqualified no-gap assertion, exclude it.

## 6. Exactly what becomes (Res_j) at d=4

Use the REVIEWED adapted-chart bridge and collapse, not a substitution guessed from (1). On the B16 family `(m,n)=(2j+1,3j+1)`, j>=2, the reviewed general-m leading theorem leaves the tied part
`F_tie=s^(2j+1)+delta v^-1 s^(j+1)+x delta^2 v^-2 s`, with both roots of `b_4(n/m)=0` retained, where `b_l(nu)=[t^l](1+t+x t^2)^nu`.
Fable proves (Piv_j) at both roots. The corrected definition of (Res_j) is over EVERY surviving post-pivot constraint, not only the nominal `[v^-1]I_i` rows; at (j,x)=(2,1/5) it includes `[v^-2]I_2`.
The equality-family Theorem 4.3 says that these constraints forcing `P_1=[v^-3]I_1` to vanish contradicts its required value kappa/3. The Astra dictionary proves, with its polynomial converse,

    (Res_j) <=> every corrected normalized GGV polynomial solution
                  at d_ODE=j+1 has mu_2=A'(0)=0.

It is mu_2, not merely mu_0. The corrected initial conditions and both mu_3 branches remain present. Thus on THIS d=4 family the claimed equality assertion is exactly the same (Res_j), not a newly weakened theorem.
No proved arrow identifies the whole atlas system (15) with that assertion. The additional common-power labels, the opposite-endpoint data, and (18) must not be hidden inside a reference to (Res_j).
As an independent control at (5,7), the checker builds the moments from `Res(G F_s F^(-i/5))`, solves only constant nonzero pivots, and retains c_6,c_4. At x=1/5 and 2/5 it finds kappa=7/625 and 42/625. On c_6!=0 the gcd of the complete residual polynomials after weighted normalization is 1; on c_6=0, P_1=0. Hence both fixed systems contradict kappa/3. This replays a control, not a uniform-in-j proof.
The raw-atlas critical calibration also matches: at (5,7), p/q=7/9 and f_0=z^20+z^11+xz^2. For g_0=[f_0^(7/5)]_+, the Wronskian is `-9x b_3(7/5)z^2` at both b_4 roots. Its raw kappa is `-x b_3`, with the sign appropriate to (12); it is not silently identified with the adapted normalization's kappa.

## 7. Validation and provenance

The checker passes 403 exact checks in 4.473 seconds, SymPy 1.14.0, with a 55-second deadline. All 18 Laurent derivative identities and both endpoint mode grids are tested against original source derivatives at exact coefficient-cover points. The source-defined negative minor has 64 nonzero pivots and eight retained constants. The two (5,7) roots are solved independently from the moment definitions, not by importing their stored certificates.
Finite tests support the universal proofs above; the integer proof of (13), the gcd proof at H5, and the exact operator derivation are not extrapolations from the tested range. The U3 period pivots are independently checked by perturbing their actual bivariate source slots.
Prediction deviation: the initial auxiliary probe incorrectly tried degree one at both calibration faces and found no solution; (5) requires degree two. The corrected quadratic probe and every other executed prediction passed. The first complete checker run passed 400 checks; the added source-defined period and infinity checks pass as well.
Required provenance, in addition to the packet and preamble:
`u1-universal-laurent-r4-gpt-6-astra-pro-20260914.md` §§2–7;
`h6-uniform-coverage-astra-20260914.md` §§2–3 (including its GGV auxiliary input);
`h3-uniform-corner-residual-opus-20260914.md` §§3–6;
`finite-moment-coordinates-all-m.md` §§1–4;
`h2ii-general-m-endgame-opus-20260914.md` §§3–6;
`h2ii-family-equality-endgame-opus-20260914.md` §§1–6, with both integrated corrections;
`h2ii-family-uniform-fable-20260914.md` §§1–4;
`h2ii-family-resj-astra-20260914.md` §§1–4;
`h5-laurent-d6-gpt-6-astra-pro-20260914.md` §§1,3–6;
`u3-h5-residual-23-gpt-6-astra-pro-20260914.md` §§2–5,7, including its integrated review limitations;
`docs/audits/b16-two-route-audit-20260914.md` §8, read from repository root.
Shell cloning failed DNS, including the follow-up retry. The original delivery was an offline two-file mail patch. In the follow-up the GitHub connector exposes Git-object and ref writes and is used to publish this checkpoint on the named worker branch, based on the same pinned chris commit. Only a verified remote commit/ref is a repository delivery; the earlier patch packaging hash is not a jc2 commit.
No repository-wide gate or independent review is claimed. Only the two worker deliverables are added; no dashboard, proof graph, or status file is edited.

## First gap

**OPEN under H9:** prove the sourced order e=E0 of (15), with all earlier and later rows, cannot be completed on every common-power or critical branch, while satisfying the actual U1 endpoint, character, and marked polynomial conditions. This requires a uniform rank/resonance and nonlinear equality argument; the factor in (16) alone is insufficient.
At H5 (2,3) the explicit remaining problem includes all 27 labels (17), U3's ord f_11=16,...,28 and five period conditions, the full 18 residual rows, and the shared Laurent infinity data (18). Their emptiness is NOT proved. No complete numerical classification of all atlas corners surviving these equality constraints is obtained.
At d=4 on the B16 family, the remaining equality assertion is exactly (Res_j) for every j and both roots. It is not claimed proved here; the fixed j controls are not progress on its uniform quantifier.

## Controls

The H5 common-power control keeps both faces but has J=0; the noncommuting two-faced fixture has J=(3/2)u K_t, not a nonzero constant. Neither is reported as a counterexample. The latter independently tests the entire moment pairing and the recovered two-ended projections of the SAME F.
The descended n=5 witness retains J=5r^2/8 despite vanishing positive w-rows. The (32,48) fixture retains J_11=486r^4. Both extreme roots retain their nonzero row-two defect. The finite-row family retains its full higher defect and fails the stipulated top form. These are replayed from their defining polynomials.
The completion term alpha*w pulls back to alpha/y and lacks polynomial descent. The Abhyankar pair has J(C,D)=C, not a nonzero constant; no coprimality assumption is manufactured from it. Genuine automorphisms retain the exact atlas multiplier, including rho-h-2=-1, and are not excluded for having Laurent poles.
Both (5,7) roots, every lower mode, all allowed integration constants, and H=alpha0=0 strata are retained. U3's nonunit-b quotient control shows why a polar root coefficient need not create a negative tail. The Euler terms and negative infinity face are checked explicitly. No fixed-case control, primitive, linear obstruction, or common-power factor is presented as the missing universal equality proof.
