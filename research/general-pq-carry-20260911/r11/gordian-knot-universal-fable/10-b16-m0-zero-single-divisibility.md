# R11-10: the B16 `m0=0` cover system has no content beyond ONE equation — and a record of two corrections made in this lane

2026-09-16. Claude Fable 5.1, lane `worker/r11-gordian-knot-universal-20260916-fable`.
**AUTHOR PROOF; independent review pending.** No project status is promoted.
This does NOT prove B16, excludes no stratum, and does not touch `m0 != 0`.

**Scope warning.** B16 itself is CONDITIONAL in this repository
(`docs/b16-proof/b16-proof.md` section 1.2): it assumes `(Res_j)` for every
`j>=2`; `j=2,3` are proved, `j=4,5` are decided only by an msolve unit-ideal
computation with Nullstellensatz cofactors pending, and `j>=6` is unsupported.
Nothing here changes that.

**This file supersedes two earlier drafts of itself.** Section 6 records exactly
what was claimed, what was wrong, and why. The mathematics that survives is in
sections 1-5.

## 1. The source data, verbatim

From `research/general-pq-carry-20260911/r10/06-b16-pell-stieltjes/`
`02-audited-system-and-root-strata.md`, sections 1-2, quoted:
```
xi=(d+theta)/(2p), lambda=1/[4(2 theta+1)], b=xi^2, p=2d-1, theta^2=d/3;
u=A/(by),  cpoly=q/(xi y^2),  W=y^3 cpoly^2,
ell=W/2-2u+1,   v=(u-1+y u_y)/y;                                      (1)
E=(b^2 y^2/2) P,   P=3(ell^2-1-4y)-8u(u-1+y u_y);   E=0 iff P=0;       (2)
marks: u(0)=1, u_y(0)=-3, ell(0)=-1,
       deg u=deg ell=p, deg cpoly=d-2,
       lc(cpoly)=1/xi, lc(u)=lambda/b, lc(ell)=(1/2-2 lambda)/b;       (3)
cover: y=(z^2-1)/4, U,L,V,Cbar the lifts of u,ell,v,cpoly,
       M(z)=(L+z)/(z-1),  M(-z)=-(L-z)/(z+1);
P1: 2UV+3M(z)M(-z)=0;  P2: (z-1)M(z)+(z+1)M(-z)=2z;
P3: 2U-(1+z)+(z-1)M(z)=((z^2-1)^3/128) Cbar(z)^2.                      (4)
```

The decisive structural point, which the cover presentation hides, is that
**`ell` and `v` are DEFINED from `u` and `cpoly` by (1)**. Only `u` (i.e. `A`)
and `cpoly` (i.e. `q`) are free.

## 2. The lifts, and why `P2` and `P3` carry no information

Because `y=(z^2-1)/4` is even in `z`, every lift of a polynomial in `y` is an
EVEN polynomial in `z`: `U, L, V, Cbar` are all even. Write
`G := ((z^2-1)^3/128) Cbar(z)^2`, which is even. Then, from (1),
```
L = 1 - 2U + G,                                                       (5)
V = 4(U-1)/(z^2-1) + 2 U'(z)/z,                                       (6)
```
and `V` is automatically a polynomial: `U` even makes `U'` odd, so `z | U'`, and
`U(+-1)=1` (the lift of `u(0)=1`) makes `(z^2-1) | (U-1)`.

**Theorem 2.1.** With `M:=(L+z)/(z-1)` and `L` even,
```
P2 holds identically,   and   P3 holds identically.                   (7)
```
*Proof.* `L` even gives `M(-z) = (L(-z)-z)/(-z-1) = -(L-z)/(z+1)`, hence
`(z-1)M(z)+(z+1)M(-z) = (L+z)-(L-z) = 2z`, which is P2. For P3,
`(z-1)M(z)=L+z`, so the left side of P3 is `2U-1-z+L+z = 2U-1+L`, and by (5)
this equals `2U-1+1-2U+G = G`, which is the right side. QED

**Corollary 2.2.** The cover system (4) has NO content beyond `P1`. Equivalently,
after (5) and (6), `P1` is the single equation
```
2 U V (z^2-1) + 3(z^2 - L^2) = 0,                                     (8)
```
which is exactly `-1` times the lift of `P` of (2) -- the same equation -- since
`M(z)M(-z) = (z^2-L^2)/(z^2-1)`, `1+4y = z^2` and `8 y u v = 2(z^2-1) U V`. The
sign is recorded because the checker verifies `lift(P) + (8) = 0`.

