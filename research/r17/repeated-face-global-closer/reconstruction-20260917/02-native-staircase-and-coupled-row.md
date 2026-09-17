# Native staircase, and the first genuinely coupled reconstruction class

17 September 2026. AUTHOR-PROOF; independent review pending. The stronger
staircase was reported in another chat, but its complete artifact was not
available. The following is a self-contained reconstruction, not an independent
promotion of that chat and not a novelty claim for the Newton/Euler principle.
Checker: `verify_reconstruction.py --section staircase` and `--section coupled`.
Terminal verdict: OPEN.

## 1. All-index native divisibility theorem

Let u>=1, r,s>1 with gcd(r,s)=1. Suppose P,Q are actual polynomials with

    P=sum_(i=0)^(ru) x^(ru-i) p_i(y),
    Q=sum_(j=0)^(su) x^(su-j) q_j(y),
    p_0=a(y)^r, q_0=beta*a(y)^s, beta!=0,

where a is nonzero and J(P,Q) is a constant. The theorem permits the constant
to be zero; the terminal application of course requires it nonzero. Then

    a^(r-i) divides p_i,  1<=i<r,
    a^(s-j) divides q_j,  1<=j<s.                         (1)

There is no y-degree bound, simple-root hypothesis, or discarded zero row.
The exchanged theorem follows by interchanging x,y, including the sign of J.

### Proof at one arbitrary root

Fix alpha with m=ord_alpha(a)>0 and put z=y-alpha. Give a zero coefficient
infinite valuation. Define

    theta=max({(rm-ord_z p_i)/i : i>=1, p_i!=0}
              union {(sm-ord_z q_j)/j : j>=1, q_j!=0}),

using -infinity for an empty union. Suppose theta>m. It is a rational number;
the weight (-theta,1) on x,z can be multiplied by a positive denominator
without changing any initial form.

Let f,g be the minimum-weight forms of P,Q. Their weights are respectively

    r(m-u*theta), s(m-u*theta),

which are negative and nonzero. They contain x^(ru) z^(rm) and
x^(su) z^(sm) with nonzero scalar coefficients. At least one is nonmonomial,
since the maximum defining theta is attained at a lower x-row.

A term of f in row i has z-exponent rm-i*theta>=0; theta>m therefore forces
i<r. Thus every x-exponent of f is strictly greater than r(u-1). Likewise
every x-exponent of g is strictly greater than s(u-1). In particular f and g
are both divisible by x.

The smallest possible Jacobian weight is

    gamma=(r+s)(m-u*theta)+theta-1.                       (2)

If J(P,Q)=kappa!=0, gamma>0 is impossible, since every term in J would have
positive weight. If gamma=0, its weight-zero part would be J(f,g)=kappa; but
J(f,g) is divisible by x, also impossible. Therefore gamma<0 and J(f,g)=0.
If the constant Jacobian is zero, its initial coefficient gives J(f,g)=0
directly, for every sign of gamma.

Weighted Euler and J(f,g)=0 imply that f^s/g^r has both original partial
derivatives zero. Hence it is a nonzero complex constant. Unique factorization
and gcd(r,s)=1 give

    f=c H^r, g=d H^s

for an actual polynomial H and nonzero constants c,d. The x-degrees give
 deg_x H=u; the strict x-order bound gives ord_x H>u-1. Consequently
H=x^u b(z). Since H^r is weighted homogeneous, H is too (compare the largest
and smallest weights of H). Thus b(z) is a monomial. Both f and g would be
monomials, contradicting the attained mixed face. This contradiction proves
theta<=m. Reading its defining inequalities gives

    ord_alpha p_i >= (r-i)m,
    ord_alpha q_j >= (s-j)m.

Applying this to every root of a proves (1). If a is constant, (1) is vacuous.
QED.

## 2. Exact guards and the information the theorem does not use

For arbitrary a,b and

    K=x^u*a+x^(u-1)*b, P=K^r, Q=K^s,

