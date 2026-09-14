# H10 under H9: automatic top primitives, the exact finite-place leading branches, and the equality endgame

14 September 2026. GPT-6 Astra Pro. **OPEN: universal residual emptiness, even with H9 assumed.**
Hypotheses throughout: H9, U1's exact source descent and retained endpoint data, and H6's stated face identity; every H5 specialization additionally assumes its full marked support and both prescribed faces, with kappa nonzero.
**AUTHOR PROOF, unreviewed**, of the new round-4 statements; no status promotion.
The leading alternative retains a common-power kernel and a critical Wronskian branch. Complete resonance subtraction supplies a global polynomial source primitive on every common-power branch with theta>0.
Sections 1-7 retain the round-3 record, with explicit corrections in section 8. The full nonlinear completion is not settled by a first sourced equation.

## Working packet

TERMINAL CLAIM: packet `packets/r3-h10-universal-endgame.md`: under the universal pole lemma H9, exclude every marked atlas residual system by the top moment, leading valuation, and equality-order steps; identify the d=4 (Res_j) specialization exactly.
ESTABLISHED: U1 sections 2-7, H6 sections 2-3, H3 sections 3-6, finite moments sections 1-4; the reviewed general-m, equality-family, Fable pivot, and Astra dictionary notes at their stated scopes. H5 sections 3-6 and U3 sections 2-5 are used only with their explicit H5 support/face hypothesis, including its p=4m to p=6m rescaling.
FIRST GAP: exclude the full marked nonlinear completions beyond the first sourced order, with both endpoint data, all eighteen H5 rows, the negative block, the five U3 periods, and the common infinity equation retained. H5's integrated exact-order-27 result removes slope four at (2,3); slope three remains to be decided.
FALSIFIER: a missing leading branch; a nonmonomial common-power initial form declared impossible without the nonzero source; a dropped negative row, character, mode, source term, or zero stratum; an actual supported solution with kappa nonzero.
FORBIDDEN INFERENCES: raw-atlas degree collapse implies the adapted polynomial hypotheses of H3; a primitive on the coefficient cover forces a single root; coprime m,n means coprime mW,nW; generic pivots are universal; the finite H5 labels are proved nonempty strata; d=4 (Res_j) closes the atlas; a first-order obstruction closes all deformation orders.
CHECK: `check_r3_h10_gpt-6-astra-pro.py`: definition-derived operator identities, the actual 28-label arithmetic filter, symbolic primitive controls, the full 18-by-18 moment pairing, the independent normalized Newton graph/path oracles, the full-face-preserving negative-period elimination, the infinity change of variables, and the stated hostile controls. It does NOT replay the complete nonlinear H5 decision or the (5,7) elimination. The old hard-coded keep set, tautological assertion, and 590 padding checks have been removed.

## 0. Frozen scope and hypotheses

Round-3 base: `chris@00bccfb3d283f8450b05c0f2bdab99510fd2cc56`. Round-4 inputs are pinned at `main@c09e592c695a7884689443c74babedc086824bd0`.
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

Whenever theta>0, C is polynomial. Every root beta of H is a simple root of C, with `C'(beta)=1/(1-theta*ord_beta(H))`; equality theta*ord_beta(H)=1 is impossible. Thus C is squarefree. For a=1 and nonmonomial H, degree comparison gives

    deg C = theta W,

a positive integer; the marked character grid also imposes `deg C = 1 mod q`. Section 8 supplies the full proof and the extra branch REQUIRED when a>1.

This sourced primitive is necessary and sufficient for the first sourced transverse equation, but not for the full nonlinear lift.

## 5. H5 (2,3): round-3 two-label remainder

The source-primitive arithmetic applied to the 28 common-power slopes leaves

    (p,q)=(3,1),(4,1),(8,3),(13,5),(14,5).

The source equation excludes (14,5). The exclusions of (8,3) and (13,5) are exactly Corollary 6 of the retained `r3-h10-universal-endgame-gpt-6-astra-pro-20260914-v1.md`, using its Theorems 4-5. They are NOT consequences of the primitive arithmetic. Those reviewed proofs remain live citations, not deleted claims.
Thus round 3 left the necessary list (3,1),(4,1). Neither label was an existence statement. The integrated H5 order-27 theorem, imported in section 8, now removes (4,1).

### 5.1. The slope-four branch

