# Hyperelliptic reduction obstruction in the primitive lambda=0 square core

11 September 2026. AUTHOR PROOF using the standard reduced-divisor/Mumford
representation theorem for a smooth hyperelliptic curve; independent review
pending. This is a mechanism independent of coefficient elimination and
resultant parity. Original unrestricted JC2 remains OPEN.

## 1. Setup

Keep the primitive lambda=0 first-intermediate square system

    N^2=H Q+R,
    [N,Q]-2[H,R]=(8/3)J !=0,                             (1)

where

    deg H=g,
    deg N=s,
    q:=deg Q=2s-g>0,
    R in C[t^beta],
    r:=deg R>0.                                          (2)

Let

    u=lc_t(N),

so monicity of H gives

    lc_t(Q)=u^2.                                         (3)

Assume only:

1. R is squarefree as a polynomial in t;
2. q<=gamma, where gamma=floor((r-1)/2) is the genus of the smooth
   hyperelliptic curve y^2=R(t);
3. 2<=q<beta.                                             (4)

No coprimality hypothesis between H and Q is needed.

## 2. The reduced Mumford pair

Put

    U=Q/u^2,                                              (5)

so U is monic of degree q. Divide N by U:

    N=K U+V,        deg V<q.                             (6)

Equation N^2-HQ=R implies

    U | V^2-R.                                           (7)

Thus the pair (U,V) satisfies the Mumford criteria on the fixed smooth
hyperelliptic curve

    C_R: y^2=R(t).                                       (8)

For a smooth hyperelliptic curve, a monic U together with deg V<deg U and
U|(V^2-R) defines a semireduced affine divisor.  No extra condition
`gcd(U,(V^2-R)/U)=1` is required for the Mumford representation.  Since

    deg U=q<=gamma,                                      (9)

this semireduced divisor is already reduced.

The coefficients U,V belong to C(z), so the family determines a rational map
from the z-line to Pic^0(C_R), after subtracting the fixed divisor at infinity
(or the standard balanced divisor at the two points at infinity in the
even-degree model).  Pic^0(C_R) is proper, so the rational map extends to P^1.
An abelian variety contains no rational curves; hence the map

    P^1 -> Pic^0(C_R)

is constant.  A divisor class on a hyperelliptic curve has a unique reduced
Mumford representative. Therefore

    **U,V in C[t].**                                      (10)

No use of the bracket equation has yet been made.

The standard inputs are the Mumford representation and reduction theorem.  In
particular, standard hyperelliptic-arithmetic references state both directions:
a pair (U,V) with U monic, deg V<deg U and U|(V^2-R) defines a semireduced
divisor, and every divisor class has a unique reduced representative of degree
at most the genus.  See D. Cantor, *Computing in the Jacobian of a
hyperelliptic curve*, Math. Comp. 48 (1987), and standard expositions of
Mumford representation/Cantor reduction.  The previous draft imposed an
unnecessary gcd(H,Q)=1 condition; this revision removes it rather than using
that condition as a hidden semireducedness premise.  No external proof text or
code is copied here.

## 3. Source symmetry forces U=t^q

The square-root construction and monic Euclidean division are unique, so Q
inherits the actual source-root action

    Q(zeta z,zeta^alpha t)=Q(z,t),
    zeta^beta=1.                                         (11)

The leading coefficient u of N has character

    u(zeta z)=zeta^(-alpha s)u(z),

hence

    u^2(zeta z)=zeta^(-2alpha s)u^2(z)
                =zeta^(-alpha q)u^2(z),                  (12)

because q=2s-g and g=beta*d is divisible by beta.

Using Q=u^2U and (10)-(12),

    U(zeta^alpha t)=zeta^(alpha q)U(t).                  (13)

Every constant-coefficient monomial t^j occurring in U therefore satisfies

    j == q mod beta.                                     (14)

But U is monic of degree q and 0<=j<=q<beta. Hence only j=q is possible:

    **U=t^q,**
    **Q=u^2 t^q.**                                       (15)

## 4. Evaluation at t=0 contradicts the scalar bracket

Because q>=2,

    Q(z,0)=0,
    Q_t(z,0)=0,
    Q_z(z,0)=0.                                          (16)

Therefore

    [N,Q](z,0)=0.                                        (17)

Also R belongs to C[t^beta] with beta>=2, so R_t(0)=0.  Since R has
z-constant coefficients,

    [H,R]=H_z R_t,

hence

    [H,R](z,0)=0.                                        (18)

Evaluating (1) at t=0 gives

    0=(8/3)J,

contradicting J!=0.

Therefore:

**Smooth reduced spectral obstruction.** No primitive lambda=0 square-core
branch can satisfy simultaneously

    R squarefree,
    2<=deg Q<=genus(y^2=R),
    deg Q<beta.                                          (19)

There is no gcd(H,Q) exception.

## 5. Immediate genuine-frontier consequences

### beta=5,d=4,g=20,s=12,deg R=10

Here

    q=2s-g=4,
    genus(y^2=R)=4,
    2<=q=4<beta=5.

Thus **every squarefree degree-10 remainder branch is impossible**, including
branches with gcd(H,Q)!=1. The only remaining degree-10 branches have singular
R.

Write

    R=c10 t^10+c5 t^5+c0,
    c10!=0.

As a quadratic in T=t^5, R is singular as a t-polynomial exactly when

- c0=0, so t=0 is a multiple root; or
- c5^2-4c10 c0=0, so the nonzero T-root is repeated (the perfect-square
  quadratic case, including overlaps with c0=0).

### beta=7,d=3,g=21,s=13,deg R=14

Here

    q=5,
    genus(y^2=R)=6,
    2<=q=5<beta=7.

Again **every squarefree degree-14 remainder branch is impossible**, with no
coprimality exception. Only singular R remains.

## 6. Scope and next target

For the frontier degree-two polynomial in T=t^beta, the hyperelliptic theorem
reduces the whole degree-2beta branch to explicit singular remainders:

1. `c0=0`, giving a large square factor at t=0;
2. `c1^2=4c2c0`, giving `R=c2(t^beta-tau)^2` over C.

These are now the cheapest exact discriminators.  They should be attacked by
normalization/factorization or by substituting the singular relations into the
finite square Euclidean system.

The theorem is a paper argument, not a finite computation.
