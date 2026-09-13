# General polar-window propagation and the effective source projection

13 September 2026. **PROVED HERE at the stated source hypotheses;
independent Astra/max audits PASS for the algebraic and analytic parts.**
Original unrestricted JC2 remains OPEN.

The actual Magnus window controls every polar source transition with
nonnegative x valuation. The resulting root-cluster multiplicities produce
a polynomial effective root for every residual case, with the same finite
source normalization. This is a source construction, not a Keller degree
reduction.

Mathematical inputs were frozen at main
`e84d328b81c025c55a854868f4b7c66526615fdc`. Section 7 records the independent
reviews; no later repository result is assumed.

## Working packet

TERMINAL CLAIM: original unrestricted polynomial JC2 over C, with all four
inverse identities. This wave addresses a general source producer, not
that terminal conclusion.

ESTABLISHED: actual literal signed-strip Keller P,Q, with leading y terms
x^(alpha*p)y^(beta*p), x^(alpha*q)y^(beta*q); 0<alpha<beta,
gcd(alpha,beta)=1, beta>=2; all actual Magnus constants a_r in
1-p<=r<=q; the actual monic characteristic in C[x,s,T]; and its complete
constant-prefix Hensel factors over C[x][[u]], including the scalar orbit.
Let g=gcd(p, all active r), N=p/g, and Delta=beta-alpha.

FIRST GAP ADDRESSED: the proved corner face power has not supplied the actual
window at later polar Newton transitions, or a general polynomial source
projection for N>1.

FALSIFIER: an allowed valuation loses a Hensel coefficient's convergence;
a retained Magnus character can cancel another at the same valuation;
or a pole of the polynomial part survives even though every exterior
root cluster has cardinality divisible by N.

FORBIDDEN INFERENCES: later-face alignment without a new argument;
coefficient-field descent implies original polynomial descent; deleting
the scalar or later tails; endpoint-only root counts imply full root
regularity; a smaller finite source projection supplies a Keller mate.

CHECK / PREDICTION BEFORE COMPUTATION: every complete discrete valuation
with v(x)>=0 and v(P)<0 admits P^(1/N) in the base completion. At each
root-disk boundary where P first becomes bounded, the complete cluster
has cardinality divisible by N. Cauchy deformation then gives a common
pole set and v(R)=v(P)/N for R=(P^(1/N))_+, with both bounded on the
complement. A face-power-only countercontrol must fail at a later polar
transition; genuine infinite tails must survive the conclusion.

## 1. Exact source inputs used

The actual characteristic is

    C(x,s,T)=product_(P(x,y_i)=s)(T-Q(x,y_i)) in C[x,s,T].

Put k=beta*g and L0=p+q. For each distinct actual packet

    U_eta(s)=sum_(r=1-p)^q a_r eta^r s^(r/p), eta^p=1,
    F_eta(u)=sum_(r=1-p)^q a_r eta^r u^(q-r),

the monic normalized characteristic has a factor C_eta over C[x][[u]],
of degree k in V. After V=F_eta(u)+W its exact shape is

    W^k+sum_(ell=1)^k c_ell(x,u) W^(k-ell),
    c_ell in u^(ell*L0) C[x][[u]]       (1<=ell<k),
    c_k=gamma_eta*x^(g*Delta)*u^(k*L0-g)
                         +u^(k*L0)*d_eta(x,u),
    gamma_eta in C*, d_eta in C[x][[u]].                 (1)

These are the proved source-attached bounds of
`universal-finite-contact-active-gcd.md`, sections 1-3. The scalar product
is retained explicitly, and d_eta contains every later term. Coefficient
zero strata are handled by the actual value of g; no saturation is used.
The narrower source-window input is independently reconstructed in
`full-window-left-face-power.md`, section 1.1.

## 2. The full window at every polar valuation

Let v be a nontrivial discrete valuation of L=C(x,y), trivial on C,
with v(x)>=0 and v(P)=-a<0, normalized by v(L*)=Z. Work in its complete
valued field K_v.
Adjoin u with u^p=P^(-1), and extend the valuation uniquely to this
finite extension. Every coefficient of C[x] has nonnegative valuation, even when v(x)=0
and another polynomial such as x-1 has positive valuation.
Consequently every series in C[x][[u]] evaluates convergently: its
u-order tends to infinity and v(u)=a/p>0. There is no exchange of two
uncontrolled Laurent limits.

