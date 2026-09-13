# Opposite terminal cluster degrees and simple-face exclusion

13 September 2026. PROVED HERE at the displayed original-chart scopes,
using the QUOTED/CHECKED nonproper-component theorem; independent Astra/max
audit PASS. Original unrestricted JC2 remains OPEN. See
`source-reduction-wave-independent-review.md` for the frozen review evidence.

Source input base: `1f414a95d157b598a5f718825de0e6132bea8f3e`.
The frozen candidate used no uncommitted repository change. Its companion
checker tests the algebraic bridges, not existence of a polynomial Keller pair.

## Working packet

TERMINAL CLAIM: original unrestricted JC2 over C. This wave supplies necessary
conditions at the opposite original boundary x=infinity, y=0; it does not
exclude all cuspidal actual triple-source pairs.

ESTABLISHED: P,Q belong to C[x,y] and J(P,Q)=kappa in C*. In the actual triple
source, their respective rectangles are (p,3p),(q,3q), their x-leading
coefficients are y^(3p),y^(3q), and their ordinary total degrees are 4p,4q.
For the minimal residual sector q>p>=2 and p does not divide q. No immersion
of r -> (F(r,0),G(r,0)) is assumed.

FIRST GAP ADDRESSED: original opposite branches can leave the banked
v(x)>=0 polar-window scope. A first-bounded original Puiseux chart does not
inherit the earlier active power theorem merely by analogy.

FALSIFIER: a negative chart coefficient of Q vanishes at a transcendental
generic P-root; the simple-root recursion introduces a denominator in the
target parameter; or a polynomial graph can be a component of the
nonproper value set of a polynomial Keller map.

FORBIDDEN INFERENCES: a simple first corner is a new theorem when old
weighted commutation already excludes it; a finite jet is a complete
polynomial pair; a Puiseux parameter is primitive; a rational Keller map
has the same global nonproper-value restrictions as a polynomial one;
or later repeated-root clusters are eliminated by a first-face test.

CHECK / PREDICTION BEFORE COMPUTATION: a first-bounded constant-prefix
chart of residue P-degree d, with Q finite on a generic P-fibre branch,
has d divisible by deg(P)/gcd(deg(P),deg(Q)). For a simple root on a polar
chart, the exact exponent K below is positive only if the putative Q
defines a forbidden polynomial graph; K=0 gives an impossible residue;
K<0 forces Q to have a pole. Both rational-Puiseux and ramified tests must
preserve the target parameter symbolically.

## 1. Checked external input and exact transfer