**Corollary 2.3 (the whole `m0=0` sector, in the plane).** The sector is exactly
```
3( ell^2 - 1 - 4y ) = 8 u ( u - 1 + y u_y ),   ell = y^3 cpoly^2/2 - 2u + 1,
u, cpoly in C[y],  deg u = 2d-1,  deg cpoly = d-2,
u(0)=1,  u_y(0)=-3,  lc(u)=lambda/b,  lc(cpoly)=1/xi.                 (9)
```
The quadratic cover, the four unknowns `U,V,M,Cbar` and the six marks
`U(+-1)=1, V(+-1)=-6, M(1)=4, M(-1)=1` are all derived data. **No emptiness
follows from this**; the point is that nothing is lost by working with (9).

**Corollary 2.5 (the top coefficient of (9) IS the definition of `theta`).**
Both sides of (9) have `y`-degree `4d-2`, and their degree-`(4d-2)` coefficients
are
```
lc(3 ell^2) = 3 lc(ell)^2 = 3(1/2-2 lambda)^2/b^2,
lc(8 u (u-1+y u_y)) = 8 lc(u) * 2d * lc(u) = 16 d lambda^2/b^2,
```
because `deg(u-1+y u_y)=2d-1` with leading coefficient `2d * lc(u)`. Equating
them and substituting `lambda=1/[4(2 theta+1)]`, so that
`1/2-2 lambda = theta/(2 theta+1)`, gives
```
3 theta^2/(2 theta+1)^2 = d/(2 theta+1)^2,   i.e.   theta^2 = d/3,     (9a)
```
which is exactly the defining relation of `theta`. Hence:

1. the leading coefficient of the single equation (9) is AUTOMATICALLY satisfied
   by R10-06's marks, on both branches;
2. `lc(ell)=(1/2-2 lambda)/b` is itself forced, since
   `deg(y^3 cpoly^2/2)=deg(2u)=2d-1` and the two leading terms combine to
   `1/(2b)-2 lambda/b`; so that mark is not an extra assumption;
3. the count of Corollary 2.4 sharpens by one: `4d-2` effective equations
   against `3d-5` free coefficients, **overdetermined by `d+3`**.

This is a second exact cross-check, independent of Theorem 5.1, between R10-06's
constants and the single equation (9).

**Corollary 2.4 (count).** `deg_y P = 4d-2`, so (9) is `4d-1` scalar equations in
the `2d + (d-1) - 4 = 3d-5` free coefficients: overdetermined by `d+4`,
growing with `d`. This is consistent with the expected emptiness and is the
correct count (see section 6 for the two wrong counts this lane published first).

## 3. Exact identities for the cover objects

These are correct and independent of section 6's corrections. Put `s:=z^2`,
`T := -L = 2U-1-G`, and `N := (T-s)/(1-s)` (a polynomial in `s`, because
`T(+-1)=1`). Then
```
M(z) = (1+z) N(s) - z,        M(1)=2N(1)-1,   M(-1)=1,                (10)
M(z)M(-z) = (1-s)N^2 + 2 s N - s,                                     (11)
2U = 1 + s + (1-s)N(s) + G,   U(+-1)=1,                               (12)
```
so the marks `M(-1)=1` and `U(+-1)=1` are automatic and `M(1)=4` is `N(1)=5/2`,
which is the lift of `u_y(0)=-3`. Moreover
```
(1-s) [ (1-s)N^2+2sN-s ] = T^2 - z^2 = (T-z)(T+z) = (1-z)M(z)(1+z)M(-z).  (13)
```

## 4. The `kappa` form

Set `kappa := (z^2-1) Cbar/8` (even, `deg_z kappa = 2d-2`, `(z^2-1) | kappa`) and
`Q := kappa^2`, so `G = (z^2-1)Q/2`. With `A:=1+z+G` and `B:=1-z+G`,
```
2A = (z^2-1)Q + 2(1+z),   2B = (z^2-1)Q + 2(1-z),   A(-z)=B(z),       (14)
A=(z+1)Ahat, 2Ahat=(z-1)Q+2;   B=(z-1)Bhat, 2Bhat=(z+1)Q-2;           (15)
4 Ahat Bhat = Psi := (z^2-1)Q^2 + 4Q - 4,                             (16)
(z^2-1) Psi = 4AB = [(z^2-1)Q+2]^2 - (2z)^2,                          (17)
W(A,B) = A B' - A' B = 2[ z G' - (1+G) ],  deg W = 4d-2,
lc(W) = 2(4d-3) lc(G) != 0.                                           (18)
```
`(z+1) | A` and `(z-1) | B`, each exactly once. These are the extremal-`abc`
shape of `04` Theorem 1.1 appearing again; `(18)` shows the Wronskian never
degenerates, so the Mason-Stothers machinery is available on the pair `(A,B)`.
**No exclusion is derived from them here.**

