# Exact local cancellation of repeated pencil fibers

2 October 2026. All-degree local theorem and precise global residual.
Worker evidence only; independent review and controller promotion pending.

## Frozen input and scope

Base commit: `1c31b4fefc97e258b4545d3ac71fca91ccdaab61`.
SHA-256 of full `git diff --binary HEAD` at the proof-input freeze:
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
(zero bytes). Source-input hashes, including untracked proof inputs:

- `source-global-sol-20261002/euler-family/sol-20261002-whole-multiple-fibers.md`:
  `e56eaab133272ce3d52b139c4b4cd9f3998669159735e0ca08d8ac31764dbb39`.
- `source-global-sol-20261002/euler-family/sol-20261002-all-positive-review.md`:
  `f3ed736bce0467c6e8d0fa9e493f8252b9ee69b0c4ee116ed35ad9545a6343a4`.
- `docs/agent/mathematical-contract.md`:
  `9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5`.

Let F,G be coprime complex plane polynomials, H=F/G nonconstant,
W=(G F_y-F G_y,F G_x-G F_x), and d=gcd(W_x,W_y).
Assume E=lambda W/d, lambda nonzero constant. For the application,
E has constant divergence r+s, every finite zero has the same positive
nondegenerate type r,s, 1<r<s coprime, and B={F=G=0}=Z(E).
The local theorem itself needs none of the eigenvalue, divergence, or
primitive-first-integral hypotheses. It covers every pencil member,
including the infinity member, at every affine point outside B.

## 1. Exact local divisor and residual critical scheme

Fix p outside B. Choose a target coordinate so the member through p is
f=K/L=0, where K and L are independent constant linear combinations of
F,G and L(p) is nonzero. Over R=O_an(C^2,p), factor the COMPLETE germ

    f=u product_(i=1)^n q_i^(m_i),

where u is a unit, the q_i are distinct irreducible analytic branches
through p, and m_i are positive integers. Put

    q=product_i q_i,     D=product_i q_i^(m_i-1).

Then the local image of d is a unit times D. In particular, no branch
at p has a larger cancellation exponent, and no extra local critical
divisor is omitted. After cancellation, the exact one-form is

    T=df/D
     =u sum_i m_i (q/q_i) dq_i + q du.                 (L)

The primitive field E is a unit times (T_y,-T_x). Thus its affine zero
scheme at p is EXACTLY

    J_p=(T_x,T_y) in R.                               (S)

This ideal, rather than only its radical, records the contact and the
multiplicity interaction. The raw critical ideal is D J_p. Divisorial
cancellation is the single colon identity

    (f_x,f_y):(D)=(T_x,T_y).

It is NOT saturation by D to all powers. For f=x^2 y^3, D=x y^2,
J_p=(x,y), but (f_x,f_y):D^infinity=R; infinite saturation erases the
actual isolated saturated-field zero at the crossing.

Proof of the divisor assertion: along the generic smooth point of q_i,
the function f has order m_i, so df has exact common order m_i-1 in
characteristic zero. Conversely, any local irreducible common divisor
of f_x,f_y is a critical curve. Pulling f back to its normalization
gives zero derivative and therefore a constant. Since this curve passes
through p and f(p)=0, that constant is zero. It is consequently one of
the q_i already retained. This proves the full gcd assertion. A local
analytic common divisor of the algebraic W coefficients must come from
a global common algebraic curve: otherwise the algebraic intersection
is zero-dimensional. Hence this local cancellation agrees with d.
Changing from H to f multiplies W by a nonzero constant and its relation
to df by the unit L^2, giving the claimed local primitive field.

## 2. Exact vanishing criterion, with no repeated-branch exception

The following conditions are equivalent:

1. E(p) is nonzero.
2. J_p=R.
3. The reduced fiber germ q=0 is smooth at p.
4. n=1 and dq_1(p) is nonzero.

Indeed, if n>=2, every q/q_i vanishes at p, and q(p)=0, so (L) vanishes.
If n=1, (L) at p is m_1 u(p) dq_1(p). Its nonvanishing is exactly
smoothness of that one reduced branch. Multiplicity m_1 cannot cancel
this derivative over C. Thus distinct branches meeting, including
tangential meetings, and every singular reduced branch force an actual
zero AFTER divisorial cancellation. No exception is introduced by
unequal multiplicities or by an analytically singular repeated factor.

Consequently, under B=Z(E), every COMPLETE reduced member is smooth on
U=C^2 minus B. Distinct reduced global components have disjoint loci on
U; an irreducible global component has neither a singular branch nor
self-intersecting analytic branches there. This is a restriction on
affine intersections only. All branches over B and all infinity points
remain in the global problem.

