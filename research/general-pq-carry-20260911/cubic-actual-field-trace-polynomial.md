# Actual field traces of reciprocal source coordinates

13 September 2026. PROVED HERE at the actual triple-root scopes below;
independent Astra/max audit PASS. Mathematical input frozen at JC2 base
`1f414a95d157b598a5f718825de0e6132bea8f3e`; see
`source-reduction-wave-independent-review.md` for the scoped audit.
This continues `cubic-source-period-and-target-moments.md` with actual
field traces and a primitive source equation. The Euler consequence is
conditional on finiteness. Original unrestricted JC2 remains OPEN.

## Scope and dependencies

Assume the actual triple-root cubic hypotheses from the reviewed source
model, including

    r=xy^3-cy, w=1/y, x=cw^2+rw^3, c!=0,
    P,Q in C[x,y] intersect C[r,w], J_xy(P,Q)=kappa!=0,
    deg_x P=p, deg_x Q=q, [x^p]P=y^(3p), [x^q]Q=y^(3q).

Write the literal transforms as F(r,w),G(r,w).  Their boundary
parametrization is

    f(r)=F(r,0), g(r)=G(r,0), deg f=p, deg g=q,
    C(f,g)=C(r), J_rw(F,G)=-kappa*w.

The source theorem supplies this actual residue-field equality; it is
not inferred by specializing a generic field equality.  All roots of
f',g' and their multiplicities are retained.  Put K=C(P,Q), L=C(x,y),
mu=[L:K], and let X be the finite normalization of C[P,Q] in L.

Banked source dependencies at the base are `docs/proof.md` (finite
normalization, open source immersion, finite flatness),
`docs/plane-boundary-and-fibers.md` (geometrically irreducible generic
Keller fibres and Riemann--Hurwitz),
`active-gap-two-finite-source-model.md`,
`immersed-source-cyclic-keller-reduction.md` (pure triple-root x edges),
and `dc2-full-moment-boundary-transfer.md` (actual f,g and the split
boundary expansion).  Rational Luroth and polynomial right-factor
descent are reconstructed below at the necessary one-variable scope.
The full-moment formula here is proved directly by global residues;
no extra DC2 module identification or external dicritical theorem is
needed.

FIRST GAP: use the resulting primitive source equation and its target
boundary factors to construct a smaller genuine Keller pair or exclude
every possible remaining opposite boundary.  Neither a trace nor a
finite-N balance alone supplies that conclusion.

## 1. N sits inside the actual finite normalization

Let N=U union V be the two-chart surface in the first period note, with
U=Spec C[x,y] and V=Spec C[r,w].  Its only critical divisor for the actual
map to the target is E={w=0}, and E maps nonconstantly by (f,g).

Every element of O(X) is integral over C[P,Q], hence integral over
O(N).  Normality of N therefore puts it in O(N).  Thus there is an
actual map j:N->X inducing the identity of L.  The composite N->A^2 is
quasi-finite: a curve in a fibre would have to lie in its critical
divisor E, but E is irreducible and has nonconstant image.  A
positive-dimensional fibre contains a curve, so all fibres are finite.
The map j is separated, quasi-finite, birational and of finite type.
Zariski's main theorem and normality of X make j an open immersion.

Consequently N is an OPEN SUBSET of the actual finite normalization.
This does not assert that N=X or that N->A^2 is finite.  The chart
V->A^2 is already nonproper along

    r=-c*t+a*t^3, w=t^(-1),

whose limit is the original point (x,y)=(a,0) in U.  This path proves
nothing about properness of N->A^2, because N contains that limit.

## 2. Both source projections locate every pole of y

The generic Keller fibres here are geometrically irreducible.  Explicitly,
P cannot be h(H) with polynomial H and deg h>1: a root a of h' is taken
by the nonconstant polynomial H, and then dP vanishes, contradicting the
Keller identity.  The noncomposite/generic-geometric-irreducibility
theorem quoted with checked hypotheses in `docs/plane-boundary-and-fibers.md`,
section 1 (Arzhantsev--Petravchuk, Theorem 1), therefore applies.  The
same argument applies to Q.  Thus the projective generic fibre used
below is connected, not a disjoint union to which a single-genus
Riemann--Hurwitz formula would be inapplicable.

On the smooth projective generic fibre P=s, the function y has degree
p: its field extension is defined by P(x,y)-s, of x-degree p.
The boundary E has p geometric points on this fibre, because deg f=p.
At each, w is a uniformizer and y=1/w has a simple pole.  These p poles
exhaust the degree of y.  Hence y has no other pole on this entire
projective generic fibre.

At any Q-polar point of this fibre, y must vanish.  It cannot have a
pole by the preceding paragraph, since Q is regular at E.  If y were
a unit, the leading coefficient y^(3p) of P as a polynomial in x
would be a unit.  The equation P=s would make x integral over the
valuation ring, hence regular; original polynomiality would then make
Q regular, a contradiction.

The same argument on Q=t uses degree q and the pure coefficient
y^(3q): E supplies all q simple y poles, and y vanishes at every
P-polar point.

