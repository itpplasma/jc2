# Universal endpoint valuation window for nonconstant lambda=0 remainders

11 September 2026. AUTHOR PROOF; independent review pending. Original unrestricted JC2 remains OPEN.

This theorem removes the perfect-square hypothesis from `primitive-zero-lambda-perfect-square-valuation-window.md`. In every primitive 2:3 lambda=0 branch in the first intermediate band, the degree of the nonconstant fixed remainder alone forces the first signed-strip normal-defect order into a short interval. At the two cheapest genuine tuples this deletes every remainder above the first beta-step degree.

## 1. Setup

Let

    p=2d,
    q=3d,
    d>=2,
    g=beta*d,
    Delta=beta-alpha>0.

Keep the primitive lambda=0 square core

    A=H^2+N,
    N^2=H Q+R,
    [N,Q]-2[H,R]=(8/3)J !=0,                             (1)

and assume the nonconstant remainder has top degree

    deg_t R=beta*k,
    1<=k<d,                                               (2)

so

    R=c_k t^(beta*k)+lower beta-step terms,
    c_k in C*.                                            (3)

Use the actual signed-strip variables

    x=z^beta,
    w=z^Delta t.

As before, the original scalar Jacobian becomes

    x( {N,Q}_{x,w}-2{H,R}_{x,w} )=C                     (4)

for one nonzero constant C.

## 2. Hatted square division and the exact R order

Define

    Hhat=x^(d Delta) H,
    Nhat=x^(2d Delta) N,
    Qhat=x^(3d Delta) Q.                                 (5)

Original signed-strip descent and monic Euclidean division give

    Hhat,Nhat,Qhat in C[x,w],
    Hhat(0,w)=G(w),
    Nhat(0,w)=0,                                         (6)

where G is the primitive monic endpoint root of degree

    deg G=g=beta*d.

Multiplying the square identity by `x^(4d Delta)` gives

    Nhat^2=Hhat Qhat+Rhat,                               (7)

where

    Rhat=x^(4d Delta) R(z,w/z^Delta).                    (8)

Because the largest t-power of R is `t^(beta*k)`, the smallest x-power in Rhat is contributed uniquely by that top term:

    ord_x Rhat=a:=(4d-k)Delta,                           (9)

with leading coefficient

    c_k w^(beta*k).                                      (10)

Let

    rho=ord_x Nhat>=1.                                   (11)

## 3. The region 2rho>=a is impossible

Assume first

    2rho>=a.                                              (12)

Equation (7) gives

    ord_x Qhat>=a.                                       (13)

If the Nhat^2 and Rhat leading terms do not cancel, equality holds; if they do, the Qhat order only increases.

Hence the un-hatted valuations satisfy

    v_x(N)>=-2dDelta+rho,
    v_x(Q)>=-3dDelta+a=(d-k)Delta.                       (14)

Therefore

    v_x(x{N,Q})>=rho-(d+k)Delta.                         (15)

On the other hand

    H=x^(-dDelta)(G+...),
    R=x^(-kDelta)(c_k w^(beta*k)+...),                   (16)

so

    v_x(x{H,R})=-(d+k)Delta.                             (17)

For leading terms `x^r f(w)`, `x^s h(w)`,

    x{x^r f,x^s h}_{x,w}=x^(r+s)(r f h'-s f' h).        (18)

