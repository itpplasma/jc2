# Multiple Keller nodes: persistent-cusp monodromy and the degree-dependent bound

2 October 2026. Exact source reduction, independent base-cluster check,
and precise block. No degree-one theorem or Keller counterexample.

## Frozen inputs and correction

Observed HEAD and supplied base:
`1c31b4fefc97e258b4545d3ac71fca91ccdaab61`.
The full staged-plus-unstaged tracked patch `git diff --binary HEAD` is
empty, SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`;
snapshot `/tmp/jc2-multiple-monodromy/input.patch`.
Input hashes, including the untracked mathematical packets:

- mathematical contract:
  `9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5`.
- `sol-global-critical-20261002/sol-20261002-monodromy.md`:
  `053a5bbc558e75901c028158f85d709dfaada88debdefc3988b42eacf6af5c9f`.
- `sol-global-pencil-20261002/sol-vanishing-cycles.md`:
  `1a32f91948d082cf4bc45326b885ca386beccffe9fdf36b6e6db616a7060b348`.

The prior graph identity R=P+2g-2 survives. Its proposed universal
all-positive => no ramified exit bridge is FALSE, as the controller's
reviewed polynomial Euler control demonstrates. Primitive H, local
branch count one, and polynomial integrating factor do not repair it.
This continuation does not use any such exclusion.

## Exact original-plane specification

Fix one polynomial Keller pair (P,Q) on the whole A², with
J(P,Q)=kappa nonzero and field degree mu. Translate one target point in
the finite-etale open to zero, so Z={P=Q=0} has exactly mu points.
Fix coprime integers 1<r<s. Consider the COMPLETE rational pencil

    H=Q^r/P^s,        C_t={Q^r-t P^s=0},  t in C*.

Assume this literal H is primitive, equivalently its generic normalized
fibre is connected. Replacing it with an unrelated primitive generator
is not allowed: the P,Q marks and persistent cusp family must be kept.
If primitive replacement is needed, that is a separate source adapter.
All finite nodes and every source-infinity branch of C_t are retained.
The actual pullback Euler field has eigenvalues r,s at all mu nodes,
no other affine zeros, and divergence r+s by constant Jacobian.

There are TWO distinct families:

    persistent cusp pencil: Q^r-tP^s=0;
    smoothing family:       Q^r-tP^s=epsilon, epsilon nonzero.

The earlier monodromy packet's positive-genus Milnor pieces belong to
the second family. They cannot be inserted into the first family's
normalized generic fibre without an additional construction.

## Persistent cusp normalization and its marked relative quotient

Near each point of Z, P,Q are analytic coordinates. After t=b^r,
the local normalization is

    P=z^r,       Q=b z^s.

It is a DISK in z, with one retained point z=0, not a Milnor surface.
Removing z=0 gives a punctured disk whose H1 is Z. A loop in t changes
the normalized parameter by a finite rotation, acting identically on
that puncture class. Its compact local disk has zero H1 and genus zero.
Thus the mu persistent cusps supply no mu(r-1)(s-1) local genus lattice.

The cyclic chart is source-faithful: globally use the normalization of
the incidence equations P=z^r,Q=b z^s with b nonzero. The cyclic deck
operation is

    b'=zeta b,       z'=eta z,
    eta^r=1,        zeta eta^s=1.

Coprimality gives a unique eta for each zeta^r=1. It keeps P,Q and the
source coordinates fixed. Each retained node section is individually
fixed as a labelled section. This deck map between cyclic charts is
not by itself the complete global monodromy: transport along the b-path
must still retain every infinity bifurcation.

Let C be a connected complete generic normalization, with marked retained
set Z_C of mu points. The elementary relative homology sequence gives

    0 -> H1(C,Z) -> H1(C,Z_C;Z) -> Z^(mu-1) -> 0.     (1)

Indeed the last term is ker(H0(Z_C)->H0(C)). The same statement holds
on the generic affine normalization after keeping its infinity punctures.
Over any actual regular base region, every labelled node is a section,
so global monodromy acts trivially on the quotient Z^(mu-1).

This is a genuine simultaneous-node constraint. It does not give an
invariant splitting: transporting an arc between nodes can add an
absolute cycle. The free abelian splitting of (1) need not split its
monodromy representation. Relative arcs carry no positive-definite
intersection form that would turn their number into a genus lower bound.
Even P¹ permits arbitrarily many marked points and the quotient (1).

## What the smoothing lattice actually retains

For epsilon small and t bounded away from zero, each local smoothing
has rank M=(r-1)(s-1) unimodular intersection homology. Disjoint Milnor
balls give L=direct_sum_(a in Z)L_a, rank mu M, as proved in the frozen
monodromy packet. Its positive genus is genuine on the smoothing fibre.

On the local two-parameter model q^r-tp^s=epsilon, coefficient-t
rotation scales p by exp(-2pi i/s). The epsilon loop scales
p by exp(2pi i/s) and q by exp(2pi i/r). These local actions commute.
Writing M_p,M_q for the independent p,q rotations, their orders are
s,r, and the local actions are M_p^-1 and M_p M_q respectively.
On complex cohomology the joint characters are indexed by
1<=i<r,1<=j<s, with eigenvalues zeta_r^i,zeta_s^j for M_q,M_p.
The same character representation occurs at every retained node.
There is no permutation of those labelled nodes in this local action.

This simultaneous representation permits arbitrary numbers of identical
orthogonal copies: direct sum preserves integrality, intersection form,
finite orders, and the commuting identities. The common P,Q coordinates
fix the local characters; they do not bound their multiplicities.
To globalize an operator, choose loops in the actual regular locus of
the TWO-parameter family. Infinity bifurcation curves must be retained;
a formal coordinate loop is not automatically such a global loop.
Other actual infinity operators may mix the transported L with its
orthogonal complement. No global invariant-summand assertion is made.

## Independent full-pencil base-cluster check

Homogenize Q^r and P^s to their common pencil degree D. Resolve ALL
basepoints, finite and infinite. In the orthogonal total-transform basis,
the generic resolved fibre and canonical class are

    C=D L-sum_i b_i E_i,       K=-3L+sum_i E_i.

Here b_i is the integer basepoint multiplicity, including infinitely
near points. Hence C²=0 and adjunction give, exactly,

    sum_all b_i²=D²,           2g-2=-3D+sum_all b_i.  (2)

For one finite (r,s) cusp basecluster, two general pencil members have
intersection rs. The ordinary cusp delta is (r-1)(s-1)/2, and the
resolution delta sum is sum b_i(b_i-1)/2. Thus

    sum_finite_one b_i²=rs,    sum_finite_one b_i=r+s-1.

With mu retained nodes, the complete infinity sums are therefore

    sum_infinity b_i²=D²-mu rs,
    sum_infinity b_i=2g-2+3D-mu(r+s-1).             (3)

No sign assumption on a volume-order or pole divisor is used. Since
b_i<=b_i² for positive integer multiplicities, (3) yields only

    mu(r-1)(s-1)+2g <= (D-1)(D-2).                (4)

This is degree dependent; it is not a degree-one inequality. Increasing
degrees of the common P,Q leaves ample room for arbitrary mu in this
numerical constraint. The graph must supply an additional source-faithful
restriction on the infinity cluster, rather than remove its terms.

An independently checked same-polynomial-pair control illustrates this.
Take P=x^N-1,Q=y, N>=2. It has N aligned finite cusps, primitive generic
pencil, and common degree D=Ns, but J=Nx^(N-1) is NONCONSTANT.
Its normalization has equation z^r=x^N-1. Put d0=gcd(r,N).
The full plane member y^r=t(x^N-1)^s has N finite cusp deltas M/2.
At its unique plane-infinity point, its nondegenerate initial binomial
has exponents a=D,b=D-r, with gcd d0. The d0 branches each have first
coprime Puiseux pair (a/d0,b/d0), and pairwise intersection ab/d0².
Consequently delta_infinity=(ab-a-b+d0)/2. Subtracting ALL these deltas
from (D-1)(D-2)/2 gives

    2g=(N-1)(r-1)-d0+1.

Substitution in (2)-(3) independently verifies the controller's formulas

    sum_infinity b_i²=Ns(Ns-r),
    sum_infinity b_i=2Ns-r-d0.

This check uses plane genus and explicit local branches, not a scalar
Riemann-Hurwitz rewrite. The control is not Keller and its Euler pullback
has poles at x=0. It tests the cluster bookkeeping, not the source theorem.

## Exact multiple-positive common-pair falsifier after localization

On the ONE surface U=D(x) in A², take

    P=x²-1,      Q=y/(2x),      J(P,Q)=1.

For r=2,s=3 the actual pullback Euler field is

    E=((x²-1)/x)partial_x+(4-x^-2)y partial_y.

It has divergence 5 and exactly two zeros (±1,0), both nondegenerate
with eigenvalues (2,3). Its primitive first integral is H=Q²/P³.
For t nonzero, the generic normalization is the connected conic

    x²-u²=1,      Q=sqrt(t)u³,      y=2sqrt(t)x u³.

It has genus zero despite TWO persistent cusps. Using w=x+u gives
x=(w+w^-1)/2,u=(w-w^-1)/2 and lists every marked or omitted point:

- w=±1: the two RETAINED normalized nodes, u=0.
- w=0,infinity: both source-infinity flags, u a simple pole.
- w=±i: both missing x=0 flags, u=±i finite and nonzero.

Here h=P^4/Q=u^5/sqrt(t) and theta=du/u. At the retained nodes,
ord(h)=5 and residue(theta)=+1; at w=0,infinity, ord(h)=-5.
At w=±i, u-u0 has order two, so h is a unit and theta has a simple zero:
both are RAMIFIED finite-time exits. No boundary flag is dropped.
The same P,Q supply all cusps, all canonical identities, and the aligned
local monodromies. The genus-zero normalization refutes transferring the
smoothing genus lower bound to the persistent-cusp pencil.

LIMIT: Q and E are rational on A², regular only on U. The absent divisor
x=0 is precisely where the full polynomial-source extension fails.
This is NOT a Keller counterexample or a counterexample on the original
plane. It falsifies only an inference from common-pair etaleness,
primitive pencil, local alignment, and simultaneous monodromy after
dropping full-plane polynomiality. All displayed checks are exact rational
identities, supplemented by the explicit complete conic parametrization.

## Gain, first gap, and bounded verdict

Established on the literal Keller carrier: labelled persistent-node
sections; the trivial rank mu-1 relative quotient (1); the separate
smoothing joint local character representation; and the complete
finite-plus-infinity cluster equations (2)-(4).

The first missing producer is a theorem using extension of BOTH P,Q
through the whole original plane to restrict the entire infinity cluster
or its action on relative arcs. Local cusp characters, the trivial marked
quotient, and the degree-dependent genus bound do not provide it. A valid
new inequality must permit the reviewed one-node ramified escapes, keep
all finite omitted marks, and use one common global polynomial pair.

No degree-one conclusion, all-hypothesis falsifier, invariant global
smoothing summand, or controller promotion is claimed. No shared state,
commit, push, host, or cluster was touched. No child agents were spawned.
