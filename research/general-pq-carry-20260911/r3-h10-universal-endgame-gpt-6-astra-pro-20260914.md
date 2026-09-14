# H10 under H9: automatic top primitives, the exact finite-place leading branches, and the equality endgame

14 September 2026. GPT-6 Astra Pro. **OPEN: universal residual emptiness, even with H9 assumed.**
**AUTHOR PROOF, unreviewed**, of the statements proved below; no status promotion.
The leading alternative retains a common-power kernel and a critical Wronskian branch. Complete resonance subtraction now supplies a GLOBAL polynomial source primitive on every common-power branch with theta>0.
At H5 this reduces 28 leading slopes to FOUR uniformly in coprime (m,n); at (2,3), combined with the previous local exclusions, only TWO remain, with the exact root configurations in section 5.2. The f_11 orders reduce to 26,27,28. Their marked nonlinear completion, and universal emptiness, remain open.

## Working packet

TERMINAL CLAIM: packet `packets/r3-h10-universal-endgame.md`: under the universal pole lemma H9, exclude every marked atlas residual system by the top moment, leading valuation, and equality-order steps; identify the d=4 (Res_j) specialization exactly.
ESTABLISHED: U1 sections 2–7, H6 sections 2–3, H3 sections 3–6, finite moments sections 1–4; the reviewed general-m, equality-family, Fable pivot, and Astra dictionary notes at their stated scopes. H5 sections 3–6 and the newly integrated U3 sections 2–5 are used only with their explicit H5 support/face hypothesis, including its p=4m to p=6m rescaling.
FIRST GAP: exclude the rank-stratified equality equations on every surviving branch of Theorem 3, with both endpoint data and all marked coefficients retained. At H5 (2,3), only (3,1) and (4,1) with the explicit root configurations below remain after the sourced polynomial-primitive test; the U3 conditions and shared infinity equation still have to be imposed on their full nonlinear completions.
FALSIFIER: a missing leading branch; a nonmonomial common-power initial form declared impossible without the nonzero source; a dropped negative row, character, mode, source term, or zero stratum; an actual supported solution with kappa nonzero.
FORBIDDEN INFERENCES: raw-atlas degree collapse implies the adapted polynomial hypotheses of H3; a primitive on the coefficient cover forces a single root; coprime m,n means coprime mW,nW; generic pivots are universal; the finite H5 labels are proved nonempty strata; d=4 (Res_j) closes the atlas; a first-order obstruction closes all deformation orders.
CHECK: `check_r3_h10_gpt-6-astra-pro.py`; independent source derivatives, finite-binomial and recurrence powers, all 18 Laurent moments, both (5,7) roots with every surviving constraint, exact slope enumeration, the equality operator, and hostile controls. No project checker is imported.

## 0. Frozen scope and hypotheses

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

Let the common-power initial form be H^m,H^n and choose a local parameter delta at the coefficient-place root. After all homogeneous resonances of smaller delta-order are subtracted, the first sourced transverse equation at order e takes the form

    D H V' + (e-nD) H' V = K,
    V=m g_e-n H^(n-m) f_e,

up to the harmless common factor H^(m-1), where K is the sourced monomial. This factorization is the exact equality-order operator. It retains every homogeneous resonance: a rational homogeneous mode corresponds to a solution of the associated homogeneous Euler equation and is subtracted before the sourced order.

For the H5 first Laurent calibration, set a=1 and write the sourced equation after normalizing constants as

    C' - theta (H'/H) C = 1,
    theta=(p*a-q)/D.

Whenever theta>0, C is polynomial. Every root of H is then a simple root of C, because substituting the root into the equation gives C' =1 there. Thus C is squarefree even when H has repeated roots. Degree comparison gives

    deg C = theta W,

which must be a positive integer; the H5 marked character grid also imposes the congruence `deg C = 1 mod q`.

This sourced primitive is necessary and sufficient for the first sourced transverse equation, but not for the full nonlinear lift.

## 5. H5 (2,3): exact two-label remainder

Apply the preceding source-primitive arithmetic to the 28 common-power slopes supplied by the marked H5 support. Before using U3, the source condition leaves only

    (p,q)=(3,1),(4,1),(8,3),(13,5),(14,5).

The simple-root sourced equation excludes (14,5). U3/local equality exclusions remove (8,3) and (13,5). Therefore every H5 (2,3) solution with kappa!=0 must lie on exactly one of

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

Therefore: **at d=4 the atlas equality-order remainder reduces exactly to `(Res_j)`; on the full Laurent atlas it does not.** The H5 calibration above is the explicit counterexample to treating that dictionary as universal.

## First gap

OPEN: exclude the full marked nonlinear completions of the two H5 (2,3) sourced branches `(p,q)=(3,1),(4,1)`, and then prove the corresponding exclusion uniformly on every atlas corner. The first unsupported implication is that the sourced polynomial-primitive classification plus U3's periods and the shared infinity equations force inconsistency. No such all-order theorem is proved here.

## Controls

The completion control still fails exact source descent and is not discarded by Laurent regularity. Max's finite-row family violates the fixed leading form, so no finite-row truncation is inferred from it. The near-Keller and extreme-row controls retain their recorded nonzero defects. Jacobian-zero compositions survive the homogeneous common-power equations and are excluded only by the nonzero sourced equation, exactly as required. Genuine triangular automorphisms retain the correct transformed nonzero bracket and are not excluded merely for Laurent poles. The Abhyankar eigen-Jacobian pair has nonconstant bracket; no perfect-power claim is inferred from it. The H5 full-face composition control realizes a nonmonomial common-power initial form with kappa=0 and therefore tests the necessity of the sourced equation.

Checker: 608 exact checks on the final continuation; all listed predictions after the initial auxiliary-degree correction matched. No Groebner basis, modular proof, msolve, or numerical emptiness inference was used.
