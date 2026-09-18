# R30 note 03 — exact compression of the remaining `[4,2]` allocations

18 September 2026. **AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED.** JC2 remains **OPEN**.
Companion checker: `check_four_two_open_allocation_compression.py`.

FULL-SCOPE GOAL: prove unrestricted two-dimensional complex JC or construct a genuine characteristic-zero polynomial Keller nonautomorphism.

ESTABLISHED FACTS USED HERE: packet 13 reduces the smallest normalized `q=3, ell=0, r=2` source to a degree-six opposite face with exactly `24` extra strict-transform polar units required at the opposite infinity point. R30 note 01 gives the complete quadratic-band allocation ledger for `[4,2]`. The allocations `(0,0)`, `(1,0)`, `(0,2)` and `B0=0` are already below budget. The only live allocations are `(2,0)`, `(0,1)` and `(1,1)`.

FIRST OPEN STEP: compress the audited `C0=0` chart inside `(2,0)` without dropping the branch at chart infinity, and sharpen the generic split-simple `(1,1)` system.

FAILURE CRITERION: any asserted local bound must include every Newton branch. Any exact legal parameter point surviving the necessary systems below is a survivor, not a contradiction, and must be reconstructed rather than discarded.

## 1. Allocation `(2,0)`: branch-complete `C0=0` reduction

Normalize the root separation to one and localize at the fourfold root:

```text
A=v^4(v-1)^2,
B=b v^2,                    b != 0,
C0=0.
```

Write the remaining packet-13 local coefficients as

```text
C=C1 v+C2 v^2+(-2a^2-4a-2)v^3+(2a+4)v^4-2v^5,
D=D0-bv,
E=(-C1+aC2+a^4-a^2)
  +(-C2-2a^3-2a^2)v
  +(3a^2+4a+1)v^2+(-2a-2)v^3+v^4.
```

For

```text
F=Psi_v,       G=4Psi-s Psi_s,
```

the Newton polygon has two distinct charts. This is exactly the chart that the independent R29 audit showed cannot be represented solely by `s=v^2 z`.

### 1.1 Ramified chart

Put `s=z v^2`. Then

```text
v^-3 F |_(v=0) = 2(bz+2),
v^-4 G |_(v=0) = 3bz+4.
```

The `G`-branch has `z=-4/(3b)`, where the normalized `F` value is `4/3`. Hence this branch contributes exactly

```text
3.                                                     (1)
```

### 1.2 Linear chart

Put `v=s w`. Before imposing exceptional contact, the first forms are

```text
s^-2 F |_(s=0) = 2b w+C1,
s^-3 G |_(s=0) = 3b w^2+2C1 w+D0.                    (2)
```

Their resultant is a nonzero scalar multiple of

```text
C1^2-4bD0.                                             (3)
```

Thus the generic `C0=0` stratum has two transverse linear branches, each contributing two, and therefore

```text
I_a = 3+2+2 = 7.                                      (4)
```

High contact is possible only on

```text
C1^2=4bD0.                                             (5)
```

Write

```text
C1=2b rho,
D0=b rho^2.                                            (6)
```

This parametrization is exact over `C`.

### 1.3 The rho=0 exceptional branch

If `rho=0`, then `C1=D0=0`. The linear chart splits further. One branch is exactly `v=0`; there

```text
F(s,0)=-b s^3+O(s^4),
```

so it contributes `3`. For the remaining branch put `v=s^2 z`; the first forms are

```text
s^-3 F |_(s=0)=b(2z-1),
s^-5 G |_(s=0)=b z(3z-1).
```

The finite branch `z=1/3` contributes another `3`. Together with the ramified branch (1),

```text
rho=0  ==>  I_a=9.                                    (7)
```

At the separate double root `B` is nonzero, hence the R30 first-band rule gives `I_c=1`. Thus this subbranch has total `10<24` and is closed.

### 1.4 The rho!=0 Hensel branch

Assume `rho!=0`. In the linear chart write

```text
F=s^2 K(s,w),
G=s^3 H(s,w).
```

Using (6),

```text
K(0,w)=2b(w+rho),
H(0,w)=b(w+rho)(3w+rho).                              (8)
```

The root `w=-rho/3` is transverse and contributes `2`. At the shared root `w=-rho`, `H_w=-2b rho!=0`, so there is one Hensel branch `w_*(s)` with `H(s,w_*(s))=0`. Put

```text
nu=ord_s K(s,w_*(s)).
```

Including all three charts gives the branch-complete formula

```text
boxed: I_a = 7+nu.                                    (9)
```

The separate double root contributes `1`, so a critical-point-free source would need

```text
nu=16.                                                (10)
```

The packet-13 leakage scalar on this allocation is

```text
lambda=b(rho^2-a),                                    (11)
```

so the legal high-contact locus has

```text
b*rho*(rho^2-a) != 0.                                 (12)
```

## 2. First exact contact eliminations for `(2,0)`

The first two coefficients of `K(s,w_*(s))` vanish identically. The first nontrivial numerator is

```text
P2 =
 4 C2^2 rho^2 +16 C2 rho^4
 -8 a^3 b rho -8 a^2 b rho^3 -8 a^2 b rho
 -16 a b rho^3 +b^2 -8 b rho^5 +16 rho^6.            (13)
```