The actual identity C(x,P,Q)=0 implies that V=u^q*Q is a zero of at least
one evaluated factor C_eta. Its W=V-F_eta(u) therefore satisfies (1).
Write e=v(x). The elementary unique-lowest-term argument gives

    v(W)>=min(L0*a/p,
              (L0-1/beta)*a/p+(Delta/beta)*e).

Indeed below this bound W^k has lower valuation than every other term
of (1). Dividing by u^q proves

    v(Q-U_eta(P)) >= B(a,e),
    B(a,e)=min(a, (1-1/(beta*p))*a+(Delta/beta)*e).
                                                               (2)

In particular

    B(a,e) > (p-1)*a/p                                  (3)

because beta>1 and e>=0. This is beyond EVERY active negative mode.
No hypothesis on a later Q:P ratio was used to evaluate the characteristic.

There is a useful Galois proof of all-character propagation. Let
Y=u^(-1), and let G be the Galois group of K_v(Y)/K_v; it is a subgroup
of mu_p because C contains all roots of unity. Its valuation is unique.
For sigma(Y)=zeta*Y, subtract sigma applied to (2) from (2). Since Q is
fixed, this gives

    v(sum_r a_r eta^r (1-zeta^r) Y^r) >= B(a,e).

If this sum is nonzero, its nonzero terms have DISTINCT valuations
-r*a/p. The smallest is at most (p-1)*a/p, contradicting (3). Thus
zeta^r=1 for every active r. Together with zeta^p=1 this gives zeta^g=1.
Hence Y^g is G-fixed, and

    P^(1/N) in K_v, N=p/g.                              (4)

The assertion means that an N-th root exists in the base completion;
all its constant root-of-unity multiples then exist there as well.
It does NOT put the root in C(x,y).

Immediate consequences are

    v(Q)=(q/p)*v(P), N divides v(P),
    the initial form of P is an N-th power.             (5)

The last assertion is in the associated graded field. In a literal
Newton chart x=t^E, y=c(t)+t^lambda*Z with coefficient residue C(Z),
if P=t^(-a)(A0(Z)+higher t terms), A0 in C[Z], then a is divisible by N
and A0=H0^N in C[Z]. The restricted chart valuation's completion embeds continuously into
C(Z)((t)), so the root supplied by (4) exists in that chart field.
This does not put t in the original completion. Its initial coefficient
is rational in Z; an N-th root of a polynomial has no finite poles,
and hence belongs to C[Z].

This proves the required alignment and active power at EVERY later
polar transition represented by such a chart, including arbitrary
moving prefixes. It applies only while v(P)<0; the v(P)=0 transition
is deliberately not declared a power.

For root existence alone, the exact scalar product is unnecessary.
The complete constant-prefix factor already has generic root errors of
u order greater than L0-1, hence

    c_ell in u^(ell*(L0-1)+1) C[x][[u]], 1<=ell<=k.

The same monic estimate gives error at least
(p-1+1/k)*a/p>(p-1)*a/p, which suffices for the Galois argument.
The stronger bound (2) uses the exact scalar coefficient in (1);
neither version discards it or the later terms.

## 3. A polynomial-part lemma from all polar transitions

Here is the independent analytic-algebraic bridge needed for original
polynomial descent of the approximate root.

**Lemma.** Let F(x,y) in C[x,y] have positive y degree Nd, with leading
y coefficient x^(a0*N), a0>=0. Let

    D=(F^(1/N))_+ in C[x,x^(-1)][y]

be the Laurent-at-y-infinity polynomial part, with leading term
x^a0*y^d. Assume F has an N-th root in the completed field of every
discrete valuation v of C(x,y) with v(x)>0 and v(F)<0. Then

1. D belongs to C[x,y].
2. On every algebraic Puiseux source path above x=0, F is bounded if
   and only if D is bounded. If F has a pole, then, with an appropriate
   local choice of its N-th root,

       D=F^(1/N)+O(1), v(D)=v(F)/N.                    (6)

For this fixed F, the conclusions also apply to its generic fibres F=s
and D=r through the finite norm-specialization argument in section 4.
An arbitrary family of different polynomials F would need its own
local-root hypothesis. No equality of the full algebraic root with D
is asserted.

### 3.1 Finite root disks defined by valuations