This also proves the GLOBAL finite-target statement.  Every target
prime divisor dominates at least one of the P and Q lines.  A further
divisor of X at which y had a pole would therefore occur on at least
one of the two generic fibres and violate its exhausted pole budget.
Thus E is the only finite-target pole divisor of y, with v_E(y)=-1.
Every prime B in X minus N has v_B(y)>0 and v_B(x)<0: a unit y would
again force x regular, and a valuation containing C[x,y] has its
centre in the original open U.  These extra divisors are retained.

## 3. Exact full-moment/field-trace identities

For every integer k>=1,

    Tr_(L/K)(y^k)=G_(y^k)(P,Q).                       (1)

Here on the generic P=s curve the full moment is

    G_(y^k)(s,z)=sum_(a finite-valued missing)
                 Res_a(y^k*dQ/(z-Q)).

Proof. Work over an algebraic closure of C(s) and choose z generic.
At each point Q=z the differential has residue -y^k; their sum is
-Tr(y^k).  At an original affine point away from Q=z there is no pole.
At any finite-valued missing point other than E, y is regular and no
residue occurs.  At a Q-polar point, y vanishes, while dQ/(z-Q) has
only a logarithmic pole, so the residue is again zero.  Global residues
therefore prove (1).  The identity descends by Galois invariance.  The
argument works with repeated boundary values as well; primitive (f,g)
below additionally separates their generic values.