Let `Pn` denote the primitive numerator of the coefficient of `s^n`, reconstructed directly from the Hensel recursion. A branch satisfying (10) must in particular have

```text
P2=P3=P4=P5=P6=0.                                     (14)
```

Eliminating the single remaining local coefficient `C2` against `P2` gives

```text
Res_C2(P2,P3) = unit * b^2 rho^4  * F23(a,b,rho),
Res_C2(P2,P4) = unit * b^2 rho^8  * F24(a,b,rho),
Res_C2(P2,P5) = unit * b^2 rho^10 * F25(a,b,rho),
Res_C2(P2,P6) = unit * b^2 rho^12 * F26(a,b,rho).      (15)
```

The primitive residual factors have exact fingerprints

```text
F23: total degree 16,  64 terms,
F24: total degree 22, 165 terms,
F25: total degree 28, 306 terms,
F26: total degree 34, 514 terms.                       (16)
```

Every pair among `F23,F24,F25,F26` is coprime over `Q[a,b,rho]`. Hence the omitted `C0=0` chart is no longer an unstructured local problem: after five necessary contacts it is the explicit algebraic system

```text
F23=F24=F25=F26=0,
b*rho*(rho^2-a)!=0,                                   (17)
```

with `C2` recovered from `P2=0`. No emptiness claim is made here.

## 3. Allocation `(1,1)`: remove the common cubic resultant component

R30 note 01 reduces the generic split-simple allocation, after solving `Q5=0` for `Y`, to

```text
R6(A,T,X)=R7(A,T,X)=R8(A,T,X)=0,                     (18)
```

on the legal locus

```text
T!=0,
H:=TX+2T+1!=0,
L:=T(2X+1)/4-A!=0.                                    (19)
```

Exact elimination of `X` reveals a common plane component which must be handled before any generic resultant inference. Define

```text
C(A,T)=8A^3+2A^2T+8A^2-4AT-8A-T^2-6T-6.             (20)
```

Then

```text
Res_X(R6,R7)=unit*T^22*C^4*G67,
Res_X(R6,R8)=unit*T^31*C^6*G68,
Res_X(R7,R8)=unit*T^37*C^6*G78.                       (21)
```

The residual plane factors have fingerprints

```text
G67: total degree 24, deg_A 22, deg_T 15, 213 terms,
G68: total degree 31, deg_A 31, deg_T 20, 376 terms,
G78: total degree 34, deg_A 32, deg_T 21, 420 terms.  (22)
```

They are pairwise coprime.

The common cubic `C=0` is not a genuine legal survivor. On `C=0`, the degree-two subresultant of `(R6,R7)` is

```text
unit*T^17*F67(A,T)*H^2,
```

while the degree-two subresultant of `(R6,R8)` is

```text
unit*T^26*F68(A,T)*H^2.                               (23)
```

After removing only powers of the legal nonzero `T`, exact elimination gives

```text
gcd_T(Res_A(C,F67), Res_A(C,F68))=1.                  (24)
```

Therefore there is no point with `C=F67=F68=0`. At any hypothetical triple common zero on `C=0`, at least one of the two degree-two subresultants in (23) is nonzero apart from `H^2`; the common root must then satisfy `H=0`, contradicting (19).

Thus

```text
boxed: C=0 is impossible on the legal split-simple high-contact locus.} (25)
```

Every legal solution of (18) must instead satisfy

```text
G67=G68=G78=0.                                        (26)
```

Since the `Gij` are pairwise coprime, the split-simple problem is now zero-dimensional in the plane `(A,T)` before reconstructing `X`. This is an exact finite candidate set, not a proof that the set is empty.

## 4. Revised `[4,2]` frontier

The allocation ledger now reads:

```text
closed: (0,0), (1,0), (0,2), B0=0;
compressed: (2,0) -> exact system (17);
open: (0,1);
compressed: (1,1) -> zero-dimensional plane system (26).       (27)
```

The highest-value next steps are therefore:

1. saturate `(17)` by `b*rho*(rho^2-a)` and test the next Hensel coefficients on every exact component;
2. solve the finite plane set `(26)` exactly and reconstruct `X,Y`, rejecting only by the legal factors in (19) or a later contact coefficient;
3. derive the analogous smooth-double-root reduction for the sole uncompressed allocation `(0,1)`.

A complete `[4,2]` exclusion is **not** claimed.

## 5. Evidence scope

**AUTHOR-PROOF:** the branch-complete Newton decomposition (1)--(12), the local intersection formula (9), the global budget implication (10), and the logical use of the resultant/subresultant certificates.

**EXACT-COMPUTATION-SCOPED:** the Hensel numerator (13), resultant factorizations and fingerprints (15)--(16), pairwise coprimality, the split-simple factorizations (21)--(22), the subresultant reductions (23), and the elimination gcd (24). The companion checker reconstructs these from the literal packet-13 local family and from the already checked R30 note-01 `R6,R7,R8` polynomials.

Not established: complete `[4,2]`, `[4,1,1]`, lower multiplicity partitions, `r>2`, `ell=1`, the immersed endpoint, unrestricted JC2, or a counterexample.
