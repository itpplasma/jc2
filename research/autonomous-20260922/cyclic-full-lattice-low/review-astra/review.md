# Independent audit of the full cyclic boundary lattice

22 September 2026. Fresh Astra Low review; no escalation required.

VERDICT: PASS.

REVIEWED SCOPE: For all a,b in C*, n>=1, d,j>=2, the generic complete
curve, its entire source boundary, the full logarithmic differential space,
its polynomial coefficient lattice saturated over C[u], and the exact source
ideal (x^n). For any rational bracket-one mate, its reduced polar marking
gives a polynomial coefficient lattice contained in this lattice, hence a
source ideal contained in (x^n). Mate existence is not assumed or established.

FIRST BAD BRIDGE: none.

## Frozen packet and checks

Base commit: `4325beeadd75a458bee6605cbf735f556a929868`.
Candidate patch SHA-256:
`81291c029611051d2a24afbc132b9c7e1595c799c0c3bb26ee9e7c689db08da1`.
Proof SHA-256:
`b0d3680a7d94627cecc11beb743a64611c90b09b3d8f1a99d454606c8e13b069`.

The independent oracle recomputed every file hash in freeze.json and the
patch hash. Applying the patch in an empty temporary directory reproduced
all three frozen files byte for byte. The original checker ran successfully
(exit 0): 154 dimension/boundary cases and 27 ambient derivative cases.
Its omission-of-dx/x mutation is rejected.

The separate oracle.py ran successfully (exit 0). It checks nine exact
discriminants over Z[X,U] and evaluates the coefficient functions at actual
plane points of 54 fibres over F_2521, with a=1,b=-1, n=1,2 and c=0,1,2.
It constructs these points from the plane equation and measures the rank of
their evaluation matrix, rather than checking a predicted quotient basis.
All ranks equal the claimed section count; duplicate-section mutations fail
independence. Cases include e=1 and e>1, including e=d. Results are retained
in oracle-results.json. Modular ranks are finite checks at the stated
parameters, not a universal characteristic-zero inference.

The source-unit-ideal consumer and closest hyperelliptic control were read
with their existing independent reviews. Their unchanged results are reused
at their recorded scope; this review does not re-audit their geometric
construction or claim new literature novelty.

## Independent reconstruction

The equation u=x(z^d+b*x^(j-1)) makes x invertible on the generic fibre.
There y=(z+a)/x^n, giving precisely the displayed smooth affine cyclic
curve. Over an algebraic closure of K, a root of
z^d=u/x-b*x^(j-1) has valuation -1/d above x=0. Its field extension
therefore has ramification index at least d, proving degree d and geometric
irreducibility. The finite nonzero branch values are the j distinct roots
of u-b*x^j, each fully ramified. The partial x derivative of the defining
equation is nonzero there. Thus the affine presentation is already normal
and smooth, and omitting x=0 and infinity removes exactly the asserted
points of its completion.

At zero the valuation vector (ord x,ord z) is (d,-1), and ord dx=d-1.
At infinity put t=1/x. The relation is
z^d=t^(-(j-1))*(-b+u*t^j). Extracting a d-th root of its invertible
factor in the geometric completed local ring reduces its normalization to
the monomial relation. With e=gcd(d,j-1), there are e branches, each with
ord t=d/e and ord z=-(j-1)/e; hence ord dx=-d/e-1.
These calculations hold on every geometric infinity branch. Branches need
not be individually K-rational; pole regularity and the divisor E can be
checked after constant extension and descend to K.

The cyclic group acts on the curve and preserves the whole E. Its character
idempotents preserve H0(omega(E)). The rational differential field has
K(x)-basis z^-h dx, 0<=h<d. If f(x)z^-h dx is regular at a nonzero finite
branch point, a pole of f of order m>=1 would have differential order
-dm+d-1-h<0. At every other finite nonzero point regularity similarly
forbids poles of f. Therefore f is a Laurent polynomial.