After x=t^M, all roots c_i(t) of F=0 are convergent Laurent series,
counted with their actual multiplicities. One elementary justification:
factor the squarefree part over C(x), restrict to a punctured disk
avoiding its discriminant and leading-coefficient zeros, and kill the
finite root permutation by a finite cyclic cover. Each root is then
holomorphic on the punctured t disk. The polynomial root bound gives
at most power growth in 1/|t|, so each root is meromorphic at zero.
This yields the required convergent Laurent expansions. Repeated
factors are restored with multiplicities; no squarefree stratum is lost.

Normalize ord_t(t)=1 and write the leading coefficient of F as a(t).
For each root c_i define

    mu_i(lambda)=ord_t a+sum_j min(lambda, ord_t(c_i-c_j)),

where ord_t(0)=infinity. This continuous piecewise linear function is
strictly increasing, tends to minus infinity and plus infinity at
the two ends, and has a unique rational zero lambda_i. The closed
valuation disk

    D_i={y: ord_t(y-c_i)>=lambda_i}

is precisely the local disk where the Gauss valuation of F first
becomes nonnegative. If two such disks meet, they coincide: their
centres then lie in each other's relevant disk, and the displayed
functions agree until the common zero. Retain each distinct disk once.
They contain every root and are pairwise disjoint.

Every y with ord_t F(y)>=0 lies in their union. To see this, choose
c_i maximizing ord_t(y-c_i). If this maximum is s, then
ord_t F(y)=mu_i(s); hence s>=lambda_i. Conversely every point of a disk
has ord_t F>=0 by the ultrametric inequality. In particular every point in the unit valuation disk ord_t y>=0 has
nonnegative F valuation, because F has integral coefficients. If no D_i
contained that unit disk, each intersecting D_i would be a proper
subdisk occupying only one residue class. Finitely many such disks
cannot cover the infinitely many constant residue classes in C.
Thus one distinguished D_0 contains the whole unit disk. Its radius
exponent is at most zero, and it can be centered at 0.

Let m_i be the number of roots in D_i, including multiplicities.
Choose rational lambda just below lambda_i, with no root contact
between lambda and lambda_i. In the chart y=c_i+t^lambda*Z,
the initial form of F is a nonzero scalar times Z^m_i and its valuation
is negative. Ramify t further so that all exponents are integers.
This chart's valuation restricts to a discrete valuation of C(x,y)
with v(x)>0 and v(F)<0. The assumed local root therefore remains a
root after extending the completed field to this chart. Its initial
coefficient lies in C(Z); thus N divides m_i.                   (7)

This is the essential use of ALL later polar transitions. A power
on the source-corner face alone does not establish (7).

### 3.2 Complex contours with uniform bounds

For small positive real t, realize each D_i by a complex disk with
the same centre (a finite Laurent truncation suffices) and radius
C_i |t|^lambda_i. Choose fixed C_i large enough that it contains its
whole root cluster with a fixed margin. Different disks remain
disjoint for sufficiently small t: distinct valuation disks have
strictly larger centre separation than their radii. Choose D_0
centered at zero with radius greater than 2, so it contains |y|<=1.

On each boundary circle, the factorization of F and mu_i(lambda_i)=0
give upper and lower positive bounds for |F| independent of t. Only
the upper bounds are needed for the contour estimate. Constants C_i
can be enlarged finitely without changing their exponents, while
retaining separation and these uniform bounds.

The germ f=F^(1/N) selected at infinity extends to a single-valued
holomorphic function outside the union of these disks. Indeed F has
no zeros there; the generators of the fundamental group encircle the
disks, and their winding numbers are m_i, divisible by N by (7).
Thus every continuation multiplier exp(2*pi*i*m_i/N) equals one.
Moreover |f|=|F|^(1/N) is bounded on every boundary uniformly in t.

For y0 in |y|<=1, deformation of a sufficiently large circle gives

    D(x,y0) = sum_i (1/(2*pi*i))
                     integral_(boundary D_i) f(z)/(z-y0) dz.    (8)

The large-circle identity follows directly from the Laurent expansion
of f and 1/(z-y0); the coefficient of z^(-1) is D(x,y0). There is no
unaccounted pole in the exterior region, since y0 lies inside D_0.

The D_0 term is bounded by twice a uniform bound for |f|. For every
other disk the bound is a constant times

    radius(D_i)/distance(y0,boundary D_i),

