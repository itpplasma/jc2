# Disjoint quadratic-parameter nodal pairs are Chebyshev fibres

21 September 2026. Author proof; independent review required. This geometric
adapter supplies complete target divisors to the separate Chebyshev source
obstruction. It does not by itself exclude a Keller map.

## Statement

Let C_1,C_2 be distinct irreducible affine plane curves with disjoint affine
supports. In one common target coordinate system (x,y), suppose each has a
polynomial parametrization (p_i(t),q_i(t)) with deg p_i=2 and deg q_i an odd
integer r_i>=3. Suppose every finite singularity of each curve is an ordinary
node. Then r_1=r_2=r is odd, and an explicit polynomial target automorphism
sends their union to

    { W^2-T_r(X)=1 } union { W^2-T_r(X)=-1 },

where T_r(cos theta)=cos(r theta). Each component has (r-1)/2 nodes.
There is no assumption that arbitrary nodal polynomial curves have a
quadratic first coordinate. The two-component union must be the COMPLETE
nonproper divisor when this adapter is used in a source exclusion.

## Equations and singularities

Completing the square in the parameter separately for each curve puts its
parametrization in the form

    x=t^2+a_i,       y=A_i(x)+t B_i(x),

where A_i,B_i are polynomials, deg B_i=(r_i-1)/2 and B_i!=0. This changes
only the parametrization, not the common target x. The inverse rational
parameter is t=(y-A_i(x))/B_i(x), so the parametrization is birational.
Its reduced irreducible equation, monic in y, is

    F_i(x,y)=(y-A_i(x))^2-(x-a_i)B_i(x)^2.               (1)

Irreducibility also follows because (x-a_i)B_i(x)^2 is not a square in
C(x). Since deg A_i <=(r_i-1)/2, the total degree of F_i is r_i.

After the shear y->y-A_i(x), the derivative of the parametrization at t=0
is (0,B_i(a_i)). If B_i(a_i)=0, (1) has a singular unibranch point
Y^2=(x-a_i)^(2m+1) times a unit, with m>=1, not an ordinary node.
If alpha!=a_i is a root of B_i of multiplicity m, there are two branches
Y=+/-sqrt(x-a_i) B_i(x) at x=alpha. Their intersection multiplicity is m.
Thus ordinary nodality forces B_i(a_i)!=0 and B_i squarefree. Conversely
these conditions give exactly deg B_i ordinary nodes and no other finite
singularities. The simple root x=a_i is a smooth point of (1).

## Disjointness forces a common polynomial pencil

Restrict F_2 to the parametrization of C_1. The resulting polynomial has no
zero, hence is a nonzero constant c_1. Therefore F_2-c_1 is divisible by
F_1. Interchanging the curves gives F_1-c_2 divisible by F_2. Total-degree
additivity in the polynomial ring implies deg F_1=deg F_2 and both
quotients are constants. Comparing coefficients of y^2 gives

    F_2=F_1+c,       c!=0,       r_1=r_2=r.

Comparing coefficients of y shows A_1=A_2=A. Apply the COMMON target shear
Y=y-A(x). The two equations now have the form

    Y^2=g(x),       Y^2=g(x)+lambda,       lambda!=0,     (2)
    g(x)=(x-a)B(x)^2,
    g(x)+lambda=(x-b)C(x)^2.

Here B,C are squarefree of degree nu=(r-1)/2, B(a)C(b)!=0, and a!=b.
Indeed g(a)=0 and g(b)=-lambda. The roots of B,C are disjoint because
lambda!=0. This is an actual pencil identity, not equality of degree data.

## Polynomial Pell identity and the Chebyshev equation

At every root of B and every root of C, g' vanishes. These are 2nu=r-1
distinct points, exactly deg g'. Hence

    g'=kappa B C,       kappa!=0.

Put G=1+2g/lambda. Equations (2) imply

    G^2-1 = (4/lambda^2)(x-a)(x-b)B^2 C^2.

Since G'=(2/lambda)kappa BC, comparison of leading coefficients gives

    r^2(G^2-1)=(x-a)(x-b)(G')^2.                        (3)

Differentiate and cancel the nonzero polynomial 2G' in the integral domain
C[x]. This gives

    (x-a)(x-b)G'' + (x-(a+b)/2)G' - r^2 G=0.            (4)

For X=(2x-a-b)/(b-a), (4) becomes

    (X^2-1)G_XX + X G_X - r^2 G=0.                     (5)

The space of polynomial solutions of degree at most r is one-dimensional:
the coefficient of X^k in the highest nonzero term of the left side is
(k^2-r^2) times that coefficient, so a nonzero solution has degree r;
subtracting a multiple of one degree-r solution leaves no nonzero lower
degree solution. The Chebyshev recurrence T_0=1, T_1=X,
T_(j+1)=2X T_j-T_(j-1) supplies such a degree-r solution of (5).
For example its defining cosine identity proves the differential equation
on an interval and hence polynomially. Thus G=gamma T_r(X).

At x=b, X=1 and G=-1, so gamma=-1. Since r is odd, replacing X by -X
absorbs that sign. In this final affine x-coordinate,

    G=T_r(X).

Choose a square root in C and set W=sqrt(2/lambda) Y. Then

    W^2-T_r(X)=(2/lambda)(Y^2-g(x))-1.                  (6)

The two values in (2) become -1 and +1, as required.

## Exact source transport and limits

The target transformation is a polynomial shear followed by invertible
affine changes of x and a nonzero scaling of y. Its inverse is polynomial
and its Jacobian is a nonzero constant. Postcomposing an actual Keller map
with it preserves the Keller condition and generic degree; its nonproper
set is transported exactly because a polynomial automorphism and its inverse
are homeomorphisms and carry compact sets to compact sets.

Therefore any all-degree source exclusion for the complete Chebyshev pair
applies to this entire disjoint quadratic-parameter nodal class. It does not
apply when there are additional nonproper components, intersections between
the two components, nonordinary intrinsic singularities, or no common
coordinate of parameter degree two.

Provenance: the common-pencil/unit-restriction idea is also stated in the
concurrent SuperMindAI *Common pencils and Suzuki saturation* manuscript,
https://supermindai.github.io/Jacobian-Conjecture/papers/03-common-pencils.html.
This note independently proves the restricted quadratic-parameter statement
and its Pell/Chebyshev adapter. It imports neither the manuscript's Suzuki
package nor its cubic-source theorem, and makes no priority claim.
