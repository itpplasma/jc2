# Finite factor-degree lattice for primitive higher-band balances

11 September 2026. AUTHOR PROOF; independent review pending. Original unrestricted JC2 remains OPEN.

This combines `balance-degree-quantization.md` with `saturated-balance-ufd-parametrization.md`. Once a primitive balance is reached, not only the degrees of n,q,r but also the degrees of the UFD factors D,T,S lie in an explicit finite triangular lattice depending only on the higher-band tail width `h=3s-2g`.

## 1. Input

At a primitive balance, the degree ladder is

    deg r=h-3k,
    deg n=s-k,
    deg q=2s-g-2k,                                      (1)

where

    0<=k<=floor(h/3).                                    (2)

The saturated UFD parametrization is

    G=D T^3,
    r=D S^3,
    q=gamma D T S^2,
    n=(gamma^2/6)D T^2 S,                               (3)

with `gcd(T,S)=1` and `gamma^3=36`.

Put

    ell=deg S.                                            (4)

## 2. Solve the factor degrees

From `deg r=h-3k` and `r=D S^3`,

    **deg D=h-3k-3ell.**                                (5)

From `deg G=g` and `G=D T^3`,

    3 deg T=g-deg D
      =g-h+3k+3ell.

Since `h=3s-2g`, this becomes

    **deg T=g-s+k+ell.**                                (6)

Equations (5)-(6) automatically reproduce the n,q degrees in (1).

## 3. Primitivity removes deg D=0

If

    deg D=0,

then D is a nonzero scalar and

    G=D T^3

is a proper cube because `deg G>0`. This contradicts the primitive endpoint hypothesis.

Therefore every primitive balance satisfies

    **deg D>0.**                                         (7)

In particular a ladder case with `deg r=0` is impossible: then (5) forces `deg D=deg S=0` and G is a cube.

## 4. Triangular lattice

Set

    m=k+ell.                                              (8)

Then (5)-(7) give

    **deg D=h-3m>0,**                                    (9)
    **deg T=g-s+m.**                                     (10)

The integer constraints are

    0<=k<=m,
    0<=m<=M:=floor((h-1)/3).                             (11)

Conversely `ell=m-k>=0`.

Thus the primitive leading factor-degree types are indexed by the finite triangular set

    **{(k,m): 0<=k<=m<=M}.**                             (12)

Its cardinality is

    **(M+1)(M+2)/2.**                                    (13)

This bound is independent of the number of fixed beta-step coefficients in the full remainder.

## 5. Small h consequences

### h=0

There is no m satisfying (11). Hence no primitive balance exists. This is consistent with the separate scalar-R closure.

### h=1 or h=2

One has `M=0`. There is exactly one type:

    k=ell=m=0,
    deg D=h,
    deg T=g-s,
    S constant.                                          (14)

### h=3

Again `M=0`. The only primitive type is

    k=ell=0,
    deg D=3,
    deg T=g-s.                                           (15)

The apparent degree-ladder case `k=1,deg r=0` is eliminated by primitivity.

Thus every higher band with `h<=3` has at most ONE primitive leading factor-degree type.

## 6. Live frontier consequences

### beta5,s14

`g=20,s=14,h=2`, so exactly

    deg D=2,
    deg T=6,
    deg S=0.                                             (16)

Every balance therefore has

    G=D T^3,
    r=D,

up to constants. All remaining endpoint orders differ only in x-adic jet order, not in leading factor degree/type.

### beta7,s15

`g=21,s=15,h=3`, so exactly

    deg D=3,
    deg T=6,
    deg S=0.                                             (17)

The second degree-ladder possibility `deg r=0` is impossible because it would make G a cube.

Thus beta7,s15 also has a SINGLE primitive leading factor type.

## 7. General research consequence

After first-intermediate closure, primitive higher-band balance complexity grows with

    M=floor((3s-2g-1)/3),

not with the raw number of coefficients or fixed spectral modes.

The next universal step should therefore be an induction or obstruction on this finite factor-degree lattice, ideally proving that the common defect D cannot Hensel-lift through both endpoints. Enumerating raw coefficient rows is strictly less structured.
