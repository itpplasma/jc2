# Marked cuspidal-cubic `B_3` core adapter, v2

21 September 2026. Author repair after independent review; fresh different
review required. V1 is preserved. No repository edit or group enumeration.

## 1. Freeze, purpose, and source assumptions

Research main inspected at
`c315bd8848e1fb6fb13e08163fbd46093142008e`. Frozen inputs:

- v1 `/tmp/sol-b3-cubic-core-adapter.md`, SHA-256
  `23cd37b7fad12743c7ccc88d3e6d4011f6af2f53702c14507557ec7260957e1a`;
- review `/tmp/luna-review-b3-cubic-core-adapter.md`, SHA-256
  `406ff40194ca5c34e4b9aa5cd97997d98ecdb0d5b7d049da578a3135785fcad6`;
- C/166--167 mixed-core theorem/review, SHA-256
  `25f73495f0f6c682576b1c69b3909d27e46425c31fa7a707a952efc9928cecf9`
  and `91fbfaabbf1c12b9846134cabe90c445a6d50b71e5ebcb247960733ec3329278`;
- C/31 local retention/source Euler and C/67 review, SHA-256
  `426f1de9af3536a9cdb5ea81b90515ef72b4646d1503dcea19cd3b425bc6e5f0`
  and `7dd045048a76b8180ea98131994ff719fc8b2807df9fc636aceeebd34ce27275`;
- C/126 branch separation, SHA-256
  `6bfe38cca99e767a51f7e40a375e3cc380ac8a3215eed668cca2c63748389065`;
- C/149--151 generating-core packets, SHA-256
  `d73aec3eb5138982cdca2934442c853ad80f43d585187e1c8068d7424d142f11`,
  `0f42687df1efa07c1705980e68e056628e3ff957bb527b5e136ffd97e3ea8779`,
  `22b7adfd99685402823fe4594838f085d8434f45c157216aca8955c80ba569de`.

No external theorem is imported. The source-label conclusions below assume
exactly the C/31/C/67 interface: a normal finite completion over the target,
a smooth affine source `X` etale over the complement, no isolated omitted
source points, actual common-frame connector paths, and retained degree-one
sections attached to actual source prime divisors. Without those assumptions,
the target `B_3` calculation alone says nothing about retained labels.

The goal is only the missing `n=3` marked graph-dual core. Union separation,
ordinary mutual contacts, common-base generation, and marked transport remain
separate supplied hypotheses.

## 2. Literal centered-cubic root marking

Let

    D={4x^3+27y^2=0},     U=C^2\D.

For `f_(x,y)(z)=z^3+xz+y`, one has
`disc_z(f)=-4x^3-27y^2`. Sending `(x,y)` to the unordered roots gives an
algebraic isomorphism

    Root:U ~= UConf_3^0(C),                             (1)

the centered unordered configuration space: elementary symmetric functions
give the inverse. Translation by the mean gives

    UConf_3(C) ~= UConf_3^0(C) x C.

Thus the literal root map identifies

    pi_1(U)=B_3.                                       (2)

No `n>=4` graph-dual result is used.

Fix small real `epsilon>0`. The line `x=-3epsilon^2` meets `D` at
`y=+/-2epsilon^3`, where

    z^3-3epsilon^2 z+2epsilon^3=(z-epsilon)^2(z+2epsilon),
    z^3-3epsilon^2 z-2epsilon^3=(z+epsilon)^2(z-2epsilon).

Positive lollipops based at `y=0` therefore give the two adjacent positive
half twists `a,b`. They are actual local cusp slice paths and satisfy

    B_3=<a,b | aba=bab>.                               (3)

Scaling `epsilon` puts both paths and a relator disc in an arbitrarily small
cusp ball. The normalization

    t |-> (-3t^2,2t^3)                                (4)

shows explicitly that the cusp has one analytic branch.

## 3. Exact one-branch cusp count from C/31--67

Let `G_q=<a,b>` be the actual local cusp group in the common frame, let
`S_q` be the retained set of the single analytic branch (4), and let `R_1,R_2`
be the retained tests obtained from the two actual slice paths above.
C/31--67 proves constancy of a retained degree-one section along the connected
punctured cusp branch. Hence, on the local fixed-sheet set,

    Fix(rho(G_q)) intersect S_q
      =Fix(rho(G_q)) intersect R_1
      =Fix(rho(G_q)) intersect R_2.                    (5)

This is the one-branch cusp compatibility; `R_1,R_2` are not incorrectly
treated as two analytic branches.

By definition `R_1 subset Fix(rho(a))` and
`R_2 subset Fix(rho(b))`. Therefore

    R_1 intersect R_2 subset Fix(rho(G_q)).             (6)

On the set in (6), (5) says membership in `R_1`, `R_2`, and `S_q` agrees.
C/31's fixed-sheet formula for the one branch now gives exactly

    #f^(-1)(q)
      =|Fix(rho(G_q)) intersect S_q|
      =|R_1 intersect R_2|.                            (7)

