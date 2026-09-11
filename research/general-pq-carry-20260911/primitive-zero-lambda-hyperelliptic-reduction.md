# Hyperelliptic reduction obstruction in the primitive lambda=0 square core

11 September 2026. AUTHOR PROOF using the standard reduced-divisor/Mumford
representation theorem for a smooth hyperelliptic curve; independent review
pending. This is a new mechanism, independent of the coefficient-elimination
and resultant-parity lanes. Original unrestricted JC2 remains OPEN.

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

so the monic H gives

    lc_t(Q)=u^2.                                         (3)

Assume in this note:

1. R is squarefree as a polynomial in t;
2. gcd(H,Q)=1 in C(z)[t];
3. q<=gamma, where gamma=floor((r-1)/2) is the genus of the smooth
   hyperelliptic curve y^2=R(t);
4. 2<=q<beta.                                             (4)

We prove that these four conditions are incompatible with (1).

## 2. The reduced Mumford pair

Put

    U=Q/u^2,                                              (5)

so U is monic of degree q. Divide N by U:

    N=K U+V,        deg V<q.                             (6)

Equation N^2-HQ=R implies

    U | V^2-R.                                           (7)

Write

    W=(V^2-R)/U.                                         (8)

Expanding (6) in N^2-R=H u^2 U gives

    u^2 H=K^2 U+2 K V+W.                                 (9)

Hence modulo U,

    u^2 H == W,

so

    gcd(U,W)=gcd(U,H)=1                                  (10)

by hypothesis gcd(H,Q)=1.

Thus (U,V) is a semireduced Mumford pair on the fixed smooth hyperelliptic
curve

    C_R: y^2=R(t).                                       (11)

Its degree q is at most the genus gamma.  The standard hyperelliptic reduction
theorem says that such a semireduced divisor of degree <=gamma is a reduced
representative of its divisor class; equivalently the low-degree semireduced
representative in a fixed class is unique (with the usual harmless balancing
choice at infinity in the even-degree model).

The coefficients U,V belong to C(z), so the family determines a rational map
from the z-line to Pic^0(C_R), after subtracting a fixed divisor at infinity.
The Jacobian Pic^0(C_R) is proper, hence this rational map extends across the
missing points of P^1.  An abelian variety contains no rational curves, so the
map P^1 -> Pic^0(C_R) is constant.  Uniqueness of the reduced semireduced
representative then gives

    **U,V in C[t].**                                      (12)

No use of the bracket equation has yet been made.

A standard reference for the facts used here is the reduced
Mumford-representation/Cantor reduction theorem: every hyperelliptic divisor
class has a unique reduced representative (u,v), with u monic,
`deg v<deg u<=genus`, and `u | v^2-f`.  See, e.g., D. Cantor,
*Computing in the Jacobian of a hyperelliptic curve*, Math. Comp. 48 (1987),
and standard modern treatments of Mumford representation.  No external proof
text or code is copied here.

## 3. Source symmetry forces U=t^q

The square-root construction and monic Euclidean division are unique, so Q
inherits the actual source-root action

    Q(zeta z,zeta^alpha t)=Q(z,t),
    zeta^beta=1.                                         (13)

The leading coefficient u of N has character

    u(zeta z)=zeta^(-alpha s) u(z),

hence

    u^2(zeta z)=zeta^(-2alpha s)u^2(z)
                =zeta^(-alpha q)u^2(z),                  (14)

because q=2s-g and g=beta*d is divisible by beta.

Using Q=u^2U and (12)-(14),

    U(zeta^alpha t)=zeta^(alpha q)U(t).                  (15)

Every constant-coefficient monomial t^j occurring in U must therefore satisfy

    j == q mod beta.                                     (16)

But U is monic of degree q and 0<=j<=q<beta.  Thus only j=q is possible:

    **U=t^q,**
    **Q=u^2 t^q.**                                       (17)

## 4. Evaluation at t=0 contradicts the scalar bracket

Because q>=2,

    Q(z,0)=0,
    Q_t(z,0)=0,
    Q_z(z,0)=0.                                          (18)

Therefore

    [N,Q](z,0)=0.                                        (19)

Also R belongs to C[t^beta] with beta>=2, so

    R_t(0)=0.

Since R has z-constant coefficients,

    [H,R]=H_z R_t,

and hence

    [H,R](z,0)=0.                                        (20)

Evaluating (1) at t=0 gives

    0=(8/3)J,

contradicting J!=0.

Therefore:

**Smooth-reduced spectral obstruction.**  No primitive lambda=0 square-core
branch can satisfy simultaneously

    R squarefree,
    gcd(H,Q)=1,
    2<=deg Q<=genus(y^2=R),
    deg Q<beta.                                          (21)

## 5. Immediate genuine-frontier consequences

### beta=5,d=4,g=20,s=12,deg R=10

Here

    q=2s-g=4,
    genus(y^2=R)=4,
    2<=q=4<beta=5.

Thus the entire squarefree/coprime stratum is impossible.  The only remaining
parts of this degree-10 branch are explicit degeneracy strata:

- R is singular as a polynomial in t; or
- gcd(H,Q)!=1.

Since R=c10 t^10+c5 t^5+c0 is a quadratic in T=t^5, singularity means either
`c0=0` (the zero root has multiplicity at least five in t) or the quadratic in
T has repeated root.

### beta=7,d=3,g=21,s=13,deg R=14

Here

    q=5,
    genus(y^2=R)=6,
    2<=q=5<beta=7.

Again the complete squarefree/coprime stratum is impossible, leaving only the
singular-R or gcd(H,Q)!=1 degeneracies.

## 6. Scope and next target

The theorem deliberately does not discard its complement.  The two remaining
degeneracies are now the cheapest exact discriminators:

1. singular R: for the frontier degree-two polynomial in T=t^beta, split
   `R=t^beta(c_1 t^beta+c_0)` from the perfect-square case
   `R=c(t^beta-tau)^2`;
2. gcd(H,Q)!=1: use the fixed common factor together with
   `N^2=HQ+R` and the scalar bracket to seek strict degree/composition descent.

The smooth hyperelliptic argument is a paper theorem, not a finite computation.