For p/q=4, theta=1/3 and deg C=2. The primitive equation forces, up to a nonzero scalar and the marked root at zero,

    H=z^(6-L)(z-beta)^L,  L=1 or 2,

with beta nonzero. The L=3 case has no nonzero sourced primitive. The normalized primitive is

    C=3 z(z-beta)/((3-L) beta).

The H5 degree-34/u^6 marking then forces

    ord_(u=lambda) f_11 = 26.

### 5.2. The slope-three branch

For p/q=3, theta=2/3 and deg C=4. The round-3 source test lists multiplicity partitions

    (5,1), (4,2), (4,1,1), (3,2,1), (3,1,1,1), (2,2,2).

Every placement of the marked zero must be retained. The full classification was only conditionally reviewed; none of the new results below assumes its completeness.
For four distinct roots, after fixing r_0=0,r_1=1,r_2=X,r_3=Y and w_i=3-2mu_i, the primitive condition gives

    w_2(w_2+w_3)X^2 + 2w_1w_2 X + w_1(w_1+w_3)=0,
    Y=-(w_1+w_2 X)/w_3,

with zero coefficients and collisions checked separately. Then

    C=3 z(z-1)(z-X)(z-Y)/(w_1(1-X)(1-Y)).

The old central-triple-zero example H=h_0 z^3(z^3-beta^3) has vanishing z^5 coefficient and gives the order-28 candidate. H5's later simple-marked-zero theorem excludes it. It is not necessary to complete the old partition list to use that theorem.

### 5.3. Consequence at the round-3 scope

The first sourced tests alone permitted f_11 orders 26,27,28. The integrated H5 exact-order-27 theorem is strictly stronger and supersedes that necessary superset.

## 6. Shared infinity end

At infinity use epsilon=1/u and the H5 rescaling t=epsilon^2 z. With `F=epsilon^-12 Fbar`, `G=epsilon^-18 Gbar`, the exact equation is

    epsilon J_(z,epsilon)(Fbar,Gbar)
         +12 Fbar Gbar_z-18 Fbar_z Gbar
          =-kappa epsilon^31,

with Fbar(z,0)=[(z-c)^2(z-4c)/z]^6 and Gbar(z,0)=[(z-c)^2(z-4c)/z]^9. Negative z-powers occur, so the polynomial-chart regularity-at-infinity Key Lemma does not apply. This system is imposed on the SAME global F,G as the finite-place systems, not on independently chosen local completions.
All marked F coefficients, endpoint constants, U3 periods, eighteen middle rows and negative-block membership conditions remain mandatory.

## 7. d=4 specialization

On the audited B16 d=4 polynomial family the opposite-endpoint Laurent block disappears after its descent bridge, W=1 in the depressed polynomial spectral variable, and the common-power kernel collapses to the tied configuration used in the reviewed equality-family notes. The complete next-order reduction is exactly the existing `(Piv_j)+(Res_j)` system. The reviewed dictionary identifies `(Res_j)` with normalized GGV coefficient rigidity at d_ODE=j+1; both leading roots and every post-pivot constraint are retained. See the retained v1 note, section 6, for the precise statement and the exceptional (5,7) constraint.
Therefore the B16 specialization is (Res_j); no proof identifies the entire Laurent atlas with it.

## 8. Round 4: repaired source theorem, and a genuine a>1 exception

**Provenance.** Both reviews `controller-uniform/reviews/r3-h10-universal-endgame-astra-opus.md` and `...-opus-2.md` were read. The retained v1 note is the source for Theorems 4-5 and Corollary 6. The argument below adopts the second referee's complete resonance-subtraction proof, rather than the former one-sentence assertion. H5's `r3-h5-decide-23-gpt-6-astra-pro-20260914.md`, sections 3-5, proves the simple marked zero and exact order 27 under the full H5 hypotheses. Together with section 5.1 this excludes slope four at (2,3), without doing the H5 worker's remaining decision.

**Theorem 7 (all corners; corrected zero/degree alternatives).** On a common-power branch put E=(m+n)D+q-pa>0 and theta=(pa-q)/D>0. There is a polynomial C satisfying

    C' - theta*(H'/H)*C = z^(a-1),             deg C = a mod q.       (19)

