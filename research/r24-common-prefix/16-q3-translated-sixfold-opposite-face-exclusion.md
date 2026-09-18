# R27 note 16 — exclude the full translated sixfold opposite-face stratum

18 September 2026. **AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED.** JC2 remains
**OPEN**. Companion checker: `check_q3_translated_sixfold_opposite_face.py`.

## Working scope

**FULL-SCOPE GOAL.** Prove unrestricted JC2 or construct a genuine
characteristic-zero polynomial Keller nonautomorphism.

**ESTABLISHED FACTS USED HERE.** In the complete normalized smallest simple
`q=3, ell=0` source cell `(u,v;r)=(2,3;2)`, packet 13 gives the complete source
family and shows that a submersion must acquire exactly `24` extra units of
strict-transform gradient-polar intersection at the opposite infinity point.
Packet 14 excludes only the centered slice `A0=u^6`; its attempted source
translation was correctly withdrawn because packet 13's coefficient relations
are not translation-covariant term by term.

**FIRST OPEN STEP.** Handle root position without translating the source. Treat

```text
A0(u)=(u-a)^6
```

directly in packet-13 coordinates.

**FAILURE CRITERION.** Any exact parameter choice with `lambda!=0` and
`ord_s Res_u(Psi_u,4Psi-sPsi_s)>=24` would refute the exclusion and must be
sent to the R28 generic-time filter.

## 1. Localize at the actual repeated root

Write

```text
v=u-a.
```

At `s=0` the strict-transform polars are `A0'(u)` and `4A0(u)`, so their only
common point is `v=0`. Let

```text
B0=b0+b1 u+b2 u^2.
```

If `B0(a)!=0`, then `G=4Psi-sPsi_s=0` solves as `s=O(v^6)` and
`F=Psi_u=6v^5+O(v^6)`, so the local intersection is `5`. If `B0(a)=0` but
`B0'(a)!=0`, then `F=0` solves as

```text
s=-(6/B0'(a))v^5+O(v^6),
```

and substitution in `G` gives

```text
G=-14v^6+O(v^7),
```

so the local intersection is `6`. Neither can supply the required `24`.
Therefore a putative submersion necessarily has

```text
B0(a)=B0'(a)=0.
```

Since `deg B0<=2`, write

```text
B0=b v^2,
b2=b,
b1=-2ab,
b0=a^2b.                                          (1)
```

Now reparameterize the free local coefficients of `C0` by `C0,C1,C2` and put
`D0=d0-ab`. Direct substitution in packet 13's complete family gives exactly

```text
Psi = v^6
    + s b v^2
    + s^2 [C0+C1 v+C2 v^2-2a^2 v^3+2a v^4-2v^5]
    + s^3 [D0-bv]
    + s^4 [v^4-2a v^3+3a^2 v^2
            +(-C2-2a^3)v+(-C1+aC2+a^4)].             (2)
```

The change from the original `c0,c1,c2` is triangular and invertible:

```text
c2=C2+38a^3,
c1=C1-2aC2-24a^4,
c0=C0-aC1+a^2C2+6a^5.                                (3)
```

Most importantly the q=3 residual scalar is

```text
lambda=b1+d0=D0-ab !=0.                              (4)
```

No source translation or covariance assumption has been used.

## 2. Exact strict-transform resultant

Set

```text
F=Psi_v,
G=4Psi-sPsi_s,
R(s)=Res_v(F,G)=sum r_k s^k.
```

A critical-point-free source would require

```text
ord_s R >=24.                                        (5)
```

The companion checker computes `R` directly from (2).

### 2a. Branch `b=0`

Here (4) says `D0!=0`. The selected coefficients are

```text
r10 = 1492992 C0^5,
r12 |_(C0=0) = -32768 C1^6,
r15 |_(C0=C1=0) = 64 D0 (4C2^3+27D0^2)^2,
r16 |_(C0=C1=0) = 13824 C2^3 D0^2 a^4.              (6)
```

Thus (5) forces `C0=C1=0` and

