# H10 under H9: global source primitives and the exact two-label H5 remainder

14 September 2026. GPT-6 Astra Pro. **OPEN: universal residual emptiness, even with H9 assumed.**
**AUTHOR PROOF, unreviewed**, of the statements proved below; no status promotion.
The leading alternative retains a common-power kernel and a critical Wronskian branch. Complete resonance subtraction now supplies a GLOBAL polynomial source primitive on every common-power branch with theta>0.
At H5 this reduces 28 leading slopes to FOUR uniformly in coprime (m,n); at (2,3), combined with the previous local exclusions, only TWO remain, with the exact root configurations in section 5.2. The f_11 orders reduce to 26,27,28. Their marked nonlinear completion, and universal emptiness, remain open.

## Working packet

TERMINAL CLAIM: packet `packets/r3-h10-universal-endgame.md`: under the universal pole lemma H9, exclude every marked atlas residual system by the top moment, leading valuation, and equality-order steps; identify the d=4 (Res_j) specialization exactly.
ESTABLISHED: U1 sections 2–7, H6 sections 2–3, H3 sections 3–6, finite moments sections 1–4; the reviewed general-m, equality-family, Fable pivot, and Astra dictionary notes at their stated scopes. H5 sections 3–6 and the newly integrated U3 sections 2–5 are used only with their explicit H5 support/face hypothesis, including its p=4m to p=6m rescaling.
FIRST GAP: exclude the rank-stratified equality equations (15) on every surviving branch of Theorem 3, with both endpoint data and all marked coefficients retained. At H5 (2,3), only (3,1) and (4,1) with the explicit root configurations (17b)--(17d) remain after the sourced polynomial-primitive test; the U3 conditions and shared infinity equation (18) still have to be imposed on their full nonlinear completions.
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


### 4.1. Factorization of the full linearized equation

**Theorem 4 (all coprime m<n, on the common-power branch).** Put `V_e=m g_e-n H^(n-m) f_e`. Direct expansion of (16) gives

    L_e=H^(m-1) [D H V_e'+(e-nD) H' V_e].                 (16a)

The scalar homogeneous equation over C(z) has exactly the solutions `V_e=c H^(n-e/D)` whenever that power belongs to C(z), and zero otherwise. For allowed Laurent variations the power must additionally have nonnegative integral order at every nonzero root of H and integral order at zero; all marked support constraints still apply. If H has a simple nonzero root, rationality alone forces `e/D` integral. These are exact resonance conditions, not generic pivot counts.
*Proof.* Differentiate the definition of V_e and collect its two terms. Dividing the homogeneous equation in the function field gives `(V_e H^(e/D-n))'=0`; taking divisor orders proves the rationality criterion, and the only differential constants are C. Conversely any allowed displayed power differentiates to zero. No division by a variable coefficient stratum is made. QED.
This computes the linearized equation at each order. It does not remove the nonlinear earlier-order sum in (15).

### 4.2. A sourced equality-order obstruction at a simple root

**Theorem 5 (uniform local statement for the degree ratio (2,3)).** Let D be a positive integer, let f,g belong to `C(z)[[delta]]` with every coefficient regular at a point beta, and let `f_0=H^2,g_0=H^3`, with H rational and having a simple zero at beta. Suppose

    delta J(f,g)+D(2f g_z-3f_z g)=delta^E K(z),
    E>0, K regular at beta, K(beta)!=0.                    (16b)

Then E cannot be odd with E<4D, and E cannot equal 4D. For even E=2r<4D the necessary leading equality is

    K(beta)=(3/2)(2D-r) H'(beta) B(beta)^2,                (16c)

where `delta^r B` is the first possible error after constructing the square root through order r-1. In particular the even pre-resonance case is NOT excluded by this lemma.
*Proof, including all constants.* Work first over C(z) and choose U=f^(1/2) with U_0=H. All rows of (16b) below E are homogeneous. If the first unmatched coefficient after subtracting an exact homogeneous series occurs at order e, its coefficient v solves
`D H v'+(e-3D)H'v=0`. By the simple root and Theorem 4, v can be rational and nonzero only for e/D integral. Successive subtraction therefore gives, through order E-1 when E<=4D,

    g=U^3+c_1 delta^D f+c_2 delta^(2D) U+c_3 delta^(3D)
          +O(delta^E).                                  (16d)