At each nonzero root beta of H it has a simple zero, and
`C'(beta)=beta^(a-1)/(1-theta*ord_beta(H))`; a zero denominator excludes the branch. At zero, writing r=ord_0 C and mu_0=ord_0 H, one has

    1<=r<=a; either r=a and theta*mu_0!=a,
    or r=theta*mu_0 is an integer in {1,...,a-1}.                    (20)

Always deg C>=a and deg C belongs to {a,theta W}. If H has a nonzero root and deg C=a, the second, resonant alternative of (20) is NECESSARY. In particular a=1 forces deg C=theta W>1; the low-degree branch cannot then occur.

*Proof.* Set u=xi+delta^q, t=delta^-p z, F=delta^-mD Fhat and G=delta^-nD Ghat. Direct differentiation gives

    O(Fhat,Ghat)=delta*J_(z,delta)(Fhat,Ghat)
                +D*(m Fhat Ghat_z-n Fhat_z Ghat)
                =q*h*kappa*delta^E*z^(a-1).                       (21)

The operator is linear in its second argument. The series `delta^e Fhat^((nD-e)/(mD))` is an EXACT homogeneous solution. Starting with Fhat^(n/m), subtract each nonzero rational homogeneous leading coefficient successively at all integer orders e<E. Its scalar equation is `D H v'+(e-nD)H'v=0`, so it is c H^(n-e/D); rationality is required, not presumed. Whenever its leading power is rational, the binomial unit expansion makes the whole subtracted series rational. All admissible constants and zero strata are retained. There are only finitely many orders before E.
The remainder delta^E w+... satisfies
`m H^(m-1)[D H w'+(E-nD)H'w]=q*h*kappa*z^(a-1)`.
Setting C=mD H^m w/(q*h*kappa) gives (19). A pole of C of order k at a root of multiplicity mu has nonzero leading coefficient -(k+theta*mu)c in the left side; away from H its coefficient is -kc. Thus no finite pole exists and C is polynomial. At a nonzero root its zero must be simple by comparing orders with the nonvanishing source; comparison of constants gives the stated derivative. At zero comparison of the first nonzero term gives (20); r>a cannot produce the required order a-1. At infinity a polynomial of degree d has left-side degree at most d-1, with leading coefficient proportional to d-theta W. Hence d>=a, and d>a requires d=theta W. If r=a and H has another root, d>a.
Finally the original descent grid is invariant under (delta,z)->(zeta delta,zeta^p z), zeta^q=1. At delta-order e, p times a z-exponent is congruent to mD-e for Fhat and nD-e for Ghat. Each nonzero subtracted mode inherits the character of its leading coefficient; its binomial unit is invariant. Thus p times every C-exponent is congruent to (m+n)D-E=pa-q modulo q. Since gcd(p,q)=1, all exponents of C equal a modulo q. QED.

**Exact control for the low-degree branch.** Take a=2,W=3,mu=2,p=q=D=1, theta=1,

    H=z(z-1)^2, C=-z(z-1), R(u)=u(u-1)^2, A(u)=u(u-1).

Then C'-(H'/H)C=z and 3A'-2(R'/R)A=-1. The latter is H6's displayed face identity for rho=3,h=1,(r0,s0)=(1,0), p(T)=(T-1)^2, auxiliary f(T)=T-1. The common-power label and its caps are also satisfied. Here deg C=a=2, theta W=3 and ord_0 C=1, not a. This is a counterexample to deriving the high-degree alternative from those identities alone, NOT a Keller pair, nor a claim that all remaining GGV corner-admissibility conditions hold. For example m=2,n=3 gives E=4>0. A stronger atlas hypothesis may eliminate this datum, but must be used explicitly.

## 9. Uniform constant-source Newton paths: no degree-ratio parameter

**Theorem 8 (every a=1 corner, every coprime m,n).** Let the actual descended Laurent pair satisfy J_(u,t)(F,G)=-h*kappa, with coefficients regular at a finite place xi, kappa nonzero, and top rows R^m t^(mW), R^n t^(nW). Put mu=ord_xi R and assume mu>W. These are hypotheses on the full pair, not on a truncated moment prefix. Its pole Newton path for wt(u-xi)=1, wt(t)=-w, w>1, after dividing F's vertices by m and G's vertices by n, is one and the same path of INTEGER vertices

    (W,mu)=(L_0,K_0) -> ... -> (L_s,K_s),
    W>=L_0>...>L_s>=1, mu>=K_0>...>K_s>=0, K_s<=L_s.     (22)

