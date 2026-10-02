# Global saturation support, exact local narrowing, and remaining bridges

Consumer B0_NEW_GLOBAL_INPUT. Universal necessary lemmas and precise block;
no all-positive uniqueness theorem or source promotion.

## Frozen source and inputs

Base: `1c31b4fefc97e258b4545d3ac71fca91ccdaab61`.
Full tracked `git diff HEAD --binary` SHA256, including staged state:
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
Exact input SHA256:

- `docs/agent/mathematical-contract.md`:
  `9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5`.
- `research/jobs/B0/source-global-sol-20261002/euler-family/sol-20261002-whole-multiple-fibers.md`:
  `e56eaab133272ce3d52b139c4b4cd9f3998669159735e0ca08d8ac31764dbb39`.
- `research/jobs/B0/source-global-sol-20261002/euler-family/sol-20261002-all-positive-review.md`:
  `f3ed736bce0467c6e8d0fa9e493f8252b9ee69b0c4ee116ed35ad9545a6343a4`.

The requested short review filename was absent; the exact matching
`sol-20261002-all-positive-review.md` above was located and read.
Contract previously read in full. Field C; S=C[x,y]. No source curve or
infinity valuation is deleted, and no finite search is used.

Assume E is polynomial on all A2, div E=c=r+s, every zero nondegenerate
of the identical positive coprime type 1<r<s, and its zero set is finite
and nonempty. Assume H=F/G is reduced and CHECKED primitive with connected
generic fiber on its actual carrier A2 minus B. The checked B=Z(E)
equality and E=lambda W/d are retained, where

    W=(G F_y-F G_y, F G_x-G F_x), d=gcd(W_x,W_y).

These assumptions concern this H only; no actual Keller primitive
replacement or whole-member adapter is assumed.

## 1. Complete affine support theorem

For EVERY irreducible component C of a complete pencil member, let m_C
be its multiplicity in that member. Then, up to a scalar,

    d=product_(m_C>=2) C^(m_C-1).                       (S)

The product runs across ALL member values and EVERY component. There are
no extra affine factors of d. Proof: at the generic point of C outside
the finite base set choose a target chart with reduced local numerator
L=C^m U and denominator T a unit. Then

    T dL-L dT = C^(m-1)(m T U dC+C(...)).

Since C is reduced in characteristic zero, at least one component of dC
is nonzero modulo C. Thus the common coefficient order is exactly m-1.
Conversely, if an irreducible divisor divides both coefficients of W,
the restriction of dH along its function field vanishes. In characteristic
zero H is constant there, so it is a component of one pencil member.
The first calculation applies and proves (S). This includes the pole
member by using 1/H. It does not replace m_C by a whole-member gcd.

Coprimality and E(H)=0 give a polynomial common Darboux cofactor K:

    E(F)=KF, E(G)=KG, K=-lambda J(F,G)/d.

The global divergence certificate is exactly

    E(d)=(2K-c)d.

Therefore the same-source rational function V=FG/d satisfies

    E(V)=cV,
    i_E(dx wedge dy)=lambda V dlog H,
    dlog H wedge dV=-(c/lambda) dx wedge dy.            (L)

These are identities in the original function field, with all their
poles retained. In particular E itself is not being replaced by its
foliation or by a time-rescaled field.

## 2. Exact two-value equivalence and local consequence

For a Mobius change H'=F'/G', the unsaturated W' is det(M)W and d' is
a scalar multiple of d. Apply (S) in this SAME new frame. One obtains

    F'G'/d' is polynomial
    iff every repeated-component value belongs to the two values
        represented by F'=0 and G'=0.                 (T)

Indeed the valuation is +1 on every component of these two members,
and -(m_C-1) on every repeated component of another member. Components
of multiplicity one outside the two members have valuation zero.
Thus existence of a polynomial V' in a pencil frame is exactly a bound
of two on the set of repeated-COMPONENT values. It is stronger than
counting whole-member multiplicities; that count ignores partial members.

If such a polynomial V' exists, it is a scalar times rad(F'G'). At any
positive zero, formal nonresonant coordinates diagonalize E to
r u partial_u+s v partial_v. Its polynomial eigenfunction V' has weight
r+s. The ONLY nonnegative integer weight solution ir+js=r+s is i=j=1:
the alternatives j=0 or i=0 require forbidden divisibility by r or s.
Therefore V'=a uv with a!=0 in the completed local ring.

Since F',G' are coprime and both vanish there, each occupies one of the
two axes. Writing F'=unit*u^m and G'=unit*v^n, invariance of H' first
gives rm=sn. The remaining unit quotient is E-invariant and hence constant.
Consequently m=s ell,n=r ell for a positive integer ell, with the two
roles possibly interchanged. This is an exact local multiplicity result.
It does not say ell=1, does not align the axis roles at different zeros,
and does not address components of a complete member missing B.