Its lowest x exponent controls the order at zero and its highest controls
the order at each infinity, since distinct exponents have distinct orders
within a character. The conditions are exactly

    k>=-1,       d(k+1)<=h(j-1).

Consequently the displayed monomials constitute the entire space, not only
a collection of admissible sections. Character projection makes cancellation
between distinct characters irrelevant to completeness. The invariant
character contributes dx/x and must not be removed.

As an independent dimension check, Riemann--Hurwitz gives

    2g-2=-2d+(j+1)(d-1)+(d-e),
    g=(j(d-1)+1-e)/2.

Since E has 1+e geometric points, Riemann--Roch gives
dim H0(omega(E))=g+e. Counting the proposed basis gives
d+sum_(h=0)^(d-1) floor(h(j-1)/d)=(j(d-1)+e+1)/2=g+e.
This also checks the smallest case d=j=2 and all gcd branches.

The sign convention is correct: du wedge dx=-u_y dx wedge dy, so
alpha=-dx/u_y obeys du wedge alpha=dx wedge dy. The coefficient of
x^k*z^-h dx is -d*x^(n+1+k)*z^(d-1-h). The factor -d is a unit and
does not change the B-module or source ideal.

For saturation, every scalar combination F of the proposed generators has
y-degree <=d-1. Its vanishing as a polynomial forces all scalar coefficients
to vanish because x,z are algebraically independent and the exponent pairs
are distinct. Any nonzero member of (u-c) has y-degree at least d:
the coefficient ring C[x] is a domain, and degrees add under multiplication.
Thus these generators remain linearly independent in the ENTIRE quotient
S/(u-c), for every c, without reducedness or irreducibility assumptions.
In particular, vanishing of all generators along the component x=0 of the
zero fibre does not imply dependence on the whole fibre.

Reducing (u-c)s=sum b_i(u)m_i forces b_i(c)=0 for every i. Cancellation
in the domain S proves (u-c)-saturation. Factoring an arbitrary base
denominator into linear factors establishes full B-saturation. Each element
of W intersect S has a common base denominator in the B-span, so this proves
the equality N=W intersect S. K-independence follows already from the
differential basis; thus N is free of the stated rank. Every generator is
divisible by x^n, and h=d-1,k=-1 supplies x^n itself. The exact ideal is
therefore (x^n), not merely an upper bound.

Finally D=Jac(u,-) acts on the generic curve and alpha(D)=1. If D(v)=1,
the one-dimensional relative differential space gives dv=alpha. At a finite
nonzero branch point dx and z^(d-1) have matching orders, and x is a unit,
so alpha is regular; it is regular at all remaining affine points as well.
A pole of v produces a differential pole of order at least two in
characteristic zero. Therefore every v-polar point belongs to E. The
inclusion H0(omega(D_v)) subset H0(omega(E)) proves the stated lattice and
ideal containment without requiring cyclic invariance of D_v.

REPLACEMENT ARGUMENT: none required.

CONDITIONAL SUFFIX THAT SURVIVES: In any actual-source application where
the reviewed positive-rank logarithmic module must generate the source unit
ideal, this proper-ideal calculation obstructs the proposed realization.
No identification of an arbitrary Keller source with this family is supplied.

UNNECESSARY DEPENDENCIES: Rational mate existence, special-fibre smoothness,
special-fibre irreducibility, selected-module controls, and finite computation
are unnecessary for the full-boundary lattice theorem. The cyclic curve and
the low y-degree generators already prove the result.

NON-CLAIMS: No new Keller-source exclusion: this entire family is already
excluded by the affine line x=0 and the reviewed injective-line consumer.
No rational mate existence, universal normal form, unit-section producer,
unrestricted inverse identity, or characteristic-zero Keller counterexample
is established. The argument uses differentials on complete curves, not a
dimension-free inversion criterion; the three-dimensional control is intact.

REOPENING CONDITION: A changed polynomial family, marking, coefficient map,
or lattice requires fresh review. A universal application requires a new
same-source adapter, not additional agreement on this family.

Only this review directory was written. No authoritative state, index,
commit, or push was changed.
