# Concrete mathematical ingredients from OpenAI math

2026-10-07. This is the requested mathematical toolkit, with exact interfaces
and potential uses. It supplements the earlier strategy screen. All source paths
are pinned to OpenAI math commit `adc7f1241b42e322a6451854ab7e4b4c146bf78a`.
The whole headline theorems are not premises. Each ingredient below is read at
proof level; its JC2 application is distinguished from its abstract validity.
The explicit request for reusable mathematics authorizes this library note;
none of these statements is presented as a new Keller exclusion.

## 1. A finite jet bound from a rational differential system

Source: *One rational matrix hitting point for noncommutative formulas*,
[`build/multiplicity.tex`](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/One-Rational-Matrix-Hitting-Point-for-Noncommutative-Formulas-September-24-2026/build/multiplicity.tex),
Theorem `thm:multiplicity`. The source attributes the estimate to Moura and
the power-series Wronskian argument to Bostan--Dumas; it supplies a formal proof.

Let F have characteristic zero. Suppose q has degree n>=1, q(0)!=0,
the entries of an m by m polynomial matrix P have degree at most n-1, and
G is invertible over F[[z]], satisfying G'=(P/q)G. For constant u,v, a nonzero
scalar y=uGv satisfies

    ord_0(y) <= (n-1)*binom(m,2)+m-1.

The finite certificate comes from derivative rows. Set R_0=u and
R_(j+1)=R_j'+R_j P/q. Then R_j=Z_j/q^j with
deg Z_j<=j(n-1). For the k-dimensional constant span of the components
of uG, the k by k minors of the first k rows have minimum order at most
(n-1)binom(k,2). Multiplication by G preserves that determinantal ideal.
A basis with distinct orders a_1<...<a_k has Wronskian order
sum a_i-binom(k,2), giving the bound.

**Possible JC2 use:** replace an unbounded search through branch coefficients
by a certified finite jet test after producing a rational connection for the
actual finite-dimensional coefficient module. This theorem needs regularity
and an invertible lattice at the tested point. At a singular boundary,
y=z^N solves y'=(N/z)y for arbitrarily large N; the regular bound cannot be
applied there. Merely writing a differential equation does not bound its jets.

## 2. Weighted derivative vanishing forces intersection multiplicity

Source: *The irrationality exponent of pi is 2*,
[`build/sections/interpolation.tex`](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/The-irrationality-exponent-of-pi-is-2-September-24-2026/build/sections/interpolation.tex),
Lemma `geom:multiplicity`, read together with its weighted Bezout proof.

Coordinates have positive degree weights rho_a. Commuting analytic vector
fields D_b form a frame, with assigned positive costs kappa_b. Polynomials
f_l of weighted degree at most N define a codimension-k irreducible component Z.
Assume every D^gamma f_l vanishes identically on Z when
sum kappa_b gamma_b<epsilon N. For a coordinate normal basis A and a field
normal basis B, both of size k, the source proves

    product_{a in A} rho_a
      <= 2*k!*epsilon^(-k)*product_{b in B} kappa_b.

In transverse flow coordinates, all monomials of cost below epsilon N vanish.
Their count gives a lower bound for the local quotient length. General linear
combinations of the equations retain an isolated zero on a transverse slice.
A power substitution clearing the coordinate weights gives the upper bound
N^k/product rho_a by ordinary Bezout. No very-general-point hypothesis or
uniform analytic flow radius is used in this comparison.

**Possible JC2 use:** this is an actual comparison between persistent derivative
vanishing and a polynomial degree budget. The Hamiltonian frame is available
on the literal source. It could test a proposed same-source ideal that is
annihilated to many derivative orders. Applying it at a missing prime needs a
regular transverse frame there; extension to the full normalization is not
supplied. A relation whose first derivative is already a unit produces no gain.

## 3. Shared coefficient packets force a determinant defect

Source: the same pi paper,
[`build/sections/determinant.tex`](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/The-irrationality-exponent-of-pi-is-2-September-24-2026/build/sections/determinant.tex),
Lemma `det:collision`. The source gives an analytic decay bound. Here is its
independently reconstructed algebraic core, without the pi-specific parameters.

Let the rows of an M by M matrix over F[[t]] be grouped by a. Suppose a row i
in group a has a convergent formal expansion

    row_i(t) = sum_{d>=0} t^d b_(i,d)(t) c_(a,d)(t),

where b_(i,d) is a scalar power series and c_(a,d) is a row-vector power series
shared by every row in that group. If group a has n_a rows, then

    ord_t det >= sum_a binom(n_a,2).

Multilinearity proves it: a term using the same d twice in one group has equal
coefficient-vector rows and vanishes. Distinct nonnegative d in n_a rows cost
at least 0+1+...+(n_a-1). Every term of smaller t-degree therefore vanishes.
The assertion also covers a zero determinant, with infinite order.

