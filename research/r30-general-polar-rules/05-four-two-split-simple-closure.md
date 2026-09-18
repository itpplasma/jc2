# R30 note 05 — exact closure of the `[4,2]` split-simple allocation `(1,1)`

18 September 2026. **AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED.** JC2 remains **OPEN**.
Companion checker: `check_four_two_split_simple_closure.py`.

This continues notes 01 and 03 only on the split-simple quadratic-band allocation `(1,1)`. It does **not** claim a complete `[4,2]` exclusion.

## 1. Previously reduced system

On the legal split-simple locus, note 01 gives dimensionless variables `(A,T,X,Y)` with

```text
T != 0,
H := T X + 2 T + 1 != 0,
L := T(2X+1)/4 - A != 0.
```

After `Q5=0` solves uniquely for `Y`, the next three contact equations are primitive polynomials

```text
R6(A,T,X)=R7(A,T,X)=R8(A,T,X)=0.
```

Note 03 eliminates `X` pairwise and factors

```text
Res_X(R6,R7) = unit * T^22 * C^4 * G67,
Res_X(R6,R8) = unit * T^31 * C^6 * G68,
Res_X(R7,R8) = unit * T^37 * C^6 * G78,
```

where

```text
C = 8A^3+2A^2T+8A^2-4AT-8A-T^2-6T-6.
```

The same note proves that `C=0` is impossible on the legal high-contact locus. Hence every legal survivor satisfies

```text
G67=G68=G78=0.                                      (1)
```

## 2. One more exact contact coefficient

Extend the same smooth critical branch by one order. The normalized coefficient `Q9`, after substituting the same `Y=Y(A,T,X)` from `Q5=0`, has denominator `H^3`. Its primitive numerator is a polynomial

```text
R9(A,T,X)
```

with exact fingerprint

```text
total degree 14, 155 terms.                          (2)
```

A source with the required local intersection `I_c=20` must have `R9=0` in addition to (1).

Exact elimination against `R6` gives

```text
Res_X(R6,R9) = unit * T^30 * C^6 * G69,             (3)
```

where

```text
G69: total degree 33, deg_A 31, deg_T 21, 417 terms. (4)
```

Therefore every legal survivor must also satisfy

```text
G69=0.                                                (5)
```

## 3. Exact characteristic-zero projection certificate

Set

```text
U(T) = Res_A(G67,G68),
V(T) = Res_A(G67,G78),
W(T) = Res_A(G67,G69).
```

The companion checker reconstructs these **over `Z`**, not modulo a prime, by exact evaluation/interpolation and obtains

```text
deg U = 546,  ord_T U = 32,
deg V = 578,  ord_T V = 37,
deg W = 571,  ord_T W = 40.                         (6)
```

The exact polynomial gcds over `Q[T]` are

```text
deg gcd(U,V) = 117,
ord_T gcd(U,V) = 32,

gcd(U,V,W) = T^32.                                  (7)
```

This is the decisive certificate. Any common zero `(A,T)` of `G67,G68,G78,G69` makes `T` a common root of `U,V,W`; by (7) it must have `T=0`. But `T!=0` is a legal split-simple condition. Hence no legal point can satisfy the necessary contacts through `R9`.

Thus

```text
boxed: the `[4,2]` allocation `(1,1)` is excluded.   (8)
```

No numerical root finding, genericity assumption, or positive-characteristic inference is used in (7): the final gcd is reconstructed and checked exactly in characteristic zero.

## 4. Revised `[4,2]` ledger

After notes 01,03,04 and this note:

```text
closed:     (0,0), (1,0), (0,2), B0=0, (1,1);
compressed: (2,0) -> F23=F24=F25=F26=0 on b*rho*(rho^2-a)!=0;
compressed: (0,1) -> R6=R7=R8=R9=0 on its displayed legal locus.
```

The highest-value remaining work is now the two nonsplit systems only: first saturate the `(2,0)` residual system and test its next Hensel coefficient on every exact component; then do the same for the `(0,1)` four-variable system. Any exact survivor must be reconstructed in the literal packet-13 source and sent to the R28 P-only filters.

## 5. Evidence scope

**AUTHOR-PROOF:** the implication from the already established legal split-simple system to (1), the necessity of the next contact `R9=0`, the logical use of (3), and the projection argument (6)--(8).

**EXACT-COMPUTATION-SCOPED:** reconstruction/fingerprint (2), factorization (3)--(4), exact integer projection resultants (6), and exact characteristic-zero gcd certificate (7). The companion checker rebuilds all of these from the literal local family already used by note 01.

Not established: complete `[4,2]`, `[4,1,1]`, lower multiplicity partitions, `r>2`, `ell=1`, the immersed endpoint, unrestricted JC2, or a counterexample.
