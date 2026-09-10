# The two-axis residual family has a critical point

STATUS: Controller-proposed proof independently reconstructed and checked:
PASS. The line-injectivity input below is QUOTED AND APPLICABILITY CHECKED,
not reproved from its underlying Newton-polygon and embedding theorems.
This closes the specified sparse counterexample search, not JC2.

## 1. Exact all-coefficient critical-point theorem

Let A>r>=2 and B>s>=2 be integers and c,d nonzero complex numbers. Then

    P=x+x^A*y^B+c*x^r+d*y^s                              (1)

has a complex critical point. Consequently P admits no polynomial mate
Q of any degree with nonzero constant Jacobian.

Proof. On y=0, the two derivatives are

    P_y(x,0)=0,    P_x(x,0)=1+c*r*x^(r-1).

Choose a nonzero complex root of x^(r-1)=-1/(c*r). At that source point
both derivatives vanish. The Jacobian with every polynomial Q therefore
vanishes there and cannot be a nonzero constant.

No degree cutoff, fixed coefficient alphabet or hypothesis about Q was
used. The strict inequalities A>r and B>s belong to the declared search
window; the derivative argument itself only needs A>=1, B>=2, r>=2,
s>=2 and c nonzero. It even permits d=0.

## 2. A quoted line test removes the complementary search cases

Gwoździewicz's Theorem 1.1 says that a polynomial Keller map over an
algebraically closed characteristic-zero field is an automorphism if its
restriction to a source line is injective. Its statement and application
were checked directly in the primary source:
[Injectivity on one line, arXiv:alg-geom/9305008v1](https://arxiv.org/html/alg-geom/9305008v1).
The source proof invokes the Abhyankar–Moh theorem and a Newton-polygon
result; those dependencies were not independently reconstructed here.

For a hypothetical Keller pair (P,Q), if P restricts to a polynomial of
degree at most one on a source line, the pair is injective on that line.
When the degree is one, P itself separates the points. When P is constant
on the line, its tangent derivative vanishes; the constant Jacobian
identity makes its normal derivative times Q's tangent derivative a
nonzero constant. Both are polynomials in the line parameter, hence both
are nonzero constants. Therefore Q restricts to a degree-one polynomial.

The resulting conclusion is: any Keller pair with this restriction is
an automorphism. It is NOT, by itself, a proof that P has no Keller mate.

## 3. Exact count and closure of the declared cluster search

The declared search fixes top x^32*y^40 and linear term x, and adds two
distinct monomials from the STRICT interior exponent window

    0<=i<32,  0<=j<40,

excluding the constant and x. There are 32*40-2=1278 allowed exponents.
With independent coefficients +/-1, its size is

    4*binom(1278,2)=3,264,012.

If neither added term is a pure x power of degree at least two, then
P(x,0)=x and the quoted line test rules out a counterexample. If neither
is a pure y power of degree at least two, P(0,y) has degree at most one,
and the same conclusion follows. Therefore the only cases not removed
by that test use one exponent (r,0), 2<=r<=31, and one exponent (0,s),
2<=s<=39. There are

    30*38*4=4,560

such coefficient-labeled cases. They are all covered by the critical-point
theorem in Section 1, which moreover treats arbitrary nonzero c,d.

Thus none of the entire declared 3,264,012-case family can produce a JC2
counterexample, independently of the progress or outcome of a bounded
mate search. This is a mathematical stop condition for that counterexample
search; already obtained records should remain evidence at their actual
scope rather than being rewritten as an all-mate exclusion.

The count relies on the strict interior window. A search admitting the
top row or right column would have different residual counts and must
not be silently identified with this one.

## 4. The resulting support requirement and its limits

Within this fixed-top-plus-x form and strict interior window, a
counterexample requires at least THREE additional nonzero monomials.
It must include a pure x monomial of degree at least two and a pure y
monomial of degree at least two, to avoid the line test. With only those
two additions, the critical-point theorem rules out even a Keller mate.

This is a support lower bound for the specified form, not unrestricted
JC2 or a lower bound invariant under arbitrary coordinate changes.
The third or further terms can alter the derivatives along y=0;
the argument above does not exclude them.

## Ledger discipline

- Complementary line-test cases: QUOTED/APPLICABLE conclusion is that a
  Keller pair would be an automorphism, hence not a counterexample.
- The 4,560 axis-residual cases and their arbitrary nonzero coefficients:
  PROVED HERE, no polynomial Keller mate exists at any degree.
- The complete strict-interior two-addition family: no counterexample,
  combining the two differently scoped conclusions above.

FIRST BAD BRIDGE: none in the axis-residual proof or this application of
the quoted line theorem. No external proof prose, implementation or
unlicensed formalization has been imported. No historical novelty is
claimed for the quoted theorem or the elementary family application.
