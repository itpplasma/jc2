# Exact pre-remainder jet discriminator for beta5 a=12

12 September 2026. AUTHOR PROOF; independent review pending. Original
unrestricted JC2 remains OPEN.

This tests whether the aligned `a=6` mechanism transfers to the ordinary even
balance `a=12,rho=4`. It does not transfer verbatim: five strict arithmetic
resonances and one triple-tie coefficient resonance survive. The result is a
finite exact blocker, not a closure.

## 1. First nonzero pre-remainder jet

Fix a root `pi|T` with `pi` not dividing `r` and put `M=ord_pi(T)`. Then

    ord_pi(G,n,q,r)=(3M,2M,M,0).                        (1)

Let `ell` in `{1,2,3}` be the first nonzero relative jet before `r` enters the
square equation, and write that jet as `(h,s,v,r_ell)`. Put

    H=ord_pi(h), S=ord_pi(s), V=ord_pi(v), W=ord_pi(r_ell).

The linear square row is `2ns=Gv+hq`. Its four disjoint valuation types are

    I:   H=M+S, V>S-M;
    II:  V=S-M, H>M+S;
    III: H=2M+V, S>M+V;
    IV:  V=S-M, H=M+S.                                  (2)

Type IV is the triple tie. Vanishing jets are interpreted by infinite order;
the corresponding two-term cases remain included.

## 2. Exact bracket coefficients

The order `12+ell` bracket has four possible leading summands. After removing
the common one-power derivative shift, their orders are

    2M+V, M+S, 3M+W, H,                                (3)

and their leading multipliers are

    A=2(4-ell)M-4V,
    B=(ell-4)M+4S,
    C=8W-6(4-ell)M,
    E=-8H.                                               (4)

In strict cases I and II the internally tied coefficient vanishes only when

    **4S=(20-3ell)M.**                                  (5)

In strict case III it vanishes only when

    **4V=(16-3ell)M.**                                  (6)

Otherwise the remainder jet must align:

    S=2M+W in I/II,  or  V=M+W in III.                  (7)

A uniquely lower remainder term cannot disappear: `C=0` would require
`8W=6(4-ell)M`, which has no solution for `1<=M<=6`, `0<=W<=2` and
`ell=1,2,3`.

For IV put `y=(G_0v_0)/(n_0s_0)`, so the other square ratio is `2-y`.
The three internally tied terms factor as

    **-(2y-1)(3M ell-20M+4S)/3.**                       (8)

Thus IV survives either the slope resonance (5) or the genuine continuum
coefficient resonance `y=1/2`.

## 3. Complete strict resonance list

Using `S<=14`, `V<=8`, `1<=M<=6`, exact arithmetic leaves no strict resonance
at `ell=1`. The complete list is

    ell=2: (M,S)=(2,7),(4,14),  (M,V)=(2,5);
    ell=3: (M,S)=(4,11),        (M,V)=(4,7).             (9)

This five-item list does not include the triple continuum `y=1/2`, which must
be retained.

## 4. Nonlinear minimal triple control

The continuum resonance is not merely formal. At a simple core root, normalize

    G=t^3, n=t^2, q=t, r=1/6.                           (10)

For a parameter `b`, the exact truncated jets

    H=t^3+(3b/2)xt^2+(3b^2/4)x^2t+(b^3/8)x^3,
    N=x^4(t^2+bxt+(b^2/4)x^2),
    Q=x^8(t+(b/2)x), R=x^12/6                          (11)

satisfy every square row through relative order three and every subscalar
bracket row. They realize `y=1/2`. At relative square order four,

    s2^2=h3*v1=b^4/16,                                  (12)

so these terms cancel and the residual is exactly `-r=-1/6`.

Thus the minimal nonlinear triple cascade dies precisely when the remainder
enters. This is an exact discriminator, not a universal closure: general
second and third jets have not been eliminated.

## 5. Square-only invariance is false

There is in fact an exact all-orders local square lift. With local parameter
`u`, `gamma^3=36`, and a unit `b` satisfying `b^4=1/(gamma r)`, put

    H=r(u)(u^3+bxu^2+b^2x^2u+b^3x^3),
    N=x^4(gamma^2/6)r(u)u^2,
    Q=x^8 gamma r(u)(u-bx),
    R=x^12r(u).                                         (13)

The geometric-product identity and `gamma^3=36` give `N^2=HQ+R` exactly.
So no square-only jet-four residual can be universal.

The bracket detects this lift. For constant `r,b` (and generally after using
`b'/b=-r'/(4r)`), its first relative coefficients are

    E0=0, E1=-52u b r^2, E2=-8b^2r^2, E3=0.            (14)

The `E2` term is a nonzero unit at `u=0`. The viable local theorem must show
that tangent corrections preserving the square divisibility cannot cancel
this normal bracket component.

## 6. Exact remaining blocker

The `a=12` branch is reduced to the alignments (7), the five strict arithmetic
resonances (9), the triple coefficient resonance `y=1/2`, and the later-first-
jet stratum. Square algebra alone admits (13); closure must prove invariance of
the bracket unit (14) under the allowed tangent corrections, or use the
opposite endpoint.
