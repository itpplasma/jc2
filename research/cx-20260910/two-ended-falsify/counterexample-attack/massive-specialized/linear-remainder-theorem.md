# A degree-independent linear-remainder exclusion

AUTHOR PROOF; controller review pending. This file does not promote its own
status. It supplies a whole-family predicate for the exact high-zero survivor
cells, not a proof of unrestricted JC2.

Let beta>=3 and d>=1. Over C(z), let D be any monic polynomial of t-degree
beta and let R=r1(z)t+r0(z). Put n=2d beta, m=3d beta and A=D^(2d)+R.
Retain every constant Magnus parameter allowed by beta divisibility:

    S=sum(h=0..5d-1) c_h A^((3d-h)/(2d)), c_0=1.

The parameters c_h are in C, not arbitrary functions of z. Let
T_l=[t^-l]S. Then

    T_1=...=T_(n-2)=0  implies  T_(n-1)=0.

In particular this whole family cannot satisfy the nonzero scalar-tail
condition. No endpoint assumption, coefficient alphabet, root support,
polynomial-descent hypothesis, or mate-support box is needed for this lemma.

## Proof

Write r=3d-h. Formal expansion gives

    A^(r/(2d)) = sum(k>=0) binom(r/(2d),k) D^(r-2dk) R^k.

For r>=0 its k=0 term is polynomial. If r>=2d, its k=1 term is polynomial
as well. The first possible k=2 negative term among all summands is the
fixed r=3d term, `(3/8)D^-d R^2`, of t-degree `2-d beta` when r1!=0.
Every other k>=2 negative term has strictly smaller t-degree: decreasing r
lowers the D exponent, and increasing k lowers total degree by at least
`2d beta-1`. This statement concerns negative-D powers; the preceding
nonnegative-D terms are polynomial and contribute no tail.

Suppose r1!=0. For j=1,...,d-1, proceed in order. Once the parameters from
earlier j have vanished, the first still possible negative coefficient is

    T_(j beta-1) = ((2d-j)/(2d)) c_(d+j) r1.

Thus c_(d+j)=0. The next coefficient is

    T_(j beta) = c_(3d+j),

so c_(3d+j)=0. The second equality uses the entire disappearance of the
previous summand, not just cancellation of its leading coefficient.
Because beta>=3, all these rows precede d beta-2. The intervening terms
from parameters not yet eliminated have lower t-degree and cannot interfere.
The remaining row is therefore

    T_(d beta-2)=(3/8)r1^2,

a contradiction. Its index is positive and at most n-2. For d=1 the
induction is empty and this last row applies directly. Hence r1=0.

Now R=r0(z) is independent of t, so the displayed binomial sum is an ordinary
Laurent series in D with coefficients in C(z). Write its negative part as
`sum(j>=1) F_j(r0) D^-j`. Since D is monic of degree beta, the leading
coefficient of D^-j is t^(-j beta). Induction on j using the original t-tail
rows gives

    F_1(r0)=...=F_(2d-1)(r0)=0,

because `(2d-1)beta<=n-2`. In particular

    F_d(r0)=(3/8)r0^2+(1/2)c_(2d)r0+c_(4d)=0.

There are exactly three contributions: `(r,k)=(3d,2),(d,1),(-d,0)`.
Its leading coefficient 3/8 is nonzero and all its other coefficients are
constants, so r0(z) is algebraic over C and hence constant. (This additional
consequence explains how the same parameters couple different z values.)
Regardless, after the first 2d-1 negative D coefficients vanish, the remaining
negative series begins at D^(-2d), hence at t^-n. Therefore T_(n-1)=0.
This proves the implication.

## Campaign consequence

For the campaign d=3 and beta=9 or11. When the first six perturbation
coefficients are zero, every original tuple has

    D=t^beta + a z^(alpha beta) + b z^(-alpha L)t^L,
    R=(c[10]z^-alpha+c[11]z^L)t
       +sum(k=1..4)c[k+5]z^(beta k).

The lemma excludes ALL such tuples and ALL complex Magnus constants. It
covers 16*9^6=8,503,056 original tuples in the declared domain, with no
coefficient enumeration. It also applies far beyond that finite domain.
These are precisely the structured cells seen surviving the first z=1
specialization; a complete survivor census is still required before claiming
that every surviving cell belongs to this family.

The theorem does not apply to the repository's quartic/sextic Laurent control:
there d=1,beta=2, and the crucial row `d beta-2` is zero, not a negative tail.
Thus the explicit beta>=3 hypothesis is essential to this argument and the
known control is preserved.