Thus the leading coefficient in (17) is a nonzero scalar multiple of

    w^(beta*k-1)(w G'-g G).                              (19)

Since rho>0, (15) is strictly larger than (17). Equation (4) therefore forces (19) to vanish. Hence

    wG'=gG.

Monicity gives `G=w^g`, a proper power, contradicting the primitive endpoint. Consequently

    **2rho<a.**                                          (20)

## 4. In the surviving region, Qhat has order 2rho

By (20), Nhat^2 is strictly earlier than Rhat in (7). Therefore

    ord_x Qhat=2rho,                                     (21)

and if

    Nhat=x^rho n(w)+...,
    Qhat=x^(2rho) q0(w)+...,

then

    **n^2=G q0.**                                        (22)

Put

    m=deg n,
    ell=deg q0.

Since `deg_t N=s<g`, one has `m<g`, and (22) gives

    2m=g+ell.                                             (23)

The un-hatted valuations are exactly

    v_x(N)=-2dDelta+rho,
    v_x(Q)=-3dDelta+2rho.                                (24)

Hence

    v_x(x{N,Q})=-5dDelta+3rho.                           (25)

The H,R valuation remains (17).

## 5. Universal lower bound rho>dDelta

Suppose

    rho<=dDelta.                                         (26)

Since k<d,

    3rho<=3dDelta<(4d-k)Delta=a.                         (27)

Equations (17),(25) show that the N,Q term is uniquely more singular than the H,R term. Its leading coefficient must therefore vanish.

Set

    A0=2dDelta-rho>0,
    B0=3dDelta-2rho>0.                                   (28)

Using (18), the leading equation is

    B0 n' q0-A0 n q0'=0.                                (29)

Thus `n^B0/q0^A0` is constant, and degree comparison gives

    B0 m=A0 ell.                                         (30)

Substitute `ell=2m-g` from (23):

    (3dDelta-2rho)m=(2dDelta-rho)(2m-g).

After cancellation,

    rho=dDelta*(2-m/g).                                  (31)

But m<g, so the right side is strictly larger than dDelta, contradicting (26). Hence

    **rho>dDelta.**                                      (32)

## 6. Universal upper bound

If

    rho>(a/3)=((4d-k)/3)Delta,                           (33)

then by (17),(25) the H,R term is uniquely more singular. Equation (4) again forces (19) to vanish and therefore `G=w^g`, contradicting primitivity.

Thus

    **rho<=((4d-k)/3)Delta.**                            (34)

Combining (32),(34):

    **dDelta < rho <= ((4d-k)/3)Delta.**                 (35)

This is the universal nonconstant-remainder endpoint window.

## 7. It strictly generalizes the perfect-square theorem

For a degree-2beta perfect square one has k=2, and (35) becomes exactly

    dDelta<rho<=((4d-2)/3)Delta,

recovering `primitive-zero-lambda-perfect-square-valuation-window.md` without any factorization of R.

No squarefreeness, singularity, Cantor class or factorization hypothesis was used anywhere in Sections 2-6.

## 8. Cheapest tuple consequences

### (alpha,beta,p,q)=(4,5,8,12)

Here d=4 and Delta=1. The possible nonconstant beta-step remainder degrees are k=1,2,3:

    k=1: 4<rho<=5       -> rho=5 only;
    k=2: 4<rho<=14/3    -> no integer;
    k=3: 4<rho<=13/3    -> no integer.                  (36)

Therefore:

**every primitive lambda=0 branch with deg R=10 or 15 is impossible at the cheapest genuine tuple, regardless of whether R is squarefree, singular, or a perfect square.**

Only the degree-five remainder can survive, and even there its endpoint order is forced to the single value

    **rho=5.**                                           (37)

Together with the complete scalar-R closure, the entire first-intermediate remainder problem at this tuple is reduced to the degree-five family.

### (alpha,beta,p,q)=(5,7,6,9)

Here d=3 and Delta=2:

    k=1: 6<rho<=22/3    -> rho=7 only;
    k=2: 6<rho<=20/3    -> no integer.                  (38)

Thus every degree-fourteen remainder is impossible directly, while every degree-seven survivor has the single endpoint order rho=7. This recovers and structurally explains the beta7 r14 and r7 allocation proved by the spectral route.

## 9. Frontier consequence

For the two cheapest genuine tuples, all lambda=0 first-intermediate remainders above the first beta-step degree are now deleted without spectral casework. The local frontier becomes the linear spectral family

    **deg R=beta**

at one exact signed-strip endpoint order.

At `(4,5,8,12)` this means beta5,s13 (and any other live s in the band) only needs the degree-five remainder. The beta5 r15 singular normalization theorem remains correct but is no longer a live allocation at this tuple.

For the other six tuples, (35) should be specialized before any new spectral coefficient campaign; if the integer interval is empty, the corresponding remainder degree is already impossible.

## 10. Non-claims

This theorem does not close the surviving k=1 linear spectral families, primitive lambda!=0, nonprimitive endpoints or arbitrary-p,q digit defects. It does not use or restore the retracted endpoint tangent-rank theorem.
