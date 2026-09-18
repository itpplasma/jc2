# R26 — primary F2 attachment through K5/K7 and quartic-root collapse

18 September 2026. **AUTHOR-PROOF + exact scoped checker.** Terminal verdict: **OPEN**.

This note pushes the degree-`(75,125)` Family-F2 route past the vague “actual pair to carrier” boundary. It uses only the published standard-pair/complete-chain data for the first F2 corner, the literal first-edge support forced by nonnegative exponents, and the Keller equation. No full second-edge support polygon, carrier occupancy theorem, or model witness is assumed.

The main result is a genuine reduction of the actual F2 survivor. The published complete chain forces a nonzero **double root** of the primitive quartic `r(w)`. The literal K5 and K7 rows then reduce every double root to two local types, and globally force

```text
P14 = r^2 h,      deg h <= 3.
```

The remaining root configurations are only the quartic partitions `[2,2]` and `[2,1,1]`, with a finite robust/deep dichotomy described below. This is now the highest-leverage source frontier.

## 1. Literature inputs and claim boundary

Two primary-source interfaces are consumed.

1. Guccione--Guccione--Valqui, *On the shape of possible counterexamples to the Jacobian Conjecture*, arXiv:1401.1784 / J. Algebra 471 (2017): the standard-pair starting triple and common-power edge structure.
2. Guccione--Guccione--Horruitiner--Valqui, *Some algorithms related to the Jacobian Conjecture*, arXiv:1708.07936, especially Theorem 2.20 and the Family-F2 chain/census: for `j=1`,

```text
(m,n)=(3,5),
A0=(5,20),
A0'=(1,0),
A1=(7/5,2).
```

These are imported literature statements, not proved here. Everything after those inputs in this note is an internal exact derivation. The conditional promotion from the global JC2 problem to this degree-`(75,125)` F2 case still depends on the external degree reductions recorded in note 00.

## 2. The actual complete chain forces a nonzero double root of `r`

For the first F2 direction

```text
(rho,sigma)=(5,-1),
l0=1,
m=3,
```

Theorem 2.20's type-II.b step has the form

```text
A1=(k0/(m l0),0) + (m_lambda/m)(-sigma/rho,1),
```

where `lambda != 0` is the selected root of the edge polynomial and `m_lambda` is its multiplicity.

Substituting `A1=(7/5,2)` gives immediately

```text
m_lambda = 6,
k0 = 3.
```

The first edge is

```text
ell(P)=lambda_P [x r(w)]^3,
w=x y^5,
deg r=4,
r(0)!=0.
```

In the usual edge variable `z=x^(1/5)y`, one has `w=z^5`. The selected `lambda` is nonzero, so `z -> z^5` is etale there. Multiplicity six of `lambda` in the `P` edge polynomial is therefore exactly multiplicity two of

```text
rho=lambda^5
```

as a root of `r(w)`. Hence every actual standardized F2 pair has a nonzero double root of the primitive quartic `r`.

Because `r(0)!=0` and `deg r=4`, its multiplicity partition is consequently either

```text
[2,2]
```

or

```text
[2,1,1].
```

No `[3,1]` or `[4]` partition is compatible with the selected root having multiplicity exactly two.

## 3. Global K5 is an actual-source identity

Use the corrected toric normalization of note 01. The common-power coefficient at depth five gives

```text
Q20 = (5/3)(lambda_Q/lambda_P) r^2 P10
      + w N5/r^10
      + gamma r^4,
```

where `gamma` is the free depth-five resonance scalar and

```text
N5 =
 - 7/729  (lambda_Q/lambda_P^5) P14^5
 +20/243  (lambda_Q/lambda_P^4) P14^3 P13 r^3
 - 5/27   (lambda_Q/lambda_P^3)
          (P14^2 P12 + P14 P13^2) r^6
 +10/9    (lambda_Q/lambda_P^2)
          (P14 P11 + P13 P12) r^9.
```

This formula needs only the first admissible depth-five lattice points `(2,0)` for `P` and `(4,0)` for `Q`; no far support endpoint is used.

The first and last displayed terms in `Q20` are ordinary polynomials. Since the actual `Q20` band is polynomial,

```text
r^10 | w N5.
```

But `r(0)!=0`, so `gcd(r,w)=1`. Therefore the actual source pair must satisfy the global divisibility

```text
boxed:  r^10 | N5.
```

This is the first depth-five condition in this route that acts directly on every actual F2 pair rather than on a chosen carrier representative.

## 4. Double-root K2--K5 classification

Let `rho` be any double root of `r`, use `s=w-rho`, and write

```text
A=ord_rho(P14),
B=ord_rho(P13),
C=ord_rho(P12).
```

The K3 divisibility from note 01 forces

```text
A >= 3.
```

### 4.1 The `A=3` branch dies exactly

K4 then forces `B=0` and, after writing

```text
r=r2 s^2+...,
P14=a3 s^3+...,
P13=b0+...,
Z=lambda_P r2^3 b0/a3^2,
```

the order-12 K4 coefficient is

```text
27 Z^2 - 9 Z + 1 = 0.
```

The order-15 coefficient of `N5` is proportional to

```text
-7 + 60 Z - 135 Z^2.
```

Modulo the K4 quadratic this is

```text
15 Z - 2.
```

But substituting `Z=2/15` into the K4 quadratic gives `7/25`, not zero. Equivalently the two polynomials have nonzero resultant. Thus

```text
A=3
```

is impossible for an actual F2 pair.

### 4.2 The `A>=4` K5 survivors

K4 first forces

```text
B>=1.
```

For `A>=4,B>=1`, the potentially sub-20 orders in `N5` are

