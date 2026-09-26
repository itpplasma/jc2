# Primitive source quotient, actual residue coordinate, and exact same-prime contact

26 September 2026. AUTHOR PROOFS; fresh independent mathematical review
required. Consumer W16_SCOPE_ASSEMBLY, all-prime-adapter-coverage owner.
Read base e1f16a1a63a7928f02d73c31127039eb6d095cb0.
No W16 closure, universal numerical contradiction, or graph promotion.

The result applies to arbitrary finite beta support, not only pure beta.
It removes two previously free interfaces: artificial chart ramification
from a nonprimitive parameter, and same-chart contact excess between
DISTINCT generic places of one ACTUAL missing prime.

## 1. Exact Galois valuation calculation

Keep the original source field L=C(x,y) and the chart cover E=C(u,c):

    x=u^(-q),
    y=u^(q+e)c-sum_(j in J) b_j u^(q+e-j),
    q,e>=1, J finite in positive integers, b_j!=0.

J is the actual support of beta; zero coefficients are deleted before
computing gcds. Put

    g=gcd(q,{e-j:j in J}),
    s=gcd(g,e)=gcd(q,e,{j:j in J}).                        (1)

Empty sets mean g=q and s=gcd(q,e). Let v be the u-adic Gauss valuation
of E with residue field C(c). The extension E/L is cyclic Galois of degree
q: E=L(u), u^q=1/x, and this binomial has degree q by the x-adic valuation
of 1/x. Each q-th root of unity zeta acts as

    u -> zeta u,
    c -> zeta^(-(q+e))c
         +sum_j b_j (zeta^(-j)-zeta^(-(q+e)))u^(-j).       (2)

Substitution fixes x,y exactly. No source automorphism is being assumed.

The decomposition group preserving v consists exactly of the zeta for
which every negative-power coefficient in (2) is zero, namely

    D_v={zeta:zeta^q=1, zeta^(e-j)=1 for all j in J}=mu_g.

If a coefficient is nonzero, the largest such j gives v(sigma(c))<0,
whereas v(c)=0, so the valuation is not preserved. If all vanish, scaling
u and the transcendental residue c preserves the entire Gauss valuation.

On the residue field D_v acts by c -> zeta^(-e)c. Its kernel has order s.
In characteristic zero the inertia group has order the normal ramification
index. The residue extension is Galois with group D_v/I_v. Therefore

    ramification(E/L at v)=s,
    kappa(v|L)=C(c^(g/s)),
    [C(c):kappa(v|L)]=g/s.                               (3)

This uses standard DVR Galois theory at an actual divisorial valuation,
not invariants of an unrelated quotient ring. Primary statement checked:
Stacks Project 15.114, especially the decomposition/inertia definitions,
residue-field exact sequence and tame ramification, tags 09E3 and 0BU6:
https://stacks.math.columbia.edu/tag/09E3
https://stacks.math.columbia.edu/tag/0BU6
The concrete groups in (1)-(3) are computed above.

## 2. The nonprimitive case has an exact source-preserving quotient

Since s divides q,e and every j in J, set

    v0=u^s, q0=q/s, e0=e/s, beta0(w)=sum_j b_j w^(j/s).

Then the SAME x,y have the exact chart expression

    x=v0^(-q0),
    y=v0^(q0+e0)(c-beta0(1/v0)).                          (4)

For every source polynomial F, its old pullback is a Laurent polynomial
in u^s,c. If it is polynomial in u,c, uniqueness of Laurent coefficients
makes it polynomial in v0,c. Thus (4) preserves every source membership
condition, not only the first coefficient.

For the unchanged source pair, if

    J_(u,c)(A,B)=-q*kappa*u^(e-1),

the exact chain rule gives

    J_(v0,c)(A0,B0)=-(q/s)*kappa*v0^(e/s-1).              (5)

The new gcd s0 is one. Its chart valuation restricts primitively to L,
and the ramified-prime chain rule identifies e0 with the ACTUAL finite-
normalizer ramification e_M. Thus a selected ramified record still has
 e0=e_M>=2. It is not legitimate to identify the original e with e_M
before dividing by s.

This also resolves the apparent higher-tail ambiguity in a generic pencil.
If the implicit equation for c(u) has a unit c-derivative at u=0, its
coefficients depend only on u^s. Uniqueness of its formal solution gives
c(u)=C(u^s). Additional coefficients cannot secretly restore primitivity
of u in this SAME-source pencil. An arbitrary unrelated formal series is
not the implicit solution under consideration.

From now on rename the primitive q0,e0,beta0 back to q,e,beta. Then
s=1 and gcd(g,e)=1. These conclusions are consequences of the explicit
quotient, not new restrictions on which sources exist.

## 3. Actual boundary coordinate and correct branch counting

Assume the reviewed chart morphism maps u=0 dominantly to the actual
missing prime M, whose normalization is M~=A1. Formula (3) says its
function field inside C(c) is C(c^g). A coordinate t on M pulls back
polynomially to C[c], is invariant under mu_g, and generates C(c^g).
It is therefore affine linear in c^g. Choose its affine normalization so

    t=c^g.                                               (6)

