# Local boundary cusp lemma in the cubic chart

13 September 2026. **PROVED HERE at the stated chart scope; independent
Astra/max audit PASS (541 fresh checks), recorded in
`chris-wave-independent-reviews-20260913.md`.** Scope: the chart identity
J_{r,w}(F,G)=-kappa*w for polynomials F,G, i.e. the actual cubic chart
r=xy^3-cy, w=1/y of a hypothetical counterexample, with the monic r-degree
and depression bounds of the immersed reductions. Standing hypothesis added
at the audit's request: the boundary germ (f,g) is nonconstant at the
common derivative zero, i.e. f' and g' are not both identically zero, so
the common order h is finite; monic f,g of degrees p,q>=2 satisfy this
automatically. The strict degree bound on the multiplier L uses the
positive-row bound deg F_1<=p-2 supplied by depression of the full
r-polynomial, not boundary depression alone. Nothing here
excludes cusps; the lemma pins the cusp obstruction to one polynomial
multiplier L and supplies an exact hostile chart family. Original
unrestricted JC2 remains OPEN.

Frozen candidate SHA256 `54a44d98b4ba7c518daccebbf14db5fb96bdbaebad496026047579c8a8bd0bb6`. Companion checker:
`check_local_boundary_cusp_lemma.py` (symbolic replay only).

TERMINAL CLAIM: For polynomial F,G over C with J(F,G)=-kappa*w, kappa nonzero, determine the forced local geometry at a common derivative zero of f=F(r,0), g=G(r,0), and prove only the global restrictions supplied by the stated degree bounds.
ESTABLISHED: The exact determinant identity and polynomiality are hypotheses. The immersed-source argument uses the zero rows and first odd row. The cited trace note gives local degree h+2; a direct proof is included below.
FIRST GAP: Determine whether the nonzero transverse first row constrains the common derivative divisor sufficiently to exclude cusps globally. No global exclusion is assumed.
FALSIFIER: An exact polynomial or formal germ with a cusp and determinant -kappa*w defeats any claimed local cusp exclusion. A claimed Puiseux pair must survive every first-row zero stratum.
FORBIDDEN INFERENCES: Finite computation is not universal proof; a chart pair is not a polynomial Keller pair in the original plane; coprime reduced derivatives do not imply coprime derivatives; do not discard a vanishing first-row component; do not infer all odd rows vanish at a cusp.
CHECK: Derive the four Jacobian rows and their local consequences; prove local degree and boundary characteristic exponents; derive global divisibility and degree bounds; replay symbolic identities and an exact cusp family in check.py.

Evidence class: the arguments below are complete author proofs at the chart scope; PROVED HERE labels below mean that. Symbolic replay checks algebra only. Unrestricted JC2 remains OPEN.

## Predictions before computation

Writing A=F_1, B=G_1, C=F_2, D=G_2, E=F_3, H=G_3, the first-row Wronskian at a cusp must satisfy (A'B-AB')(a)=-kappa. Consequently the orders of f' and g' should differ by at most one; after a linear target change the boundary branch should have orders h+1 and h+2, where h=min(ord_a f',ord_a g'). A local polynomial family with arbitrary h>=1 should realize this cusp and show that the determinant alone does not bound h.

The verification script will test coefficients by independently differentiating the full pair, and will test the explicit family against the complete determinant, not just against its first four rows.

## Exact coefficient equations

Reader: a research colleague checking the cusp obstruction in the cubic chart. Set t=r-a, and use primes for r derivatives. Every assertion below is conditional on the stated chart determinant; no existence of an original-plane Keller counterexample is asserted.

For every m>=0, direct multiplication of F_r G_w-F_w G_r gives

    [w^m]J = sum_{i+j=m+1} (j F_i' G_j - i F_i G_j').

Thus, with missing polynomial rows interpreted as zero, the exact rows are

    m=0: f' G_1 - F_1 g' = 0;
    m=1: 2 f' G_2 + F_1' G_1 - F_1 G_1' - 2 F_2 g' = -kappa;
    m=2: 3 f' G_3 + 2 F_1' G_2 + F_2' G_1
                      - F_1 G_2' - 2 F_2 G_1' - 3 F_3 g' = 0;
    m=3: 4 f' G_4 + 3 F_1' G_3 + 2 F_2' G_2 + F_3' G_1
                      - F_1 G_3' - 2 F_2 G_2' - 3 F_3 G_1' - 4 F_4 g' = 0.