Every displayed summand is an EXACT homogeneous solution of (16b)'s left-hand side: for `delta^e f^nu`, the two contributions cancel when `2D nu=3D-e`. Terms whose starting order is >=E need not be subtracted. All c_i, including zero, are retained.
Let k be the first order at which a coefficient of U is not regular at beta, and write `f=A^2+Delta`, where A is U truncated below k and `Delta=delta^k B+O(delta^(k+1))`, with B regular and B(beta)!=0. Such a first coefficient has a simple pole because it equals B/(2H). The binomial expansion

    U^3=A^3+(3/2)A Delta+(3/8)Delta^2/A+O(delta^(3k))

has its first nonregular coefficient at order 2k, with principal part `(3/8)B^2/H`. The half-root term in (16d) has its first possible pole at 2D+k. Consequently k<2D and 2k<E are impossible: the unique earlier pole at 2k would contradict regularity of g. Thus U is regular through `floor((E-1)/2)` for E<=4D.
For odd E=2r+1<4D, take A through order r. Then Delta starts at r+1, so U^3 is regular through order E. Also `E-2D<=r`, so the half-root contribution at E is regular. The order-E coefficient v of the difference in (16d) is therefore regular. Its sourced equation is
`2H[D H v'+(E-3D)H'v]=K`, which vanishes at beta, a contradiction.
For E=2r<4D, take A through r-1. The same difference v has principal part `-(3/8)B^2/H`; the half-root term is still regular at this order. Substitution into its sourced equation and evaluation at beta gives exactly (16c), including its sign. All derivatives of B are multiplied by H and vanish at beta.
Finally E=4D has r=2D. At that order both the cubic and half-root terms may have a simple pole, but no higher pole: v has principal part `-((3/8)B^2+(c_2/2)B)/H`. The sourced equation is now `2D H(Hv)'=K`. Since Hv is regular, K(beta)=0, again a contradiction. An additional order-4D homogeneous term is c_4/H and is annihilated by the same operator, so it cannot evade this conclusion. QED.
The first-pole argument is in the local ring at beta, not an assertion that the global spectral variable is polynomial. Laurent coefficients are regular at every nonzero beta, which is exactly how the theorem is used next.

### 4.3. Complete resonance subtraction and the polynomial source primitive

**Theorem 7 (uniform in the corner and m,n, on a common-power branch).** Let (14)--(15) hold with E0>0, f_0=H^m, g_0=H^n. Put `theta=(pa-q)/D` and assume theta>0. There is a polynomial C(z) satisfying

    C' - theta (H'/H) C = z^(a-1).                        (16e)

No squarefree hypothesis on H is made. Every nonzero root of H is a simple root of C and has multiplicity mu with theta*mu != 1. At zero C also vanishes. One may choose C with every exponent congruent to a modulo q; its degree is either a, or the integer theta*W>a, in that character. For a=1 and nonmonomial H, only the latter alternative is possible; C is squarefree and rad(H) divides C.
*Proof of the load-bearing subtraction.* For fixed f=Fhat the left side of (15) is linear in g=Ghat. For every integer j>=0 the formal series `delta^j f^((nD-j)/(mD))` is an EXACT homogeneous solution, by direct differentiation: its two contributions have the factor `j+D(m*(nD-j)/(mD)-n)=0`. Its leading coefficient is H^(n-j/D). Such a series has rational coefficients precisely when that leading power is rational. Subtract f^(n/m) first. Inductively, a first unmatched coefficient at order j<E0 solves `D H h'+(j-nD)H'h=0`, hence is c_j H^(n-j/D) or zero. Subtract the corresponding entire homogeneous series, retaining c_j, and continue through E0-1. This is a FINITE induction in C(z)[[delta]], including every rational resonance when H is a proper power, not just j divisible by D. The remaining coefficient v at E0 is rational and satisfies

    m H^(m-1) [D H v'+(E0-nD)H'v]=q h kappa z^(a-1).
    C=(mD/(q h kappa)) H^m v.                             (16f)