The exact local expansion at K0(r_i)=f(r_i)=s is

    Q=g(r_i)-kappa*w^2/(2*f'(r_i))+O(w^3).

It gives the two concrete identities

    Tr(y)=0,
    Tr(y^2)=-kappa*sum_(f(r_i)=P)
                       1/(f'(r_i)*(Q-g(r_i))).       (2)

The second rational function is nonzero.  The values g(r_i) are
generically distinct because C(f,g)=C(r); each displayed pole has
nonzero residue.  These are equalities in the original target field,
not just leading evaluations at w=0 and not traces on a Kummer cover.

## 4. An actual primitive polynomial with controlled target coefficients

First y is a primitive element for L/K.  Indeed over k=C(y), rational
Luroth writes k(P,Q)=k(h) inside k(x).  The polynomials P,Q have their
only x-pole at infinity.  The intermediate place under infinity is
k-rational, and the whole fibre over it is just infinity (otherwise P
would have another pole).  A rational generator with its sole simple
pole at that intermediate place pulls back to a polynomial h in k[x].
Then P and Q are polynomials in h over k.  If deg_x h>1, h_x is a
nonconstant common divisor of P_x,Q_x in k[x], contradicting their
Keller Bezout identity P_x*Q_y-Q_x*P_y=kappa.  Hence deg h=1 and

    C(P,Q,y)=C(x,y).                                  (3)

Let Gamma(S,T)=Res_r(f(r)-S,T-g(r)), normalized monic in T.  Primitive
(f,g) implies Gamma is reduced irreducible with T-degree p and
S-degree q; both extreme leading coefficients are nonzero constants.
The primitive polynomial of y has the form

    Gamma(P,Q)*Y^mu+A_2(P,Q)*Y^(mu-2)+...+A_mu(P,Q),  (4)

with nonzero A_mu and no Y^(mu-1) term.  For every j>=2,

    A_j in C[P,Q], deg_Q A_j<=p-1, deg_P A_j<=q-1.     (5)

To prove this, consider the monic minimal polynomial over K.  Away
from Gamma all y conjugates are integral by section 2.  At generic
Gamma, exactly two conjugates have valuation -1/2: E has ramification
index two and residue degree one.  All others are integral.  Every
elementary coefficient consequently has pole order at most one.
Multiplying by Gamma puts every coefficient in C[P,Q], since that
ring is normal and the statement has been checked at all its prime
divisors.  Equation (2) makes the first coefficient zero and gives a
genuine pole in the second, so Gamma is the exact primitive leading
coefficient, not an arbitrary common denominator.

At Q=infinity on generic P, every conjugate of y tends to zero.
Thus each nonleading monic coefficient has positive valuation there,
which proves its strict T-degree drop in (5).  Swapping P,Q proves
the strict S-degree drop.  The second coefficient is explicitly

    A_2=(kappa/2)*Gamma(P,Q)*sum_(f(r_i)=P)
                          1/(f'(r_i)*(Q-g(r_i))),    (6)

and has the sharper bounds deg_Q A_2<=p-2 and deg_P A_2<=q-2.
For the first bound, the top T coefficient cancels because
sum 1/f'(r_i)=0 for a degree-p polynomial with p>=2.  The Q-fibre
trace formula gives the analogous cancellation using g' for the
second bound.  All later coefficients in (4) are retained.

## 5. The constant term retains every missing opposite divisor

The original line L0={y=0} has a nonconstant immersed polynomial
parametrization (P(x,0),Q(x,0)).  It is also primitive: any proper
polynomial right factor would have a critical derivative, at which
both x derivatives would vanish, contradicting the original Jacobian.
Let Gamma_0 be the reduced equation of its image.

For each prime B in X minus N, put b_B=v_B(y)>0 and let d_B be its
residue-field degree over its reduced target curve Gamma_B.  The norm
divisor formula gives, up to a nonzero scalar and allowing repeated
target images,

    Norm_(L/K)(y)=Gamma_0*product_B Gamma_B^(b_B*d_B)/Gamma.

Therefore

    A_mu=constant*Gamma_0*product_B Gamma_B^(b_B*d_B). (7)

This product is over all missing primes, including unramified ones.
The order-one zero on L0 and its residue degree one explain the
exponent of Gamma_0.  No other original affine divisor is a zero of y.
If N=X is finite over the target, the product is empty and A_mu is a
scalar multiple of Gamma_0.  Without finiteness that simplification is
invalid.  The bounds (5) supply numerator degree budgets but do not
prove the absence of any extra factor.

## 6. A finite-N Euler/Riemann--Hurwitz restriction

Assume in this section ONLY that N->A^2 is finite, equivalently N=X.
Let d(r)=gcd(f'(r),g'(r)) and H=deg d.  Then

    mu=H+3,                                         (8)
    n_Q+2*g_P=p-H-1>=1,                             (9)
    H<=p-2.                                        (10)

Here g_P is the genus of the smooth projective generic P fibre and
n_Q>=1 is the number of its Q-polar points.  The symmetric equation is
n_P+2*g_Q=q-H-1.

Local proof. The critical divisor is reduced and equals E.  Its
Jacobian has nonzero gradient, so the differential has rank one at
every point of E (rank zero would make that gradient zero).  At a
common derivative zero r=a of order h=ord_a d>=1, choose a generic
linear target coordinate u whose transverse derivative is nonzero and
whose restriction to E has order h+1.  It is a source local coordinate.
In complementary source coordinate t, E is u=phi(t), ord phi=h+1.
For the other target coordinate v, its derivative at fixed u is

    partial_t v=unit*(u-phi(t)).

Putting u=0 and integrating gives ord_t(v(0,t)-v(0,0))=h+2.
Thus the finite local degree is h+2.  At an immersed E point, the
ordinary reduced-fold calculation instead gives degree two, the same
formula with h=0.  No cusp simplicity or squarefree d is assumed.

Global Euler count. For a target point z, finite flatness gives total
local degree mu.  Each E point over z reduces the number of distinct
points by h+1; all other points are unramified.  Integrating this count
with compactly supported Euler characteristic gives

    chi(N)=mu*chi(A^2)-chi(E)-sum_a ord_a d=mu-1-H.

This formula also handles collisions of distinct E points at the same
target value: it sums over source points before integrating.  A finite
algebraic stratification makes the count an ordinary covering count
on each stratum.  Here chi(N)=2, from its two affine-plane charts and
their overlap A^1 times G_m.  Equation (8) follows.

For generic P=s, the finite map Q on the N fibre has exactly p simple
finite ramification points, the p E points.  There are no other finite
ramification points.  On the smooth projective completion, its polar
ramification contribution is mu-n_Q.  Riemann--Hurwitz gives

    2*g_P-2=-2*mu+p+(mu-n_Q),
    mu=p+2-n_Q-2*g_P.

Combining with (8) proves (9)-(10).  In particular H=p-1 forces
N->A^2 to be NONFINITE.  It does not exclude that actual cubic stratum:
the additional opposite boundary must then be retained.

If N is nonfinite, missing finite-Q points can contribute ramification
to the projective P fibre; the general formula contains
sum_(b finite-Q, missing from N)(e_b-1) in addition to p, summed over
GEOMETRIC points of the projective generic fibre. An index by global
boundary primes instead requires the corresponding residue-degree weights.
Such terms
cannot be dropped.  No unrestricted Euler formula for singular X minus
N is asserted here.

## 7. Behavioral controls and limit of the mechanism

The canonical finite cusp maps on V=A^2_{r,w},

    F=r^n+w,
    G=r^(n+1)+(n+1)*r*w/n, n>=2,

have Jacobian -(n+1)w/n, degree mu=n+1 and H=n-1.  They verify
chi(V)=mu-1-H=1, not chi(N)=2.  Their reciprocal polynomial is

    (T^n-S^(n+1))*Y^(n+1)
      +((n+1)/(2n))*S^(n-1)*Y^(n-1)+...+1/n^n.

In particular its constant term is nonzero, because this finite chart
has no added original y=0 line.  These maps do not satisfy the original
source descent; they are controls for signs, degree, trace and the
crucial distinction between V and N, not Keller counterexamples.

The source axes images and the escaping curve cannot be silently
identified. Neither the degree budgets
in (5),(7) nor the finite-N identity (8) supplies a new contradiction
for the remaining arbitrary cusp multiplicities and missing factors.
The exact new prerequisites are (1)-(7); no polynomial inverse, common
right factor, or genuine Keller degree reduction is claimed.