Consequently the unchanged outputs on the boundary have the form

    A(0,c)=p(c^g), B(0,c)=r(c^g), p,r in C[t].             (7)

The target residue degree f is [C(t):C(p(t),r(t))]. It is NOT g.
For a generic transverse target line alpha P+beta1 Q=gamma, its boundary
polynomial

    H(t)=alpha p(t)+beta1 r(t)-gamma

has N=f*deg(Gamma) distinct roots t_1,...,t_N. Avoid t=0 and the finite
critical/special values. The chart cover has gN roots c, but the actual
source curve has only N places at M: the g lifts of each t_i are the
same place, related by the decomposition group and reparametrization.
This is why separately counting every c-root would overcount branches.

## 4. Exact contact, not just a lower bound

Use a maximal-pole source frame as in chart-conductor-contact-20260926.md.
After subtracting the limiting projective slope, write at each such place

    v=1/x=u^q,
    w=y/x=chi(u)+u^R c(u),
    R=2q+e,
    chi(u)=-sum_j b_j u^(R-j), 0<R-j<R.                  (8)

The frame and support inequalities in (8) remain explicit hypotheses.
A chart with j>R must first be re-adapted; no formula here silently applies
to it. The primitive quotient in section 2 preserves these inequalities.

List the exponents m_i=R-j increasingly. Set d_0=q,
d_i=gcd(d_(i-1),m_i), and

    K=sum_i (d_(i-1)-d_i)m_i, g=d_last.

The same g as in (1) occurs because R is congruent to e modulo q.
Since gcd(g,e)=1, gcd(g,R)=1. The earlier self-conductor argument gives

    c_self=K+(g-1)R-q+1,
    I0=K+gR=c_self+3q+e-1.                              (9)

Consider DISTINCT actual generic places i,j at M. Their c-constants
satisfy c_i^g=t_i != t_j=c_j^g. In the q conjugate factors defining their
intersection, roots of unity outside mu_g first separate at the fixed
chi exponents, contributing K. For the g remaining factors, the possible
coefficient cancellation would be

    c_i=zeta^R c_j, zeta in mu_g.

Because gcd(g,R)=1, this happens exactly when c_i^g=c_j^g. It is impossible
for distinct t_i,t_j. Hence ALL these g factors separate at order R, and

    I(branch_i,branch_j)=I0                              (10)

EXACTLY. The equality includes arbitrary higher implicit coefficients:
none can change an already nonzero coefficient at order R.

The earlier allowance for a positive same-chart excess E_p was appropriate
for two arbitrary formal branches with the same residue parameter. It is
not present for the distinct generic places of one actual M and one
unchanged generic pencil. Equal residue orbits represent the same place;
its implicit germ is unique at the transverse line. Special target lines
and degenerate boundary points remain outside this generic-line theorem.

## 5. Exact cross-branch budget on the same polynomial pencil

Let D be the total degree of this SAME generic source pencil curve. At a
place p on M, let T_p be its total intersection with all other branches at
the same projective point that do not belong to this M. This includes
other actual missing primes and target-infinity branches; none is silently
dropped. Adjunction with the exact chart Jacobian gives, as derived in
the preceding conductor packet,

    c_p=(D-3)q-(e-1).

Using the whole-curve conductor decomposition and (9)-(10),

    c_p=c_self+(N-1)I0+T_p,
    D*q-N*I0=T_p>=0.                                   (11)

In particular T_p is the SAME integer for every one of the N generic
places on M. There is no free E_p left in this interface. Each T_p is
still an actual geometric intersection sum, not a freely selected ledger.

For pure beta with gcd(q,e)=1, g=1 and
c_self=(q-1)(q+e-1), I0=q(q+e+1), as before. For mixed beta, the entire
finite gcd tower and the residue-orbit argument apply without replacing
beta by a pure monomial.

## 6. Controls and the remaining mathematical task

For q=2,e=3, chi=-u^6,R=7, the implicit branches are
 (w+v^3)^2-a^2 v^7=0.
The choices a and -a describe the same branch. Choices a,b with a^2!=b^2
have intersection 14=I0. Counting a,-a as distinct would manufacture a
spurious exceptional contact. The q=3,e=2,chi=-u^6,R=8 example similarly
uses the actual residue a^3 and contact 24. The companion checker compares
these and mixed-prefix examples by polynomial resultants, not only gcds.

The theorem supplies a uniform primitive mixed-beta field/ramification
adapter and exact same-prime contacts. It does NOT supply an upper or lower
bound on the remaining T_p strong enough for a contradiction, and does not
prove an outer-face descent for mixed beta. Those are distinct remaining
objectives. In particular, (11) is not to be relabeled as the missing global
degree upper bound. Its geometric information must be used with a genuinely
additional relation or obstruction on the actual cross-branch terms.