The fourth rows F_4,G_4 occur in row m=3. They disappear only after evaluation at the cusp, where f'=g'=0. Omitting them from the polynomial identity would be incorrect.

## First-row cusp restrictions (PROVED HERE)

Let h=min(h1,h2)>=1 and write locally

    f'=t^h u,  g'=t^h v,  min(ord u,ord v)=0.

Row 0 implies

    F_1=L u,  G_1=L v

for a unique analytic germ L: divide by whichever of u,v is a unit. Substituting in the first-row Wronskian cancels the derivatives of L:

    W := F_1' G_1-F_1 G_1' = L^2(u'v-uv').

Row 1 evaluated at a gives W(a)=-kappa. Therefore L(a) is nonzero, (u'v-uv')(a) is nonzero, and (F_1(a),G_1(a)) is nonzero. In particular,

    ord_a F_1=h1-h,   ord_a G_1=h2-h,
    |h1-h2|<=1.

Here is the complete split into the possible vanishing strata.

* If h1=h2=h, both F_1(a),G_1(a) are nonzero, and their logarithmic derivatives are distinct:
  (F_1'/F_1-G_1'/G_1)(a)=-kappa/(F_1(a)G_1(a)).
* If h1=h<h2, necessarily h2=h+1. Then F_1(a) is nonzero, G_1 has a simple zero, and F_1(a)G_1'(a)=kappa.
* If h2=h<h1, necessarily h1=h+1. Then G_1(a) is nonzero, F_1 has a simple zero, and F_1'(a)G_1(a)=-kappa.

For the unequal case, if (say) v has order e>0 and u is a unit, then u'v-uv' has order e-1 with nonzero leading coefficient. Its being a unit forces e=1. This proves the split without excluding either zero component. The equal-order case excludes neither nonzero component; the further row constraints are retained below.

There is also a full jet constraint, stronger than evaluation alone. With A=F_1, B=G_1, C=F_2, D=G_2, row 1 reads

    W+kappa=2 t^h(Cv-uD).                             (1)

Consequently W+kappa vanishes to order at least h; if W_h denotes the coefficient of t^h in W+kappa, then

    2(C(a)v(a)-u(a)D(a))=W_h.

For 1<=j<h, W^(j)(a)=0. These are necessary constraints on the first-row jets and on the transverse combination of the second-row values; the individual second-row values need not vanish.

## Evaluated rows 2 and 3 (PROVED HERE)

Write E=F_3 and H=G_3. All quantities in the following equations are evaluated at a:

    A D'-B C' = 2(A'D-CB'),                          (2)
    A H'-B E' = 3(A'H-EB')+2(C'D-CD').              (3)

These are exactly rows 2 and 3 at a. They retain every zero stratum of C,D,E,H. In particular they are linear constraints on the displayed derivatives, not assertions that second or third rows vanish.

For an explicit chart valid in every first-row stratum, apply a constant determinant-one target change sending (A(a),B(a)) to (alpha,0), alpha nonzero. The determinant remains -kappa*w. In these target coordinates B'(a)=kappa/alpha, and the equations become

    D'(a) = 2 A'(a)D(a)/alpha - 2 kappa C(a)/alpha^2,
    H'(a) = [3 A'(a)H(a)+2(C'(a)D(a)-C(a)D'(a))]/alpha
             -3 kappa E(a)/alpha^2.

No division by C,D,E,H is used. Equation (1) must still be imposed; the two evaluated equations do not replace the polynomial rows.

## Local map and boundary branch (PROVED HERE)

