# R27 note 16 — direct exclusion of the full sixfold opposite-face stratum

18 September 2026. **AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED.** JC2 remains
**OPEN**. Companion checker:
`check_q3_direct_sixfold_opposite_face.py`.

## Working scope

**FULL-SCOPE GOAL.** Prove unrestricted JC2 or construct a genuine
characteristic-zero polynomial Keller nonautomorphism.

**ESTABLISHED FACTS USED HERE.** In the complete normalized smallest simple
`q=3, ell=0` source cell `(u,v;r)=(2,3;2)`, note 13 gives

```text
Psi(s,u)=A+sB+s^2 C+s^3 D+s^4 E,
P=x^4 Psi(1/x,y),
lambda=b1+d0 != 0,
```

with the explicit packet-13 coefficient relations. The q=3 infinity point
contributes `27` to the projective gradient-polar intersection and the first
blowup at the opposite infinity point contributes `30`. Hence a submersion
must obtain exactly `24` additional units from the strict transforms

```text
F=Psi_u,
G=4 Psi-s Psi_s.
```

Note 14 excluded only the literal slice `A=u^6`; its attempted source
translation was correctly withdrawn because packet 13 is not translation
covariant term-by-term.

**FIRST OPEN STEP.** Treat

```text
A=(u-a)^6
```

directly in the original packet-13 family, with arbitrary `a`, using a shift
only as a local coordinate for the intersection calculation and never as a
source normalization.

## 1. A local first-jet lemma forces a double zero of B

Let `v=u-a`. More generally, if `A` has multiplicity `m>=3` at `u=a`, write

```text
A=A_m v^m+O(v^(m+1)),  A_m!=0.
```

If `B(a)!=0`, then `G_s(0,a)=3B(a)!=0`; solving `G=0` for `s` gives
`s=O(v^m)`, so

```text
F(v,s(v))=m A_m v^(m-1)+O(v^m).
```

Therefore

```text
I_(0,a)(F,G)=m-1.                                  (1)
```

If `B(a)=0` but `B'(a)!=0`, then `F_s(0,a)=B'(a)!=0`; solving `F=0`
gives

```text
s=-(m A_m/B'(a)) v^(m-1)+O(v^m).
```

For `m>=3`, the `s^2 C` terms have strictly larger order, and

```text
G(v,s(v))=(4-3m) A_m v^m+O(v^(m+1)).
```

Since `4-3m!=0`,

```text
I_(0,a)(F,G)=m.                                    (2)
```

For the sixfold face a submersion needs local intersection `24`, so (1)-(2)
force

```text
B(a)=B'(a)=0.
```

Because `deg B<=2`, necessarily

```text
B=b v^2                                             (3)
```

for some `b`, including the case `b=0`.

This lemma is independent of any source translation and will also be useful
for the remaining multiplicity partitions.

## 2. Exact local form in packet-13 coordinates

Insert `A=(u-a)^6` into the literal packet-13 coefficient relations and only
then set `u=a+v`. Define the local free coefficients `C0,C1,C2` by the first
three Taylor coefficients of `C`, and put `d=D(a)`. Direct expansion gives

```text
A = v^6,
B = b v^2,

C = C0+C1 v+C2 v^2-2 a^2 v^3+2 a v^4-2 v^5,
D = d-b v,
E = v^4-2 a v^3+3 a^2 v^2
    -(C2+2 a^3)v+(a^4+a C2-C1).                    (4)
```

The original q=3 residual scalar becomes

```text
lambda=d-a b !=0.                                   (5)
```

Equation (4) is a coordinate rewrite of the original normalized family, not a
claim that a translated source remains normalized.

Let

```text
R(s)=Res_v(F,G)=sum r_k s^k.
```

There is only one repeated root of `A`, so a critical-point-free source would
require

```text
ord_s R >=24.                                       (6)
```

If `R` vanished identically the two strict-transform polars would have a common
component, which already contradicts submersion.

## 3. Branch b=0

Here (5) gives `d!=0`. Exact elimination from (4) yields

```text
r10 = 1492992 C0^5,

r12 |_(C0=0) = -32768 C1^6,

r15 |_(C0=C1=0)
    =64 d (4 C2^3+27 d^2)^2.                       (7)
```

Thus (6) forces

```text
C0=C1=0,
C2^3=-(27/4)d^2,
```

