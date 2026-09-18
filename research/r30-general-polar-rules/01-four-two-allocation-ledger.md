# R30 note 01 — `[4,2]` quadratic-band allocation ledger and split-simple reduction

18 September 2026. **AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED.** JC2 remains **OPEN**.
Companion checker: `check_four_two_allocation_ledger.py`.

This note continues the repaired fourfold programme after the independent audit
reopened `[4,2]`.  It does not revive the invalid claim that one weight-`(1,2)`
chart sees every polar branch.  Instead it uses the branch-complete R30 Euler
identity and treats the possible zero allocations of the *same global quadratic
band* `B0` across the fourfold and double roots.

The main new results are:

1. the previously untreated `B0 identically zero` allocation is harmless;
2. the allocation in which `B0` has simple zeros at both repeated roots reduces
   exactly to a four-variable contact system, whose first exceptional
   leading-coefficient stratum is impossible; on the generic stratum it reduces
   further to three explicit equations in three variables;
3. after combining this with the already checked other-double-root packet, the
   full `[4,2]` problem has only three genuinely open quadratic-band allocations.

No complete `[4,2]` exclusion is claimed.

## 1. Exhaustive quadratic-band allocation ledger

Write

```text
A0=(u-a)^4 (u-c)^2,   h=c-a !=0,
```

and let `B0` be the degree-at-most-two packet-13 first band.  If `B0` is not
identically zero, the pair

```text
(ord_a B0, ord_c B0)
```

can only be

```text
(0,0), (1,0), (0,1), (1,1), (2,0), (0,2).           (1)
```

The R30 first-band rule gives immediately

```text
ord_a B0=0  => I_a=3,
ord_a B0=1  => I_a=4,                                (2)
```

at the multiplicity-four root.  At the double root, `B0(c)!=0` gives the
generic contribution `I_c=1`.

Consequently:

```text
(0,0): I_a+I_c=4,                                    closed;
(1,0): I_a+I_c=5,                                    closed;
(0,2): I_a+I_c<=12,                                  closed by R29 note 10;
B0=0:   I_a+I_c<=12,                                 closed below.           (3)
```

The only allocations that can still absorb the required opposite-infinity
budget `24` are therefore

```text
(2,0): B0 double at the fourfold root;
(0,1): B0 simple at the double root, other zero elsewhere;
(1,1): B0 simple at both repeated roots.             (4)
```

This is an exact allocation ledger, not a dimension count.

## 2. The allocation B0 identically zero is harmless

The retained `b=0` calculation of R29 notes 03--04 gives

```text
I_a<=9                                                (5)
```

at the fourfold root; the independent audit did not invalidate that branch.
It remains to account for the separate double root.

Put `t=u-c`.  Then

```text
A=t^2(t+h)^4,
Psi=A+s^2 C+s^3 D0+s^4 E.
```

Since

```text
F_t(0,0)=2h^4 !=0,
```

`F=Psi_t=0` is one smooth graph `t=t(s)`.  Exact expansion gives

```text
[s^2] G(s,t(s)) = 2 C(0),                            (6)
```

and, on `C(0)=0`,

```text
[s^3] G(s,t(s)) = D0.                                (7)
```

Here the packet-13 leakage is exactly `lambda=D0`, so legality gives `D0!=0`.
Thus

```text
I_c<=3.                                               (8)
```

Together with (5),

```text
boxed: B0 identically zero => I_a+I_c<=12<24.         (9)
```

This closes a whole allocation that the previous fourfold packet did not
couple to the second repeated root.

## 3. Split-simple allocation

Now take the allocation `(1,1)`.  Up to its nonzero scalar coefficient,

```text
B0=b(u-a)(u-c),   b!=0.                              (10)
```

At the fourfold root `B0` has a simple zero, so R30 gives

```text
I_a=4.                                                (11)
```

A critical-point-free source would therefore require

```text
I_c=20                                                (12)
```

at the double root.

Localize at `c=a+h` with `t=u-c`.  The literal packet-13 family is

```text
A=t^2(t+h)^4,
B=b t(t+h),
D=D0-bt,

C=C0+C1 t+C2 t^2
  +(-2a^2+4ah-6h^2)t^3+(2a-6h)t^4-2t^5,

E=(-C1+C2a+C2h+a^4+4a^3h+2h^4)
  +(-C2-2a^3-2a^2h+2ah^2-2h^3)t
  +(3a^2-2ah+h^2)t^2+(-2a+2h)t^3+t^4.               (13)
```

Again `F_t(0,0)=2h^4`, so the double-root polar has one smooth critical graph.
Writing

```text
G(s,t(s))=sum g_n s^n,
```

exact expansion gives

```text
g2=(4C0 h^2-b^2)/(2h^2).                             (14)
```

Thus high contact forces

```text
C0=b^2/(4h^2).                                        (15)
```

The next coefficient then is

```text
g3=(4D0 h^6-2C1 b h^3-b^3)/(4h^6),                  (16)
```

so high contact also forces

```text
D0=C1 b/(2h^3)+b^3/(4h^6).                           (17)
```

The coefficient `g4` vanishes identically, exactly as predicted by the R30
Euler resonance for `M=4`.