Slopes strictly decrease. Every edge (L,K)->(l,k), of reduced slope p/q>1, obeys the following conditions, independent of m,n. Put D=Lp-Kq. Then D>0, q divides L-l, and there is a partition d=r_1+...+r_t of d=(L-l)/q such that

    N=L(p-q)/D is an integer >=2, N=1 mod q,
    N*l != L, N*r_i != L for every i, 1+q*t<=N.           (23)

Consequently the absence of a path in this finite graph excludes the whole corner at this finite place for ALL coprime m,n. Keeping a path asserts only necessity, not a nonlinear completion. The extra true inequality (m+n)D>p-q has deliberately been omitted from the graph; omission enlarges it and removes the last degree-ratio parameter.

*Proof.* Write P(w),Q(w) for the least weights of F,G. When both are negative, all monomials of their initial forms have positive t-exponent, since coefficient vanishing orders are nonnegative. The Jacobian valuation gives P+Q<=1-w. Equality would make the leading angular Jacobian a nonzero constant, although both initial polynomials vanish at z=0 and hence their angular Jacobian is divisible by z. Thus P+Q<1-w and the initial bracket vanishes.
On an interval with monomial initial forms delta^K t^L and delta^H t^J, this says KJ=LH, so Q/P is constant. At large w the top rows give Q/P=n/m. Continuity propagates the ratio across every break while the weights are negative. This region cannot end at w_0>1: continuity would give P=Q=0 there, contradicting P+Q<=1-w_0<0. Thus it covers every w>1. Coprimality implies that the corresponding vertices of F and G are respectively m(L,K), n(L,K) with L,K integers. At a break, vanishing of the angular bracket gives m f g'-n f'g=0. Unique factorization over C[z] gives f=H^m,g=H^n up to nonzero constants, with H having extreme exponents L,l, both positive. The last vertex must have K<=L; otherwise its weight becomes positive before w reaches one. Positive decreasing slopes give the strict coordinate inequalities in (22).
Write H=z^l P(z^q) with deg P=(L-l)/q and P(0)!=0. Theorem 7, applied to this edge (its proof uses only the actual Jacobian), supplies a polynomial C with C'-(p-q)H'C/(D H)=constant nonzero. Since a=1, all distinct roots of H are simple zeros of C and deg C=N=L(p-q)/D>=2. The character gives N=1 mod q. If the distinct roots of P have multiplicities r_i, H has 1+q*t distinct roots and multiplicities l at zero and r_i at every root in the i-th nonzero orbit. The no-resonance and root-count conditions are exactly (23). Every coefficient-zero stratum is covered by a shorter edge or partition. No negative coefficient was discarded from the actual pair. QED.

**Corollary 9 (H5 for every coprime m,n).** Under H5's full support and faces for the actual pair, W=6,mu=15,a=1 at u=lambda. The graph (22)-(23), with NO bound involving m+n, has exactly one terminal path:

    (6,15)->(1,0), slope 3.                              (24)

Hence the pole polygons of F and G are respectively the single edges
`(6m,15m)->(m,0)` and `(6n,15n)->(n,0)`. In particular

    ord_lambda f_i >= 3i-3m (i>m), f_m(lambda)!=0,
    ord_lambda g_j >= 3j-3n (j>n), g_n(lambda)!=0.         (25)

The common degree-six face has a SIMPLE marked zero. Slopes 4,8/3,13/5 are excluded uniformly in the degree ratio, not merely at (2,3).

*Finite proof after the uniform reduction.* The nine first edges and all possible lower-slope successors reachable from them are listed below. Every successor not listed is forbidden by (23). The tests range only over 1<=l<L<=6 and 0<=k<K<=15; no degree-ratio bound or sample is used.

| First endpoint | First slope | N | Possible later vertices before weight one |
|---|---:|---:|---|
| (1,0) | 3 | 4 | terminal |
| (1,2) | 13/5 | 16 | none |
| (2,3) | 3 | 4 | none |
| (3,6) | 3 | 4 | none |
| (3,7) | 8/3 | 10 | (1,2), then none |
| (4,7) | 4 | 2 | (2,3), then none |
| (4,9) | 3 | 4 | (1,2), then none |
| (5,11) | 4 | 2 | (1,2) or (2,4), then none |
| (5,12) | 3 | 4 | (1,2) or (3,7); the latter goes to (1,2) |

