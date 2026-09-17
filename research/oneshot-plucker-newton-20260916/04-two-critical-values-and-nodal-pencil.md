# A marked two-critical-value polynomial forced by the full bracket

16 September 2026. PROVED-HERE from notes 02-03 and the exact formal identities below; independent review pending. This is a necessary structure theorem for every actual top-weight (2,3) pair, with arbitrary finite negative tails. It is not a proof that those pairs exist or do not exist.

## Normalized theorem

Suppose F,G in B_2 have nonzero constant bracket and actual maximal weights (2,3). After the legal constant rescalings, translations and triangular change of note 03, one may further normalize its notation so that

    S=qR+A,
    F=S^2+C+sum_(j>=1)q^-j D_j,
    G=S^3+(3/2)CS+(3/2)R D_1+sum_(j>=1)q^-j E_j,            (1)

with T^ceil(j/2)|D_j,E_j, gcd(R,T)=1, and bracket kappa!=0. There exists a polynomial Dcal(w) such that

    Dcal'=-4 kappa R,                                      (2)
    C(sigma)=Dcal(sigma) in {+1,-1}                         (3)

at EVERY sigma in {0,1} union {roots of R}. Consequently every finite critical value of Dcal is in {+1,-1}, while 0 and 1 are unramified preimages of these two values. The degree of Dcal is deg(R)+1, unbounded.

Define the ACTUAL polynomial element

    W=G^2-F^3+(3/4)F in B_2.

Its maximal weight is zero and its weight-zero coefficient is

    W_0(w)=-Dcal(w)/4.                                    (4)

In particular the same pair produces a nonpositive-weight polynomial pencil, not just a leading-form analogy.

Every root of R produces an actual nonproper component of the decoded plane map, as in note 03. Each is one of the two NODAL cubics

    Gamma_c: V^2=(U-c)(U+c/2)^2, c=+1 or -1,               (5)

which are the disjoint singular fibres h=-c/4 of

    h(U,V)=V^2-U^3+(3/4)U.                                (6)

The omitted surface line {w=1,r=0} produces Gamma_(C(1)) as well. If R is nonconstant, BOTH cubics (5) occur in the same decoded map's nonproper set. No assertion that they exhaust that set is made.

## 1. A formal parameter with polynomial, not localized, coefficients

Start in the notation (1) of note 03, retaining lambda,mu. Put H=sqrt(F), choosing the formal branch H=qR+A+O(q^-1). For the proof this is ONLY a formal bookkeeping parameter; no polynomiality of sqrt(F) is asserted.

Solve instead for S as a formal Laurent series in H^-1 from

    F=S^2+C+sum R^j D_j/(S-A)^j=H^2.                     (7)

Writing t=H^-1 and S=t^-1 h(t), the equation is

    h^2+C t^2+sum R^j D_j t^(j+2)/(h-A t)^j=1,
    h(0)=1.

Its recursion divides only by 2, so h belongs to C[w][[t]]. In particular all coefficients remain POLYNOMIAL in w, including at roots of R. Expressing G in the same parameter by

    Ghat=S^3+(3C/2+lambda)S+mu+3R D_1/2
                  +sum R^j E_j/(S-A)^j

therefore also has polynomial coefficients in w. This is why specialization at R=0 below is legitimate; solving directly for q would hide this fact behind powers of 1/R.

The high rows from note 03 give

    Ghat=H^3+lambda H+mu+g_1(w)H^-1+g_2(w)H^-2
                                  +g_3(w)H^-3+... .      (8)

## 2. The full bracket, not just the common-power row

Differentiate at fixed H, equivalently fixed F. On the faithful localization,

    partial_w Ghat|H=kappa/(q^2 F_q)
                   =kappa R/((S-A)^2 F_S).

The exact formal expansion starts

    partial_w Ghat|H=(kappa R/2)H^-3
                     +kappa RA H^-4+O(H^-5).             (9)

Comparing with (8) proves

    g_1=nu in C, g_2=rho in C, g_3'=kappa R/2.            (10)

No finite check is replacing this coefficient comparison; (7) and the leading derivative 2S give the displayed orders universally.

## 3. Simultaneous specialization at both regularity lines and all roots of R

At any sigma in {0,1} or any root of R, ALL R^j D_j and R^j E_j vanish. For 0,1 this uses the full B_2 negative-weight divisibility; for roots of R it uses j>=1. The polynomial-coefficient construction in section 1 lets us specialize the whole series. With c=C(sigma), it becomes EXACTLY

    Ghat(H,sigma)=sqrt(H^2-c)(H^2+c/2+lambda)+mu.

