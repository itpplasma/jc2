# Four surviving Cantor torsion cases in the cheapest low-remainder frontiers

11 September 2026. AUTHOR PROOF; independent review pending. This specializes
`primitive-zero-lambda-linear-spectral-torsion.md` to the two cheapest open
low-remainder cases and uses one exact Cantor reduction step plus degree
comparison. Original unrestricted JC2 remains OPEN.

## 1. General one-step identity

Let the fixed squarefree spectral polynomial be

    R=c t^beta+c0,
    c,c0 in C*,

and write as usual

    U=Q/u^2,
    N=K U+V,
    deg V<deg U,
    U | V^2-R.

When one Cantor reduction already reaches degree at most the spectral genus,
put

    W=(R-V^2)/U.                                         (1)

After multiplication by a nonzero coefficient-field scalar, W is the monic
polynomial `Ured` of the unique reduced class. The torsion theorem therefore
forces

    W=lambda t^e,
    lambda in C(z)^*,                                    (2)

with the allowed e determined by the fixed beta-torsion class.

We now combine (2) with the ordinary t-degrees before using the scalar bracket.

## 2. beta=5, g=20, s=12, deg R=5

Here

    deg U=deg Q=2s-g=4,
    deg V<4,
    R=c5 t^5+c0.

The genus is two, and one Cantor step has

    deg W<=max(5,2*3)-4=2.

The torsion classification permits `e=0,1,2`.

If e=0, equation

    R-V^2=lambda U                                      (3)

would have right side of degree four. If `deg V=3`, the left side has a degree
six term `-lc(V)^2 t^6`, impossible because R has degree five. Thus
`deg V<=2`, but then the degree-five term `c5 t^5` survives, again impossible.
Therefore

    **e!=0.**                                            (4)

Hence the whole squarefree beta=5,s=12,degR=5 branch reduces to only

    **e=1 or e=2.**                                      (5)

More explicitly:

### e=1

Now

    R-V^2=lambda t U.                                    (6)

The right side has degree five. Therefore `deg V<=2`; comparison of the leading
coefficient gives

    lambda=c5 in C*.                                     (7)

The reduced class is one of the two classes `+T,-T`.

### e=2

Now

    R-V^2=lambda t^2 U.                                  (8)

The right side has degree six, so V must have degree three. If `v3=lc(V)`,

    lambda=-v3^2.                                        (9)

The reduced class is `+2T` or `-2T`.

Thus an arbitrary C(z)-spectral family has collapsed to two explicit algebraic
Cantor types.

## 3. beta=7, g=21, s=13, deg R=7

Here

    deg U=deg Q=2s-g=5,
    deg V<5,
    R=c7 t^7+c0,

and the spectral genus is three. One Cantor step satisfies

    deg W<=max(7,2*4)-5=3.

The torsion theorem permits `e=0,1,2,3`.

If e=0, the right side of `R-V^2=lambda U` has degree five. A degree-four V
would create an uncancelled degree-eight term, while `deg V<=3` leaves the
nonzero degree-seven term of R. Impossible.

If e=1, the right side has degree six. The same alternatives give degree eight
or degree seven on the left. Impossible.

Therefore

    **e=2 or e=3.**                                      (10)

For e=2 the right side has degree seven, so `deg V<=3` and leading comparison
gives

    lambda=c7 in C*.                                     (11)

For e=3 the right side has degree eight, so V has degree four and

    lambda=-lc(V)^2.                                     (12)

Thus the complete squarefree beta=7,s=13,degR=7 branch reduces to the two
explicit torsion types `+/-2T` and `+/-3T`.

## 4. Consequence for the game

The following previously functional branches are now finite case splits:

    beta=5,s=12,r=5:  e in {1,2},
    beta=7,s=13,r=7:  e in {2,3}.                        (13)

Each e-case is governed by one polynomial identity

    **R-V^2=lambda t^e U**                               (14)

plus `N=KU+V`, `Q=u^2U` and the scalar bracket. These four exact algebraic
systems are cheaper discriminators than the unreduced coefficient systems and
should replace broad Groebner searches for the corresponding strata.

This note does not yet exclude the four cases. It proves that no other reduced
spectral class can occur in these two frontiers.

Standard input: one-step Cantor reduction and the finite torsion classification
already proved in this packet. No external proof prose or code is copied.