Substitution and E0=(m+n)D+q-pa give (16e). Thus earlier nonlinear terms have been absorbed by exact homogeneous solutions, not incorrectly declared divisible by H.
If C had a pole of order k>0 at a root of H of multiplicity mu, the leading coefficient in (16e) would have the nonzero factor -k-theta*mu. A pole elsewhere is also impossible, by differentiation. Thus C is polynomial. At a nonzero root of H, C must vanish to cancel H'/H, and a zero of order >=2 could not produce the nonzero right side there. This proves simplicity and theta*mu!=1. At zero a nonzero C(0) would create an unwanted simple pole. For a=1 an additional multiple root of C outside H would also make the left side zero, so C is squarefree.
Because H(zeta z)=zeta^W H(z), averaging `zeta^-a C(zeta z)` over zeta^q=1 preserves (16e) and selects its character. If d=deg C, its leading coefficient is multiplied by d-theta*W. Degree comparison gives d=a or d=theta*W>a. For a=1, d=1 cannot accommodate zero and a nonzero root of H. This proves every assertion. Other branches (E0=0, theta<=0, or no positive pole) are not eliminated by this theorem. QED.

This closes a genuinely global obstruction in the equality row: a local primitive at each individual root is insufficient; (16e) must have ONE polynomial C. Conversely, (16e) supplies a rational source completion for f=H^m by (16f). That completion has poles at nonzero roots of H and does not supply a marked Laurent solution. It is a control, not a counterexample.

**Proposition 9 (no transverse pivot degeneracy after nD).** At any order e>nD, the correction V_e in (16a) has no homogeneous freedom on the marked Laurent space, even at repeated roots. Indeed every exponent of g_e is >=(nD-e)/p; every exponent of H^(n-m)f_e is at least this bound because ord_0 H>=D/p by (13). Thus every possible exponent k of V_e satisfies
`Dk+(e-nD)W >= (e-nD)(W-D/p)=(e-nD)q*mu/p>0`.
The leading coefficient of (16a) on z^k is therefore the nonzero number `lc(H)^m*(Dk+(e-nD)W)` in row z^(mW+k-1). Descending these rows gives V_e uniquely, and all unconsumed rows and exact marked reconstruction `m g_e-n H^(n-m)f_e=V_e` remain compatibility equations. This is NOT uniqueness of f_e,g_e, nor a claim that those nonlinear compatibilities vanish. This proof gives a corner-uniform pivot statement without generic minors or a squarefree restriction.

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


### 5.1. Four equality-order exclusions: the necessary list is now 23

**Corollary 6 (H5 (2,3), under exactly the stated H5/U1/U3 inputs).** The labels `(8,3),(11,4),(13,5),(14,5)` cannot occur in a solution. For each of these labels the cap in (13) gives `H=z^(6-q)(z^q+h_1)`, h_1!=0, up to a nonzero scalar. Its nonzero roots are simple for EVERY h_1!=0; no generic root assumption is used.
For `(11,4)` one has `(D,E0)=(6,23)`; for `(13,5)`, `(D,E0)=(3,7)`. These are odd with E0<4D, so Theorem 5 applies to the source `K=q kappa`, which is nonzero at every such root. For `(14,5)`, `(D,E0)=(9,36)`, exactly the forbidden first resonance E0=4D.
The remaining `(8,3)` case has `(D,E0)=(3,10)`, an even pre-resonance, so (16c) does NOT exclude it. Instead use the original t-row at u=lambda0. From (14) and regularity of both hats,
`ord f_i>=max(0,ceil((8i-6)/3))` and `ord g_j>=max(0,ceil((8j-9)/3))`.
In `[t^0]J=sum_(i+j=1)(j f_i' g_j-i f_i g_j')`, these bounds leave only `f_0'(lambda0) g_1(lambda0)` possibly nonzero. For example f_1 vanishes, f_i for i>=2 and g_j for j>=2 have orders at least 4 and 3, respectively; negative indices must pair with those excluded positive indices.
The order-delta-one equation is homogeneous since E0=10. In it `2 ghat_1-3H fhat_1=c H^(8/3)`; the simple nonzero roots forbid a nonzero rational right side. The exact marked exponent map gives
`fhat_1 in span{z,z^4,z^7,z^10}` and `ghat_1 in span{z,z^4,z^7,z^10,z^13,z^16}`.
Since ord_0 H=3, `ghat_1=(3/2)H fhat_1` has no z term. That coefficient is precisely the original g_1(lambda0), so the t^0 source is zero, contradicting kappa!=0. QED.
After these four exclusions, (17) is replaced by the necessary list

    q=1: p=3,...,14; q=2: p=7,9,11,13,15;
    q=3: p=10,11,13,14; q=4: p=13,15.                     (17a)