```text
C2^3=-(27/4)D0^2.                                    (7)
```

If `a!=0`, then `C2 D0 a!=0` and `r16!=0`, contradiction. If `a=0`, the next
coefficient is

```text
r18=256 C2(2C2^6+21C2^3D0^2+81D0^4),                (8)
```

which becomes `7776 C2 D0^4!=0` under (7). Hence `b=0` is impossible for every
root position `a`.

### 2b. Branch `b!=0`

The first two coefficients are

```text
r8 = 80000 C0 b^6,
r9 |_(C0=0) = 10000 b^5(4D0 b-C1^2).                 (9)
```

Therefore

```text
C0=0,
C1^2=4D0 b.                                          (10)
```

If `D0=0`, then `C1=0` and the checker gives

```text
r11=10000 b^7!=0,                                    (11)
```

contradicting (5). Thus `D0!=0`, hence also `C1!=0`.

Put

```text
rho=C1/(2b),   so D0=b rho^2,
rho!=0.
```

Introduce dimensionless variables

```text
a=A rho^2,
b=B rho^7,
C2=Y rho^6.                                          (12)
```

Here `B!=0`. After (9)-(12), the necessary vanishings `r11=r12=r13=r14=0`
reduce, after division by explicit nonzero scalar powers of `B` and `rho`, to
four polynomials

```text
E11(A,B,Y)=E12(A,B,Y)=E13(A,B,Y)=E14(A,B,Y)=0.        (13)
```

The normalizing factors are respectively

```text
r11 = -10000 B^5 rho^49 E11,
r12 =   8000 B^4 rho^48 E12,
r13 =   1200 B^3 rho^47 E13,
r14 =     32 B^2 rho^46 E14.                         (14)
```

For reference the first two are

```text
E11 = 8A^3B+8A^2B-B^2-4Y^2,

E12 = 10A^3B^2-16A^3BY+24A^2BY-20AB^2
      +7B^2Y-10B^2+8Y^3.                             (15)
```

`E13,E14` are reconstructed directly from the resultant by the checker rather
than copied as long hand expressions.

Exact Groebner reduction over `Q[A,B,Y]`, grevlex with variable order
`Y,B,A`, gives a basis containing

```text
B^3.                                                  (16)
```

Equivalently `B^3` reduces to zero modulo `(E11,E12,E13,E14)`. Hence every
common zero of (13) has `B=0`, contradicting the branch hypothesis `B!=0`.

So the `b!=0` branch is also impossible.

## 3. Conclusion

Both branches contradict the required order 24. Therefore

```text
boxed:
lambda!=0 and A0=(u-a)^6 for arbitrary a in C
  ==> P has an affine critical point.
```

This closes the **entire sixfold opposite-face partition**, including the
translated slices that packets 14-15 correctly left open. The proof does not
translate the source; it localizes at the actual repeated root and retains the
position parameter throughout the packet-13 coefficient relations.

The next highest-value target is the full translated `[5,1]` partition
`A0=(u-alpha)^5(u-beta)`, `alpha!=beta`. The same localization removes the
false covariance issue: first force a double zero of `B0` at the multiplicity-
five root, retain the root position and separation in the induced local
`C0,D0,E0` bands, then test the strict-transform resultant. A reusable local
multiplicity-four bound remains the preferred continuation if `[5,1]` does not
collapse comparably.

## 4. Evidence scope

**AUTHOR-PROOF:** the local intersection deductions forcing (1), the exact
reparameterization (2)-(4), the branch decomposition, and the inference from
(16) to contradiction.

**EXACT-COMPUTATION-SCOPED:** the resultant coefficients (6),(8)-(11), the
normalizations (14), and the Groebner certificate (16). The checker derives the
local family from packet 13's literal coefficient relations before computing
the resultant.

Not established: the full translated `[5,1]` partition, the lower repeated-root
partitions, `r>2`, the `ell=1` q=3 passport, the immersed `g=1` endpoint,
unrestricted JC2, or a counterexample.
