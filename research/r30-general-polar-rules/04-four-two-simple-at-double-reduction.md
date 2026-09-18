# R30 note 04 — `[4,2]` allocation `(0,1)` smooth-double-root reduction

18 September 2026. **AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED.** JC2 remains **OPEN**.
Companion checker: `check_four_two_simple_at_double.py`.

This treats the only `[4,2]` quadratic-band allocation left uncompressed by R30 notes 01 and 03: `B0` is nonzero at the fourfold root and has a simple zero at the separate double root. It does not claim a complete `[4,2]` exclusion.

## 1. Local family

Normalize the root separation to one. At the double root put `t=u-c`, so the fourfold root is `t=-1` and

```text
A=t^2(t+1)^4.
```

Write the quadratic first band as

```text
B=b t(t-j),                                            (1)
```

where

```text
b != 0,   j != 0,   j != -1.                          (2)
```

The first condition says the zero at the double root is simple; the second prevents the other zero from coinciding with the double root; the third is precisely `B(a)!=0` at the fourfold root.

The literal packet-13 local family is

```text
Psi=A+sB+s^2 C+s^3(D0-bt)+s^4 E,

C=C0+C1 t+C2 t^2+(-2a^2+4a-6)t^3+(2a-6)t^4-2t^5,

E=(-C1+C2a+C2+a^4+4a^3+2)
  +(-C2-2a^3-2a^2+2a-2)t
  +(3a^2-2a+1)t^2+(-2a+2)t^3+t^4.                    (3)
```

Since `F=Psi_t` has

```text
F_t(0,0)=2 !=0,
```

the double-root polar has one smooth critical graph `t=t(s)`. Therefore its local contribution is exactly

```text
I_c=ord_s G(s,t(s)),   G=4Psi-s Psi_s.                (4)
```

At the fourfold root `B(a)!=0`, so the R30 first-band rule gives

```text
I_a=3.                                                (5)
```

A critical-point-free source must therefore have

```text
I_c=21.                                               (6)
```

## 2. First forced contacts

Exact implicit expansion of (4) gives

```text
g2=(4C0-b^2 j^2)/2,
```

hence

```text
C0=b^2 j^2/4.                                         (7)
```

The next coefficient is

```text
g3=(2C1 b j+4D0+2b^3j^3+b^3j^2)/4,
```

so high contact also forces

```text
D0=-C1 b j/2-b^3j^2(2j+1)/4.                         (8)
```

As expected from the branch Euler identity at `M=4`,

```text
g4=0.                                                 (9)
```

Thus (6) requires, in particular,

```text
g5=g6=g7=g8=g9=0.                                    (10)
```

## 3. Dimensionless variables and the first exceptional divisor

On the legal locus (2), put

```text
q=b^2 j^2,
u=1/j,
x=C1.                                                 (11)
```

Then `q*u!=0` and `u!=-1`. After (7)--(8), divide only the explicit legal factor `b` from odd-index coefficients. The coefficient `g5` is linear in `C2`; its `C2` coefficient is a nonzero scalar multiple of

```text
H=q u+3q+x+1.                                         (12)
```

### 3a. Exceptional branch H=0

On `H=0`,

```text
x=-1-3q-qu.                                           (13)
```

Then `g5=0` determines `u`:

```text
u=(-8a^3-2a^2q-8a^2+4aq+8a+q^2+6q+4)/2.             (14)
```

Substitute (13)--(14) into the primitive numerators of `g6,g7,g8,g9`, calling the resulting polynomials

```text
E6(a,q,C2), E7(a,q,C2), E8(a,q,C2), E9(a,q,C2).
```

Their exact pairwise eliminations against `E6` have the form

```text
Res_C2(E6,E7)=unit*q*J67(a,q),
Res_C2(E6,E8)=unit*q*J68(a,q),
Res_C2(E6,E9)=unit*q*J69(a,q),                         (15)
```

with fingerprints

```text
J67: total degree 13, deg_a 12, deg_q 11,  94 terms,
J68: total degree 22, deg_a 18, deg_q 18, 215 terms,
J69: total degree 28, deg_a 24, deg_q 22, 353 terms.  (16)
```

Eliminating `a` gives the compact certificate

```text
gcd_q(
  Res_a(J67,J68),
  Res_a(J67,J69)
)=q^15.                                                (17)
```

But `q!=0` by (2),(11). Hence

```text
boxed: H=0 is impossible for a branch reaching g6=...=g9=0.} (18)
```

This removes the first exceptional leading-coefficient stratum exactly.

### 3b. Generic branch H!=0

Now `g5=0` uniquely determines `C2`. In the variables (11), write

```text
R0=
 -8a^3-2a^2q-8a^2+4aq+8a
 +2q^2u^3+24q^2u^2+78q^2u+73q^2
 +4qu^2x+4qu^2+36qux+12qu+60qx-6q
 +2ux^2+4ux+12x^2-8.
```

Then

```text
C2=R0/(4H).                                            (19)
```

Substitution into `g6,g7,g8,g9`, after clearing only powers of the explicitly nonzero `H` and `u`, gives four primitive polynomials

```text
R6(a,q,u,x)=R7(a,q,u,x)=R8(a,q,u,x)=R9(a,q,u,x)=0.    (20)
```

Their exact fingerprints are

```text
R6: total degree 11, 142 terms,
R7: total degree 12, 212 terms,
R8: total degree 16, 515 terms,
R9: total degree 16, 699 terms.                        (21)
```

Every pair is coprime in `Q[a,q,u,x]`.

The packet-13 leakage scalar satisfies

```text
4u lambda/b =
 -(2x+2q+qu+4au+4u+4),                               (22)
```

so the legal generic system is (20) together with

```text
q*u*(u+1)*H*(2x+2q+qu+4au+4u+4) != 0.                (23)
```

No emptiness claim is made for (20).

## 4. Consequence for `[4,2]`

After notes 01,03,04 the exact allocation ledger is now

```text
closed:     (0,0), (1,0), (0,2), B0=0;
compressed: (2,0) -> note-03 system F23=F24=F25=F26=0;
compressed: (0,1) -> generic system (20), H=0 excluded;
compressed: (1,1) -> note-03 zero-dimensional plane system G67=G68=G78=0. (24)
```

Thus every still-possible `[4,2]` source is contained in one of three explicit exact algebraic systems. There is no longer an unclassified quadratic-band allocation or a missing local chart.

The next highest-value calculation is the finite split-simple plane set from note 03, followed by saturation of the `(2,0)` and `(0,1)` systems by their displayed legal factors. An exact survivor must be reconstructed in the literal packet-13 source and sent to the R28 P-only filters; it is not a Keller counterexample merely by surviving these necessary conditions.

## 5. Evidence scope

**AUTHOR-PROOF:** smooth-branch reduction (4), budget (5)--(6), the legal variable changes, and the logical use of the exact eliminations.

**EXACT-COMPUTATION-SCOPED:** coefficients (7)--(9), exceptional reduction (13)--(17), generic solution (19), fingerprints/coprimality (21), and leakage identity (22). The companion checker reconstructs all coefficients from (3) by exact formal implicit expansion.

Not established: complete `[4,2]`, `[4,1,1]`, lower partitions, `r>2`, `ell=1`, the immersed endpoint, unrestricted JC2, or a counterexample.