QUOTED/CHECKED input: Nguyen Van Chau, *Non-proper value set and the
Jacobian condition*, Theorem 1, pages 1--2 of the
[primary arXiv paper](https://arxiv.org/pdf/math/0305088),
arXiv:math/0305088v1; published in Ann. Polon. Math. 84 (2004), 203--210,
DOI 10.4064/ap84-3-2.

In the notation D_P=D a, D_Q=D b, gcd(a,b)=1, that theorem gives, for
every irreducible nonproper component of a polynomial Keller map, a
polynomial parametrization whose two positive degrees are M a and M b.
The displayed source-monic hypothesis is obtained by choosing a generic
invertible linear source direction: both top homogeneous forms are
nonzero on that direction. This preserves ordinary degrees, the Keller
condition up to a nonzero scalar, and the nonproper target set.

There is no substitution of x-degrees into this theorem. In the actual
triple-source application the rectangle and its nonzero corner monomial
give D_P=4p and D_Q=4q, so a=p/gcd(p,q), b=q/gcd(p,q).

Here are two elementary consequences, with their adapters explicit.

### 1.1 The degree ratio holds for every polynomial parametrization

Let C be such a nonproper component, with coordinate functions u,v and
function field K_C. Both u and v are nonconstant by Nguyen's theorem.
For any nonconstant polynomial parametrization

    Z -> (A(Z),B(Z))

with image closure C, the function-field tower gives

    deg A = [C(Z):K_C] [K_C:C(u)],
    deg B = [C(Z):K_C] [K_C:C(v)].

Apply the same identities to Nguyen's parametrization. Therefore

    deg A : deg B = D_P : D_Q,
    D_P/gcd(D_P,D_Q) divides deg A.                    (1)

No parametrization is asserted to be primitive. The index
[C(Z):K_C] is retained and cancels only in the ratio.

### 1.2 A polynomial graph is impossible, for any Keller degrees

Suppose a component were the graph v=h(u), h in C[u]. The target
automorphism (u,v) -> (u,v-h(u)) carries it to a horizontal line and
preserves the Keller condition and the nonproper set up to this same
automorphism. Apply Nguyen's theorem to (P,Q-h(P)), after a generic
linear source change as above. Its components cannot have constant
second coordinate. This is a contradiction.

This argument makes no assumption on the original degree ratio and
does not require h to be nonconstant.

## 2. Universal first-bounded terminal chart divisor theorem

PROVED HERE, using the checked input in section 1.

Let e be a positive integer, ell an arbitrary integer, and
c(t) in C[t,t^(-1)] a finite Laurent polynomial. Use the ORIGINAL source
substitution

    y=t^e,     x=c(t)+t^ell Z.                         (2)

Assume its generic constant-Z path escapes in the original plane, and

    P(c(t)+t^ell Z,t^e) = A(Z)+t H(t,Z),
    H in C[t,Z],     d=deg A>=1.                     (3)

Since P and Q are polynomials and c is finite Laurent, their transforms
are finite Laurent polynomials in t with polynomial coefficients in Z.
No completion or pole regularity of a coefficient field is being
silently promoted to original polynomiality.

Let s be transcendental over C, let z0 be any root of A(Z)-s in an
algebraic closure of C(s), and let Z(s,t) be the unique formal lift
with Z(s,0)=z0 solving the equation P=s. Generic separability gives
A'(z0) != 0. Assume that the actual Q is finite on this one generic
branch. Then

    Q(c(t)+t^ell Z,t^e) = B(Z)+t I(t,Z),
    I in C[t,Z],                                    (4)

and B is nonconstant with

    deg A : deg B = D_P : D_Q.                       (5)

In particular the integer in (1) divides d.

Proof of the only chart-regularity bridge: if the Q-transform had a
lowest negative power t^j B_j(Z), then B_j is a nonzero polynomial in
C[Z]. After substituting Z(s,t), its leading coefficient would be
B_j(z0). But z0 is transcendental over C because A(z0)=s. Consequently
B_j(z0) != 0, and Q would have a pole. This proves (4) on the WHOLE
chart, not just on the chosen branch.

For generic constant z, the original source path (2) escapes and has
target limit (A(z),B(z)). Its image closure is an irreducible curve
contained in the nonproper set. That set is an algebraic curve, as in
the checked theorem; hence this closure is one of its components.
Section 1.1 proves (5). If B were constant, it would already contradict
the same theorem. This proves every assertion.

### Actual triple-source consequence

At EVERY chart satisfying (2)--(3) and the stated actual finite-Q
condition, including a later first-bounded opposite chart with original
x a pole and v(P)=0,

    p/gcd(p,q) divides d.                            (6)

Thus d=1 is impossible in the nondividing sector. This is a terminal
residue-polynomial degree statement. It is NOT an assertion that A is
a power, or that every root multiplicity of A is divisible by this
integer. It also does not assert that every opposite branch has finite
Q. The period mechanism explicitly leaves Q-polar opposite branches.

## 3. Simple-root trichotomy in arbitrary constant-prefix polar charts

Use (2), and suppose Omega is a positive integer such that

    P(c(t)+t^ell Z,t^e) = t^(-Omega) L(t,Z),
    L in C[t,Z],     A(Z)=L(0,Z).

Let zeta be a simple root of A. It may be zero in a translated chart;
for the unshifted chart in section 4 we explicitly require zeta!=0.
Set

    K = Omega+ell+e.                                (7)

There is a unique series

    Z(s,t) in C[s][[t]],     Z(s,0)=zeta,
    L(t,Z(s,t))-s t^Omega=0.                         (8)

Indeed the coefficient of each new unknown is the same nonzero
constant A'(zeta). Induction divides only by this constant, never by a
polynomial in s. This proves the FULL symbolic-target recursion.

Assume that the constructed source branch escapes for generic s. Then
exactly the following alternatives occur for any putative polynomial
Keller mate Q:

    K>0: impossible by the polynomial-graph obstruction;
    K=0: impossible already by a nonzero Laurent residue;
    K<0: Q has a pole of order -K on this branch.     (9)

To prove this, all original polynomial expressions in x(s,t),y=t^e
belong to C[s]((t)), with a uniform finite lower bound. Differentiating
P=s along the branch and using the ORIGINAL Jacobian gives

    dQ/dt = kappa e t^(e-1) / P_x,
    P_x = t^(-Omega-ell) L_Z(t,Z(s,t)),
    dQ/dt = kappa e t^(K-1) / L_Z(t,Z(s,t)).         (10)

The denominator is a unit with constant term A'(zeta). If K>0,
comparison of Laurent coefficients gives

    Q(x(s,t),t^e)
      = q0(s) + kappa e/(K A'(zeta)) t^K
        + higher t powers,
    q0 in C[s].                                    (11)

This is polynomial, not merely rational, target dependence. For each
fixed s, the analytic implicit-function theorem supplies a convergent
branch at t=0, because the same derivative A'(zeta) is nonzero. For a
Zariski-open set of s the source escapes by hypothesis. Hence a dense
subset of the polynomial graph (s,q0(s)) belongs to the nonproper set.
Its closed graph is a component, contradicting section 1.2.

If K=0, the t^(-1) coefficient in (10) is the nonzero constant
kappa e/A'(zeta). A derivative of a Laurent series over a characteristic
zero field has zero t^(-1) coefficient. This is impossible.
If K<0, integrating just the leading Laurent term gives the nonzero
term kappa e/(K A'(zeta)) t^K in Q. This proves (9).

This theorem explicitly applies beyond an unshifted first corner,
provided the finite constant-prefix chart and its escaping property
are supplied. It makes no claim about a repeated-root step, where (8)
no longer has a constant invertible derivative.

## 4. Unshifted Newton faces and the degree-loss-one corollary

Take coprime positive integers h,e. For a polynomial
P=sum a_ij x^i y^j put

    Omega=max_(a_ij!=0)(h i-e j),
    A(Z)=sum_(h i-e j=Omega) a_ij Z^i.

If Omega>0 and A has a simple nonzero root zeta, then the unshifted
chart x=t^(-h)Z,y=t^e has an escaping branch (8). Section 3 gives

    Omega >= h-e  implies NO polynomial Keller mate;
    Omega < h-e   implies Q is polar on this branch. (12)

The equality in (12) is the residue case, not the graph case.

For the binomial face y^N x^p+a x^m, where a!=0 and 1<=m<p, and with
ALL other support strictly above its supporting line, put

    k=p-m, g0=gcd(N,k), h=N/g0, e=k/g0.

Then Omega=hm, A(Z)=Z^m(Z^k+a), and every nonzero root is simple.
Moreover

    K=h(m-1)+e > 0.

Therefore no polynomial Keller mate exists. This is uniform in every
p,m,N and needs no gcd(p,m)=1 assumption. If there are additional
terms ON the face, the conclusion applies exactly when its actual
face polynomial has a simple nonzero root. If an intermediate support
term lies below the proposed face, this is not the face and this
corollary cannot be invoked. The case m=0 is deliberately not included:
Omega=0 there and s enters the face equation itself.

### Degree loss one: complete source construction including p=2

In the actual triple model suppose

    P=y^(3p)x^p + A_(p-1)(y)x^(p-1)+...+A_0(y),
    a=A_(p-1)(0) != 0.

All lower-x terms lie strictly above the face between (p,3p) and
(p-1,0), regardless of their coefficients, including every zero
stratum. Section 4 with N=3p,m=p-1 proves a contradiction.

For an independent explicit description let z=1/x and write

    M(z,y,s)=z^p(P(1/z,y)-s)
      =y^(3p)+A_(p-1)(y)z+...+(A_0(y)-s)z^p.

The implicit derivative M_z(0,0,s)=a is independent of s. Its unique
root is

    z(y,s)=-y^(3p)/a+... in C[s][[y]],
    x(y,s)=-a y^(-3p)+... in C[s]((y)).

On this root,

    P_x=-z^(2-p) M_z,
    ord_y(P_x)=-3p(p-2),
    Q=q0(s)+O(y^(3p(p-2)+1)),   q0 in C[s].           (13)

For p=2 the derivative has order zero, so Q-q0 has positive order
one. No p-2 division or hidden p>2 premise occurs.

Using the original ordinary degrees directly, any polynomial
parametrization of this graph has form (h,q0(h)). If q0 is nonconstant its degree
ratio is 1:deg q0, even when h is nonprimitive. Nguyen gives p:q, so
deg q0=q/p, impossible when p does not divide q. If q0 is constant the
positive-degree conclusion is already violated. Alternatively section
1.2 gives the contradiction without the nondividing assumption.

Applying the same construction with P and Q exchanged gives

    deg_x P(x,0) <= p-2,
    deg_x Q(x,0) <= q-2,                             (14)

where the zero polynomial has degree -infinity. The Q-side direct
graph degree would require deg p0=p/q<1. The constant c!=0 in the
triple source is unrestricted: only the actual pure leading edges and
rectangles are used. Neither derivative-gcd squarefreeness nor any
cuspidal multiplicity assumption occurs.

## 5. Scope, overlap, and remaining first gap

The degree-loss-one statement and simple BINOMIAL FIRST-CORNER cases
in the nondividing x-degree sector can also be obtained from the old
weighted-Jacobian face-power argument. They are useful explicit
corollaries, not claimed as a new independent JC2 frontier closure.

The substantive uniform additions in this packet are:

* the actual first-bounded terminal chart divisor rule (5), including
  original x poles and v(P)=0;
* the arbitrary constant-prefix simple-root trichotomy (9), with
  complete C[s]-descent and the exact equality-residue case.

The banked all-polar effective-root theorem assumes original v(x)>=0
and v(P)<0; it cannot be transferred to the present opposite terminal
charts without a new argument. The present argument is instead the
explicit original polynomial chart and actual nonproper component.
It proves only the stated degree divisibility, not the banked active
power or active-index gcd on this different valuation.

OPEN: force a forbidden simple/affine terminal cluster, or otherwise
classify and exclude/reduce the surviving repeated opposite clusters
with finite Q, using the actual source coefficients. No result here
forces such a cluster. Q-polar opposite branches remain possible at
the stated hypotheses. No complete canonical cusp field is attached,
no proper intermediate polynomial plane is constructed, and no
Keller degree reduction or unrestricted inversion follows from this
packet alone.

## 6. Behavioral checks and an essential hostile control

The companion checker constructs symbolic-s Hensel branches, compares
an independent quadratic closed form, verifies original Px and the
literal derivative exponent, and tests a ramified binomial branch.
It also uses the EXACT RATIONAL Keller pair

    P=x^3 y^6-x^2 y^3,     Q=1/(x y^2),     J(P,Q)=1.

For x=t^(-3)Z,y=t, its polar face is Z^2(Z-1), Omega=3,
and its simple branch near Z=1 has Q=t/Z -> 0. Thus it really does
produce a graph at infinity on its rational domain. This is not a
counterexample: Q is not an original polynomial, and the map is not
defined on the entire affine source. It blocks replacing the global
polynomial hypothesis by a rational symplectic identity or field
attachment alone.

No bounded test proves any universally quantified statement above;
the proofs and the checked external theorem carry those quantifiers.