## 3. Multiplicities and contact survive in the scheme

These exact formulas hold for arbitrary positive m,n and every k>=1:

    f=y^m (y-x^k)^n,
    D=y^(m-1)(y-x^k)^(n-1),
    T_x=-n k x^(k-1)y,
    T_y=(m+n)y-m x^k.

The residual local algebra is

    R/J_p isomorphic to C{x}/(x^(2k-1)).

This follows by substituting y=m x^k/(m+n). Its length is exactly
2k-1. The two reduced branches are smooth, their contact order is k,
and their intrinsic branch excess is zero. Cancellation does not erase
their contact: arbitrarily high contact produces arbitrarily long
residual critical schemes even though both branches are smooth.

For a transverse crossing f=x^m y^n the primitive field is, up to a
nonzero scalar at p, (n x,-m y), and has opposite-sign eigenvalue ratio
-n/m. A unit multiplying f or the field does not change that ratio.
For k>1 the preceding tangential model has degenerate linearization.
For a singular single branch f=(y^2-x^3)^m, cancellation gives the
field m(2y,3x^2) and the residual ideal (y,x^2), of length two.

More generally, a reduced germ of total multiplicity >=3 gives order
at least two for T, hence zero linearization. For total multiplicity
two, either the two smooth branches are transverse, giving the saddle
ratio above, or the tangent cone is a double line, giving determinant
zero. Thus a nondegenerate zero at a regular-map point can only arise
from two transverse reduced branches, and it has a saddle eigenvalue
ratio. This is a local classification, not a global zero-count theorem.

The polynomial identities for x^2 y^3, y^2(y-x^3)^4, the repeated cusp,
and the control below were independently differentiated with exact
SymPy arithmetic in a bounded scratch command. The all-m,n,k formulas
and theorem are proved directly above; no finite search or degree
cutoff is used to universalize them.

## 4. Local roots allow partial repetition; no global root is produced

At a regular point of a smooth repeated component, (L) is nonzero.
There is a local holomorphic transverse coordinate v with f=v^m:
absorb u by a local m-th root and use smoothness of q_1. This local
root does not assert that H has a rational global root or a rational
target factorization. Generic connectedness does not turn all such
local roots into one global root. Different disjoint components of a
complete member may have different local m values; the local criterion
places no equality or divisibility relation between those values.

A complete polynomial primitive-pencil control isolates this point:

    F=x^2(x-1)^3,    G=y,    H=F/G,
    d=x(x-1)^2,
    V=W/d=(-x(x-1),-(5x-2)y).

Its complete zero member has disjoint smooth lines x=0 and x=1, with
multiplicities 2 and 3, and whole-member gcd one. Every nonzero finite
generic member is the graph y=F/t, hence irreducible and connected.
The complete infinity member is y=0. Its base set and field zero set
both equal {(0,0),(1,0)}. There are no nonbase field zeros. Thus
primitive connectedness plus B=Z(V) does NOT exclude disjoint partial
repetition. The exact missing requested hypotheses are div(V)=3-7x
(nonconstant) and eigenvalues (-1,-3) at (1,0); the other zero has
eigenvalues (1,2). This is not an all-positive constant-divergence
counterexample. It is a falsifier only of the weaker local/primitive
inference. It retains both complete members and the whole affine plane.

## 5. Quantifier gain and first remaining bridge

Before: a repeated component might lose its singular intersection under
saturation; the mechanism in x^7 y^2/(x-1)^3 might be exceptional.
After: for EVERY coprime polynomial pencil and EVERY affine nonbase
point, the saturated-field zero criterion and its local scheme are
(L)-(S), with no degree, multiplicity, or contact bound. Every reduced
fiber singularity forces a zero. Under the all-positive hypotheses all
such affine singularities are excluded because B=Z(E).

First unsupported bridge: primitive H, constant divergence, and all
positive identical base nodes imply that the multiplicities of smooth
pairwise-disjoint nonbase fiber components have a common whole-member
divisor, or exclude partially repeated complete members altogether.
Local cancellation proves neither assertion. The first falsifier of
that stronger bridge would be an actual full-plane polynomial E with
the stated divergence and ALL-node data, and a primitive complete
member having some multiplicity >1 but overall gcd one. The control
above intentionally fails two source hypotheses and is not that object.

Surviving conditional suffix: every putative partial member has smooth,
disjoint support on U. A global argument may study its remaining
connections only through the complete base set and infinity, retaining
every branch and every component. No orbifold whole-fiber assignment,
properness, tameness, infinity disjointness, or source-global conclusion
has been inferred. Controller promotion awaits independent review.
