# Universal endpoint valuation window for degree-2beta perfect-square remainders

11 September 2026. AUTHOR PROOF; independent review pending. Original unrestricted JC2 remains OPEN.

This note generalizes the beta=5 split-specific calculation in `primitive-zero-lambda-perfect-square-e0-valuation-window.md`. The split degree is in fact unnecessary. In every primitive 2:3 lambda=0 branch with d>=3, a degree-2beta perfect-square Euclidean remainder forces the first signed-strip normal-defect order into one short interval. This closes the perfect-square overlap at both of the two computationally cheapest genuine tuples.

## 1. General 2:3 square-core setup

Let

    p=2d,
    q=3d,
    d>=3,
    g=beta*d,
    Delta=beta-alpha>0.

Keep the primitive lambda=0 square core

    A=H^2+N,
    N^2=H Q+R,
    [N,Q]-2[H,R]=(8/3)J !=0,                             (1)

with

    deg_t H=g,
    deg_t N=s<g,
    deg_t Q=2s-g.

Assume the spectral remainder is a nonzero degree-2beta perfect square

    R=S^2,
    S=gamma*(t^beta-tau),                                (2)

where `gamma in C*` and `tau in C` (the zero-root square is tau=0).

Use the signed-strip coordinates

    x=z^beta,
    w=z^Delta t.

The change of variables has Jacobian

    partial(x,w)/partial(z,t)=beta*z^(beta+Delta-1),

while the normalized scalar Jacobian is `c*beta*z^(Delta-1)`. Hence for source-root invariant functions the square-core bracket is

    x( {N,Q}_{x,w}-2{H,R}_{x,w} )=C                     (3)

with `C in C*`.

## 2. Polynomial hatted square division

Original signed-strip descent gives

    Ahat=x^(2d Delta) A in C[x,w].

Define

    Hhat=x^(d Delta)H,
    Nhat=x^(2d Delta)N,
    Qhat=x^(3d Delta)Q.                                  (4)

Then Hhat,Nhat,Qhat are polynomials in C[x,w], Hhat is monic of w-degree g, and at the primitive proper-power endpoint

    Hhat(0,w)=G(w),
    Nhat(0,w)=0,                                         (5)

where G is primitive, monic, and has degree g.

Furthermore

    Nhat^2=Hhat Qhat+Shat^2,                             (6)

where

    Shat=x^(2d Delta)S
         =gamma*x^((2d-1)Delta)(w^beta-tau*x^Delta).     (7)

Set

    r=ord_x Nhat >=1,
    s0=(2d-1)Delta.                                      (8)

The leading x-symbol of Shat is `gamma*w^beta`.

## 3. Primitivity forces r<s0

Suppose `r>=s0`. Equation (6) forces

    ord_x Qhat>=2s0,                                     (9)

because otherwise Hhat Qhat would be the unique term below order 2s0.

Thus the un-hatted invariant functions have valuations

    v_x(N)>=-2dDelta+s0=-Delta,
    v_x(Q)>=-3dDelta+2s0=(d-2)Delta.                     (10)

For leading terms `x^a f(w)`, `x^b h(w)`,

    x{x^a f,x^b h}_{x,w}
       =x^(a+b)(a f h'-b f' h).                          (11)

Hence `x{N,Q}` has valuation at least `(d-3)Delta`, which is nonnegative because d>=3.

On the other hand

    H=x^(-dDelta)(G+...),
    R=x^(-2Delta)(gamma^2*w^(2beta)+...),                (12)

