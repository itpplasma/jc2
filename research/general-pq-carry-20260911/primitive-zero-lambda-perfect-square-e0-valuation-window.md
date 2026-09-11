# Endpoint valuation window for the beta=5 perfect-square e=0 split

11 September 2026. AUTHOR PROOF; independent review pending. Original unrestricted JC2 remains OPEN.

This note continues `primitive-zero-lambda-perfect-square-split.md` and attacks its cheapest split degree `e=0` by a mechanism different from coefficient elimination. It uses the actual signed-strip endpoint filtration and the scalar Jacobian to force the first normal-defect order into a narrow interval. For the cheapest `alpha=4,beta=5` sector the interval contains no integer, so both e=0 perfect-square families are excluded.

## 1. Setup and signed-strip variables

Keep

    beta=5, d=4, g=20, s=12,
    Delta=beta-alpha=5-alpha,

and the primitive lambda=0 square core

    N^2=H Q+R,
    [N,Q]-2[H,R]=(8/3)J !=0.

Assume the perfect-square e=0 split. After a harmless nonzero constant normalization and a choice of sign,

    R=S^2,
    N=T Q-S,
    H=T^2 Q-2 T S,                                      (1)

where `deg_t T=8`, `deg_t Q=4`, and either

    S=t^5

or

    S=t^5-tau,    tau in C*.

Use the actual signed-strip coordinates

    x=z^5,
    w=z^Delta t.

Every source-root invariant rational function belongs to `C(x,w)`. The change of variables has Jacobian

    partial(x,w)/partial(z,t)=5 z^(4+Delta).

The normalized scalar bracket has the standard form

    J=c*5*z^(Delta-1),    c in C*,

so for invariant functions, after dividing the common Jacobian factor, the square-core equation is exactly

    x( {N,Q}_{x,w}-2{H,R}_{x,w} )=C,                    (2)

for one nonzero constant `C in C*`.

## 2. Polynomial hatted square division

The original signed-strip descent gives

    Ahat=x^(2d Delta) A in C[x,w].

Let

    Hhat=x^(d Delta) H,
    Nhat=x^(2d Delta) N.

Then `Hhat` is the monic approximate square root of `Ahat`, hence is polynomial, and

    Ahat=Hhat^2+Nhat,
    Hhat(0,w)=G(w),
    Nhat(0,w)=0,                                         (3)

where `G` is the primitive monic endpoint root of degree 20.

Put

    Qhat=x^(3d Delta) Q.

Multiplying `N^2=HQ+S^2` by `x^(4d Delta)` gives

    Nhat^2=Hhat Qhat+Shat^2,                             (4)

where

    Shat=x^(2d Delta)S
         =x^((2d-1)Delta)(w^5-tau*x^Delta)               (5)

with `tau=0` for the zero-root square. Since `Hhat` is monic in `w`, monic Euclidean division of the polynomial `Nhat^2` by `Hhat` shows that `Qhat` is polynomial as well; the displayed degree-ten remainder is exactly `Shat^2`.

Set

    r=ord_x Nhat >=1,
    s0=(2d-1)Delta=7Delta.                               (6)

The leading coefficient of `Shat` at x-order `s0` is `w^5` in both square families.

## 3. The e=0 split fixes the leading factors when r<s0

Define in the invariant field

    Theta=x^(-d Delta) T.

Scaling (1) gives

    Nhat=Theta Qhat-Shat,
    Hhat=Theta^2 Qhat-2Theta Shat.                        (7)

Assume first `r<s0`. Write

    a=ord_x Theta,
    b=ord_x Qhat.

Since `Shat` starts later than `Nhat`, the first equation in (7) gives

    a+b=r.

In the second equation the first term has order `2a+b=a+r`, while the second has order `a+s0>a+r`. Since `Hhat` has x-order zero by (3),

    a=-r,
    b=2r.                                                 (8)

Let the leading x-symbols be

    Theta=x^-r theta(w)+...,
    Qhat=x^(2r) q(w)+... .

Then

    Nhat=x^r n(w)+...,
    G=theta^2 q,
    n=theta q.                                            (9)