## 5. The leading marks and an exact consistency identity

Lifting along `y=(z^2-1)/4` turns the three leading marks of (3) into
```
lc_z(Cbar) = (1/xi) 4^{-(d-2)},
lc_z(U)    = (lambda/b) 4^{-(2d-1)},
lc_s(N)    = lc_z(L) = ((1/2-2 lambda)/b) 4^{-(2d-1)}.                (19)
```

**Theorem 5.1.** The degree-`(4d-2)` coefficient of (12) is the identity
```
2 lc_z(U) = - lc_s(N) + lc_z(Cbar)^2/128,                             (20)
```
and the three values (19) satisfy (20) IDENTICALLY in `d` and on both branches
`theta = +- sqrt(d/3)`, using `b=xi^2`:
```
lc(Cbar)^2/128 = (1/b) 4^{-(2d-1)}/2,
-lc(N) + lc(Cbar)^2/128 = 4^{-(2d-1)} (1/b)[-(1/2-2 lambda)+1/2]
                        = 4^{-(2d-1)} (2 lambda/b) = 2 lc(U).
```
Hence exactly two of the three leading marks are independent.

This is a nontrivial cross-check between R10-06's independently derived constants
`xi, lambda, b` and this lane's lift bookkeeping; it holding for every `d` and
both branches is evidence that both are right. It is verified symbolically in
`d, theta` and numerically at `d=5..11` by the checker.

## 6. CORRECTION RECORD: two claims of this lane, withdrawn

Both concern earlier drafts of this same file and are withdrawn in full.

**W1 (first draft).** Claimed: the cover system "with all its marks" is
equivalent to a single divisibility `U | (1-s)N^2+2sN-s` in the two unknowns
`(N, Cbar)`, with all six marks automatic, and the fibre "overdetermined by
exactly 3, uniformly in `d`".
Wrong because: it used only the six marks displayed in R10-06 section 2 and
omitted the three LEADING marks of section 1, which R10-06 explicitly warns are
not implied by degree, parity and endpoints. Restored here as (19), Theorem 5.1.

**W2 (second draft, the serious one).** Claimed, after restoring (19), that the
overdetermination is 5; and, in a sub-case analysis, that `V` may be taken as a
free unknown defined by `P1`, hence that the divisibility discharges itself and
only three scalar normalisations remain, with a naive expected dimension that
was POSITIVE.
Wrong because: **`V` is not free.** By (1), `v=(u-1+y u_y)/y` is DEFINED from
`u`, so `V` is determined by `U` through (6). Treating `P1` as a definition of
`V` converts the system's only equation into a tautology, which is exactly why
the count came out under-determined. With `V` determined, `P1` is a genuine
equation, and by Corollary 2.4 the system is overdetermined by `d+4`, growing
with `d` — the opposite conclusion, and the one consistent with the programme's
expectation.

Both errors have the same root: treating derived objects (`ell`, `v`, hence
`L`, `V`, `M`) as independent unknowns because the cover presentation lists them
as such. **Rule extracted for the lane and for any successor: in the `m0=0`
sector, only `u` and `cpoly` are unknowns; `ell`, `v`, `L`, `V`, `M`, `N`, `T`
are all functions of them, and any count or sub-case analysis that varies them
independently is invalid.** Theorem 2.1 is the positive form of this rule: the
two equations `P2` and `P3` that look like constraints are identities.

Nothing in sections 1-5 depends on W1 or W2. In particular Theorem 2.1,
Corollaries 2.2-2.4, the identities (10)-(18) and Theorem 5.1 are unaffected.

## First gap

Emptiness of (9) for every `d>=7` (the range still unsupported in
`docs/b16-proof`). Nothing here excludes any stratum, and the `m0 != 0` sector
is untouched.

## Controls

- Theorem 2.1 is checked symbolically for a general even `L`, so it cannot be
  an artefact of a fixture.
- (6) is checked against the literal lift of `v=(u-1+y u_y)/y` for explicit `u`.
- (20) is checked symbolically in `d, theta` and numerically on both branches.
- The `kappa` identities (14)-(18) are checked on explicit `Cbar` at `d=5,6,7`.
- The withdrawn claims W1, W2 are NOT checked, because they are withdrawn; the
  checker instead verifies the fact that refutes W2, namely that `V` is
  determined by `U` via (6).

## Checker

`check_r11_b16_reduction.py`: verifies (5),(6) against the literal lifts;
Theorem 2.1 (`P2` and `P3` are identities) for a general even `L`; the
identities (10)-(13); the `kappa` identities (14)-(18); Theorem 5.1's identity
(20) symbolically and numerically; and the degree count of Corollary 2.4.

## 7. Triangular elimination: the sector is an explicit system in `q` alone

