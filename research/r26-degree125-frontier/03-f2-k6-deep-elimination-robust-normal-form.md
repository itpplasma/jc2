# R26 — corrected K6 kills the deep branch; robust cusp normal form

18 September 2026. **AUTHOR-PROOF + exact scoped checker.** Terminal verdict: **OPEN**.

This note continues directly from `02-f2-primary-attachment-k5-k7.md`. A short literal depth-six calculation removes the remaining “deep” double-root channel. Consequently every double root is robust, so the global source factorization strengthens to

```text
P14=r^2 h,
P13=r s,
deg h<=3,
deg s<=7.
```

The corrected `Q19` and first `Q18` residues then collapse to a two-polynomial cusp system whose only common root is the common-power value. This replaces the four-stratum frontier of note 02 by only two root partitions with explicit radical congruences.

## 1. Deep K5 survivor is impossible already at `Q19`

At a double root `rho` write local parameter `z=w-rho` and

```text
r=r2 z^2+...,
A=ord(P14),
B=ord(P13),
C=ord(P12).
```

After K5 and the tuned K7 exclusion, the only unresolved non-robust channel was

```text
D: A>=6, B=1, C>=1.
```

For depths `d>=5` the corrected literal dictionary is

```text
a_d=P_{15-d}/(lambda_P w r^3),
b_d=Q_{25-d}/(lambda_Q w r^5).
```

At depth six the common-power coefficient is

```text
b6=[T^6](1+a1 T+a2 T^2+...)^(5/3).
```

It contains

```text
-(5/81) a2^3.
```

On the deep cell,

```text
ord(a1)=A-6 >=0,
ord(a2)=1-6=-5,
ord(a3)=C-6 >=-5,
ord(a4)>=-6,
ord(a5),ord(a6)>=-6.
```

The literal prefactor `w r^5` contributes order `10` because `rho!=0`. Every monomial in `b6` other than `a2^3` therefore contributes order strictly greater than `-5`, whereas

```text
ord(w r^5 a2^3)=10-15=-5.
```

Its exact coefficient is

```text
boxed:
 -5 rho lambda_Q q1^3
 /(81 lambda_P^3 r2^4),
```

where `P13=q1 z+...`; all displayed guards are nonzero.

The transported depth-five resonance contributes at depth six

```text
-eta/(3 w r) * (4/3)a1
```

inside the normalized `B` series, hence after multiplying by `lambda_Q w r^5` it is proportional to

```text
r P14,
```

of local order at least `8`. It cannot cancel the pole.

Thus `Q19` would be Laurent with an unavoidable `z^-5` term. The deep branch is impossible.

Combining this with note 02:

```text
Tuned: killed at Q18.
Deep : killed already at Q19.
```

Therefore **every double root is robust**:

```text
ord(P14)>=4,
ord(P13)>=2.
```

## 2. Global factorization is now uniform

At simple roots, K3/K4 gave

```text
ord(P14)>=2,
ord(P13)>=1.
```

At double roots the robust conclusion gives exactly the multiplicities needed for

```text
r^2 | P14,
r   | P13.
```

Write

```text
P14=r^2 h,
P13=r s.
```

The first-edge weight lines give the ordinary degree bounds

```text
deg P14<=11,
deg P13<=11.
```

Since `deg r=4`,

```text
boxed:
deg h<=3,
deg s<=7.
```

The only possible quartic root partitions remain

```text
[2,2]
```

or

```text
[2,1,1],
```

but there is no longer any local R/D decoration.

## 3. Exact robust `Q19` and `Q18` root residues

Substitute

```text
P14=r^2 h,
P13=r s
```

into the corrected literal depth-six and depth-seven formulas, keeping the depth-five resonance free.

The complete `Q19` expression has denominator exactly one power of `r`. Modulo `r`, its numerator is a nonzero scalar/unit multiple of

```text
F6 =
 729 lambda_P^4 P12^2
-486 lambda_P^3 P12 s h
+108 lambda_P^2 P12 h^3
- 81 lambda_P^3 s^3
+162 lambda_P^2 s^2 h^2
- 63 lambda_P s h^4
+  7 h^6.
```

The complete `Q18` expression has denominator `r^2`. Reducing its numerator modulo `r` gives a nonzero scalar/unit multiple of

```text
F7 =
 729 lambda_P^4 P12^2 h
+729 lambda_P^4 P12 s^2
-972 lambda_P^3 P12 s h^2
+189 lambda_P^2 P12 h^4
-324 lambda_P^3 s^3 h
+378 lambda_P^2 s^2 h^3
-126 lambda_P s h^5
+ 13 h^7.
```

Polynomiality therefore forces

```text
r | F6,
r | F7.
```

Only this first `Q18` residue is used here; the remaining `r^2` layer may still contain `P11` and is deliberately left for the next producer.

## 4. Cusp normal form and unique common root

Define

```text
U = 3 lambda_P s - h^2,
V = 27 lambda_P^2 P12 - h^3,
W = V - 3 h U.
```

Direct expansion gives the exact identities

```text
boxed: F6 = W^2 - 3 U^3,
```

```text
boxed: F7 = h F6 + 3 U^2 W.
```

At any root `alpha` of `r`, polynomiality of `Q19,Q18` gives

```text
F6(alpha)=F7(alpha)=0.
```

Then

```text
3 U(alpha)^2 W(alpha)=0.
```

If `U(alpha)=0`, the first equation gives `W(alpha)=0`; if `W(alpha)=0`, the first equation gives `U(alpha)=0`. Hence in either case

```text
U(alpha)=W(alpha)=V(alpha)=0.
```

Equivalently, the exact resultants are

```text
Res_V(F6,F7)=-27 U^7,
Res_U(F6,F7)=-81 V^7
```

in the `(U,V)` normal form.

Let

```text
sigma=rad(r)
```

be the squarefree radical of the quartic. Since every root of `r` is nonzero and the preceding argument holds at every root,

```text
boxed:
sigma | 3 lambda_P s - h^2,
```

```text
boxed:
sigma | 27 lambda_P^2 P12 - h^3.
```

These are global original-source congruences, not carrier conditions.

## 5. New frontier

The four decorated strata `RR,DR,Rss,Dss` from note 02 are superseded. Only two root partitions remain:

```text
S22 : r has multiplicities [2,2],       deg sigma=2,
S211: r has multiplicities [2,1,1],     deg sigma=3.
```

Both satisfy

```text
P14=r^2 h,        deg h<=3,
P13=r s,          deg s<=7,
sigma | 3 lambda_P s-h^2,
sigma | 27 lambda_P^2 P12-h^3.
```

The next exact attack is now the **second `Q18` layer**. After imposing these two radical congruences, divide the full corrected `Q18` numerator by one copy of `r` and reduce again modulo `r`. That residue contains the first derivative/Hermite information and the `P11` coupling. Compute it separately for `S22` and `S211`; either it gives an exact obstruction, or it determines the remaining Hermite jets and exposes the next source row.

This is a smaller and more faithful target than a generic carrier sweep or a raw high-dimensional Groebner system.

The checker `check_f2_k6_robust_normal_form.py` replays the depth-six pole, the corrected depth-six/depth-seven root residues, the cusp identities, and their resultants. The repository-wide gate has not been run through the GitHub-only connector, so this remains **AUTHOR-PROOF**, not `PROVED HERE`.

No polynomial inverse or Keller counterexample has been produced. JC2 remains **OPEN**.