```text
5A,
3A+B+6,
2A+C+12,
A+2B+12,
B+C+18.
```

Exact valuation comparison leaves only three K5 possibilities:

```text
R:  A>=4, B>=2;                         robust,
T:  A=5,  B=1, C=0;                    tuned,
D:  A>=6, B=1, C>=1.                   deep
```

On the tuned cell, cancellation of the unique order-19 pair is possible only for

```text
P12(rho)= c5 q1/(6 lambda_P r2^3),
```

where

```text
P14=c5 s^5+...,
P13=q1 s+....
```

## 5. The tuned K5 cell dies at the literal Q18 row

The remaining point is whether the depth-five resonance can repair the later pole. It cannot.

Write normalized series

```text
Ahat=1+a1 t+a2 t^2+...,
Bhat=1+b1 t+b2 t^2+...,
U=log Ahat,
L=5 log Ahat - 3 log Bhat,
c=w r.
```

The zero Keller rows satisfy the exact logarithmic transport equation

```text
(5/t-U_t/3)L_w + (c'/c+U_w/3)L_t = 0.
```

If the first resonance is

```text
L5=eta/c,
```

then the next two coefficients are forced:

```text
L6=-(1/3)u1 L5,
L7=(-u2/3+u1^2/18)L5.
```

Equivalently, through depth seven,

```text
Bhat=Ahat^(5/3)
     - eta/(3c) t^5 Ahat^(4/3)
     + O(t^8).
```

At depth seven the literal band is `Q18`. On the tuned `A=5,B=1,C=0` cell, the only common-power terms contributing to pole order `-6` are

```text
-(5/27) a2^2 a3
+(20/243) a1 a2^3.
```

After the exact K5 tuning above, their combined literal coefficient is

```text
boxed:
 rho * 25 c5 lambda_Q q1^3
 / (486 lambda_P^4 r2^7).
```

Every displayed factor is nonzero. The resonance correction is proportional to

```text
r^4 [(4/3)a2+(2/9)a1^2],
```

whose two local orders on this cell are `3` and `6`; it has no pole and cannot cancel the order-`-6` term. The remaining common-power monomials also occur at strictly higher local order.

Therefore the actual polynomial `Q18` would have an unavoidable pole. The tuned K5 cell is impossible.

The double-root classification for an actual F2 pair is now only

```text
R: A>=4, B>=2,
D: A>=6, B=1, C>=1.
```

This conclusion applies at **every** double root of `r`, not only the root selected by the complete chain, because K2--K7 are global polynomial identities and every root of `r` is nonzero.

## 6. Global quartic collapse

At a simple root of `r`, K3 forces

```text
ord(P14)>=2,
```

and K4 then forces

```text
ord(P13)>=1.
```

At a double root, the preceding classification gives `ord(P14)>=4`. Hence globally

```text
boxed:  r^2 | P14.
```

Write

```text
P14=r^2 h.
```

The weight-14 band has points `(3+k,1+5k)`. Ordinary degree at most 75 gives

```text
4+6k <= 75,
```

so

```text
deg P14 <= 11.
```

Since `deg r=4`,

```text
boxed: deg h <= 3.
```

Substituting `P14=r^2 h` into K4 and dividing by `r^6`, the residue modulo `r` is simply

```text
27 lambda_P^2 P13^2.
```

Thus

```text
r | P13^2.
```

At a robust double root this is strengthened by K5 to `ord(P13)>=2`; at a deep root `ord(P13)=1` and simultaneously

```text
ord(h)>=2,
ord(P12)>=1.
```

Therefore the entire quartic root geometry has only the following global strata.

### Partition `[2,2]`

There are two double roots.

- **RR:** both robust. Then `r | P13`.
- **DR:** exactly one deep and the other robust. The deep root is a double zero of `h`, a simple zero of `P13`, and a zero of `P12`; the robust root is a double zero of `P13`.
- **DD is impossible**, because two distinct deep roots would force at least four zeros of `h`, contradicting `deg h<=3`.

### Partition `[2,1,1]`

There is one double root and two simple roots.

- **Rss:** the double root is robust; `P13` is divisible by the complete quartic `r`.
- **Dss:** the double root is deep; `h` has a double zero there, `P12` vanishes there, and `P13` is divisible by the squarefree radical of `r`.

So the former open-ended carrier attachment has collapsed to four finite source strata:

```text
RR,
DR,
Rss,
Dss.
```

## 7. New sharp blocker

The next attack should not be another generic carrier march. It is now a finite global Hermite/divisibility problem in the original band polynomials:

1. substitute

```text
P14=r^2 h,     deg h<=3
```

into the exact K4--K7 rows;
2. treat the four strata `RR,DR,Rss,Dss` separately;
3. impose the exact degree bounds on `P13,P12,P11,...` and the root jets forced above;
4. compute the first Hermite/cokernel condition that distinguishes existence from nonexistence in each stratum;
5. kill a stratum by an exact identity/resultant, or lift an exact survivor to the next literal source row.

This is substantially smaller than the previous “prove an actual-pair carrier attachment” task: the first edge, the selected double root, K1--K5, and the tuned K7 obstruction are now attached directly to the actual standardized F2 pair.

The checker `check_f2_actual_k5_k7_frontier.py` replays the algebra and valuation comparisons exactly. Repository-wide `scripts/gate.py` has not been executed by the GitHub-only connector in this run, so these new nodes remain **AUTHOR-PROOF**, not `PROVED HERE` or `INDEPENDENT-PASS`.

No polynomial inverse or Keller counterexample is produced. JC2 remains **OPEN**.
