# Canonical primary order: weight bands, all branches, and the missing orbit

19 September 2026. **AUTHOR-PROOF; fresh independent Luna review pending.**
This is a mathematical continuation, not an independent review or a JC2 proof.
Base inspected: `c6fe97d9bfccad4f99d0d52d00af15e44bb7f253`; concurrent
`6ce473947ca4b7a1f9073e5e299e63562fa0725d` was also inspected.
The canonical claim below is exactly the coefficient-kernel target of notes
64/70, with a nonzero scalar lambda allowed. It does NOT assert arbitrary RNS
coverage or identify a translated-prefix slice with the canonical slice.
Checker: `check_primitive_primary_mechanism.py` (controls, not a universal proof).

## 1. Exact theorem to review

Let a,b,k be positive integers, r>=2, gcd(a,b)=1, and lambda in C*.
Put M=ar, N=(k+b)r, D=M+N, L=a+b, rho=ak, E=rho*r. Set

    H=y^k(x^a y^b-1),       P=H^r+lambda*x+Delta.

Require Delta to be supported in [0,M] x [0,N] and to satisfy the complete
canonical jet condition

    Delta(t^b, t^(-a)+t^(a(k-1))*w) in t^(b+1) C[t,w].       (K)

The expression before imposing (K) is a Laurent polynomial. In particular,
(K) means that ALL coefficients t^e*w^h with e<=b vanish, not just a finite
list of w powers chosen experimentally.

Form the actual degree-D projective gradient polars at [0:1:0]:

    Phi(sigma,X)=sigma^D P(X/sigma,1/sigma),
    F=Phi_X,       G=D*Phi-sigma*Phi_sigma-X*Phi_X.

**Theorem P (author proof below).** Under these hypotheses,

    Res_X(F,G) = C0*lambda^(a(r-1))*sigma^I + O(sigma^(I+1)),
    I = M*(D-k-1)-b,
    C0 = (-1)^(M-1) M^M (kr)^(a-1) (b/a)^(a(r-1)) != 0.  (P)

Consequently the local primary intersection is finite and equals I.
No genericity in the coefficients of Delta is imposed. No condition ak>b,
no squarefreeness of the complete polar, and no gcd condition on r are needed.
The coefficient of x^M*y^N remains one as a consequence of (K).

The result is uniform on this defined canonical kernel. It does not supply
(K) for an arbitrary Keller/RNS source. Its translated-prefix extension is a
separate source-adapter problem. Independent review must verify the complete
weight-band argument and the all-root count below, not only run samples.

## 2. The jet kernel has an explicit basis

Group the monomials of Delta by signed weight d=b*i-a*j. For each nonempty
weight group, let (i0,j0) be the pair of smallest i. Primitivity gives exactly

    (i,j)=(i0+a*q,j0+b*q),       0<=q<=ell_d,
    Delta_d=x^i0*y^j0 R_d(Z),   Z=x^a*y^b,  deg R_d<=ell_d<=r.

In the canonical chart, with Y=1+t^rho*w,

    Delta_d(t^b,t^-a Y) = t^d Y^j0 R_d(Y^b).

The coefficient t^(d+rho*h)*w^h is the h-th Taylor coefficient at Y=1.
Different weight groups cannot cancel this coefficient: d=e-rho*h is
uniquely recovered from the row (e,h). Because Y^j0 is a unit at Y=1 and
Y->Y^b has nonzero derivative there, (K) is equivalent to

    (Z-1)^s_d divides R_d(Z),
    s_d=max(0, floor((b-d)/rho)+1).                         (2.1)

Therefore an explicit basis of K in this weight group is

    x^i0*y^j0 * (Z-1)^s_d * Z^q,
    0<=q<=ell_d-s_d.                                     (2.2)

If s_d>ell_d, the weight group is zero. This replaces a global dense jet
nullspace with small univariate divisibility problems. Its dimension is
sum_d max(0,ell_d-s_d+1). The checker compares this basis with an independently
assembled binomial jet matrix, including a nonprimitive comparison below.

For a nonzero group, d+rho*s_d>b and s_d<=r imply d>-rho*r=-E.
Thus no perturbation term is on or below the seed's primary Newton edge.
In particular the corner group d=-E is zero. This proves the leading-face
claim from the kernel; it is NOT assumed from the rectangle alone.

## 3. Outer weighted chart and all root clusters

Use a NEW parameter t for the exact projective cover

    sigma=t^a,       X=t^L U.