The first nonresonant remaining coefficient is

```text
g5=-b N5/(8h^14),                                    (18)
```

where

```text
N5=
 -10 C1^2 h^6+4 C1 C2 h^7-28 C1 b^2 h^3+4 C1 h^10
 +8 C2 b^2 h^4+4 C2 h^11+8 a^3 h^11+2 a^2 b^2 h^5
 +8 a^2 h^12-4 a b^2 h^6-8 a h^13-17 b^4
 +14 b^2 h^7+8 h^14.                                 (19)
```

## 4. Four dimensionless variables

On the legal split-simple locus `hb!=0`, introduce

```text
A=a/h,
T=b^2/h^7,
X=C1 h^3/b^2,
Y=C2/h^3.                                             (20)
```

After (15)--(17), every coefficient `g_n` through the checked range is a
nonzero legal monomial times a polynomial

```text
Q_n(A,T,X,Y).
```

The checker reconstructs these polynomials directly from (13), rather than
importing a precomputed list.  For `n=5,6,7,8` their
`(total degree, number of terms)` fingerprints are

```text
Q5: (4,14),
Q6: (6,24),
Q7: (6,39),
Q8: (8,72).                                           (21)
```

The first one is compact enough to record:

```text
Q5=
 -8A^3-2A^2T-8A^2+4AT+8A
 +10T^2X^2+28T^2X+17T^2
 -4TXY-4TX-8TY-14T-4Y-8.                             (22)
```

The leakage scalar reduces to

```text
lambda/b = h ( T(2X+1)/4 - A ).                      (23)
```

Hence the legal locus contains

```text
T!=0,
L:=T(2X+1)/4-A !=0.                                  (24)
```

Condition (12) implies, in particular,

```text
Q5=Q6=Q7=Q8=0.                                       (25)
```

## 5. The first exceptional coefficient stratum is empty

The coefficient of `Y` in `Q5` is

```text
-4 H,   H:=TX+2T+1.                                  (26)
```

First suppose `H=0`.  Since `T!=0`, put

```text
X=-2-1/T.
```

Substitute this into

```text
Q5,
Q6/T,
Q7,
Q8.
```

The exact characteristic-zero Groebner basis over `QQ[A,T,Y]` is

```text
{1}.                                                  (27)
```

Therefore

```text
boxed: H=0 is impossible for a split-simple branch reaching (25).}  (28)
```

On the remaining branch `H!=0`, equation `Q5=0` determines `Y` uniquely:

```text
Y = -(
  8A^3+2A^2T+8A^2-4AT-8A
  -10T^2X^2-28T^2X-17T^2+4TX+14T+8
 )/(4H).                                              (29)
```

Substitution into `Q6/T,Q7,Q8` leaves three exact numerator equations

```text
R6(A,T,X)=R7(A,T,X)=R8(A,T,X)=0.                     (30)
```

Their fingerprints are

```text
R6: total degree 9,  55 terms,
R7: total degree 10, 62 terms,
R8: total degree 14, 134 terms.                       (31)
```

The only denominators cleared in this reduction are powers of the explicitly
nonzero `H` and the legal `T`.  Thus (30), together with (24) and `H!=0`, is
an exact three-variable necessary system for the split-simple allocation.

No claim is made here that (30) is empty.  A direct exact Groebner attempt is
substantially denser than the preceding certificates and is left as the next
elimination target rather than replaced by a numerical inference.

## 6. Revised `[4,2]` frontier

After this packet, the quadratic-band allocation problem is no longer an
unstructured local maximum problem.  The only live allocations are:

```text
A. (2,0): double zero of B0 at the fourfold root.
   The treated note-04 Hensel branch is bounded, but the audited generic
   C0=0 branch with a!=-1 and j!=0 remains open.

B. (0,1): simple zero at the double root, with the other zero away from a.
   Here I_a=3; the double-root smooth branch must supply at least 21.

C. (1,1): split-simple zeros at both repeated roots.
   Here I_a=4; H=0 is now excluded, and the generic branch is exactly (30).  (32)
```

The highest-value next calculation is A, because the independent audit already
reduces its generic `C0=0` branch to three parameters after solving the first
contact equations.  In parallel, (30) is now small enough for exact modular
resultant/Groebner elimination with rational replay.

This is also the first concrete use of the R30 shared-band principle: the
quadratic band cannot choose its high-contact behavior independently at the two
repeated roots.

## 7. Evidence scope

**AUTHOR-PROOF:** the exhaustive allocation list (1), use of the R30
first-band rule in (2)--(4), the smooth-double-root argument (6)--(9), the
position-honest split-simple family (13), the implications (14)--(17), the
legal scaling (20), and the reduction from the global budget to (12).

**EXACT-COMPUTATION-SCOPED:** the coefficients (14),(16),(18)--(19), the
reconstruction/fingerprints (21), leakage identity (23), the unit Groebner
certificate (27), and the generic compression (29)--(31).  The companion
checker derives all of these from the literal packet-13 local family using
exact rational arithmetic.

Not established: complete `[4,2]`, `[4,1,1]`, lower multiplicity partitions,
`r>2`, `ell=1`, the immersed endpoint, unrestricted JC2, or a counterexample.