The w-degree bounds are `deg theta<=8`, `deg q<=4`. Since `G` is monic of degree 20, (9) forces

    deg theta=8,
    deg q=4.                                              (10)

In particular both are nonconstant.

## 4. Lower bound r>4Delta from the scalar bracket

Return to the un-hatted invariant functions. Equations (3),(8) give x-valuations

    v_x(N)=-8Delta+r,
    v_x(Q)=-12Delta+2r,
    v_x(H)=-4Delta,
    v_x(R)=-2Delta.                                      (11)

For leading terms `x^a f(w)` and `x^b g(w)`,

    x {x^a f,x^b g}_{x,w}
      =x^(a+b)(a f g'-b f' g).                           (12)

Suppose `r<=4Delta`. Then `r<s0`, so (9) applies. The first term in (2) has valuation

    -20Delta+3r <= -8Delta,

whereas the second has valuation `-6Delta`. Hence the leading coefficient of `x{N,Q}` must vanish by itself.

Put

    A0=-8Delta+r,
    B0=-12Delta+2r.

Using `n=theta q`, its leading coefficient is

    q[(4Delta-r) theta q'
       +2(6Delta-r) theta' q].                            (13)

It cannot vanish. If `r<4Delta`, vanishing would imply

    d/dw [ theta^(2(6Delta-r)) q^(4Delta-r) ]=0,

so a product of positive powers of the two nonconstant polynomials theta,q would be constant. If `r=4Delta`, (13) reduces to a nonzero multiple of `theta' q^2`, again impossible.

Therefore every e=0 perfect-square branch satisfies

    **r>4Delta.**                                        (14)

## 5. Upper bound r<=14Delta/3 from the primitive endpoint

The leading x-symbols of `H` and `R` are

    x^(-4Delta) G(w),
    x^(-2Delta) w^10,                                    (15)

for both square families. Hence by (12) the leading coefficient of `x{H,R}` is

    2Delta*w^9 (w G'-20G).                               (16)

The valuation of `x{H,R}` is `-6Delta`. On the other hand, from (11) the possible leading valuation of `x{N,Q}` is at least

    -20Delta+3r.

If

    r>14Delta/3,                                         (17)

then `-20Delta+3r>-6Delta`, so the `H,R` term is uniquely most singular in (2). Its coefficient (16) must vanish. Thus

    wG'=20G.

Since G is monic of degree 20,

    G=w^20,

which is a proper power and contradicts the primitive endpoint hypothesis.

Therefore

    **r<=14Delta/3.**                                    (18)

Notice that Section 5 does not require `r<s0`; the bound follows directly from the original valuations of H,R and the fact that the N,Q term cannot have a lower valuation than its displayed leading-order estimate. If a cancellation raises the N,Q valuation, the conclusion is only stronger.

## 6. Exact valuation window and cheapest-sector closure

Combining (14),(18):

    **4Delta < r <= 14Delta/3.**                          (19)

Since r is an integer x-adic order, the only possible values by Delta are

    Delta=1: none,
    Delta=2: r=9,
    Delta=3: r=13 or 14,
    Delta=4: r=17 or 18.                                 (20)

Hence:

**Corollary.** In the `alpha=4,beta=5` sector (`Delta=1`), both beta=5,s=12,r=10 perfect-square e=0 families

    R=c*t^10,
    R=c*(t^5-tau)^2

are empty.

This closes the current e=0 perfect-square discriminator for the cheapest `(alpha,beta)=(4,5)` residual sector without a coefficient Groebner elimination.

## 7. Frontier effect and non-claims

The theorem is useful beyond Delta=1 because it reduces the remaining e=0 endpoint departure to one or two exact x-orders for each Delta>1. The next e=0 attack should use the fixed endpoint factorization at the surviving order, the marked factor `(w-kappa)^(4Delta)|G`, and the opposite endpoint rather than restart a full coefficient search.

Not claimed:

- no exclusion yet of the residual Delta=2,3,4 orders in (20);
- no statement for split e=1 or e=2;
- no claim that primitive means squarefree;
- no use of the retracted endpoint tangent-rank statement;
- no unrestricted JC2 conclusion.