Then

    Phi(t^a,t^L U)=t^(L*M) A(t,U),
    A(0,U)=(U^a-1)^r,
    F(t^a,t^L U)=t^(L*(M-1)) f(t,U),     f=A_U,
    G(t^a,t^L U)=t^(L*M) g(t,U),
    g=kr*A-(t/a)*A_t+(b/a)*U*A_U.                         (3.1)

The last equation is the chain rule with the actual projective Euler polar.
It must not be replaced by an Euler expression from a different chart.
At t=0,

    f0=ar U^(a-1)(U^a-1)^(r-1),
    g0=r (U^a-1)^(r-1)*((k+b)U^a-k).

The polynomial f has degree M-1 and unit leading coefficient M+O(t).
Its roots, with multiplicity, split by Hensel/Weierstrass into:

    a-1 roots tending to U=0;
    r-1 roots tending to each zeta with zeta^a=1.

When a=1 the first group is empty. On the first group g is a unit, since
its value at (0,0) is kr*(-1)^r. Multiple or ramified roots within a cluster
are retained; only the DISTINCT clusters need the coprime-factor Hensel lemma.
There is no root at U=infinity because the leading coefficient is a unit.

## 4. Inner chart: use H itself as the transverse coordinate

For each zeta^a=1 introduce v by

    U=zeta*(1+t^rho*v)^(1/a),      U^a-1=t^rho*v.

The chosen power-series root is a unit with constant term zeta. In the
original source coordinates x=t^b U, y=t^-a, one has H=v exactly.
Each basis term (2.2) becomes

    t^(d+rho*s_d) U^(i0+a*q) v^s_d,

which is divisible by t^(b+1). Consequently, on EVERY cluster,

    A(t,U(t,v))=t^E B_zeta(t,v),
    B_zeta=v^r+lambda*zeta*t^b+t^(b+1) R_zeta(t,v),
    R_zeta in C[[t,v]].                                    (4.1)

The lambda term initially is lambda*t^b*U; replacing U by zeta changes it
only in t^(b+rho), which belongs to the remainder since rho>=1. This also
explains why ak>b is unnecessary. When ak<=b one must keep the higher terms
of H in the original w chart, or simply use the exact coordinate v=H.

Differentiation at fixed t gives

    f=t^(E-rho) a U^(a-1) (B_zeta)_v.                       (4.2)

The derivative (B_zeta)_v=r v^(r-1)+t^(b+1)(R_zeta)_v is v-regular of order
r-1. Its distinguished factor gives exactly r-1 roots v_j(t), all of positive
valuation, counted with multiplicity. Their images under U(t,v) are roots of
f in the zeta cluster. Since that cluster has degree r-1, these exhaust it.
This root-count argument is essential: a convenient one-branch expansion would
not prove the resultant statement.

At fixed U, t*v_t=-rho*v. Using (3.1), (4.2), and E/a=kr, restriction to
f=0 cancels BOTH the E term and all transverse derivative terms:

    g|_(f=0) = -(t^(E+1)/a) (B_zeta)_t.                    (4.3)

But (B_zeta)_t=lambda*zeta*b*t^(b-1)+t^b S_zeta(t,v).
Evaluating at each v_j therefore gives

    g(t,U_j(t))=-(b/a)*lambda*zeta*t^(E+b)
                 + terms of strictly larger valuation.   (4.4)

No lower-parameter pivot is divided out. The coefficient is nonzero for all
allowed specializations. This is the mechanism: the critical equation kills
motion in the transverse direction, leaving the first true t-residual.

## 5. Norm, cover scaling, and leading coefficient

The product formula for a degree-(M-1) polynomial f and degree-M polynomial g
now gives

    ord_t Res_U(f,g)=a*(r-1)*(E+b).

This counts the a clusters; the U=0 group contributes units. The constant
coefficient of the leading term is

    M^M * (kr*(-1)^r)^(a-1)
        * product_(zeta^a=1) (-(b/a)*lambda*zeta)^(r-1)
    = (-1)^(M-1) M^M (kr)^(a-1) (b/a)^(a(r-1))
        * lambda^(a(r-1)),

because product_(zeta^a=1) zeta=(-1)^(a+1).
The exact resultant scaling is

    Res_X(F,G)(t^a)=t^(L*M*(M-1))*Res_U(f,g).               (5.1)

Indeed the row factors contribute 2*L*M*(M-1), while X=t^L U contributes
L*M*(M-1), which must be subtracted, not added a second time.
Dividing the t-order by a yields

    I = (L*M*(M-1)+a*(r-1)*(ak*r+b))/a
      = M*(D-k-1)-b.

