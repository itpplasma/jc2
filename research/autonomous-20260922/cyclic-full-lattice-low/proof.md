# Entire boundary logarithmic lattice of a cyclic plane family

22 September 2026. AUTHOR-PROOF; fresh independent review required.
Owner: cyclic_full_lattice_low. Base: 4325beeadd75a458bee6605cbf735f556a929868.

Fix a,b in C*, n>=1, d>=2, j>=2, and set

    S=C[x,y], z=x^n y-a, u=x z^d+b x^j, B=C[u], K=C(u).

The exact implication proved is: the entire generic logarithmic coefficient
space with **every source-boundary point** marked has polynomial lattice
whose source ideal is exactly (x^n). In particular, any rational Hamiltonian
mate's full reduced polar marking has polynomial coefficient lattice with
source ideal contained in (x^n). This removes the double-cover, odd-degree,
and explicit-rational-slice restrictions of the reviewed
cas-rational-slice-full-space-low/proof.md and review-astra/review.md.
The original carrier is this actual polynomial plane, not a surrogate chart.
The first checkpoint is all character and infinity pole orders; the consumer
is the reviewed actual-source unit-ideal requirement. No universal source
normal form, rational mate existence, or unrestricted JC2 claim is made.

## Source and boundary

We have u_y=d*x^(n+1)*z^(d-1). At x=0, u_x=(-a)^d; at z=0
and x!=0, u_x=b*j*x^(j-1). Thus u is a submersion. Its generic affine
source has the exact presentation

    S tensor_B K = K[x,x^-1,z]/(z^d-(u-b*x^j)/x).

Indeed u=x*(z^d+b*x^(j-1)) inverts x, and y=(z+a)/x^n.
The polynomial in z is irreducible even over algebraically closed constants:
the valuation -1 at x=0 of its right side makes its root totally ramified
of degree d. Let C be the smooth complete curve of this field. Its boundary
E consists exactly of p0 over x=0 and all points over infinity. The affine
presentation is smooth: its finite branch points have z=0 at the simple,
nonzero roots of u-b*x^j, and the x derivative of that equation is nonzero.

Put e=gcd(d,j-1). After extending constants to an algebraic closure of K,
the orders are

    p0:        ord(x)=d,    ord(z)=-1,       ord(dx)=d-1;
    infinity:  ord(x)=-d/e, ord(z)=-(j-1)/e, ord(dx)=-d/e-1.

There are exactly e infinity points; at each nonzero finite branch point
ord(z)=1 and ord(dx)=d-1. These assertions follow by taking the d-th
root of the unit in z^d=x^-1*(u-b*x^j) locally. At infinity its valuation
is -(j-1), giving e branches and ramification d/e. Characteristic zero
makes the leading derivative coefficients nonzero.

## Full logarithmic space, including the invariant character

The group z -> zeta*z preserves E. Since all d-th roots of unity lie in K,
character projections preserve H0(C,omega(E)). Every character differential
has uniquely the form f(x)*z^-h*dx with 0<=h<=d-1 and f in K(x).
At a finite nonbranch point different from zero, regularity forbids a pole
of f. At a nonzero finite branch point a pole of f of order m>=1 would
give differential order -dm+d-1-h<0, also forbidden. Thus f is Laurent
polynomial. For a Laurent monomial x^k the logarithmic condition at p0 is

    dk+d-1+h >= -1,

which is equivalent to k>=-1 for every h in the stated range. At each
infinity it is

    [-d(k+1)+h(j-1)]/e - 1 >= -1,

equivalent to k<=floor(h(j-1)/d)-1. Different powers of x have different
orders, so no leading cancellation can change either bound within one
character. Projection handles cancellation between characters. Consequently
the following is an exact K-basis of the whole space:

    x^k*z^-h*dx,
    0<=h<=d-1,  -1<=k<=floor(h(j-1)/d)-1.                 (1)

For h=0 this includes precisely dx/x. If the upper bound is -1 the
single k=-1 term is included. This proof handles every infinity branch,
including gcd(d,j-1)>1; checking only one chosen branch is unnecessary.

## Polynomial coefficients and all-fibre saturation

Let alpha=-dx/(d*x^(n+1)*z^(d-1)), so du wedge alpha=dx wedge dy
and alpha(Jac(u,-))=1. The coefficients eta/alpha of (1), up to the
nonzero scalar -d, are

    m_(h,k)=x^(n+1+k)*z^(d-1-h).                          (2)

They are polynomials, all divisible by x^n. Let N be their B-span and W
their K-span. We prove N=W intersect S, not merely generic divisibility.

For each c in C, a constant linear combination F of the polynomials (2)
has y-degree at most d-1. If F is nonzero, it cannot belong to (u-c),
since u-c has y-degree d and multiplication by a nonzero polynomial
cannot lower y-degree in C[x][y]. Further, F=0 implies all its scalar
coefficients vanish: (2) are distinct monomials in the algebraically
independent x,z. Hence their images in S/(u-c) are linearly independent
for every c, including the whole possibly reducible zero fibre.

If (u-c)s=sum b_(h,k)(u)*m_(h,k), reduction modulo u-c forces every
b_(h,k)(c)=0. Divide the coefficients by u-c and cancel in S to deduce
s in N. Factoring any base polynomial over C proves full B-saturation.
Every element of W intersect S has a nonzero B-multiple in N, proving
the equality. B-independence also follows from the K-basis (1).

The generator h=d-1,k=-1 is exactly x^n, and all others are its
multiples. Therefore

    S*(W intersect S)=(x^n).                             (3)

This is a full saturation computation across every base denominator,
not a selected basis argument that overlooks new polynomial sections.

## Any rational mate and the exact consumer limit

If v in C(x,y) satisfies Jac(u,v)=1, then dv=alpha on C. The form
alpha is regular at every finite nonzero point, including branch points
(where its order is zero). A pole of a rational function in characteristic
zero gives its differential a pole of order at least two. Thus the entire
reduced v-polar divisor D is contained in E. There is no need to prove
that D is stable under the cyclic action: compute with the larger stable
divisor E instead. It follows directly that

    {a in S: a*alpha in H0(C,omega(D))} subset W intersect S,

so its source ideal is contained in (x^n), and cannot be the unit ideal.

The reviewed unrestricted-producer-next/proof.md, Section 2, with its
review-astra/review.md, requires a source-unit ideal for an actual source
module of positive rank. Formula (3) identifies exactly which requirement
this carrier cannot imitate. No new Keller source exclusion is claimed:
the entire family already has the actual affine line x=0 in its zero
fibre, so the existing injective-line consumer is a cheaper exclusion.
The boundary-lattice theorem itself has no rank or mate hypothesis.

The closest reviewed hyperelliptic family is recovered by d=2,j=2g+1,
n=g+1,a=b=1. Its smaller mate marking removes additional sections; the
larger boundary space here still has ideal (x^(g+1)). The decisive geometry
is complete curves and their cyclic characters. No dimension-free
invertibility implication is applied to the three-dimensional control.

## Verification and provenance

The proof is symbolic for all stated parameters. check.py supplies finite
exact checks only: ambient differentiation verifies the submersion formulas;
an independent Riemann--Hurwitz/Riemann--Roch dimension count checks the
number of monomials (1), and boundary orders test each proposed section.
Removing the invariant dx/x section is a deliberate negative mutation.
The executable's output records its actual range and failure exit status.
Neither agreement nor repository presence is a theorem review.
No authority file, index, commit, or push is changed.