so `x{H,R}` has valuation `-(d+2)Delta`. Its leading coefficient is

    2*gamma^2*Delta*w^(2beta-1)*(wG'-gG).                (13)

It is therefore the uniquely most singular term in (3). Vanishing of (13) gives `wG'=gG`, hence, by monicity,

    G=w^g,

which is a proper power. This contradicts the primitive endpoint. Therefore

    **r<s0=(2d-1)Delta.**                                (14)

## 4. Leading square relation for r<s0

When r<s0, the square term Shat^2 begins after Nhat^2. Equation (6) therefore gives

    ord_x Qhat=2r.                                       (15)

Write

    Nhat=x^r n(w)+...,
    Qhat=x^(2r) q0(w)+... .

The leading equation is

    n^2=G q0.                                             (16)

Let

    m=deg n,
    k=deg q0.

Because deg n<g and G has degree g,

    2m=g+k,
    m<g.                                                  (17)

## 5. Universal lower bound r>dDelta

The un-hatted valuations are now

    v_x(N)=-2dDelta+r,
    v_x(Q)=-3dDelta+2r,
    v_x(H)=-dDelta,
    v_x(R)=-2Delta.                                      (18)

Assume `r<=dDelta`. Then

    v_x(x{N,Q})=-5dDelta+3r <= -2dDelta,
    v_x(x{H,R})=-(d+2)Delta.                             (19)

Since d>2, the N,Q term is strictly more singular. Its leading coefficient must vanish.

Put

    a=2dDelta-r>0,
    b=3dDelta-2r>0.

Using (11), the leading equation is

    b*n'*q0-a*n*q0'=0.                                   (20)

Thus the rational function `n^b/q0^a` is constant, and degree comparison gives

    b*m=a*k.                                              (21)

Substitute k=2m-g from (17):

    (3dDelta-2r)m=(2dDelta-r)(2m-g).

After cancellation,

    r*g=dDelta(2g-m),

so

    r=dDelta*(2-m/g).                                    (22)

But m<g, hence the right side is strictly larger than dDelta, contradicting the assumption. Therefore

    **r>dDelta.**                                        (23)

No factorization of the perfect-square spectral curve and no split-degree assumption is used.

## 6. Universal upper bound

By (14), the valuations (18) apply to every survivor. If

    r>((4d-2)/3)Delta,                                   (24)

then

    -5dDelta+3r > -(d+2)Delta.

Thus the H,R term is uniquely most singular in (3). Its leading coefficient (13) must vanish, again forcing the nonprimitive root G=w^g. Hence

    **r<=((4d-2)/3)Delta.**                              (25)

Combining (23),(25) yields the universal perfect-square window

    **dDelta < r <= ((4d-2)/3)Delta.**                   (26)

## 7. The two cheapest genuine tuples are closed

For the computationally cheapest genuine tuple

    (alpha,beta,p,q)=(4,5,8,12),

one has d=4 and Delta=1. Equation (26) becomes

    4<r<=14/3,

which contains no integer. Therefore **every degree-ten perfect-square remainder branch is impossible**, independently of split degree e.

For the next genuine tuple

    (alpha,beta,p,q)=(5,7,6,9),

one has d=3 and Delta=2. Equation (26) becomes

    6<r<=20/3,

again with no integer. Therefore **every degree-fourteen perfect-square remainder branch is impossible** at that tuple as well.

In particular, the beta=5,s=12,r=10 perfect-square split e=0,1,2 casework is completely retired for the (4,5,8,12) tuple, and the corresponding beta=7 perfect-square branch is retired for (5,7,6,9).

## 8. Other recorded tuples

For reference, if a degree-2beta perfect-square remainder occurs at the other six recorded residual tuples, (26) leaves only the following finite order sets:

    (alpha,beta,p,q)=(1,2,24,36):  d=12, Delta=1,  r=13,14,15;
    (1,3,18,27):                    d=9,  Delta=2,  r=19,20,21,22;
    (1,5,12,18):                    d=6,  Delta=4,  r=25,26,27,28,29;
    (1,8,8,12):                     d=4,  Delta=7,  r=29,30,31,32;
    (1,11,6,9):                     d=3,  Delta=10, r=31,32,33;
    (2,7,8,12):                     d=4,  Delta=5,  r=21,22,23.

This table is only the integer specialization of the proved window, not a claim that every listed square branch actually survives all other equations.

## 9. Frontier effect and non-claims

The perfect-square mechanism is now structural rather than Cantor casework. For the two cheapest genuine tuples, no coefficient elimination remains in this branch. For the remaining tuples, any continuation starts from the finitely listed endpoint order and should combine the fixed leading relation `n^2=Gq0`, the marked factor of G, and the opposite endpoint.

Not claimed:

- no exclusion of the remaining finite order sets in Section 8;
- no statement about nonsquare singular spectral remainders;
- no use of the retracted endpoint tangent-rank theorem;
- no unrestricted JC2 conclusion.