There are 23 labels, all p/q>=3 and hence E0>4D. This is genuine new exclusion of four branches, not a claim that the other 23 are nonempty. Their post-resonance nonlinear equations, every repeated-root stratum, all U3 data, and the shared infinity equation (18) remain. Theorem 5 does not extend past its stated bound by extrapolation.

### 5.2. The sourced polynomial primitive leaves only two H5 labels at (2,3)

**Corollary 8 (exact source-compatible restriction).** For the 23 labels in (17a), (16e) has a solution only at `(p,q)=(3,1)` or `(4,1)`. Here a=1 and theta=(p-q)/(6p-15q); all labels have 4D<E0<5D. Consequently `1<deg C=6theta<=4`. Writing d=6theta gives `p/q=(5d-2)/(2d-2)`: d=2,3,4 yield (4,1),(13,4),(3,1). The middle label has d=3 not congruent to 1 modulo 4 and is excluded. Equivalently its H=z^2(z^4+h_1) has five distinct roots, too many for C. Thus twenty-one additional labels are excluded, not just moved to a new inequality.
Before using the fixed-(2,3) exclusions, the same source argument is UNIFORM in coprime m,n on the H5 two-face support: substituting p/q=(5d-2)/(2d-2) in the finite bounds of (13) and imposing d=1 mod q leaves, among the original 28 labels, (3,1),(4,1),(8,3),(13,5),(14,5). The last has theta=1 at a simple nonzero root, impossible by Theorem 7. The remaining four do admit the source polynomial below or in the checker; only at (2,3) are (8,3),(13,5) removed by the previous local arguments. This also proves the two-label necessity without using U3's order-15 exclusion; (16e) already excludes (15,1).
At `(4,1)`, D=9,E0=42,theta=1/3 and deg C=2. Therefore H has precisely two distinct roots. With the marked zero kept fixed, (13) implies

    H=h_0 z^(6-L)(z-beta)^L, beta*h_0!=0, L=1 or 2,
    C=3z(z-beta)/((3-L)beta).                              (17b)

Indeed the cap gives L<=3; a quadratic vanishing at 0,beta is a multiple of z(z-beta), and (16e) on it is the constant beta*(1-L/3). Hence L=3 is excluded and the displayed C proves sufficiency for this source condition when L=1,2.
At `(3,1)`, D=3,E0=13,theta=2/3 and deg C=4. The complete marked source-compatible set has the following finite recipe. Take integers mu_0,...,mu_3>=0 summing to 6, with mu_0,mu_1>=1; set w_i=3-2mu_i (all nonzero). Take a root X of

    w_2(w_2+w_3)X^2+2w_1w_2 X+w_1(w_1+w_3)=0,
    Y=-(w_1+w_2 X)/w_3,  r=(0,1,X,Y),                    (17c)