Write `u = sum_{i=0}^{2d-1} u_i y^i`, `cpoly = sum_{i=0}^{d-2} c_i y^i`, and let
`P` be the left side of (9) minus its right side, `deg_y P = 4d-2`.

**Theorem 7.1 (pivot formula).** For `1 <= k <= 2d-1`, the coefficient of
`y^{4d-2-k}` in `P` is a polynomial of degree ONE in `u_{2d-1-k}`, with leading
coefficient
```
pi_k = -(1/b) [ 6 + lambda (32d - 8k - 24) ].                         (21)
```
(For `k=0` the coefficient is quadratic in `u_{2d-1}`, and is the automatic
relation `theta^2=d/3` of Corollary 2.5.)

*Proof.* In `3 ell^2` the only contribution containing `u_{2d-1-k}` comes from
`2 e_{2d-1} e_{2d-1-k}` with `e_j := [y^j] ell`, and
`e_{2d-1-k} = ([y^{2d-1-k}] y^3 cpoly^2/2) - 2 u_{2d-1-k}`, giving
`-12 e_{2d-1} u_{2d-1-k}`. In `-8 u (u-1+y u_y)` put `g:=u-1+y u_y`, so
`g_i=(1+i)u_i` for `i>=1` and `g_0=0`; the terms of `[y^{4d-2-k}](u g)`
containing `u_{2d-1-k}` are `u_{2d-1} g_{2d-1-k} + u_{2d-1-k} g_{2d-1}
= (4d-k) u_{2d-1} u_{2d-1-k}`, giving `-8(4d-k) u_{2d-1} u_{2d-1-k}`. With the
marks `e_{2d-1}=(1/2-2 lambda)/b` and `u_{2d-1}=lambda/b`,
```
pi_k = -12(1/2-2 lambda)/b - 8(4d-k) lambda/b
     = -(1/b)[6 - 24 lambda + 32 d lambda - 8 k lambda],
```
which is (21). A term `u_{2d-1-k}^2` would need `2(2d-1-k)=4d-2-k`, i.e. `k=0`.
QED

**Theorem 7.2 (the pivots never vanish).** For every integer `d>=2`, every
`k` with `0 <= k <= 2d-1`, and either branch `theta=+-sqrt(d/3)`, `pi_k != 0`.

*Proof.* `pi_k=0` iff `6 + lambda(32d-8k-24)=0`. With
`lambda=1/[4(2 theta+1)]` this is `8d - 2k + 12 theta = 0`, i.e.
```
k = 4d + 6 theta = 4d +- 2 sqrt(3d).                                  (22)
```
Both values exceed `2d-1`: for the smaller one,
`4d - 2 sqrt(3d) > 2d-1` iff `2d+1 > 2 sqrt(3d)` iff `(2d+1)^2 > 12d` iff
`4d^2-8d+1 > 0`, which holds for every integer `d>=2` (at `d=2` the left side is
`1`, and it is increasing for `d>=1`). Hence no admissible `k` solves (22). QED

**Corollary 7.3 (elimination).** For every `d>=2` the coefficients
`u_{2d-2}, u_{2d-3}, ..., u_0` are successively and UNIQUELY determined, by
solving the coefficient of `y^{4d-2-k}` for `k=1,2,...,2d-1` in turn, as explicit
rational expressions in `c_0,...,c_{d-2}` (the pivots (21) being the only
denominators). Consequently:

> **The `m0=0` sector is equivalent to an explicit system of `2d+1` polynomial
> equations in the `d-2` free coefficients `c_0,...,c_{d-3}` of `q`**, namely
> the `2d-1` remaining coefficient equations (those of `y^j`, `0<=j<=2d-2`)
> together with the two marks `u_0=1` and `u_1=-3`, which the elimination has
> already determined. It is overdetermined by `d+3`, in agreement with
> Corollary 2.5 (Corollary 2.4 gives `d+4` before the automatic top
> coefficient is discounted).

All of `A` (i.e. `u`), `ell`, `v`, `L`, `V`, `M`, `N`, `U`, `T` are eliminated;
only `q` remains, and the number of unknowns drops from `3d-1` to `d-2`.

**Remark 7.4 (what is now executable, and what is not).** For each fixed `d` the
elimination is a finite, purely triangular computation requiring no Groebner
basis: `2d-1` successive linear solves. It produces the `2d+1` equations in
`d-2` unknowns explicitly. What is NOT supplied here is a uniform-in-`d`
emptiness proof for that final system; that is the remaining research content of
the sector, and this lane does not claim it. But the reduction is uniform: the
pivots are given in closed form by (21) and are proved nonzero for all `d>=2`,
so the elimination itself never breaks down, on either branch, at any degree.
