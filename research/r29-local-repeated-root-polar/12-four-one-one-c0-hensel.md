# R29 note 12 — position-honest `[4,1,1]` `C0=0` Hensel filter

18 September 2026. **AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED.** JC2 remains
**OPEN**.  Companion checker:
`check_four_one_one_c0_hensel.py`.

This note repairs the specific chart omission identified by the independent
R29 fourfold audit.  It treats the `C0=0` stratum at an arbitrary fourfold
root of the literal packet-13 family, with a general quadratic cofactor.  It
does not translate the source and reuse the coefficient relations.

## Working scope

**FULL-SCOPE GOAL:** prove unrestricted two-dimensional complex JC or construct
a genuine characteristic-zero polynomial Keller nonautomorphism.

**ESTABLISHED FACTS USED HERE:** in the normalized smallest `q=3, ell=0,
r=2` source cell, the selected infinity contributes `27` and the opposite
infinity must contribute `24` extra strict-transform polar units.  For a
degree-six opposite face with partition `[4,1,1]`, the two simple roots have
no local polar contribution at `s=0`; hence a critical-point-free source would
need the fourfold root alone to contribute `24`.

**FIRST OPEN STEP:** close the omitted `C0=0` chart at a position-honest
fourfold root, including its chart-at-infinity branch and the legal leakage
divisor.

**FAILURE CRITERION:** any calculation that uses only `s=v^2z`, drops the
`v=sw` chart, divides by `rho`, `e`, `d^2-4e`, or `rho^2-a` without recording
the corresponding zero stratum, or interprets a finite-field calculation as
characteristic zero is invalid.

## 1. Literal local family and `[4,1,1]` hypotheses

Let the actual fourfold root be `u=a`, put `v=u-a`, and write the opposite
face as

```text
A=v^4(v^2+d v+e),       e != 0,
```

where `[4,1,1]` additionally requires

```text
Delta=d^2-4e != 0.                                  (1)
```

The literal packet-13 coefficient relations at this root are

```text
Psi=A+sB+s^2 C+s^3 D+s^4 E,
B=b v^2,

C=C0+C1 v+C2 v^2
  +(-2a^2+2ad-2e)v^3 +(2a-2d)v^4-2v^5,
D=D0-bv,

E=(-C1+aC2+a^4-a^2e)
  +(-C2-2a^3+a^2d)v
  +(3a^2-2ad+e)v^2+(-2a+d)v^3+v^4.                 (2)
```

Here `F=Psi_v`, `G=4Psi-sPsi_s`, and the packet-13 leakage scalar is

```text
lambda=D0-a b.                                      (3)
```

The first-band Newton rules give local contribution `3` when `B(a)!=0` and
`4` when `B(a)=0, B'(a)!=0`.  Thus only the double-zero stratum
`B=bv^2` with `b!=0` can threaten the missing budget; the separate `B=0`
branch is bounded by `9` by the earlier fourfold Newton calculation (and
`lambda=D0!=0` there).

## 2. All `C0` strata and the missing chart

In the weight chart `s=v^2z`, the leading forms of the literal family are

```text
v^-3 F |_(v=0) = 2(bz+2e),
v^-4 G |_(v=0) = 4e+3bz+2C0 z^2.                    (4)
```

The `F` branch has `z0=-2e/b`.  Evaluating the second form there gives

```text
2e(4e C0-b^2)/b^2.                                  (5)
```

Consequently, for `C0 != 0` away from `C0=b^2/(4e)`, the finite ramified
branch contributes `4`, while the companion chart `v=sw` has
`G/s^2|_(s=0)=2C0 != 0` and contributes `2`.  Thus `I=6` on this generic
stratum.  The exceptional nonzero stratum `C0=b^2/(4e)` is the Hensel branch
treated in the valid part of R29 notes 03--04; its exact checker proves
`I<=14` after the `d=0`/`d!=0` split.

When `C0=0`, however, `G/s^2` vanishes identically at the linear-chart
origin.  This is the branch at `z=infinity` omitted by the original generic
claim.  The rest of this note treats it explicitly.

## 3. Branch-complete `C0=0` reduction

For `C0=0`, the ramified chart in (4) becomes

```text
v^-3 F |_(v=0) = 2(bz+2e),
v^-4 G |_(v=0) = 3bz+4e.                             (6)
```

For the branch-complete intersection count it is convenient here to follow the
`G=0` ramified branch `z=-4e/(3b)`: the leading value of `F/v^3` is
`4e/3`, so this branch contributes `3`.  (Following the `F=0` branch instead
gives the equivalent order-four contribution before the chart-at-infinity
pieces are added.)  In the chart at infinity,
`v=sw`, set