which is uniformly bounded (indeed tends to zero), by disk separation
from D_0. Hence D(x,y0) is uniformly bounded for |y0|<=1. Evaluating
at d+1 fixed distinct points in that disk and inverting their constant
Vandermonde matrix bounds every coefficient of D. Those coefficients
are Laurent polynomials in x, so none has an x pole. This proves 1.

### 3.3 Pole equivalence, including generic moving fibres

If y0(t) is any Puiseux path with F(t,y0(t)) bounded, section 3.1 puts
it inside one of the valuation disks. Increase its contour constant
so that y0 remains inside with a fixed margin. Formula (8) again
applies. The enclosing disk contributes a uniformly bounded term,
and all other terms are bounded by separation. Therefore D is bounded.

If F(t,y0(t)) has a pole, the path lies outside EVERY valuation disk
with strict separation in order: ord_t(y0-c_i)<lambda_i for all i.
The large contour now encloses the simple kernel pole z=y0 in the
exterior, so the same deformation gives

    D(x,y0)-f(x,y0)
         =sum_i (1/(2*pi*i)) integral_(boundary D_i)
                                      f(z)/(z-y0) dz.          (9)

Every right-hand term is bounded, and in fact its radius/distance
ratio tends to zero. Since f has a pole, (9) proves (6). It also
proves the converse boundedness assertion for D. Section 4 applies these statements to all roots at a chosen complex
fibre value, then removes possible negative norm coefficients. No
uniform specialization of an infinite series is needed.

This completes the lemma. The analytic argument proves an exact
algebraic regularity statement; it is not a numerical estimate.

## 4. General actual polynomial root and common finite normalization

Apply sections 2-3 to the original F=P and N=p/g. The selected root has
leading term x^(alpha*g)y^(beta*g). The ordinary monic Laurent root
recursion gives its polynomial part in C[x,x^(-1)][y]. Section 3 now
proves

    R=(P^(g/p))_+ in C[x,y],
    deg_y R=beta*g, deg_x R<=alpha*g.                    (10)

The x-degree bound uses the actual rectangle: every coefficient of
P/(x^(alpha*p)y^(beta*p)), expanded at y=infinity, has x degree <=0.
The finite coefficient recursion for the root therefore has x degree
at most alpha*g. All coefficient-zero strata are included.

Use the actual monic norms

    H_P(x,s,T)=Norm_(C(x,y)/C(x,P))(T-R),
    H_R(x,r,T)=Norm_(C(x,y)/C(x,R))(T-P).

They include all beta*p and beta*g generic source roots, with norm
multiplicities even if some values coincide. The respective leading
y coefficients are powers of x. After inverting x the fibre equations
are monic, so resultants or multiplication matrices give

    H_P in C[x,x^(-1),s,T], H_R in C[x,x^(-1),r,T].

In particular there is no denominator in s or r. Suppose a coefficient
of H_P has a lowest negative x term x^(-j)*h(s), where j>0 and h!=0.
Choose a complex s0 with h(s0)!=0. Every root of P(x,y)=s0 is an
algebraic Puiseux path at x=0; P is bounded there, so (6) makes R
bounded. Every elementary symmetric function of these values is
bounded, contradicting that negative coefficient. Hence

    R is integral over C[x,P].                          (11)

The same argument for H_R chooses a complex r0. Bounded R on each
R=r0 path implies bounded P by (6), so all negative x coefficients
of that norm also vanish. Thus

    P is integral over C[x,R].                          (12)

Specialized repeated roots retain their multiplicities; no
discriminant or coefficient stratum is removed. At x!=0 both leading
y coefficients are units, so no other finite x denominator occurs.
This explains why x-positive information suffices for these norms;
it is not a claim about x=infinity valuations.
Since actual Q is integral over C[x,P], transitivity after adjoining
P to C[x,R] also gives

    Q is integral over C[x,R].                          (13)

The rings C[x,P] and C[x,R] thus have the same integral closure in the
SAME field L=C(x,y): the intermediate ring C[x,P,R] is integral over
each. Their exact projection degrees are

    [L:C(x,P)]=beta*p, [L:C(x,R)]=beta*g.                (14)

For a residual actual stratum g<d<=p, this is a strict source projection
degree decrease by N=p/g>1. It is not a Keller degree reduction.
Also R(0,y) is nonconstant: otherwise (12) at x=0 would make the
already nonconstant P(0,y) integral over C and therefore constant.
More precisely, the established source budget gives
deg_y P(0,y)=N*ell_0>0, and

    deg_y R(0,y)=ell_0.