retaining only distinct r_i. The equation is LINEAR when w_2+w_3=0, and that stratum remains. For arbitrary beta,h_0!=0 put

    H=h_0 product_(i=0)^3 (z-beta*r_i)^mu_i,
    C=beta*3 T(T-1)(T-X)(T-Y)/(w_1(1-X)(1-Y)), T=z/beta.   (17d)

A zero mu_i denotes a root of C unused by H. In particular the marked zero has multiplicity mu_0, not necessarily the largest multiplicity. No translation of the actual chart has been used.
*Necessity and sufficiency.* C is squarefree and contains the roots of H. At its four roots, (16e) gives `1/C'(r_i)=w_i/3` after scaling the chosen nonzero H root to 1. The first three coefficients at infinity in the partial fractions of 1/C give `sum w_i=sum w_i r_i=sum w_i r_i^2=0`. Their last two equations are exactly (17c). Conversely distinct r_i give a rank-three Vandermonde matrix; these moments determine the four reciprocal derivatives up to scale. Formula (17d) fixes that scale at r_1. Then C'-theta(H'/H)C is polynomial of degree <=2 and equals 1 at all four roots of C, so equals 1 identically. This proves BOTH directions for the polynomial-primitive condition.
The possible nonzero multiplicity partitions are exactly
`(5,1), (4,2), (4,1,1), (3,2,1), (3,1,1,1), (2,2,2)`.
There are only eight partitions of 6 into two to four positive parts. For (3,3) and (2,2,1,1), the weights in the moment equations are two equal positive and two opposite negative weights: equality of the sums and sums of squares makes the two unordered pairs of roots identical, contradicting distinctness. All other partitions occur. For classification of the ABSTRACT root sets, temporarily normalizing a largest root to 0 and the next listed root to 1 gives the exhaustive collision-free equations respectively
`9X^2+3X+2, 9X^2-3X-1, 2X^2+X+2, 2X+1, X^2+X+1, X^2-X+1`.
This auxiliary normalization is not a coordinate change of the polynomial pair. Recipe (17c), not that ordering, keeps EVERY placement of the actual marked zero. The checker treats all 35 ordered tuples, including eight linear cases; 44 distinct-root solutions counted with ordering survive. These are not 44 inequivalent charts or full solutions.
**Sharper f_11 cut.** On (17b), h_5=[z^5]H is nonzero, so the exact exponent map in (14) gives ord_lambda0 f_11=30-p=26. On (17d), it gives 27 unless h_5=0. The multiplicity-weighted centroid of the six abstract normalized root sets is respectively 1/6, 1/3, (1+X)/6, 1/4, 0, (1+X)/3; substitution in their displayed polynomials shows it is a root only for (3,1,1,1), at its triple root. Hence h_5=0 occurs exactly when that triple root is the marked zero, giving H=h_0 z^3(z^3-beta^3). U3 section 1 has f_11 in u^6 C[u], degree 34 and leading coefficient -36c, so its order at lambda0!=0 is at most 28. In this last stratum it is therefore exactly 28 and
`f_11=-36c u^6(u-lambda0)^28`.
Thus the new residual obligation at (2,3) is (15) on (17b) and (17c)--(17d), with f_11 of order 26,27 or 28, all U3 periods, endpoint constants, support and infinity equation (18). The source primitive is compatible there; marked nonlinear completion is not proved possible or impossible. No reduction of these systems to d=4 (Res_j) is established.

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