```text
K=F(s,sw)/s^2,       H=G(s,sw)/s^3.
```

Before imposing exceptional contact,

```text
K(0,w)=2bw+C1,
H(0,w)=3bw^2+2C1w+D0.                               (7)
```

The resultant of the two displayed forms is a nonzero scalar multiple of
`C1^2-4bD0`.  Therefore the generic `C0=0` chart has finite local
intersection `7`; it cannot supply the required `24`.

The only possible higher-contact stratum is parameterized exactly by

```text
C1=2b rho,       D0=b rho^2.                         (8)
```

This is not a division by `rho`; it covers the whole discriminant locus over
`C`.  On (8),

```text
K(0,w)=2b(w+rho),
H(0,w)=b(w+rho)(3w+rho).                              (9)
```

If `rho=0`, use the `G=0` branches in the two remaining charts.  The exact
branch `v=0` contributes `3`, and the companion chart `v=s^2z` has leading forms

```text
s^-3 F |_(s=0)=b(2z-1),
s^-5 G |_(s=0)=b z(3z-1),                             (10)
```

so its finite branch contributes `3`.  Together with the ramified order-three
branch above, `I=9`.  This remains below `24` (and is legal only when the leakage scalar
`lambda=-ab` is nonzero).

Assume now `rho!=0`.  The root `w=-rho/3` in (9) is transverse, and the
shared root `w=-rho` is Hensel-simple because

```text
H_w(0,-rho)=-2b rho != 0.                             (11)
```

Let `w_*(s)` be the unique formal branch of `H=0` through `-rho`, and write
`K(s,w_*(s))=sum k_n s^n`.  The complete two-chart Newton accounting is

```text
I=7+nu,       nu=ord_s K(s,w_*(s)).                  (12)
```

The packet-13 leakage condition on (8) is

```text
lambda=b(rho^2-a),
so b*rho*(rho^2-a) != 0.                              (13)
```

## 4. Exact contact system on the legal branch

The literal Hensel recursion gives `k0=k1=0` identically.  Let `P_n` be the
primitive numerator of `k_n`, reconstructed from (2), for `n=2,...,7`.  An
intersection `I>=24` would require `nu>=17`, hence necessarily

```text
P2=P3=P4=P5=P6=P7=0.                                 (14)
```

The exact replay has the following fingerprints (total degree, number of
terms):

```text
P2  (8, 9)       P3  (12, 18)      P4  (16, 45)
P5  (20, 84)     P6  (24, 153)     P7  (28, 254).    (15)
```

The checker reconstructs these polynomials from the displayed position-honest
family; it imports no precomputed expansion and does not specialize the
quadratic cofactor to a square.

To retain every legal nonzero factor, introduce an auxiliary variable `q` and
add the expanded equation

```text
q*b*rho*e*(d^2-4e)*(rho^2-a)-1=0.                    (16)
```

The exact characteristic-zero replay over `Q` returns

```text
[-1]:
```

from `msolve`, i.e. the augmented system (14),(16) has no solution over the
algebraic closure of `Q`.  Therefore the legal `rho!=0` branch has
`nu<=7`, hence

```text
I<=14<24.                                             (17)
```

This closes the omitted `C0=0` chart for the `[4,1,1]` budget.  Combined with
the `rho=0`, generic `C0=0`, `C0=b^2/(4e)`, and `b=0` strata above, every
fourfold local stratum treated here lies below the required `24` units.

## 5. Evidence scope and nonclaims

**AUTHOR-PROOF:** the position-honest family (2), the chart split (4)--(13),
the leakage identity, and the necessity of (14) for a fourfold contribution
of `24`.

**EXACT-COMPUTATION-SCOPED:** the contact fingerprints (15) and the
characteristic-zero `msolve` certificate (16).  The certificate is for the
displayed finite system on the stated legal divisor; it is not a generic
dimension argument and not a finite-field inference.

The note does not by itself supply an independent review or promote a graph
node.  It does not close other degree-six partitions, `r>2`, `ell=1`, the
immersed `g=1` endpoint, the full unrestricted JC2, or construct a Keller
counterexample.  The earlier `C0=b^2/(4e)` Hensel bound is retained at its
stated exact-computation scope; the present checker independently repairs only
the omitted `C0=0` chart.

Run:

```text
python3 research/r29-local-repeated-root-polar/check_four_one_one_c0_hensel.py
```
