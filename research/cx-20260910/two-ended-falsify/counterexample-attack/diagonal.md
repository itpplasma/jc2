# No polynomial Keller mate for x+F(x^a y^b)

AUTHOR PROOF, independent review pending. This is an all-degree exclusion
of the displayed first-component family, not unrestricted JC2. No historical
novelty is claimed.

**Theorem.** Let a>=1 and b>=2 be integers, let F in C[h] be nonconstant,
and put

    h=x^a y^b,             P=x+F(h).

There is no Q in C[x,y] with [P,Q]=c for any nonzero constant c. The value
F(0) is unrestricted. In particular this excludes all proposed remaining
components P=x+F(x^4 y^5), including F(h)=h^8+c0 h^k, at every possible
degree of Q.

## Proof by a Laurent coefficient

Suppose such a Q exists. Since P(x,zeta y)=P(x,y) for zeta^b=1, its
character-one projection

    Q1(x,y)=(1/b) sum_(zeta^b=1) zeta^(-1) Q(x,zeta y)

still satisfies [P,Q1]=c. Indeed the bracket of P with Q(x,zeta y) is
zeta c. Every monomial of Q1 has y exponent bj+1 with j>=0. Consequently
there is a finite Laurent polynomial

    R(x,h) in C[x,x^(-1),h],       Q1=y R(x,x^a y^b).

For example x^i y^(bj+1) contributes x^(i-aj) h^j to R. The substitution
C[x,x^(-1),h] -> C[x,x^(-1),y] is injective, so identities in the source
may be read as identities in the independent variables x,h.

Compute the bracket by the ordinary chain rule. All mixed F' R_h terms
cancel, giving the exact identity

    xR+b xh R_h-b xh F'(h) R_x+a h F'(h) R=cx.              (1)

Write R=sum_k x^k R_k(h), with finitely many terms and R_k in C[h], and
let k0 be its smallest exponent. The polynomial R is nonzero because its
bracket is c. If k0<=0, the coefficient of x^k0 in the left side of (1) is

    (a-bk0) h F'(h) R_k0(h).

The first two terms of (1) start at x^(k0+1). The displayed coefficient is
nonzero: a-bk0>0, F' is nonzero, and R_k0 is nonzero. The right side cx has
zero coefficient at every exponent <=0. This contradiction shows k0>=1,
so R belongs to x C[x,h].

But setting h=0 in (1) gives x R(x,0)=cx, hence R(x,0)=c. This contradicts
R in x C[x,h]. The hypothetical Q therefore does not exist.

## Scope and the first boundary of the argument

The proof uses the exact equation with a constant right side and the complete
polynomial Q; there is no upper degree cutoff, no dropped coefficient, and
no independent-variable replacement of a necessary descent constraint.
The character projection is a linear operation on a hypothetical mate,
not a source or target automorphism.

The hypotheses a>0 and b>=2 are used. If a=0, P=x+F(y^b) has the polynomial
mate y. If b=1, character-one projection no longer removes y^0 terms, so
R=Q/y can have negative powers of h; the final evaluation at h=0 is then
unavailable. This proof makes no assertion for that case.

The excluded family can have no critical points: for a,b>=2, P_y vanishing
away from the axes forces F'(h)=0, where P_x=1; on the axes P_x=1 as well.
Thus the obstruction goes beyond the existence of a critical-point witness.
It still applies only to the exact diagonal family, not arbitrary additions
to the sparse first component or arbitrary Keller pairs.

## Exact replay

The local SymPy interpreter checked (1) against direct x,y differentiation
on 27 choices: a in {1,2,4}, b in {2,3,5}, and F in
{h,h^2+3h,h^8+2h^3}. The test mate was
Q1=2y+3xy^(b+1)-x^2 y^(2b+1), whose Laurent representation has both
negative and nonnegative x exponents for the relevant choices. Every
expanded difference was zero. These checks verify the chain-rule formula;
the all-degree exclusion is supplied by the coefficient proof above.
