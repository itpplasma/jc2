# R27 note 17 — exclude the B0=0 branch of the full translated [5,1] stratum

18 September 2026. **AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED.** JC2 remains
**OPEN**. Companion checker: `check_q3_five_one_Bzero.py`.

## Working scope

In the complete normalized smallest simple `q=3, ell=0` source cell
`(u,v;r)=(2,3;2)`, packet 13 gives the complete source family and shows that a
submersion must obtain exactly `24` units of strict-transform polar
intersection at the opposite infinity point.

Treat the full translated `[5,1]` face directly. After a diagonal scaling of
the root separation, but **without translating the source**, write

```text
A0(u)=(u-a)^5(u-a-1).
```

Put `w=u-a`. High contact at the multiplicity-five root forces the quadratic
band `B0` to have a double zero there. This note treats the branch

```text
B0=0.
```

Then the q=3 residual scalar is

```text
lambda=d0 !=0.
```

## 1. Exact local packet-13 form

Reparameterize the first three Taylor coefficients of the packet-13
`C0`-band at `w=0` as `C0,C1,C2`. Direct substitution into the literal
packet-13 coefficient relations gives

```text
A=w^5(w-1),

C=C0+C1 w+C2 w^2
  -2a(a+1)w^3+2(a+1)w^4-2w^5,

D=d,

E=(-C1+a C2+a^4)
  +(-C2-2a^3-a^2)w
  +a(3a+2)w^2-(2a+1)w^3+w^4,                       (1)

Psi=A+s^2 C+s^3 d+s^4 E,
d=lambda!=0.
```

At the repeated root the strict-transform gradient polars are

```text
F=Psi_w,
G=4Psi-s Psi_s.                                      (2)
```

A submersion would require

```text
I_(0,0)(F,G)=24.                                     (3)
```

## 2. If C0 is nonzero, the intersection is exactly 8

Assume `C0!=0`. Give `w,s` weights

```text
wt(w)=2,  wt(s)=5.
```

Then the lowest weighted parts of (2) are

```text
in(F)=-5w^4,
in(G)=-4w^5+2C0 s^2.
```

Modulo `w^4`, the second initial form is `2C0s^2`. Hence the initial ideal
is

```text
(w^4,s^2),
```

and therefore

```text
I_(0,0)(F,G)=8.                                      (4)
```

This is far below (3). Thus high contact forces

```text
C0=0.                                                (5)
```

## 3. If C1 is nonzero, the intersection is exactly 10

Assume now `C0=0`, `C1!=0`. Give

```text
wt(w)=1, wt(s)=2.
```

The leading forms are

```text
in(F)=-5w^4+C1 s^2,
in(G)=w(-4w^4+2C1s^2).                               (6)
```

On every branch of the first equation,
`w^4=(C1/5)s^2`; substitution into the second leading form gives

```text
(6/5)C1 w s^2,
```

which is nonzero on each Puiseux branch. There are four branches and each
contributes order `5/2` in `s`, hence

```text
I_(0,0)(F,G)=4*(5/2)=10.                              (7)
```

Equivalently this is the Newton intersection number of the two
quasi-homogeneous initial forms. Thus (3) forces

```text
C1=0.                                                (8)
```

## 4. With C0=C1=0 the first resultant coefficient is nonzero

Set (5),(8) in the **full** local family (1), retaining arbitrary root position
`a` and arbitrary `C2`. Exact elimination gives

```text
Res_w(F,G)
 = -12500 d^4 s^12 + O(s^13).                        (9)
```

The coefficient is independent of `a` and `C2`. Since `d=lambda!=0`,

```text
ord_s Res_w(F,G)=12,
```

contradicting (3).

## 5. Conclusion

Therefore, for every position of the multiplicity-five root,

```text
boxed:
A0=(u-a)^5(u-a-1), lambda!=0, B0=0
  ==> P has an affine critical point.
```

So any putative critical-point-free source in the full translated `[5,1]`
partition must lie in the complementary branch

```text
B0=b(u-a)^2,  b!=0.
```

This reduces the remaining `[5,1]` problem to the one distinguished central
polar branch discussed after note 15.

## 6. Evidence scope

**AUTHOR-PROOF:** the packet-13 local rewrite (1), the Newton/initial-ideal
intersection calculations (4),(7), and the reduction to (9).

**EXACT-COMPUTATION-SCOPED:** the companion checker reconstructs (1) from the
literal packet-13 coefficients and verifies the exact coefficient
`[s^12]Res_w(F,G)=-12500d^4` after `C0=C1=0`.

Not established: the `b!=0` branch of the full translated `[5,1]`
partition, the lower multiplicity partitions, `r>2`, the `ell=1` q=3
residual profile, the immersed `g=1` endpoint, unrestricted JC2, or a
counterexample.
