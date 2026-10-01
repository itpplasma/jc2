# Odd-exponent quadratic obstruction on the original source chart

1 October 2026. AUTHOR theorem and exact countercontrol, review pending.
This concerns degree two in the original chart coordinate u. It does not
replace u by a descended parameter u^h or select such a degree on every
hypothetical source. Higher normal degrees and even exponents remain open.

## Original source and claim

Let q,e>=1, n=q+e, beta in w*C[w], and let P,Q belong to C[x,y]. Set

    x=u^-q,  y=u^n*(c-beta(1/u)),
    A=P(x,y), B=Q(x,y) in C[u,c].

Suppose A=alpha(c)u^2+a(c)u+b(c), alpha nonzero, and
J_(u,c)(A,B)=kappa*u^m with kappa nonzero and m>=1 odd. Suppose the
critical line u=0 is noncollapsed: c -> (A(0,c),B(0,c)) is nonconstant.
Then these hypotheses are inconsistent. There is no bound on deg_u B,
q, e or beta. In the Keller application m=e-1 by the exact chart Jacobian.

Use the cover coordinate w=1/u. On the retained cover line w=0,

    c=w^n*y+beta(w),  x=w^q.

Thus A and B lie in C[w^q,y] inside C[w,y] on the original source cover;
in particular they have nonnegative retained valuation. Also ord_w(c)>=1
with coefficients in C(y). We never identify the cover field with the
source field: only u^q=1/x is guaranteed in the latter.

The inputs are the reviewed odd trace reduction, nonresonant quadratic
finiteness producer, and `weighted-root-obstruction.md`. This proof adds
the complete resonant odd-exponent source exclusion.

## One root, at the retained limit

The trace lemma says alpha is constant or C*(c-c0)^d. If alpha(0)!=0,
then alpha(c)u^2 has retained order -2. The other two terms have order
at least -1 and 0. This contradicts source regularity of A. Thus alpha
is nonconstant and c0=0. Divide A and kappa by C, so alpha=c^d.

Noncollapse implies b is nonconstant. If b were constant and a nonzero,
the Jacobian at u=0 gives a*(B(0,c))'=0 and the line collapses. If a=0,
the coefficient of u in J is 2alpha*(B(0,c))'. For m>1 this forces
B(0,c) constant. For m=1 it would require a polynomial derivative equal
to kappa/(2alpha), impossible for nonconstant alpha.

Put D=a^2-4c^d b. If deg D>d, the reviewed producer makes C[u,c] finite
over literal C[A,B]. Then u satisfies a monic equation with coefficients
regular at w=0, impossible since ord_w(u)=-1. Equivalently u^q=1/x would
be integral over the original normal source ring. Hence only deg D<=d
remains.

## The regime 2 ord(a)>=d

Let s=ord_0(a), allowing s=infinity. In this regime D is divisible by
c^d, so D=D0*c^d for a constant D0. Therefore

    A+D0/4=c^d*(u+a/(2c^d))^2.

For d=2k, this is V^2 with V=c^k u+a/(2c^k) polynomial. For d=2k+1,
it is c*V^2 with V=c^k u+a/(2c^(k+1)) polynomial. Both partial derivatives
of A are divisible by V. Thus V divides kappa*u^m in C[u,c]. Its linear
u coefficient c^k forces k=0 and V a scalar multiple of u. The even
case has k>=1 and is impossible. The odd case reduces to d=1,a=0,b
constant, already excluded by noncollapse.

## The regime 2s<d

The weighted-root theorem leaves only s=0,d=1 or 2, or s=1 with even
d>=4. Higher s is impossible. The additional arithmetic condition on
the last case is unnecessary below.

For s=0,d=1, write a=a0+cH. Resonance gives D=a0^2+D1 c, and
b=a0 H/2+c H^2/4-D1/4. Put v=u+H/2. Up to an additive constant,

    A=c v^2+a0 v.

If H=0, b is constant. If H is nonzero of degree h>=0, give c weight 1
and v weight -1. The right side kappa*(v-H/2)^m has highest weight mh,
and that part is a nonzero multiple of c^(mh). The exact derivation J(A,-)
lowers weight by one. A preimage of that part would have weight mh+1>0.
For its greatest v exponent N, the coefficient of the next v power is
2j-N, with j=mh+1+N; this is strictly positive. It cannot produce a
polynomial independent of v. Thus H nonzero is impossible.

For s=0,d=2, write a=a0+a1 c+c^2 H. Resonance gives
D=a0^2+2a0 a1 c+D2 c^2, and b=(a1^2-D2)/4+(a0+a1 c)H/2+c^2 H^2/4.
Again put v=u+H/2. Up to a constant,

    A=c^2 v^2+(a0+a1 c)v.

With the same weights, its derivation is

    delta=(2cv+a1)*(c partial_c-v partial_v)+a0 partial_c.

The first term preserves weight and acts on a weight-W polynomial as
W*(2cv+a1); the second lowers weight by one. If H has degree h>=1,
the top required weight is mh>0. Higher weights in B are impossible
since their first term is nonzero. At weight mh the equation would
require (2cv+a1) to divide a nonzero c^(mh), which it does not. If H is
a nonzero constant, the required top weight is zero. B can have no
positive weight; its weight-zero first term vanishes and the second
lowers weight. It therefore cannot produce the nonzero constant part.
Thus H=0 and b is constant, contradicting noncollapse.

Finally take s=1,d>=4. Subtract b(0) from A. The invariant-subtraction
argument in the weighted-root proof replaces B by B-f(A), f polynomial,
such that each monomial c^j u^i has

    j-(d-1)i >= -m*(d-1),  or i<=m+j/(d-1).

The replacement preserves both the Jacobian and source regularity.
At c=0 the Jacobian equation is

    -(a1*u+b'(0))*partial_u B(u,0)=kappa*u^m.

Since a1!=0, polynomial divisibility forces b'(0)=0 and
B(u,0)=-kappa*u^m/(m*a1)+constant. For a monomial with j>0, its retained
valuation is at least j-i >= -m+j*(1-1/(d-1))>-m. Terms with j=0,i<m
also have larger valuation. Thus the displayed nonzero u^m coefficient
is the unique term of valuation -m. B-f(A) has a retained pole, contrary
to its original-source regularity. This completes the contradiction.

## Why source regularity is indispensable

Put z=cu+1/2 and w0=c^2 u+c/2 (w0 here is a polynomial, not the cover
coordinate w). The exact pair

    A=w0^2+z=c^4 u^2+(c+c^3)u+c^2/4+1/2,
    B=-(8/3)w0^3-(4z-1)w0-u

satisfies J(A,B)=u, D=c^2 and noncollapsed line image
(c^2/4+1/2,-c^3/3-c/2). Yet on u=-t/2,c=1/t it has A=0,B=t/2, so it is
nonfinite. A positive-dimensional fiber would have to lie in u=0 by
the nonzero Jacobian elsewhere, but that line has nonconstant image;
thus the map is also quasifinite. This refutes finiteness based only on
the quadratic, power-Jacobian and noncollapse hypotheses. The retained
source pole in B explains exactly why it does not contradict this theorem.

## Quantifier gain and residual

Before: odd-exponent quadratic charts had a resonant arbitrary-leading
coefficient gap. After: that gap is excluded on every original admitted
source chart under noncollapse. The argument retains arbitrary q,e,beta
and the cover/source distinction. It supplies no original-degree-two
selector, no even-exponent theorem, and no higher-normal-degree reduction.
For a descended parameter v=u^h, retained ord(v)=-h changes the valuation
inequality; this proof cannot be transplanted by renaming v to u.
