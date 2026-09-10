# A degree-independent gradient-face rejection rule

STATUS: PROVED HERE, using the same quoted Bernstein theorem and applicability
check as `three-addition-bkk.md`. This is a search rule, not a JC2 degree bound.

Let `P` be a Laurent polynomial over `C`, and suppose:

1. the Newton polygons of `P_x` and `P_y` are two-dimensional;
2. for every non-axis weight, the exposed face of `P` is a monomial or a
   binomial, is not contained in a coordinate axis, and has nonzero weight;
3. in each of the four axis directions, the actual initial forms of `P_x`
   and `P_y` have no common zero in the torus.

Then `P_x,P_y` have a common zero in `(C*)^2`. Consequently `P` has no
polynomial Keller mate of any degree.

For a non-axis face, differentiation preserves the exposed terms. A monomial
face leaves a nonzero monomial in at least one derivative. For a binomial face,
weighted Euler says a common derivative zero is also a zero of the face.
The logarithmic derivatives of a two-term Laurent polynomial cannot both
vanish at a torus zero unless its exponent vectors coincide. Thus every
initial gradient system is torus-empty. The four axis systems are empty by
hypothesis. Bernstein nondegeneracy and the positive mixed volume of the two
two-dimensional derivative polygons force at least one torus solution.

This yields a coefficient-uniform preflight algorithm: build the derivative
Newton polygons; enumerate their normal fans; check monomial/binomial faces
combinatorially; and reserve symbolic gcd or resultant work for axis faces and
faces with at least three support points. A family passing this rejection rule
must never enter the mate solver.

## Parameterized five-term corollary

For integers

    A>=3,  B>=3,  2<=r<=A-1,  2<=s<=B-1,  0<=u<=A-1,

assume

    s(A+1)>B,                    (strict base quadrilateral)
    B(u-r) != A-r.              (no third point on the sloping edge)

For all nonzero complex `c,d,e`,

    P=x+x^A y^B+c x^r+d y^s+e x^u y

has a torus critical point and hence no polynomial Keller mate.

Indeed `(1,0),(r,0),(A,B),(0,s)` form a strict convex quadrilateral: the only
nonautomatic orientation is `s(A+1)-B>0`. The added `(u,1)` lies on none of
its four edges; the only possible sloping-edge equality is precisely the
excluded equation `B(u-r)=A-r`. A line through a diagonal cannot support the
other two vertices. Hence every exposed face has at most two terms. The two
pure-axis vertices rule out a zero-weight supporting line for a mixed-sign
weight, while equal-sign weights are plainly nonzero.

The axis checks are uniform. At minimum `y`, `(P_y)_w=e x^u`; at maximum `y`
and maximum `x`, `(P_x)_w=A x^(A-1)y^B`; at minimum `x`, `(P_x)_w=1` unless
`u=1`, when `(P_y)_w=ds y^(s-1)`. Finally `P_x` contains the noncollinear
points `(0,0),(r-1,0),(A-1,B)`, and `P_y` contains
`(A,B-1),(0,s-1),(u,0)`, whose determinant based at `(0,s-1)` is

    -A(s-1)-u(B-s)<0.

The general rule applies. The former `(32,40)` theorem is one instance; its
coarse ranges make the sloping-edge equality equation impossible.

## Generator rule

A new sparse family is eligible for mate solving only if it fails this test
for a recorded reason. The preferred escape is an exposed face with at least
three terms whose derivative initials share a factor. The repeated-square
families use exactly that escape. Merely changing degrees, coefficient
alphabets, or adding interior monomials does not create a new domain.
