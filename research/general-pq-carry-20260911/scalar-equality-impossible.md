# The scalar equality 3rho=5delta is impossible in the square core

11 September 2026. AUTHOR PROOF; independent review pending. Original unrestricted JC2 remains OPEN.

This eliminates the last scalar-order escape in the endpoint trichotomy. Combined with the constant-tail absorption theorem, every surviving primitive square-core endpoint must encounter a genuine pre-scalar balance.

## 1. Setup

Keep a lambda=0 square-core endpoint in the signed-strip normalization with

    delta=d*(beta-alpha),
    scalar order=5delta.

Assume

    **3rho=5delta.**                                     (1)

The square equation has `2rho=10delta/3<5delta`. Any nonconstant remainder coefficient before scalar would create a pre-scalar H,R term and hence belong to the balance analysis; therefore at the scalar-leading stage one has

    Nhat=x^rho(n+...),
    Qhat=x^(2rho)(q+...),                                (2)

with

    **n^2=Gq.**                                          (3)

At scalar order a nonconstant remainder coefficient may occur:

    Rhat=...+x^(5delta) r(w)+...,                         (4)

where the omitted earlier term may include the exceptional constant tail `c*x^(4delta)`. That constant-tail term contributes zero to every bracket coefficient because its w-derivative vanishes and its resonance factor `4delta-a` is zero.

## 2. The scalar bracket is an exact derivative

At order `5delta`, the leading N,Q coefficient is

    (rho-2delta)nq' +(3delta-2rho)n'q.

Using (1), both numerical factors equal `-delta/3`, so this is

    -(delta/3)(nq)'.                                    (5)

The H,R contribution from (4), including the factor `-2[H,R]`, is

    2delta G r' -2(4delta-5delta)G'r
      =2delta(Gr)'.                                      (6)

No higher N,Q or H,R coefficient can enter this x-order. The prescribed scalar Jacobian is a nonzero complex constant, so for some `C in C*`,

    delta [ 2(Gr)' -(1/3)(nq)' ]=C.                      (7)

Integrating in w,

    **2Gr-(1/3)nq=L(w),**                                (8)

where L is affine and has nonzero slope `C/delta`.

Equivalently,

    **nq=6Gr-3L.**                                       (9)

## 3. UFD contradiction

Square (9) and use (3):

    n^2 q^2=G q^3
      =9(2Gr-L)^2.                                       (10)

Thus

    **G q^3=9(2Gr-L)^2.**                                (11)

Reduce (11) modulo the nonconstant polynomial G. The left side vanishes and the right side becomes

    9L^2.

Hence

    **G | L^2.**                                         (12)

But the residual square-core endpoint has `deg G=g=beta*d>2`, while L is a nonzero affine polynomial by (7)-(8). Therefore (12) is impossible.

Consequently:

    **there is no square-core endpoint with 3rho=5delta.** (13)

No primitivity of G is needed for the final divisibility contradiction; only the square-core equations and `deg G>2` are used.

## 4. Consequences for delayed orders

`primitive-zero-lambda-universal-endpoint-order-trichotomy.md` proved that every primitive delayed branch `a>=5delta` requires

    3rho=5delta.

Equation (13) therefore removes ALL primitive delayed branches, including the cases with `3|delta` which remained arithmetically possible there.

Thus the earlier condition `3 not divide delta` is no longer needed for delayed closure.

## 5. Consequences for the constant-tail resonance

`constant-tail-absorption.md` reduced constant-tail branches to:

1. an ordinary balance at their first nonconstant next jet when `rho<5delta/3`;
2. the equality `3rho=5delta`;
3. impossibility when `rho>5delta/3`.

The equality is now excluded by (13). Hence the constant-tail mechanism contributes no independent surviving endpoint type at all.

## 6. Simplified primitive endpoint theorem

Combining the endpoint trichotomy, constant-tail absorption and (13):

> **Every surviving primitive lambda=0 square-core endpoint has a genuine pre-scalar nonconstant balance**
>
>     a=3rho<5delta.

The balanced leading equation may be saturated, so this is not yet a contradiction. But there are no delayed, scalar-equality or independent constant-tail escape branches left.

For beta5,s14, the old `a=16` frontier is completely gone and `a=18,rho=6` cannot survive as a scalar equality; it can only arise as a pre-scalar balance if its nonconstant remainder really starts there, where the separate balance/resonance analysis applies.

## 7. Nonprimitive scope

The proof applies to any branch which has already been normalized to the square-core target formula `B=(A^(3/2))_+`, including two-ended nonprimitive cases with `c_*=1`. It does not apply directly to `c_*>1` branches carrying extra positive Magnus columns, because those columns can contribute at scalar order.
