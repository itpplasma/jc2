# R29 note 21 — `[3,2,1]` double-zero exceptional staircase

19 September 2026. **AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED.** JC2 remains
**OPEN**. Companion checker:
`check_triple_root_3_2_1_double_exceptional.py`.

This note treats only the exceptional `C1=2h^3q` subchart of the
double-zero-at-the-double-root allocation in the fixed packet-13
`q=3, ell=0, r=2` `[3,2,1]` cell. It does not analyze the simple-zero chart
at the double root, and therefore does not by itself close `[3,2,1]`.

At the actual roots write

```text
h=c-a != 0,       q=d-c != 0,       h+q=d-a != 0,
t=u-c,
A=t^2(t+h)^3(t-q),
B=b t^2,           b!=0,
D=(d0-bc)-bt.
```

The separation `h+q!=0` is part of the `[3,2,1]` partition (otherwise `d=a`
and the nominal triple root is quadruple). It is inherited from note 19 and is
not an additional Hensel denominator.

The packet-13 `C` and `E` bands are reconstructed from the global polynomial;
the absolute position `c` is retained. Since `F=Psi_t` has
`F_t(0,0)=-2h^3q`, its local critical curve is a unique smooth graph. On the
double-zero high-contact locus,

```text
C0=0,       d0=bc,       lambda=d0-2bc=-bc !=0,
C1=2h^3q.                                             (1)
```

The coefficients `g2,g3,g4,g5` vanish identically on (1). The next two exact
coefficients are

```text
g6=P6/(2h^3q),
P6=-b^2+4c^2h^3q(2c-3h+q),                            (2)

g7=3b*P7/(4h^6q^2),                                   (3)
P7=-2C2h^3q-b^2+4c^3h^3q-6c^2h^4q+2c^2h^3q^2
   -4h^6q+12h^5q^2.
```

Because `h*q*b!=0`, `g7=0` solves uniquely for `C2`. If `P6!=0`, the local
contribution is already `I_c=6`. Assume henceforth `P6=0` and `g7=0`.

## The next-contact obstruction

After substituting the unique `C2` from `P7=0`, reduce the numerators of
`g8,g9` modulo `P6` as polynomials in `b`. The exact remainders are nonzero
legal factors times

```text
L8=-2ch+6cq+3h^2-11hq+3q^2,
L9=-6c^2h+18c^2q+9ch^2-30chq+9cq^2
   -6h^2q+2hq^2.                                    (4)
```

Put `x=c/h`, `y=q/h`. Since `h*c*q!=0`, simultaneous `g8=g9=0` forces

```text
l8=-2x+6xy+3-11y+3y^2=0,
l9=-6x^2+18x^2y+9x-30xy+9xy^2-6y+2y^2=0.           (5)
```

The exact lexicographic Groebner basis of (5) has generators

```text
(2x+y^2-y-3)/2,
y(3y^2-7y+3)/3.                                     (6)
```

The `g10` numerator, after the same `P6` reduction and the `C2` substitution,
has legal prefactor `96 c^2 h^11 q^3(2c-3h+q)` and residual dimensionless
polynomial

```text
Q=36x^3y-12x^3+18x^2y^2-57x^2y+18x^2
  +6xy^2-18xy-6y^2+3y-1.                             (7)
```

The remainder of `Q` modulo (6) is `-6y^2+3y-1`. Its gcd with
`3y^2-7y+3` is `1` (resultant `159`). The factor `2c-3h+q` is also nonzero
on `P6=0`, because otherwise `P6=-b^2`, contradicting `b!=0`. Therefore
`g10` cannot vanish after `g6=g7=g8=g9=0` on the legal locus.

Consequently `I_c<=10`. At the triple root, `B(a)=b h^2!=0` and `h+q!=0`, so
the first-band rule gives `I_a=2`. The remaining simple root has
`F(0,d)=A0'(d)=(h+q)^3q^2!=0` by note 19, hence `I_d=0`. This exceptional
allocation contributes at most

```text
I_a+I_c <= 2+10=12 < 24.                             (8)
```

## Evidence status and nonclaims

The smooth-branch setup and budget implication are AUTHOR-PROOF. The contact
fingerprints, exact remainder identities, Groebner basis, and gcd certificate
are EXACT-COMPUTATION-SCOPED over `Q`; the companion checker reconstructs the
literal family and the Hensel coefficients through `g10`.

The simple-zero double-root chart (`ord_c B=1`) remains OPEN. No complete
`[3,2,1]` closure, `[3,3]` nonzero-`B` closure, or unrestricted JC2 claim is
made.

Run:

```text
python3 research/r29-local-repeated-root-polar/check_triple_root_3_2_1_double_exceptional.py
```