This proves (P), subject to independent checking of the written argument.
The finite test program does not substitute for sections 2--5.

## 6. Why the nonprimitive failure is a missing-orbit failure

Let g=gcd(a,b), a0=a/g, b0=b/g, Z0=x^a0*y^b0. The same weight grouping has
step (a0,b0) and degree ell_d<=g*r. The canonical kernel condition gives

    (Z0-1)^s_d divides R_d(Z0),

not divisibility by (Z0^g-1)^s_d. It controls the edge component Z0=1 and
leaves the other g-1 components untested. Equivalently, under the deck action
of sigma=t^a the roots U^a=1 split into g orbits (U -> omega^(-b) U).
For g=1 there is one orbit; for g>1 one canonical chart is insufficient.

For the note-64 witness (a,b,k,r)=(2,2,2,2), the independent replay gives

    outer baseline: L*M*(M-1)=48,
    U=0:  ord_t g=0,  leading coefficient 4,
    U=+1: ord_t g=10, leading coefficient -1,
    U=-1: ord_t g=6,  leading coefficient 4.

Hence I=(48+10+6)/2=32. The old 34 would require both nonzero clusters to
have order 10. On x=-t^2, y=t^-2+t^2*w, the perturbation has a leading pole
4*t^-2. Dividing by a different cover index cannot remove that pole or turn
32 into 34. The other component simply did not obey the retained-jet condition.

**All-component repair (author corollary).** For arbitrary positive a,b, impose
(K) on every edge-component chart, equivalently

    (Z0^g-1)^s_d divides R_d(Z0) in every weight group.      (6.1)

The basis is x^i0*y^j0*(Z0^g-1)^s_d*Z0^q, 0<=q<=ell_d-g*s_d.
Now s_d<=r on nonzero groups, the leading face is preserved, and the proof
in sections 3--5 applies to every root. Formula (P), including its leading
coefficient, follows without primitivity under this stronger all-component
hypothesis. This does NOT retroactively validate the old one-chart claim.
Two exact nonprimitive all-component controls are included in the checker.

## 7. Moving-prefix lemma: the route beyond the canonical kernel

Do not equate this theorem with the already different translated family.
Here is the precise mechanism to test there. Suppose in one cluster

    U=h(t)+t^rho*v,
    A(t,U(t,v))=t^E B(t,v),       E=ak*r,
    B=c*v^r+ell*t^b+t^(b+1)R(t,v),  c*ell!=0.

In (3.1), every h'(t) contribution is a multiple of B_v. Also E/a=kr.
Therefore on the actual polar f=A_U=0,

    g=-(t^(E+1)/a)*B_t,

and its leading order is E+b, independently of h. This lemma requires the
normal form, all-cluster coverage, and source coefficient links to be PROVED.
A local change of variables need not be a global polynomial automorphism, but
its exceptional factors and transformed polar equations must be retained.
If B has an earlier t-dependent term surviving on B_v=0, the conclusion changes.
The lemma tells Luna exactly which source statement is sufficient; it does not
supply that statement for all passports or all prefixes.

In the original canonical source chart sigma is actually

    sigma=t^a/(1+t^rho*w),

whereas sigma=t^a is EXACT in the separate weighted projective cover used in
section 3. The unit does not affect a valuation at a branch through w=0, but
one must not equate the two substitutions when taking derivatives or resultants.
This sharpens the parameter bookkeeping in note 70 without altering its samples.

## 8. Review and source boundaries

Priority review points: equivalence (2.1), absence of lower Newton faces,
Weierstrass exhaustion of r-1 roots per cluster, all multiplicities, the factor
a in (5.1), and the all-component condition in section 6. Do not replace any
of these with successful samples. The statement has no arbitrary-source or
Keller premise: it is about the explicitly defined polynomial family only.

The nonprimitive witness remains valid. The existing q3 translated-family
proof remains separate. Neither all positive source rectangles nor one large
weight satisfying u+v>=16 implies membership in (K). No paper publication,
novelty, Lean completion, or unrestricted JC2 claim is made.

Classical input consulted: Gwozdziewicz--Lenarcik--Ploski,
*Polar invariants of plane curve singularities: intersection theoretical
approach*, arXiv:0901.1552v1, section 1.2 (Weierstrass/Newton--Puiseux
factorization and root valuations), section 1.1 (intersection multiplicity).
https://arxiv.org/html/0901.1552v1
The specialized kernel proof and coefficient calculation above are new
AUTHOR deductions in this handoff; no literature novelty claim is asserted.