Choose E sufficiently large that x=t^E,y=t^(-1) makes the zero-x row
dominate P and all positive-x terms of R have positive order. The
path identity (6) then forces the zero-x row of R to have degree
deg_y P(0,y)/N. Polynomiality is proved before this argument.

The same actual active-lattice expansion yields

    (Q^(g/q))_+=R+a_(q-g)/(q/g).                        (15)

The constant, including its zero stratum, is retained. Its verification
is formal at y=infinity: every other commuting term of the selected
(q/g)-th root has negative effective-root exponent; the full scalar
remainder also contributes only negative y degree.

## 5. Scope, nonclaims and the remaining producer

The new output is universal in the noncoprime family, including g*Delta>2:
a complete later-polar window, actual root polynomiality, and a strictly
smaller finite source projection with the same normalization. It does not
require Delta=2, K<e or a fixed degree tuple.

It does NOT prove that R has a polynomial Keller mate, that C(P,Q,R)=L,
that R lies in C(P,Q), that P is R^N, or that the smaller projection can
be iterated as a Keller map. The terminal descent still requires an
original target-field/degree-reduction argument. Formula (14) is a
same-field finite-projection invariant, not an original plane automorphism.

The first-coefficient-only attempt was abandoned at its actual failure:
for A=H^N+t^j A_j+..., the first root correction is
A_j/(N H^(N-1)), and later moving jets can cancel the resulting poles.
The subsequent argument above changes representation to the actual
characteristic, then uses all polar root clusters. It does not assume
those first corrections are polynomial.

External input scope: only the elementary convergent Puiseux fact is used,
with its finite-monodromy/root-bound proof included in section 3.1.
The standard finite-root statement was checked against
[Victor Ivrii's author textbook appendix](https://www.math.utoronto.ca/ivrii/APM-textbook/ChapterA/LA.1.html);
the included root-bound argument also handles escaping roots.
No external Jacobian, properness, characteristic-pair, or ramification
theorem is imported. No historical novelty claim is made.

## 6. Independent behavioral controls

1. A non-Keller family F=x^(a*N)y^(b*N)+c*y^r at the root-polynomiality
   failure threshold must have a non-N-power polar transition; this
   prevents corner-only or leading-divisibility shortcuts.
2. A polynomial R with moving coefficients and F=R^N+c (c constant)
   retains a nonzero infinite Laurent root tail, while its polynomial
   part is exactly R and the finite-normalization comparison holds.
3. Multimode noncoprime composition controls P=R^6+1, Q=R^9+R^8 retain
   active g=1<gcd(6,9), negative active modes and a nonzero later tail.
   They are Jacobian-zero controls, NOT residual Keller examples.
4. The genuine polynomial automorphism F=x+y^n retains its nonzero
   infinite root tail; its approximate root is polynomial and regular
   on each finite F fibre. Its parameter chart is outside the residual
   beta>=2 source hypotheses, so it tests only the lemma/conclusion.

5. The noncomposition control F=y^4+ell*x*y+1, D=y^2 has all polar
   local square roots but is not a polynomial in D when ell!=0.
   Its two norms are (T^2+1-s)^2-ell^2*x^2*T and
   (T-r^2-1)^2-ell^2*x^2*r. They retain ell=0.
6. N=1 gives D=F and no strict projection decrease.

`check_general_effective_root.py` checks these predictions. They are
independent behavioral oracles, not a finite proof of the universal
theorem. In particular the later polar face of the first control is
4*W^2+1, with two simple roots, despite its earlier square corner.

## 7. Review provenance

The frozen candidate has SHA256
`eed7b8b6542b3cb13267fe9327a6e96f4b1d7569fad4834d0cfa473f5543a45d`.

The independent algebraic review of sections 1-2 passed with SHA256
`21e4b7e37419026f07dc4b145674e0976ea3aa47d0268a399b7d53e79549f7b1`.
The independent analytic/descent review of sections 3-4 passed with
SHA256 `2ae98dcb07884fdc057f2392471939141ca26fec915c31373e53961eb4d8b6e1`.

This integration makes their valuation normalization, continuous chart
embedding, unit-disk coverage and finite norm-specialization arguments
explicit. The algebraic review also verified the shorter constant-prefix
dependency; the analytic review verified the restriction-degree refinement.
Neither review or this integration promotes the broader finite-Magnus
module, an affine Kummer-divisor regularity theorem or terminal JC2.