Generic connectedness of H is not a claim that its germ at each base
point has one generic branch: locally H can be a rational function of
v^r/u^s, and local branches can reconnect outside that neighborhood.
Only the triangularizable theorem reviewed below has excluded that
possibility on its whole carrier.

## 3. Every infinity valuation remains in the same identity

Resolve the pencil on a smooth projective surface X. Retain every divisor
over the original infinity line, and distinguish divisors over finite B.
For EVERY such divisorial valuation nu_D, without a sign assumption,

    nu_D(V)=nu_D(F)+nu_D(G)-nu_D(d).

The pullback of (L) remains exact, including the actual pullback of
Omega=dx wedge dy. Here is its local coefficient budget, which exposes
rather than removes possible cancellations. Choose a target frame in
which H is a unit generically on a dicritical D. In coordinates D:u=0,
write V=u^n b and Omega=u^k a du wedge dv with a,b units. If n!=0,
the nonconstant tangential H gives

    k=n-1.

If n=0, both H and V are regular units generically there, so k>=0;
the identity does not prohibit finite-nonzero V at this boundary.

For a vertical D, choose a target frame in which H=u^m A, m>0, A a unit,
and write the corresponding V=u^n B. The leading coefficient of
dlog H wedge dV is

    u^(n-1)(m partial_v B-n B partial_v A/A).

Thus k=n-1+epsilon_D, epsilon_D>=0, where epsilon_D records the exact
cancellation order; when the displayed coefficient is nonzero it is
zero. These expressions hold at every generic boundary divisor, with
the actual target frame and canonical discrepancy retained. No local
node hypothesis bounds those cancellation orders or sums of infinity
valuations here. The exact projective identities do not on their own
produce the two-value bound in (T).

## 4. Two separate first bridges and surviving suffix

First missing implication: full all-positive polynomial E plus checked
primitive H implies that repeated COMPONENTS occur over at most two
values, equivalently that some frame has polynomial V' in (T).
The saturation certificate proves their exact support, not this bound.

Second missing implication, even after that first step: those two
complete members have globally uniform gcd multiplicities. The local
(s ell,r ell) result alone does not control components missing B,
global axis allocation, or different local ell. None is supplied by
whole-fiber orbifold counting after the fact.

Surviving suffix: (S), (L), (T), the conditional exact local weight
consequence, and the uncancelled infinity budgets above. They are reusable
source-full necessary lemmas. They do not prove at most one zero, do not
declare either whole member multiple, and do not assume an actual Keller
first-integral adapter has passed.

## 5. Independent reconstruction of the triangularizable theorem

Frozen author input `sol-continuation-saturation-falsifier.md` SHA256:
`0019a442f9b86eab6aff2f4dda5b2abfd345a302e0de48d79a4dac9b2bfdbaff`.
Verdict: ACCEPT its stated unbounded triangularizable theorem, with the
extra triangularizability hypothesis retained. Fresh algebraic review;
no author checker was run and no universal source adapter is promoted.

Independently: in triangular coordinates E=A(x)partial_x+
(B(x)y+C(x))partial_y, divergence gives B=c-A'. Constant nonzero A
has no zero; A=0 has a zero curve. Every repeated root of A would have
eigenvalues 0,c. Every simple root a either gives one zero and
A'(a) in {r,s}, or has B(a)=0,C(a)!=0 and A'(a)=c. The excluded
B(a)=C(a)=0 case is a complete zero line. Thus EVERY root, including
ones with no zero above it, has positive derivative in {r,s,c}.

If deg A>=2, dx/A has exactly these simple finite poles, positive
residues 1/A'(a), and zero residue at the ONE infinity point. Their
complete sum cannot be zero. Hence A=alpha(x-a), B=beta, with
{alpha,beta}={r,s}. Polynomial shift y-h(x-a) solves
alpha u h'-beta h=C(a+u): every coefficient denominator alpha*n-beta
is nonzero, including n=0, by positivity and coprimality with r>1.
This gives a polynomial automorphism to weighted Euler on ALL A2.

Its invariant field is C(tau), tau=v^r/u^s. If H=phi(tau) has degree
k>1, a generic fiber comprises k irreducible binomial curves meeting
only at the removed origin, so it is disconnected. Primitive connected
H forces phi Mobius. The two complete multiple members then have
multiplicities r,s; every other member is irreducible reduced. Direct
reconstruction gives d=u^(s-1)v^(r-1), W=d(r u,s v), and the complete
generic normalization has its sole infinity point with time-form residue
-1, balancing +1 at the retained node. No degree cutoff, missing root,
or extra infinity point enters this argument.

This establishes one zero ONLY in that stated class. The universal
triangularizability implication remains unproved and is not assumed.