Put gamma(t)=(f(a+t)-f(a),g(a+t)-g(a)) and V(t)=(F_1(a+t),G_1(a+t)). The preceding factorization says

    gamma'(t)=t^h rho(t)V(t),  rho(0) nonzero,
    det(V(0),V'(0))=kappa.

Choose independent linear target coordinates X,Y with X(V(0)) nonzero and Y(V(0))=0. The determinant condition implies Y(V'(0)) is nonzero. Integrating the two derivative series now gives

    ord_t X(gamma(t))=h+1,
    ord_t Y(gamma(t))=h+2.                           (4)

Indeed the leading coefficients are rho(0)X(V(0))/(h+1) and rho(0)Y(V'(0))/(h+2), respectively, and neither vanishes. Set m=h+1. An analytic change of the source parameter, obtained by taking an m-th root of the unit in X(gamma(t)), gives

    X=s^m,  Y=c s^(m+1)+higher powers, c nonzero.

The parametrization is primitive: a ramification index e>1 of a parameter onto the normalization would divide the orders of both X and Y, whereas gcd(m,m+1)=1. Equivalently, the stabilizer of this parametrization under s -> zeta*s with zeta^m=1 is trivial because its first Y exponent is m+1. Thus the image of this one source germ is an irreducible branch of multiplicity m and one Puiseux pair (m,m+1)=(h+1,h+2). Its tangent intersection multiplicity is h+2. The gcd becomes one at that first characteristic exponent, so there are no later characteristic pairs. Other source points may have the same image; this statement concerns the branch contributed by (a,0).

The map has rank one at (a,0), since its r derivative is zero and its w derivative V(0) is nonzero. To compute its finite local degree, take u=X(F-f(a),G-g(a)), t=r-a as source coordinates. Since u_w(0) is nonzero this is a local analytic coordinate change. The critical line w=0 is expressed as

    u=phi(t),   ord_t phi=h+1.

For a complementary linear target coordinate v, the determinant chain rule gives, with t held as the second source coordinate,

    v_t(u,t)=epsilon(u,t)*(u-phi(t)),               (5)

where epsilon is an analytic unit. Explicitly the determinant in (u,t) equals the old determinant multiplied by the nonzero target determinant and divided by J_rw(u,t)=-u_w; moreover w itself is an analytic unit times u-phi(t). Thus no vanishing factor is lost in (5).

Subtracting an analytic function of u from v is an invertible target change. After doing so the exact analytic form is

    (u,t) -> (u, integral_0^t epsilon(u,s)*(u-phi(s)) ds),
    epsilon(0,0) != 0,   ord phi=h+1.               (6)

At u=0 its second coordinate has order h+2 with nonzero coefficient. Hence

    dim_C C{u,t}/(u,v)=dim_C C{t}/(v(0,t))=h+2.

This also proves finiteness of the germ: the displayed quotient is finite dimensional (or apply Weierstrass preparation to the second coordinate). Its local degree is therefore h+2, agreeing with section 6 of the trace note. The restricted one-variable function has A_{h+1} order h+2. Formula (6) is an exact analytic normal description retaining the unit and the function phi; no uniqueness of the full map under analytic equivalence, and no analytic equivalence of every boundary branch to a monomial cusp, is claimed. The Puiseux pair specifies the branch's characteristic type, which is what the determinant forces here.

## Global polynomial restrictions (PROVED HERE)

Now impose the question's monic r-degree bounds, with f of degree p and g of degree q. Let

    d=gcd(f',g') monic, D0=deg d,
    U=f'/d, V=g'/d, gcd(U,V)=1.

Polynomial row 0 and Bezout imply a polynomial L with

    F_1=L U,  G_1=L V.                             (7)

For example U divides F_1 because it is coprime to V; the other identity follows by cancellation. Define S=U'V-U V'. Polynomial row 1 becomes

    kappa+L^2 S = 2d(F_2 V-U G_2).                 (8)

Thus d divides kappa+L^2 S, with its full multiplicities. At every zero of d, L and S are nonzero, so

    gcd(d,L)=gcd(d,S)=1.

If d has any zero, L is nonzero. Since deg U=p-1-D0 and deg F_1<=p-2, equation (7) gives

    0<=deg L<=D0-1.                                (9)

This is precisely the polynomial freedom that the immersed argument loses when d=1. When d=1 the same degree comparison forces L=0; when D0>=1 it does not.

The cusp orders h_a are exactly the multiplicities of roots of d. Therefore the number N of distinct cusps and their orders satisfy

    N <= sum_a h_a = D0 <= min(p-1,q-1),
    h_a+1 = multiplicity of its image branch,
    h_a+2 = local map degree.

These statements include repeated roots of d. The row-1 congruence (8), together with (9) and gcd(d,LS)=1, is stronger than just the counting bound, but does not imply that d is constant.

There is one further elementary global obstruction: f and g cannot have a common polynomial right factor s(r) of degree greater than one. Suppose f=fbar(s), g=gbar(s). Choose a root a of s', and let e=ord_a(s-s(a))>=2. It is a common derivative zero. Every nonconstant linear combination of f-f(a),g-g(a) is a series in s-s(a), so its t-order is divisible by e. The two linear combinations in (4) have consecutive orders h+1,h+2, a contradiction. In particular any explicitly supplied common polynomial right factor of degree >1 excludes the chart pair. This proof uses no global polynomial-factorization theorem and makes no separate claim of function-field equality.

The comparison of leading r coefficients also gives the G-row degree bound used in the immersed note: if F is depressed, [r^(q-1)]G is constant in w. Indeed the coefficient of r^(p+q-2) in J is p times its w derivative, so it is zero for p,q>=2. Hence deg_r G_k<=q-2 for k>=1. This is compatible with (9), and does not force L to vanish at cusps.

## Higher-row jet constraints

For completeness, rows 2 and 3 give constraints beyond their values. In the local notation of the first proof set

    T2=2 A'D+C'B-A D'-2 C B',
    T3=3 A'H+2 C'D+E'B-A H'-2 C D'-3 E B'.

Their exact local forms are

    T2=3 t^h(vE-uH),
    T3=4 t^h(vF_4-uG_4).

Thus T2 and T3 and all their derivatives of order less than h vanish at a. The coefficient of t^h in T2 fixes 3(v(a)E(a)-u(a)H(a)); that in T3 involves the retained fourth-row values. Together with (1), these identities specify all the polynomial row constraints, including their cusp jets. In particular, equations (2)-(3) alone are not sufficient for extending arbitrary point data to full polynomial rows.

## Sharp polynomial cusp family (PROVED HERE)

For any integer D0>=1, choose any monic polynomial d(r) of degree D0 whose r^(D0-1) coefficient is zero. It may have arbitrary repeated roots subject to this centering. Put

    p=D0+1, q=D0+2,
    f(r)=p integral_0^r d(s) ds,
    g(r)=q integral_0^r s d(s) ds,
    F=f+lambda*w,
    G=g+lambda*(q/p)*r*w,
    kappa=lambda^2*q/p,  lambda != 0.              (10)

For any prescribed nonzero kappa one can choose lambda over C. Both zero rows are monic, F is depressed in r, and the only positive rows have r degrees 0 and 1, within p-2 and q-2. The boundary derivatives are f'=p d, g'=q r d, so their monic gcd is exactly d. Direct differentiation, valid for arbitrary d, proves the complete identity

    J(F,G)=p*d*lambda*(q/p)*r
            -lambda*(q*r*d+lambda*(q/p)*w)
          =-kappa*w.

Every root of d is a cusp, with its full multiplicity. At a nonzero root of multiplicity h, h1=h2=h and both first-row values are nonzero. At a=0, h1=h and h2=h+1; the second first-row component vanishes simply. An invertible determinant-one target interchange realizes the opposite zero stratum. In particular d=r^h gives

    F=r^(h+1)+lambda*w,
    G=r^(h+2)+lambda*(h+2)/(h+1)*r*w,
    local degree h+2, boundary pair (h+1,h+2).

This is an exact polynomial family satisfying every Jacobian row, stronger than a formal family satisfying only rows 0-3. It attains sum h_a=D0=p-1; choosing a centered squarefree d attains N=p-1. Thus no smaller universal total-cusp bound can follow from just the determinant and the displayed degree conditions for all p,q. No uniform bound on cusp order independent of p,q follows either.

The family also makes the first unsupported global inference explicit. Its first odd row has multiplier L=lambda/p in (7), and W=-kappa identically, so the divisibility (8) places no further restriction on d. The step “depression forces L=0” fails when d is nonconstant: degree only gives deg L<=D0-1. The row constraints supply no vanishing of that multiplier or of the first odd row.

To see nonzero higher rows without losing the exact determinant, one may apply the determinant-one target shear

    (F,G) -> (F, G+b F^2+c F^3)

to the one-cusp example. At r=0 its new second and third rows are G_2(0)=b lambda^2 and G_3(0)=c lambda^3, with b,c arbitrary, while F_2=F_3=0. The determinant stays -kappa*w, and the cusp's characteristic type is unchanged by this target automorphism. This is a local control for higher-row nonvanishing; no assertion is made that this extra shear preserves the previous r-degree bounds. A target interchange supplies nonzero F_2,F_3 controls as well.

These chart examples are not original polynomial Keller counterexamples. For example, in the single-cusp family with r=xy^3-cy and w=1/y, F becomes (xy^3-cy)^(h+1)+lambda/y, which has a pole at y=0. Original polynomial descent fails explicitly. No conclusion about actual-source admissibility follows from satisfying chart rows and r-degree bounds.

## Verification prediction and scope

Before running check.py, the predicted outcomes are: all four symbolic coefficient formulas agree with direct differentiation; (10) has exactly the stated full determinant for symbolic coefficients in d; the one-cusp examples have all three first-row zero strata after target changes, the predicted local degrees, and nonzero sheared higher rows. The script will print PASS or FAIL and return a failing exit status for any failed equality. The universal claims above rest on the algebraic and analytic proofs, not on the finite examples.

OPEN: A condition from the original cubic source that excludes the retained L and d, or proves sufficient polynomial descent/regularity for a further reduction. Neither the local cusp lemma nor the chart degree bounds construct that condition. The finite-normalization assumption in the trace note is not among this task's hypotheses; its sharper conditional bound D0<=p-2 is therefore not available here.

Verification completed: `python3 check_local_boundary_cusp_lemma.py` returned exit status 0, with **PASS: 43 checks; 0 failures**. The generic quartic divisor check is symbolic in all its lower coefficients; additional checks retain repeated roots, both vanishing first-row components, and arbitrary nonzero higher-row values. These checks do not assert original-source polynomial descent or replace the written proofs.

## Ported from the max branch (commits 7d7547d and f40f40c, 13 September 2026)

The following two controls were written on `origin/max` against the imported
copy of this note and are ported verbatim; the companion checker gained the
corresponding checks (PASS: 52 checks). They sharpen the obstruction: no
finite row depth and no formal completion can kill the multiplier L; the
proof must use the complete descent ideal globally, especially at
t=r*w=-c (the line x=0), together with finite support and the rectangle
bounds.

## Original-polynomial finite-row hostile control

Original polynomiality by itself still does not kill the multiplier at any
finite row depth. Put

    z=r*w=x*y^2-c,       u=w*(c+r*w)=x*y,
    S_N=(u/c)*sum_(j=0)^N (-z/c)^j
        =w+a_N*r^(N+1)*w^(N+2),
    a_N=(-1)^N/c^(N+1).

For centered monic `d` of degree `D`, set `p=D+1`, `q=D+2`,
`f'=p*d`, `g'=q*r*d`, and choose `alpha^2*q/p=kappa`. Then

    F_N=f+alpha*S_N,
    G_N=g+alpha*(q/p)*r*S_N

are original polynomials and retain the chart degree bounds whenever
`D>=N+2`. Their first-row multiplier is `L=alpha/p != 0`, while

    J_(r,w)(F_N,G_N)=-kappa*S_N*S_(N,w)

    =-kappa*(w+(N+3)*a_N*r^(N+1)*w^(N+2)
                +(N+2)*a_N^2*r^(2*N+2)*w^(2*N+3)).

Hence every row through `w^(N+1)` agrees with the target determinant,
including rows 0--3 when `N>=2`; the first defect is exact and visible.
This is a hostile control against any finite full-window argument. It is not
a Keller pair because the displayed later defect remains. The missing step
is compatibility of the complete infinite tail with both original descent and
the exact constant Jacobian, not another finite row or local cusp jet.

The completion itself is also hostile. With `z=r*w` and `u=w*(c+z)`, the
`z`-adic identity

    w=(u/c)*sum_(n>=0)(-z/c)^n

supports the formal pair

    F_infty=f+alpha*w,
    G_infty=g+alpha*(q/p)*r*w,

with `J_(r,w)=-kappa*w` and `L=alpha/p != 0` for every repeated or squarefree
`d`. It is not in `A` because `w` is not in `A`; the `S_N` above are its
finite polynomial approximants. Therefore compatibility at every finite depth
or in the completion does not imply global `Phi_h` divisibility: divisibility
by `t+c` is not closed under this coefficientwise limit. A successful descent
argument must use finite support and the rectangle bounds globally, especially
at `t=-c`.

Verification completed: `python3 check_local_boundary_cusp_lemma.py` returned exit status 0, with **PASS: 52 checks; 0 failures**. The generic quartic divisor check is symbolic in all its lower coefficients; additional checks retain repeated roots, both vanishing first-row components, arbitrary nonzero higher-row values, and the original-polynomial finite-row control. These checks do not assert original-source polynomial descent or replace the written proofs.