Only (1,0) has K<=L. This table is a complete finite certificate for the normalized graph. The checker independently enumerates every edge on all 96 vertices using rational slopes/partitions and integer determinants/ordered compositions, and independently traverses the paths by DFS and BFS. Restoring m,n merely multiplies the already proved vertices, so this is not finite-case extrapolation. At (2,3) it reproduces H5 sections 3-4. What has been removed is that proof's apparent dependence on the 2:3 ratio and its m+n=5 bound. The source-soluble face H=z(z-1)^5 is retained as a control; (24) is NOT emptiness.

For a different a=1 corner, replace (6,15) by (W,mu) and use the same finite graph with that initial vertex. For a>1 the angular equality can be nonzero despite both initial polynomials vanishing at zero, and Theorem 7 admits its low-degree resonance. Neither argument is silently extended to that regime.

## 10. Uniform period elimination preserving the whole finite face

**Theorem 10 (every H5 m>=2; the full F markings retained).** Fix c*lambda!=0, the H5 support and both F faces, and ANY F with the finite Newton edge of Corollary 9. Keep its entire finite initial polynomial H^m fixed, including every zero coefficient. The 3m negative-source periods are

    P_h=[z^(h+1) epsilon^(h-1)]U^(h/(6m)), 1<=h<=3m,
    F=u^(6m) z^(-6m) U(z,epsilon), epsilon=1/u, z=(u^2 v)^(-1),
    [z^0]U=(1-lambda epsilon)^(15m),
    U(z,0)=(1-6cz+9c^2z^2-4c^3z^3)^(3m).                (26)

P_1=0 identically. There is a triangular polynomial construction replacing F by F* such that all P_2,...,P_(3m) vanish, while preserving the full support, BOTH prescribed F faces, every negative F row, the rows f_m, f_(6m-2), f_(6m-1), f_(6m), and the entire finite initial polynomial. Every pivot is the nonzero rational h/(6m); no coefficient stratum is saturated away.
This construction does NOT keep an already specified G or its Jacobian fixed. It proves that periods alone cannot exclude a prescribed surviving face; it does NOT solve any missing G row or the simultaneous two-endpoint problem.

*Why these are all the negative-source periods.* The exact Laurent moment identity gives I_-h'=kappa*Phi_h with Phi_h=Res_v F^(h/(6m)). Its coefficient cover is C(u,sqrt B), B=u(u-lambda)^5. In a binomial term of depth h+1 the order at u=0 is at least h/2-sum floor(r_i/2), where sum r_i=h+1. This is >=0 for even h and >=-1/2 for odd h, so Phi_h du is regular on the cover above zero. This uses h<=3m, so every contributing f_(6m-r_i) has positive index and its required u-divisibility applies. At lambda, an odd-character differential has only even powers in sqrt(u-lambda), hence no residue. For even h it is rational in u and its only possible finite residue is at lambda, opposite the infinity residue. The cover is rational via t^2=u/(u-lambda), with u=lambda*t^2/(t^2-1); it has two unramified points above infinity. In odd character those residues are opposite. Therefore, for every h in the entire range, Phi_h has a primitive on this cover iff its chosen infinity residue vanishes. Direct substitution gives Phi_h=u^(h-2)[z^(h+1)]U^(h/(6m)), proving (26). This is U3 section 5's proof rederived for every m, not a fixed-case extrapolation. Since (1-6cz+9c^2z^2-4c^3z^3)^(1/2)=(1-cz)sqrt(1-4cz), its z^2 coefficient vanishes and P_1=0.

*Construction.* For h=2,...,3m set

    i=6m-h-1, A=ceil(i/2)=3m-floor((h+1)/2),
    K=3i-3m=15m-3h-3, D_h=2+floor((h+1)/2),
    Delta_h f_i=u^A (u-lambda)^K (u^(D_h)-lambda^(D_h)),   (27)

and change no other row. Its degree is 18m-3h-1, exactly h-1 below the allowed top u-degree 6m+2i. It obeys the lower u-divisibility, and its lambda-order is K+1 because lambda!=0. Thus it changes neither the opposite face nor the coefficient on the finite Newton edge. Here i>=3m-1>m and i<=6m-3, so all the named rows and the negative endpoint remain unchanged. In U the change is exactly

    Delta_h U=z^(h+1) epsilon^(h-1)
       (1-lambda epsilon)^K (1-lambda^(D_h) epsilon^(D_h)).        (28)