Expanding this literal expression gives

    g_1(sigma)=-(3c^2+4lambda c)/8,
    g_2(sigma)=0,
    g_3(sigma)=-(c^3+lambda c^2)/8.                       (11)

Thus rho=0, and every marked c is a root of

    3c^2+4lambda c+8nu=0.                               (12)

Note 03's finite-line immersion gives 3C(j)/2+lambda!=0, j=0,1. This is half of the derivative of (12) at that root, so (12) has two DISTINCT roots c_+,c_-. Write Delta=c_+-c_-!=0. The two possible values in the last line of (11) are distinct, because

    [-(c_+^3+lambda c_+^2)/8]
       -[-(c_-^3+lambda c_-^2)/8]=-Delta^3/32.           (13)

Consequently J=g_3 is a polynomial with J'=kappa R/2 and all its critical values among two specified distinct numbers. The marked points 0,1 have nonzero J' by gcd(R,T)=1.

## 4. Legal normalization and the global pencil element

Translate F by 2lambda/3. Then C is translated by the same amount and lambda becomes zero. The two roots of (12) are now opposite nonzero numbers. Nonzero constant rescaling of F and G, using a chosen complex square root for the scale of S, makes them +1,-1. Translate G to remove mu. These are affine target automorphisms and preserve a nonzero constant bracket (whose rescaled value is still denoted kappa). No source-coordinate root or rational target transformation occurs.

Now nu=-3/8, rho=0, J(sigma)=-C(sigma)/8. Defining Dcal=-8J proves (2)-(3). Equation (8) becomes

    Ghat=H^3-(3/8)H^-1+J H^-3+O(H^-4).

Since F=H^2, squaring proves W=2J+O(H^-1). The change between H and q has nonzero leading factor R over C(w), so W has no positive q-weight and W_0=2J=-Dcal/4. Since W is already an actual element of B_2, this proves (4) without an inverse-series descent claim.

## 5. Actual boundary cubics, and why the two colours both occur

At a root alpha of R, note 03 constructs the actual escaping family with target parametrization

    (U,V)=(s^2+c,s^3+(3/2)c s), c=C(alpha) in {+1,-1}.

Elimination gives (5), and substitution gives h=-c/4. The node is (-c/2,0) and its quadratic form is nondegenerate since c!=0. These are nodes, NOT cusps and NOT curves isomorphic to A1. The polynomial normalization has two distinct points above the node.

There is another actual escaping family even if R is constant. In the literal decoder phi_2, fix generic q=q0!=0 and let w tend to 1, so r=T(w)/q0^2 tends to zero. Choosing s^2=1-w gives y=q0/s tending to infinity and x=(s-1)/y^2. Its finite target limit is the restriction of (F,G) to {w=1,r=0}, namely Gamma_(C(1)) because R(1)!=0. Closure supplies the full cubic component.

Suppose deg R>=1 and all cubics just produced had the same sign c. Then every critical value of J and the value J(1) would equal the same number j. A polynomial J of degree d>=2 with only one finite critical value j must have J-j=a(w-b)^d: indeed, if J-j has k distinct roots, the multiplicity of J' at these roots is d-k; having ALL d-1 derivative roots there forces k=1. But J(1)=j would then force J'(1)=0, contrary to (2). Therefore both signs occur, proving that both disjoint nodal cubics are components of the SAME nonproper set when R is nonconstant.

## 6. Explicit nonclosure controls and the remaining geometric question

The two-critical-value condition alone is consistent. For example

    Dcal=8w(w-1)+1, R=w-1/2, kappa=-4, C=Dcal

satisfy (2)-(3), including both unramified marked endpoints and the off-endpoint critical point. This is necessary data, NOT a bracket-one pair. Arbitrary finite negative tails have not been constructed.

Nor does knowing that two nodal cubics occur prove they exhaust the nonproper set. Extra components can arise from other ends of the (q,w) surface chart. A theorem whose premise is that the WHOLE reduced nonproper set is the disjoint union of two nodal cubics cannot be applied until those other ends are excluded. In the constant-R case only one cubic has been forced for this decoder. Those are explicit surviving cases, not an invocation of vague 'infinity control'.

The earlier suggestion that reduced top weights (2,3) should lead to a cusp and then an immediate obstruction was too coarse. The full bracket and BOTH regularity lines instead force precisely the nodal pencil (6). The new invariant is the marked polynomial Dcal and the actual nonpositive-weight element W, not the raw leading monomial parametrization.

verify_shabat.py independently derives the formal coefficients, specializes them, checks the critical-value separation, verifies both nodal Hessians and the elliptic-pencil identities, and retains the nonempty necessary-data control. All 30 symbolic assertions pass. No historical-priority claim is made.