The previous pushed checkpoints passed 403 and 438 checks. This continuation passes **659 exact checks in 7.744 seconds**, SymPy 1.14.0, with a 55-second deadline. It independently differentiates the source and proper-power homogeneous modes, solves the degree-bounded primitive equation, verifies all 35 marked quartic tuples modulo their full linear/quadratic equations, retains both algebraic roots and all zero strata, checks the centroid/f_11 consequence and verifies the nonzero transverse pivots on repeated-root examples. Rational source completions with forbidden nonzero-root poles are retained as controls, not marked solutions.
The original tests of all 18 Laurent moments, both endpoint grids, the 64 negative-block pivots, both (5,7) roots and all hostile controls still pass. No project checker or precomputed residual certificate is imported. Universal claims use the proofs above; the finite recipe is complete because its degree and multiplicity bounds are proved, not extrapolated from a degree sample.
Prediction deviation: the initial auxiliary probe tried degree one, whereas both calibration faces require degree two. Its corrected quadratic probe passed. All subsequent predictions P10--P24 matched, including the rational proper-power resonance, the 23-to-2 source filter, the nonempty source-only controls, the linear quartic cases and the sharper f_11 cut. The first replay of this continuation passed 625 checks; P24 added the separately predicted centroid tests, giving the final 659. No mathematical prediction in this continuation failed.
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
Shell cloning failed DNS, including the present continuation retry. The original delivery was an offline two-file mail patch. In the follow-up the GitHub connector exposes Git-object and ref writes and is used to publish this checkpoint on the named worker branch, based on the same pinned chris commit. The initial checkpoint is verified at `21a649d7453df8794ebb8bd119ed7f3102d683c2`; the earlier patch packaging hash is not a jc2 commit.
This continuation starts from the verified worker commit `78dd508dcfba9e98543cc30c5ecefa1a1599ac95`; chris remains at the pinned base. No repository-wide gate or independent review is claimed. Only the two worker deliverables are changed; no dashboard, proof graph, or status file is edited.
Checker SHA256: `d912353b65a1a2857176a29b12d36951aa8c53078646b437e7558af48070d8ec`.

## First gap

**OPEN under H9:** exclude marked nonlinear completion of (15) on every remaining critical/common-power branch, with all earlier and later rows. For theta>0, Theorem 7 now imposes the global polynomial condition (16e); Proposition 9 closes transverse pivot nonvanishing for e>nD. Neither result eliminates the earlier-order coefficients or proves the remaining compatibility equations inconsistent.
At H5 (2,3) the remaining problem is exactly restricted to the TWO labels (3,1),(4,1) and source-compatible configurations (17b)--(17d), with U3's five periods, the sharper f_11 orders 26,27,28, all 18 residual rows and the shared infinity data (18). Their emptiness is NOT proved. The general atlas also retains critical and theta<=0 branches not excluded by Theorem 7.
At d=4 on the B16 family, the remaining equality assertion is exactly (Res_j) for every j and both roots. It is not claimed proved here; the fixed j controls are not progress on its uniform quantifier.

## Controls

The H5 common-power control keeps both faces but has J=0; the noncommuting two-faced fixture has J=(3/2)u K_t, not a nonzero constant. Neither is reported as a counterexample. The latter independently tests the entire moment pairing and the recovered two-ended projections of the SAME F.
The descended n=5 witness retains J=5r^2/8 despite vanishing positive w-rows. The (32,48) fixture retains J_11=486r^4. Both extreme roots retain their nonzero row-two defect. The finite-row family retains its full higher defect and fails the stipulated top form. These are replayed from their defining polynomials.
The completion term alpha*w pulls back to alpha/y and lacks polynomial descent. The Abhyankar pair has J(C,D)=C, not a nonzero constant; no coprimality assumption is manufactured from it. Genuine automorphisms retain the exact atlas multiplier, including rho-h-2=-1, and are not excluded for having Laurent poles.
Both (5,7) roots, every lower mode, all allowed integration constants, and H=alpha0=0 strata are retained. U3's nonunit-b quotient control shows why a polar root coefficient need not create a negative tail. The Euler terms and negative infinity face are checked explicitly. The new even pre-resonance control has nonzero local forcing and prevents falsely strengthening Theorem 5 to every E; it is not a full marked Keller pair. No fixed-case control, primitive, linear obstruction, or common-power factor is presented as the missing universal equality proof.

The new proper-power control retains a rational j=1 resonance although D=3; restricting to j divisible by D would be false. The theta<0 control has a rational nonpolynomial C and prevents deleting that hypothesis. The source-compatible p=3,p=4 rational completions have nonzero Jacobian forcing but poles at nonzero roots of H, so are rejected by the exact Laurent/marked membership, not misreported as Keller pairs.
