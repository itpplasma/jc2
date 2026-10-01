# A minimum counterexample enters the literal RNS source

Controller candidate, 1 October 2026. Independent full review pending.
Base: 7fc49a03edc4e4929e04de5c09b5a60d519581a3.
Owner: W16_GLOBAL/algebra/global-obstruction-descent.
Recipient: RNS_SCOPE_ASSEMBLY, literal source entrance only.

## Exact claim and dependencies

If a plane Keller counterexample exists, choose one minimizing
deg P+deg Q among all polynomial Keller counterexamples. The affine inverse
and one-line degree decrease in result.md and weighted-descent.md exclude
those Euler-field types. In an SL2 source frame its remaining ordinary tops
therefore have the form

    H_top=(x^p y^q)^s0,
    P_top=c1*(x^p y^q)^a, Q_top=c2*(x^p y^q)^b,
    p,q>0, gcd(p,q)=1, p!=q, c1*c2!=0.

Its coefficients lie in the exact rectangles [0,ap]x[0,aq] and
[0,bp]x[0,bq]. After swapping and scaling outputs and a fresh permitted
target centering, it has the literal B0/RNS form

    P=x^(r*u)y^(r*v)+U,
    Q=beta*x^(s*u)y^(s*v)+V,
    gcd(r,s)=1, 1<r<s, u,v>0, beta!=0,

where U,V occupy the closed rectangles minus their northeast corners,
the chosen target center lies in a finite-etale open, and mu>1.
The marked conductor inequality and RNS application reviews remain open.

No monicity in x is assumed in the two-line source frame. The statement
uses a minimum counterexample, not a claimed terminating procedure for
every starting pair. Existence of any counterexample gives such a minimum
because total output degrees are positive integers.

## No positive-weight nonmonomial face survives

For any coprime positive weights (u0,v0), the known H monomial has weight
s0*(p*u0+q*v0)>u0+v0: both exponents s0*p,s0*q are positive and at
least one exceeds one. Thus the weighted cofactor row and no-poles lemma
of weighted-descent.md apply to the complete source for every such weight.

If u0,v0>=2, that lemma excludes a nonmonomial weighted top of H.
For weights (1,k), k>=2, suppose its primitive weighted top h is
nonmonomial. The row gives a polynomial T=Axy+Bx^(k+1) with

    X_T h=-C h.

If A!=0, diagonalize X_T using z=y-c*x^k, c=-B/A. Fixed weight and
eigenvalue then force h=x^i*z^j, with c!=0,j>0 for nonmonomial h.
If A=0,B!=0, the nilpotent x^k*partial_y has polynomial eigenvectors
only in C[x], so no nonmonomial h occurs. If T=0, C=0 gives
rho/lambda=A1*deg_w(h)/(k+1)<1 for the corresponding eigenfunction.
A nonmonomial h has weight at least k, so A1=1, deg_w(h)=k and
h is a multiple of y-c*x^k with c!=0.

In both remaining nonmonomial cases the weighted top of P, a power
of h, contains a nonzero pure-x term of degree deg_w P. But its already
known ordinary top has weight a*(p+kq)>a*(p+q)=deg P. Therefore
deg_w P>deg P, contradicting that pure-x term's ordinary degree.
The argument for (k,1) is symmetric: T=Axy+By^(k+1), a shear in x
diagonalizes it, and a nonmonomial top forces a pure-y term of degree
deg_w P>=a*(kp+q)>deg P. This proof does not use the one-line edge
selection or monicity. At weights (1,1) H_top is already one monomial.

Thus H has no nonmonomial face for any positive rational normal.

## The whole source has rectangular support

At weights (1,1), (s0*p,s0*q) is the unique top support point of H.
If a support point lies outside its closed rectangle, choose a positive
rational weight sufficiently favoring the offending coordinate. That
point then exceeds the anchor. Moving from (1,1) to this weight, the
first transition exposes a tie face for a positive rational normal.
Its top contains at least two monomials, contradicting the previous
section. Hence H has support in [0,s0*p]x[0,s0*q].

For every positive weight the unique top of H is consequently the same
monomial, with primitive factor x^p*y^q. The rational kernel lemma makes
the weighted top of P a monomial (x^p*y^q)^A_w. Its known ordinary
top forces A_w>=a. If A_w>a, its ordinary degree exceeds deg P,
impossible. Therefore A_w=a for all positive weights. Letting one
integer weight grow while the other stays one bounds every P support
exponent by ap,aq separately. The identical argument gives bp,bq for Q.

## Minimum degree supplies the coprime RNS exponents

If a divides b, the target shear Q_new=Q-c*P^(b/a), with the exact
leading coefficient c, strictly lowers deg Q. Its Jacobian stays kappa,
it has a polynomial inverse target change, and noninvertibility is
preserved. The new output cannot be constant because its Jacobian with
P is nonzero. This contradicts minimum total degree. Likewise b cannot
divide a. In particular a!=b.

Let g=gcd(a,b), r=a/g, s=b/g, swapping outputs to put r<s. Then
gcd(r,s)=1 and r,s>=2. Put u=g*p,v=g*q. A constant scaling makes
P's northeast coefficient one and leaves Q's coefficient beta!=0.
These invertible source/target changes preserve the field degree and
the existence or absence of a polynomial inverse. They give precisely
the literal coefficient rectangles, without an ansatz or finite bound.

## Generic target centering is available and preserves the carrier

Write R=C[P,Q], K=Frac R, L=Frac S, S=C[x,y]. The field extension
L/K is finite. The monic minimal equations of x,y over K have rational
coefficients in P,Q. Clear their finitely many denominators with a
nonzero f in R. Then x,y are integral over R_f and S_f=R_f[x,y] is
finite over R_f. The constant-J map is etale everywhere, hence this
restriction over D(f) is finite etale, with generic degree mu.

Choose a complex target point in this nonempty open and translate it
to zero. Subtracting constants changes only the southwest coefficient
of each rectangle and preserves degrees, northeast coefficients,
constant nonzero Jacobian, mu and noninvertibility. The translated zero
fiber has all mu points retained and etale. Build the cusp polynomial
Q^r-beta^r*P^s, all its factors and their marks afresh at this center;
no old-center factors or marks are identified with them.

The independently reviewed mu-one terminal inverse lemma in the graph
excludes mu=1 for a counterexample, so mu>1 as required by the B0
consumer. Localized finiteness is used only to choose the center and
does not imply finiteness over the whole literal R.

The actual source entrance is now reduced to the literal RNS carrier.
Nothing here proves its marked conductor allocation, imports a sign
from an unmarked budget, or closes RNS_SCOPE_ASSEMBLY or JC2.
