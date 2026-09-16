# Cubic case: exact connection and a complete constant-leading theorem

Status: AUTHOR-PROOF, independent review pending. The mate degree and all x-coefficient degrees are unrestricted. The theorem assumes the cubic leading coefficient is a NONZERO CONSTANT; nonconstant leading coefficient is not silently normalized away. This is not unrestricted JC2 or a solution of every degree_y=3 chart.

## 1. Exact depressed cubic system

For P=a*y^3+B(x)y^2+C(x)y+D(x), a in C*, set z=y+B/(3a), divide P by a, and adjust kappa accordingly. This is a polynomial source shear with determinant one and a constant target scaling. Write the normalized polynomial as

    P=z^3+s(x)z+b(x), t=b(x)-p,
    Q=u(x,p)+v(x,p)z+w(x,p)z^2.

Original polynomiality gives u,v,w in C[x,p]. In basis (1,z,z^2), note 01 gives

    M = [[s,-3t,0],[0,-2s,-3t],[3,0,-2s]],
    N = [[0,-b',0],[0,-s',-2b'],[0,0,-2s']],
    M (u',v',w')^T + N (u,v,w)^T = (-kappa,0,0)^T.

The third row gives u=(2/3)s w+c(p); equivalently Tr(Q)=3c(p). The exact remaining system is

    2s v'+s'v+3t w'+2b'w=0,
    -9t v'-3b'v+2s^2 w'+2s s'w=-3kappa.                 (C1)

The inverse-different vector is

    eta=(4s^2,-9t,6s)^T/(4s^3+27t^2).

The coupling between v and w is real; a scalar positivity argument copied from rank two is not valid.

## 2. Theorem: all constant-leading cubic Keller pairs

If the normalized cubic P=z^3+s(x)z+b(x) has a polynomial mate of constant nonzero Jacobian, then

    s(x)=s_0 in C, b(x)=alpha*x+beta, alpha!=0.           (C2)

Every mate is

    Q=(kappa/alpha)z+h(P), h in C[P].                   (C3)

Returning to an unnormalized leading coefficient gives

    P=a*z^3+c*z+alpha*x+beta,
    z=y+B(x)/(3a),
    Q=(kappa/alpha)z+h(P),                             (C4)

where a,alpha are nonzero constants. Note 09 gives all four polynomial inverse identities. The proof below does not bound deg Q, deg B, or an intermediate cancellation chain.

## 3. A stronger intermediate classification: monic cubic submersions

The Keller equation implies P has no affine critical point. For the normalized cubic,

    P_z=3z^2+s, P_x=s'z+b'.

For each fixed x, these have a common root iff

    H(x)=s(s')^2+3(b')^2=0.

This remains true when s'(x)=0. Therefore H has no complex zero and

    s(s')^2+3(b')^2=c_0 in C*.                          (C5)

If s is constant, (C5) makes b linear with nonzero slope, giving (C2). Suppose s is nonconstant. Leading degrees in (C5) force

    deg s=2k, deg b=3k, k>=1.

We now prove k=1, including the potentially common-root stratum.

## 4. Polynomial abc lemma, proved here

If coprime nonzero polynomials A+B=C are not all constant, then

    max(deg A,deg B,deg C)<=#distinct_roots(ABC)-1.       (ABC)

Proof: W=A'B-AB' is nonzero, since characteristic zero and coprimality would otherwise make A/B constant. At a root of multiplicity m of any of A,B,C, W vanishes to order at least m-1; use W=A'C-AC' for roots of C. The three root sets are disjoint. Thus deg W>=deg(ABC)-#roots(ABC), whereas deg W<=deg A+deg B-1. This bounds deg C; cyclic permutations give the other bounds. No external applicability assumption is imported.

## 5. The finite last remainder has degree at most TWO

Take the Laurent square root xi=s^(1/2) in C((x^-1)); it exists because deg s=2k. Choose epsilon with epsilon^2=-1/3 and sign such that b' and epsilon*s'*xi have the same leading term. Equation (C5) implies

    b'-epsilon*s'*xi=c_0/[3(b'+epsilon*s'*xi)]
                     =O(x^(-3k+1)).

The derivative of (2epsilon/3)s*xi is epsilon*s'*xi. Since -3k+1<=-2, formal integration gives a constant gamma such that

    b-gamma-(2epsilon/3)s*xi=O(x^(-3k+2)).

There is no logarithm in this step. Squaring shows that the actual polynomial

    R=4s^3+27(b-gamma)^2

satisfies deg R<=2. R is nonzero: R=0 would, upon differentiation, make (C5)'s constant zero.

Put B0=b-gamma. If s and B0 are coprime, then 4s^3,27B0^2,R are pairwise coprime. Applying (ABC) gives

    6k<=2k+3k+2-1=5k+1,

so k=1.

Do NOT omit common roots. If s(r)=B0(r)=0, (C5) gives B0'(r)!=0. Hence R has a zero of exactly order two at r. Its degree bound forces R=lambda*(x-r)^2. Write s=(x-r)^e*s1 and B0=(x-r)*B1, with e>=1, B1(r)!=0. Dividing the polynomial identity gives

    4(x-r)^(3e-2)*s1^3+27B1^2=lambda.

The two nonconstant terms are coprime. Their degree is 6k-2, while the number of their distinct roots is at most

    1+(2k-e)+(3k-1)=5k-e.

(ABC) yields 6k-2<=5k-e-1, or k+e<=1, impossible. Thus the common-root stratum cannot occur. This completes the all-degree argument k=1.

## 6. The entire nonconstant-s family and its legal reduction

Comparing coefficients in (C5) for deg s=2, deg b=3 gives exactly

    s=-3(h(x)^2+delta),
    b=2h(x)^3+3delta*h(x)+gamma,
    h(x)=lambda*x+mu, lambda!=0, delta!=0.               (C6)

Indeed substitution gives H=27lambda^2 delta^2. Conversely, the quadratic/linear coefficient comparison forces this form after choosing the sign of h to match the cubic leading term.

Set Z=z-h(x) and X=h(x)+Z/3. This is a polynomial source automorphism: its determinant is lambda!=0 and its inverse is h=X-Z/3, x=(h-mu)/lambda, z=Z+h. It turns P into

    P=3X Z^2-3delta Z+gamma.                            (C7)

Thus (C6) is a genuine escaping SUBMERSION family, but not a Keller family. No rational coordinate has been introduced.

Here is a direct unbounded no-mate proof, not a finite search. If J_(X,Z)(P,Q)=kappa1!=0, restriction to Z=0 gives

    Q(X,0)=kappa1*X/(3delta)+constant.

Give X,Z weights -2,1. The least-weight part of P-gamma is 3X Z^2 of weight zero; -3delta Z has positive weight. The least weight ell of Q is at most -2. For its nonzero weight-ell part Q_ell,

    J_(X,Z)(3X Z^2,Q_ell)=3ell*Z*Q_ell.

This nonzero term has weight ell+1<=-1 and is the UNIQUE lowest bracket weight. It cannot equal a constant. Contradiction. This proves that every nonconstant-s submersion in (C6) has no polynomial mate, with arbitrary mate support.

Consequently only (C2) survives. In coordinates (P,z), x=(P-z^3-s_0 z-beta)/alpha is polynomial. The Keller equation becomes alpha*(partial Q/partial z)_P=kappa, proving (C3). Scaling back gives (C4).

## 7. Computation and exact scope

The symbolic tests compare C1 with native polynomial Jacobians, verify the inverse-different vector, C5-C7, the exceptional quadratic remainder, and every inverse identity on nontrivial polynomial shifts and target shears. The first suite passed 1596 exact assertions across the package. Its bounded tests calibrate the written all-degree proof, not replace polynomial abc or the lowest-weight argument.

A separate degree-four-s discovery calculation predicted that the nonzero constant equation (C5) should fail; exact coefficient elimination indeed left only zero-constant solutions. That experiment motivated, but is not the justification for, the all-k proof above.

For a genuinely nonconstant A(x), the substitution z=y+B/(3A) is not a polynomial source automorphism. The safe generic relation is obtained instead with Z=A*y+B/3:

    Z^3+(A*C-B^2/3)Z+
       (2B^3/27-A*B*C/3+A^2*D-A^2*p)=0,
    P_y=(3Z^2+A*C-B^2/3)/A.

Its source is -kappa*A rather than -kappa in the cleared fibre equation, and its coefficient lattice is localized at A. Neither (C5) nor the monic polynomial-abc proof has been asserted to apply to that case. It is attacked separately, not declared solved here.