Thus (7), not a two-branch reading of C/126, is the cusp term consumed by
the `B_3` Euler ledger of C/166--167.

## 4. Actual peripheral meridian and longitude

On `D^*=D\{0}`, the cubic at parameter `t` is

    (z-t)^2(z+2t).

The oriented normal-circle bundle is homotopy equivalent to a torus. A
positive normal meridian `m` splits the double root once, so

    Root_*(m)=a.                                       (8)

For fixed small `delta>0`, the roots

    t(1+delta), t(1-delta), -2t                       (9)

define an actual pushed-off normal-framed longitude as `t` travels once
positively around zero. All roots rotate once, so

    Root_*(ell)=Delta^2=(ab)^3.                        (10)

Changing the framing multiplies `ell` by a meridian power and does not change
the image subgroup. Hence the actual peripheral image is

    <a,Delta^2>.                                       (11)

## 5. Complete `B_3` quotient and centralizer proof

Starting from (3), add

    u=aba,    v=ab.

Then

    a=v^(-1)u,    b=u^(-1)v^2.

Substitution in `aba=bab` is exactly

    u^2=v^3,

so Tietze transformations give

    B_3=<u,v | u^2=v^3>.                              (12)

The common element

    z=u^2=v^3=(ab)^3=Delta^2

is central: from `u^2=v^3`, it commutes with both generators. Quotienting
(12) by `z` gives

    B_3/<z>=<ubar,vbar | ubar^2=1, vbar^3=1>
            =C_2*C_3.                                 (13)

This also proves directly that the kernel of the quotient is exactly `<z>`;
it is the normal closure of the central element `z`, hence just `<z>`.

Under the standard faithful identification of `C_2*C_3` with `PSL_2(Z)`,
the image of `a` is the parabolic class of

    T=[1 1;0 1].

For completeness, if `A=[p q;r s] in SL_2(Z)` commutes with `T` in
`PSL_2(Z)`, then `AT=+/-TA`. The minus sign forces `p=r=s=0`, contradicting
determinant one. The plus sign gives `r=0` and `p=s=+/-1`, so modulo sign
`A=T^q`. Therefore `C_(C_2*C_3)(T)=<T>`. Lifting through (13) yields

    C_(B_3)(a)=<a,Delta^2>.                            (14)

Equations (11) and (14) prove that the actual smooth-cusp peripheral image
is the full centralizer of the positive half twist.

## 6. Actual retained invariance under the longitude

The retained degree-one source sections over `D^*` form a finite local system
on the connected punctured cusp branch. Continuation around the actual
longitude (9) permutes these retained sections, so it preserves their label
set `R_1`. The positive normal meridian fixes every retained section
pointwise, by the degree-one extension across a smooth retained divisor.
Consequently the entire actual peripheral group, and therefore its image
`<a,Delta^2>`, preserves `R_1`.                         (15)

If actual root paths `g,g'` carry `a` to the same positive half twist, then
`g'^(-1)g` centralizes `a`. By (11),(14) it is represented by an actual
peripheral loop; by (15) it preserves `R_1`. Hence

    R_(gag^-1)=rho(g)R_1                              (16)

is independent of the actual conjugator. This is the precise peripheral
retained transport required by C/166--167. Target centralizer equality alone
would not prove (16).

## 7. Conditional insertion into a generating-core union

The two lollipops, relator disc, cusp connectors, and representatives of
`m,ell` are compact. Put them in a polydisc `P`. If a supplied separated or
marked-transport construction keeps every other component away from all
these witnesses, they define

    j:B_3 -> pi_1(C^2\D_total).

Forgetting the other components and applying (1) composes with `j` to the
identity, so `j` is injective with the actual cusp/peripheral marking.

For a vertical translate, `4x^3+27(y-c)^2` is monic of degree two in `y`
after scaling. Products with the other supplied monic component equations
remain monic. On one common regular `x`-fibre, use common-base lollipops; the
two cubic puncture meridians lie in `j(B_3)`. Thus the C/151 fibre-to-total
surjectivity proof includes this cubic factor whenever the other component
cores contain their own fibre meridians. Under the separately supplied
ordinary mutual-node/no-triple, common-frame source-label, and joint-
generation hypotheses, C/166--167 may therefore include this `n=3` core,
with intrinsic contribution

    E_i=|R_1 intersect R_2|                            (17)

by (7).

No different-shape transport or union geometry is asserted here. An
affine-equivalent cubic may be used only with its explicit orientation-
preserving positive root marking and transported witnesses.

## 8. Frontier record

MODE / RESULT: REPAIR; the three review gaps are filled explicitly.

EVIDENCE: C/31--67 one-branch formula (5)--(7), Tietze quotient (12)--(13),
peripheral longitude/local-system invariance (9)--(16).

FIRST GAP: none in the standalone adapter pending fresh review. Union use
still requires separately supplied marked transport and ordinary geometry.

NON-CLAIMS: no arbitrary union exclusion, nonordinary contact, automatic
source data, Keller counterexample, or unrestricted JC2 conclusion.
