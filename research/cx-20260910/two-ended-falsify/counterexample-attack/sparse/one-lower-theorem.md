# Complete exclusion of the one-lower-monomial target family

AUTHOR PROOF; the independent audit is recorded in ../review/diagonal-review.md.
This is a family exclusion, not a degree-pair exclusion or a JC2 proof.

**Theorem.** For every c in C and integers 0<=r<=32, 0<=s<=40 other than
(0,0),(1,0),(32,40), the polynomial

    P=x+x^32 y^40+c x^r y^s

has no polynomial partner Q of ANY degree with [P,Q] a nonzero constant.
The baseline c=0 is included. The coefficient c is not restricted to the
four values used in the finite search.

Proof. If c=0, apply the diagonal theorem with h=x^4 y^5 and F(h)=h^8.
Assume c!=0. If s=0, the excluded exponents imply r>=2. At y=0 choose
x!=0 with x^(r-1)=-1/(cr). Then both derivatives of P vanish.

Suppose s>0. Write A=32, B=40 and e=rB-sA. When e!=0, put

    u=s/e,       v=-B/(ce),
    d=(A-1)s-B(r-1)=31s-40(r-1).

Here d cannot vanish. Since gcd(31,40)=1, d=0 would give s=40k,
r=1+31k. In the stated rectangle only k=0 or k=1 is possible; these
are precisely the excluded exponents (1,0) and (32,40).

The exponent matrix of the monomial map

    (x,y) -> (x^(A-1)y^B, x^(r-1)y^s)

has determinant d!=0. It is surjective on (C*)^2: choose complex
logarithms of u,v and solve the invertible two-by-two linear system,
then exponentiate. Thus a point with these values exists. At that point

    P_x=1+Au+crv=0,
    P_y=(x/y)(Bu+csv)=0.

Every polynomial partner has zero Jacobian there.

Finally if e=0, then (r,s)=(4k,5k). The bounds and exclusions give
1<=k<=7. Therefore P=x+F(x^4 y^5), F(h)=h^8+c h^k, a nonconstant
polynomial for every c. The all-degree [diagonal theorem](../diagonal.md)
excludes a polynomial Keller mate. This exhausts the cases.

The finite 5,401-case search was discovery and replay evidence. This proof
removes both of its artificial bounds: the four-value coefficient alphabet
and the degree rectangle for Q. It retains the structural restriction of
only one additional monomial in P. Adding two or more lower monomials is
not covered by this theorem.
