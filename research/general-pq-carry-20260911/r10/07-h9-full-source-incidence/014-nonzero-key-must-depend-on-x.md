# The surviving key polynomial must depend on x

2026-09-16. Evidence: AUTHOR PROOF, independent review pending.
Decision: FOLLOW THROUGH on the global Euler/key-polynomial route.
Theorem 13.1 already proves K!=0. This note excludes K in C[y]. Thus every
hypothetical terminal positive contact forces a nonzero key polynomial with
positive x-degree. Universal positive-contact exclusion is still OPEN.

## 1. Global Euler notation

Retain an actual polynomial Keller pair

    J(P,Q)=kappa in C^*,       1<m<n,

and put

    A=(m*P*Q_x-n*Q*P_x)/kappa,
    B=(m*P*Q_y-n*Q*P_y)/kappa,
    V=B*partial_x-A*partial_y.                           (1)

Direct calculation gives

    B_x-A_y=m+n,
    V(P)=mP,
    V(Q)=nQ.                                             (2)

At a terminal positive radial contact, Theorem 12.1 says

    A=c*(y+K),        c=H/D>0,                           (3)

where K is an ORIGINAL polynomial and Theorem 13.1 says K!=0.
Moreover its exact pullback has maximum radial degree strictly below -H.

## 2. Suppose K depends only on y

Assume for contradiction K in C[y]. Then A=a(y) is a nonzero polynomial.
Equation (2) integrates in x to

    B=((m+n)+a'(y))*x+f(y)                               (4)

for a polynomial f(y).

Let y0 be any root of a, and set

    alpha=a'(y0),
    L(x)=(m+n+alpha)*x+f(y0).                            (5)

The line y=y0 is invariant under V, and restriction of the two eigenvalue
equations gives

    L(x)*p'(x)=m*p(x),
    L(x)*q'(x)=n*q(x),                                  (6)

where p=P(x,y0), q=Q(x,y0).

### Multiple roots are impossible

If y0 is a multiple root, alpha=0 and L has slope m+n. A nonzero polynomial
solution of L p'=m p would require exponent m/(m+n) to be a nonnegative
integer; similarly q would require n/(m+n). Neither is possible because
0<m,n<m+n. If L were constant or zero the same equations force p=q=0.
Hence p=q=0 identically. Then y-y0 divides both P and Q, so it divides their
Jacobian, contradicting kappa!=0. Thus every root of a is simple.

### At a simple root exactly one restricted component vanishes

If both p and q were nonzero, (6) with nonzero slope lambda=m+n+alpha
would give

    p=C*L^r, q=C'*L^s,
    r=m/lambda, s=n/lambda in Z_{>0}.                   (7)

The equality m*s=n*r and gcd(m,n)=1 imply r=m*t,s=n*t for an integer t>=1.
Since m,n>1, both x-derivatives vanish at the root of L. The Jacobian then
vanishes at that point, contradiction. The zero-slope case forces both
polynomials zero and is already impossible.

They cannot both vanish identically either. Therefore exactly one of p,q
is zero.

If p=0 and q!=0, then on y=y0

    kappa=-P_y*q'.                                      (8)

Both factors are polynomials in x whose product is a nonzero constant, so
q' is a nonzero constant and q is affine of degree one. Comparing the x
coefficient in L q'=n q gives

    m+n+alpha=n,
    alpha=-m.                                           (9)

Likewise, if q=0 and p!=0, then P' and Q_y are nonzero constants and

    alpha=-n.                                           (10)

Thus EVERY root y_i of a is simple and satisfies

    a'(y_i) in {-m,-n}.                                 (11)

## 3. A polynomial cannot have two or more such roots

If deg a=r>=2, all roots are simple and the partial-fraction expansion gives

    1/a(y)=sum_i 1/(a'(y_i)*(y-y_i)).                   (12)

Because the left side is O(y^-r), the coefficient of y^-1 is zero:

    sum_i 1/a'(y_i)=0.                                  (13)

But by (11) every summand is either -1/m or -1/n. Their sum is a strictly
negative rational number, contradiction. Therefore

    deg a<=1.                                           (14)

## 4. The terminal radial order excludes degree at most one

Since K in C[y], write K=sum k_j y^j. Under y=t^-H, its radial exponents are
-H*j. The strict bound

    maxdeg_t K(X,Y)<-H                                  (15)

forces k_0=k_1=0. Since K!=0, K has degree at least two. By (3), so does a.
This contradicts (14).

**Theorem 14.1.** On every hypothetical terminal positive contact,

    K=D/(H*kappa)*(m*P*Q_x-n*Q*P_x)-y

is a nonzero polynomial of POSITIVE x-degree. QED.

## 5. Scope and controls

The argument uses the full global identities (1)--(3), not just the contact
face. It handles multiple roots, the zero-slope restriction in (5), and both
possible vanishing restrictions. No generic root is selected and no root
difference is inverted. The partial-fraction identity is applied only after
simplicity is proved.

The strict radial bound is used only at the end, where for a polynomial in y
it is literal and has no polynomial-center ambiguity. The R9-02 non-Keller
control is not covered by the premise J(P,Q)=constant.

## NEXT ACTION

Let d=deg_x K>=1 and k_d(y) its leading x coefficient. Literal source descent
plus (15) forces a large zero of k_d at y=0. Combine that with the highest-x
part of V(P)=mP,V(Q)=nQ and the H6 strict successor/root data. The goal is an
integer descent in d or an impossible root-multiplicity inequality, not a
support-only exclusion.