**Possible JC2 use:** compare exact minor orders with a whole-source rank
certificate while retaining correlations between restrictions of one polynomial.
This supplies an exact positive defect caused by repeated coefficient packets,
rather than a crude dimension count. Actual sharing of the vectors c_(a,d)
must be proved. Merely choosing the same mixed weight does not imply it, and
different branches may carry different packets. No new determinant budget for
Keller sources is asserted here.

## 4. A positive normal bundle can force formal ratios to be rational

Source: *Integrability of split tangent bundles on rationally connected manifolds*,
[`build/sections/boxes.tex`](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Integrability-of-split-tangent-bundles-on-rationally-connected-manifolds-September-23-2026/build/sections/boxes.tex),
Lemma `lem:rational`. The source identifies the Hironaka--Matsumura formal
rational-function theory as background. The reusable section count is explicit.

On S=P1 times P1, let Delta be the diagonal and L a formal line bundle along
the WHOLE Delta whose restriction has degree d>=0. For
M_m=L tensor O_S(m,m), normal-order pieces of its global formal sections inject
into H^0(P1,O(d+2m-2k)). Consequently

    dim H^0(formal Delta, M_m)
      <= sum_{k>=0} max(d+2m-2k+1,0) = m^2+O(m).

The source of pairs of ordinary sections of O_S(m,m) has dimension
2(m+1)^2. For a formal map, first choose S_0 whose restriction to Delta is
not identically zero. Applied to the coordinate sections S_0,S_nu, this forces
a nonzero relation A S_0+B S_nu=0 and a rational ratio S_nu/S_0=-A/B.
Canceling the common normal power makes the ratio holomorphic near some point
of Delta. This reconstructs a formal map rationally near an open part of Delta;
global regularity needs the separate exceptional-curve argument in the source.

**Possible JC2 use:** this is a real algebraization input for a globally glued
formal construction, stronger than a formal inverse at one point. One would
need an actual complete curve with the positive normal bundle and the formal
object over its entire support. A germ at an infinity branch does not supply
those data. Rational reconstruction alone also does not prove polynomiality.

## 5. Confluent row interpolation for repeated jets

Source mechanism: Nagata paper,
[`build/sections/04-interpolation.tex`](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Nagatas-Conjecture-for-Plane-Curves-September-23-2026/build/sections/04-interpolation.tex),
Lemma `lem:interpolation`. The following Hermite extension is a project
derivation, not a claim that this statement occurs verbatim upstream.

Work over a field F of characteristic zero. Choose distinct heights K_i.
At height i choose distinct centers j_(i,a),
positive horizontal multiplicities n_(i,a), and a positive vertical depth r_i.
Put N_i=sum_a n_(i,a). For integers q,m>=1 suppose

    N_i <= m,
    sum_{i:N_i>=t} r_i <= q*(m-t+1),  1<=t<=m.

Then the polynomial space spanned by K^ell J^b with
0<=b<m and 0<=ell<q(m-b) surjects onto

    direct_sum_i F[J,K] /
      ((K-K_i)^r_i, product_a (J-j_(i,a))^n_(i,a)).

Thus every compatible rectangular jet packet can be prescribed at these
special centers. No genericity assumption is present beyond distinct heights
and distinct centers within each row. The target dimension is sum_i r_i N_i.

Proof: order the heights by decreasing N_i and treat vertical layers
ell=0,...,r_i-1 successively. At layer ell multiply a univariate Hermite
correction p(J), of degree at most N_i-1, by

    A(K)=product_{h before i}(K-K_h)^r_h * (K-K_i)^ell.

This vanishes to the required orders on all earlier packets. Its ell-th
K derivative at K_i is a nonzero scalar, so p matches the residual horizontal
jets of that layer. Let s=sum_{h before i}r_h+ell be deg A. The tail bound gives
s+1<=q(m-N_i+1). Hence every correction monomial satisfies
b<=N_i-1 and deg_K<=s<q(m-b), as required. Later layers preserve earlier ones.
Univariate Hermite interpolation follows from the Chinese remainder theorem
for the distinct factors (J-j_(i,a))^n_(i,a).

**Possible JC2 use:** this removes the need to pretend the actual branch data
are very general points when building finite polynomial jet matrices. It is
a ready interpolation tool once the degree budget and row-tail bounds are
proved for the actual data. It does not permit incompatible independent values
on different branches meeting at one source point: they must descend from one
ambient jet packet. The bounds above are inputs, not consequences of J=kappa.

## Use and provenance

The first practical candidates are the confluent interpolation tool and the
rational-system multiplicity bound. The pi multiplicity comparison and shared
packet determinant defect offer possible source-specific budgets. The formal
algebraization count is relevant only after constructing its global support.
These are reusable mathematical ingredients, not five new active routes.

The earlier [source audit](openai-math-methods-20261007.md) records collection
scope and formalization limits. Existing weighted-Wronskian results in JC2
were retrieved before this extraction; the new item 1 is a general rational
connection estimate, not a claim that Wronskians were absent from our work.
No local formalization or acceptance of the headline pi, integrability or
noncommutative hitting theorem is claimed. The statements, derivations and
source adapters receive independent reconstruction at frozen input below.