one has J=0 and p_i=binom(r,i)*a^(r-i)*b^i, with the analogous Q expression.
At a root where b is a unit, all staircase orders are attained exactly. Thus
(1) is a necessary structural theorem, not a contradiction using kappa!=0.

Coprimality is essential: P=x^2 y^2+x, Q=P^2 has J=0, u=1,r=2,s=4,a=y,
and p_1=1. The claimed a-divisibility would be false without gcd(r,s)=1.

No common root is declared a coordinate. The proof uses the simultaneous
initial forms and all polynomial terms of both components, rather than an
independent linear system with the approximate root held fixed.

## 3. First coupled obstruction: divisibility of rows is not a polynomial root

Put t=1/x, p(t,y)=a^r+p_1t+p_2t^2+... and h=p^(1/r), normalized by h_0=a.
Then

    h_1=p_1/(r*a^(r-1)),
    h_2=(p_2-binom(r,2)*a^(r-2)*h_1^2)/(r*a^(r-1)).       (3)

The staircase makes h_1 polynomial. Write

    p_1=a^(r-1)*b_1, p_2=a^(r-2)*c_2,

where for r=2 the second representation just means c_2=p_2. Equation (3) is

    h_2=[c_2-(r-1)*b_1^2/(2r)]/(r*a).                    (4)

The exact next class is therefore

    [c_2-(r-1)*b_1^2/(2r)] in C[y]/(a).                  (5)

The quotient must retain the full multiplicity of a, not just its radical.
Its vanishing is equivalent to polynomiality of h_2; it is not a consequence
of the two separate staircase divisibilities. For u>=2 this is already a
coefficient of the proposed degree-u polynomial approximation in x. For u=1,
it lies beyond that finite polynomial part and is not the same obligation.

## 4. A native polynomial control passes through row su and still has h_2 a pole

The first full two-polynomial prefix test gives

    P=x^4*y^6+2*x^3*y^4+(5/2)*x^2*y^2+(3/4)*x,
    Q=x^6*y^9+3*x^5*y^7+(21/4)*x^4*y^5
       +(35/8)*x^3*y^3+(63/32)*x^2*y.

Independent native differentiation and monomial convolution agree exactly:

    J(P,Q)=(189/128)*x^2.                               (6)

Here (u,v;r,s)=(2,3;2,3), a=y^3, and both supports are inside the literal RNS
rectangles with their northeast coefficients one. The x-Jacobian row indexed
j is the coefficient of x^(u(r+s)-1-j)=x^(9-j). All rows j=0,...,6=su vanish;
the first failure is j=7 and the true constant endpoint is j=9. Accordingly,
the homogeneous corrected channels through su obey their equations, by the
triangular all-row identity. Nevertheless

    h_1=y, h_2=3/(4y),
    c_2-(r-1)*b_1^2/(2r)=(3/2)*y^2 notin (y^3).          (7)

This control is NOT Keller and is not a full repeated-face survivor. In
particular P(0,y)=Q(0,y)=0 also violates the source-line consequence of full
Keller input; its first signed forms need not commute. It refutes only the
prefix implication that polynomial native rectangles, the staircase, and
corrected equations through su force (5) to vanish. A full-system proof may
use later homogeneous equations, both edges, and kappa; none is refuted by
this example.

The simpler full J=0 composition P=(xa)^r+(xa)^(r-2), Q=(xa)^s has a formal
h_2=1/(ra) as well. It shows why zero-Jacobian completion is not terminal
nonzero-endpoint evidence, but with u=1 it is weaker for the finite-root task.

## 5. Current production boundary

The next theorem is not another separate valuation bound. It must control the
coupled class (5), or show exactly how its persistence forces a violation of
one of the original component supports at later rows. Formal root tails may
be infinite for polynomial inputs. Neither staircase (1) nor a pole in (4)
alone licenses a contradiction. The oblique native congruences, the opposite
edge, and all nonzero-endpoint equations remain available and unconsumed at
this next step.

The completed output here is (1) with an all-index proof, the precise native
class (5), and a sharp prefix boundary (6)-(7). It is intermediate; unrestricted
RNS exclusion and the four-inverse producer remain OPEN.