so `C2!=0`. The next coefficient is

```text
r16=13824 C2^3 a^4 d^2.                            (8)
```

If `a!=0`, (8) already contradicts (6). If `a=0`, the relation from (7)
gives instead

```text
r18=7776 C2 d^4 !=0,                               (9)
```

again a contradiction. Hence `b=0` is impossible for every root position.

## 4. Branch b!=0

The first two coefficients are

```text
r8 = 80000 C0 b^6,

r9 |_(C0=0)=10000 b^5(-C1^2+4 b d).                (10)
```

Therefore (6) forces

```text
C0=0,
C1^2=4 b d.                                         (11)
```

The coefficient `r10` then vanishes identically. The remaining equations are
weighted homogeneous with

```text
wt(a)=2, wt(b)=7, wt(C1)=8, wt(C2)=6, wt(d)=9.
```

Choose `tau` with `tau^7=b` and write

```text
a=tau^2 z,
C1=tau^8 x,
C2=tau^6 y,
d=tau^9 x^2/4.                                     (12)
```

After removing nonzero scalar and `tau` factors, vanishing of
`r11,r12,r13,r14` is exactly the following four equations:

```text
f11 = x^3 z^2-x^2 y^2+4 x z^3-1,

f12 = 5 x^6+40 x^4 z-96 x^3 y z^2-64 x^2 y^3
      +256 x y z^3-224 y-320 z^3,

f13 = 45 x^6 y+25 x^5+160 x^4 y z+90 x^4 z^4
      +256 x^3 y^2 z^2+200 x^3 z+64 x^2 y^4
      -240 x^2 z^5-256 x y^2 z^3+960 x z^2
      +824 y^2+1920 y z^3+800 z^6,

f14 = 1026 x^7 z^2-2376 x^6 y^2-5750 x^5 y+1044 x^5 z^3
      +1760 x^4 y^2 z+8100 x^4 y z^4+8099 x^4
      +8320 x^3 y^3 z^2-6000 x^3 y z+960 x^3 z^4
      +1280 x^2 y^5+800 x^2 y^2 z^2-21600 x^2 y z^5
      +19560 x^2 z-5120 x y^3 z^3+206400 x y z^2
      +212800 x z^5+70480 y^3+206400 y^2 z^3
      +136000 y z^6-39200 z^2.                     (13)
```

Exact Groebner reduction over `Q` gives

```text
Groebner(f11,f12,f13,f14; y,x,z, grevlex) = [1].    (14)
```

Thus (13) has no complex solution. In particular the `b!=0` branch cannot
satisfy even the first four post-(11) conditions required by (6). Notice that
this contradiction is stronger than needed: it does not use the residual
inequality `lambda!=0` after the branch has reached (11).

## 5. Conclusion

Both branches are impossible, for arbitrary `a`. Therefore the complete
normalized smallest q=3 source family satisfies

```text
boxed:
lambda!=0 and A0=(u-a)^6
  ==> P has an affine critical point.                (15)
```

This repairs the scope gap left by note 14 without invoking source-translation
covariance. The **entire sixfold opposite-face multiplicity partition `[6]` is
excluded** in the smallest `q=3, ell=0` source cell.

The next highest-value target is the full `[5,1]` partition. Note 15 already
excludes the centered slice; the same local first-jet lemma forces any
high-intersection fivefold root to carry a double zero of `B`, reducing the
direct arbitrary-position calculation to the analogue of (4) with one simple
residual root. If `[5,1]` closes, move to a reusable multiplicity-four bound
for `[4,2]` and `[4,1,1]` rather than returning to finite Keller rows.

## 6. Evidence scope

**AUTHOR-PROOF:** the local first-jet intersection lemma, the direct packet-13
coordinate rewrite (4)-(5), the branch reduction, and the inference from the
24-unit polar budget.

**EXACT-COMPUTATION-SCOPED:** the resultant coefficients (7)-(10), weighted
normalization (12), reconstruction of the four polynomials (13), and the exact
unit Groebner basis (14). The checker begins from the original packet-13
sixfold specialization, verifies the local rewrite, and reconstructs every
finite equation used above.

Not established: the `[5,1]` partition away from its centered slice, the other
proper degree-six multiplicity partitions, `r>2`, the `ell=1` q=3 passport,
the immersed `g=1` endpoint, unrestricted JC2, or a counterexample.