P_l for l<h cannot see this z-degree. In P_h only the first binomial term can see it, and only the constant term of U's remaining factor contributes at epsilon^(h-1). Thus adding s_h Delta_h F changes P_h by precisely (h/(6m))*s_h. Choose s_h=-(6m/h)P_h of the current F, successively. This sets all periods to zero and leaves all previous ones zero. The procedure is polynomial in the free coefficients and parameters, with only nonzero rational denominators; it treats every zero stratum. QED.

At (2,3) this imposes exactly the FIVE periods requested in the packet, on a SINGLE global F, without disturbing H5's order-27 face:

| h | changed row | Delta_h f_i | period pivot coefficient |
|---|---:|---|---:|
| 2 | 9 | u^5(u-lambda)^21(u^3-lambda^3) | [u^29]f_9 |
| 3 | 8 | u^4(u-lambda)^18(u^4-lambda^4) | [u^26]f_8 |
| 4 | 7 | u^4(u-lambda)^15(u^4-lambda^4) | [u^23]f_7 |
| 5 | 6 | u^3(u-lambda)^12(u^5-lambda^5) | [u^20]f_6 |
| 6 | 5 | u^3(u-lambda)^9(u^5-lambda^5) | [u^17]f_5 |

**Exact full-F control.** The checker constructs every row -6,...,12 with c=lambda=1, finite face H^2 for H=z(z-1)^5, both prescribed F faces, and all Newton cuts. It then applies (27), using independently implemented bivariate binomial powers and an Euler recurrence. All five periods vanish on that same global supported F; all negative F rows and f_11 remain byte-for-byte the same symbolic polynomials. In particular f_11=u^6(u-1)^27(-36u+26). This is an F-only control, not an asserted Keller solution; no G was constructed.
The exact successive repair scalars are -12774, 2611485/2, -332981558/3, 336050107951/36, -6911242582982/9. They are computed, not inserted as expected answers. The final independent replay re-extracts U from the repaired polynomials, rather than trusting the accumulated period coordinates.

**Coordination and next joint obligation.** The simultaneous companion `r3-h10-universal-endgame-gpt-6-astra-pro-20260914-newton.md` at cdfa3af proves the exact all-m order 15m-3; its files and checker are preserved unchanged by merge 0440d6c. Theorem 10 now supplies a legal period-elimination coordinate slice for the H5 worker and for every m on this corner. On that slice the WHOLE G, its positive-part marked membership, both sets of endpoint constants, all eighteen residual rows at (2,3), and the shared infinity equation of section 6 must still be imposed together. Solving the periods has not made those constraints identities. The fixed-system decision belongs to the H5 worker; this uniform coordinate theorem neither duplicates that decision nor imports an unmerged certificate.

## First gap

The surviving H5 slope-three face has not been excluded with its full nonlinear rows, five periods, negative block and shared infinity equation. The uniform Newton path now reduces H5 to this single slope at every coprime degree ratio, and Theorem 10 solves all negative-source periods while keeping its F faces. Neither step excludes the simultaneous nonlinear F,G completion or the arbitrary-corner endgame. The a>1 resonant alternative (20) must also be retained in any universal proof.

## Controls and validation

The completion control lacks exact source descent; the finite-row control violates the fixed leading form; the near-Keller and extreme-row controls have their recorded nonzero defects. No new conclusion is inferred from those incomplete systems. The checker directly differentiates the Abhyankar pair and triangular automorphisms, and retains the H5 common-power zero-Jacobian control. The latter is not excluded without kappa!=0. Both d=4 roots and their old elimination are cited from v1, not claimed rerun here.
Predictions were recorded before computation. The a>1 low-degree example and the definition-derived identities pass. The previous padded check count is withdrawn; only the current checker's printed, substantive tests count. The source repair passed 32 tests in 4.610 s; the normalized graph continuation passed 37 in 4.495 s; the period-lift continuation passed 68 in 5.340 s. All new mathematical predictions matched the exact probes; no Groebner computation was used. The repository-wide integration gate is the controller's responsibility and has not been run in this connector-only worker.
