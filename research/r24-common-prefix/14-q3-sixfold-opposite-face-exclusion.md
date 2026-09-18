# R27 packet 14 — exclude the sixfold opposite-face root at the normalized opposite origin

18 September 2026. **AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED.** JC2 remains
**OPEN**. Companion checker: `check_q3_sixfold_opposite_face.py`.

Packet 13 proved that a critical-point-free source in the complete normalized
smallest simple-root `q=3, ell=0` cell must lie on the discriminant of the
opposite degree-six face polynomial `A0`. This packet removes the most
singular stratum:

```text
A0(u)=(u-alpha)^6.
```

Thus concentrating all six opposite-face roots at one point does not supply
the missing 24 units of projective polar intersection.

## 1. Exact stratum treated here

Use the complete normalized source family of packet 13,

```text
Psi(s,u)=A0+s B0+s^2 C0+s^3 D0+s^4 E0,
P=x^4 Psi(1/x,y),
lambda=b1+d0 != 0.
```

This packet treats the **literal normalized stratum**

```text
A0=u^6,
B0=b0+b1 u+b2 u^2,
C0=c0+c1 u+c2 u^2-2u^5,
D0=d0-b2 u,
E0=u^4-c2 u-c1.                                      (1)
```

No source translation is used. A translation `y -> y+alpha` preserves the
outer rectangle and Keller property, but it does not preserve packet 13's
coefficient normal form term-by-term; in particular the transformed
`C0,E0` relations change. Therefore the computation below must **not** be
promoted from `A0=u^6` to the whole family `A0=(u-alpha)^6` without a
separate covariance/re-normalization lemma. This scope correction was made
before the result was consumed further.

## 2. The strict-transform polar resultant

At the opposite infinity point packet 13 reduces the strict transforms of the
two gradient polars to

```text
F=Psi_u,
G=4 Psi-s Psi_s.                                     (2)
```

Put

```text
R(s)=Res_u(F,G)=sum r_k s^k.
```

The first blowup already contributes 30 to the projective polar intersection,
whereas the other q=3 infinity point contributes 27. A submersion has no affine
polar intersection, so Bezout forces the strict-transform contribution at the
opposite point to be exactly 24. Equivalently,

```text
ord_s R >= 24.                                       (3)
```

The resultant has degree at most 24; only the vanishing in (3) is used below.

Exact elimination from (1)-(2) gives the following selected coefficients:

```text
r5 = 11337408 b0^5,

r6 |_(b0=0) = -537824 b1^6.                          (4)
```

Hence (3) forces

```text
b0=b1=0,
lambda=d0 !=0.                                       (5)
```

The next useful coefficient is

```text
r8 |_(b0=b1=0) = 80000 b2^6 c0.                     (6)
```

There are two cases.

## 3. Case b2=0

With `b0=b1=b2=0`, exact elimination gives

```text
r10 = 1492992 c0^5.
```

Thus `c0=0`. Then

```text
r12 = -32768 c1^6,
```

so `c1=0`. The next two selected coefficients become

```text
r15 = 64 d0 (4 c2^3+27 d0^2)^2,                    (7)

r18 = 256 c2
      (2 c2^6+21 c2^3 d0^2+81 d0^4).               (8)
```

If `r15=0`, then

```text
c2^3=-(27/4)d0^2.
```

Since `d0!=0`, also `c2!=0`, and substitution into (8) gives

```text
r18 = 256 c2 * (243/8) d0^4 !=0,
```

contradicting (3).

## 4. Case b2!=0

Equation (6) gives `c0=0`. The coefficient `r9` then reduces to a nonzero
constant times

```text
b2^5(4 b2 d0-c1^2).
```

Thus

```text
c1^2=4 b2 d0.                                        (9)
```

Here `c1!=0`. Substitute `b2=c1^2/(4d0)`. The next three relevant
coefficients are nonzero scalar multiples of

```text
r11: c1^8 (c1^6+256 c2^2 d0^4),                     (10)

r12: c1^6 (7 c1^6 c2+512 c2^3 d0^4-640 d0^6),       (11)

r13: c1^4 (103 c1^6 c2^2
            +800 c1^3 d0^4
            +2048 c2^4 d0^4
            +23040 c2 d0^6).                         (12)
```

Vanishing of (10) gives

```text
c1^6=-256 c2^2 d0^4.                                 (13)
```

Using (13), equation (11) gives

```text
c2^3=-(1/2)d0^2.                                     (14)
```

Substitute (13)-(14) into (12). It reduces to a nonzero scalar multiple of

```text
c1^4 d0^4 (c1^3+44 c2 d0^2),
```

so

```text
c1^3=-44 c2 d0^2.                                    (15)
```

Squaring (15) gives

```text
c1^6=1936 c2^2 d0^4,
```

contradicting (13), since `c2 d0!=0`.

Both cases are impossible.

## 5. Conclusion

Therefore the complete normalized smallest q=3 source family satisfies, at
the exact stratum treated here,

```text
boxed:
lambda!=0 and A0=u^6
  ==> P has an affine critical point.
```

This excludes the sixfold root **at the normalized opposite origin**. The
translated sixfold strata `A0=(u-alpha)^6`, `alpha!=0`, remain open until
a covariance/re-normalization lemma or a direct alpha-dependent elimination is
proved. Packet 13 still excludes the squarefree branch.

The next highest-value step is to obtain a local upper bound for the extra
strict-transform polar intersection contributed by a root of multiplicity
`m<6`, keeping track of the low-degree bands `B0,D0`. If the total over
all repeated roots is always below 24, packet 13's entire smallest q=3 source
cell closes.

## 6. Scope

**AUTHOR-PROOF:** the two resultant case splits and contradiction for the
literal normalized stratum `A0=u^6`.

**EXACT-COMPUTATION-SCOPED:** the companion checker computes the resultant from
(1)-(2), verifies the selected coefficient identities, and checks both
algebraic contradictions.

Not established: translated sixfold roots `A0=(u-alpha)^6` with
`alpha!=0`, the remaining degree-six multiplicity partitions, `r>2`,
the `ell=1` q=3 passport, the immersed `g=1` endpoint, a polynomial inverse,
or a counterexample.
