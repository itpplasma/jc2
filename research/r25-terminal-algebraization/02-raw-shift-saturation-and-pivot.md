# R25 raw-shift saturation and producer pivot

17 September 2026. **EXACT NATIVE NEGATIVE CONTROL / AUTHOR ANALYSIS.** Terminal verdict **OPEN**.

This note consumes the corrected raw-origin warning in `01-first-native-cokernel.md` and tests it on a literal polynomial family in the smallest terminal sector. The result is decisive for tactics: the generic raw first-boundary cokernel obstruction is not merely formally removable; its missing constant is killed by explicit admissible original-polynomial directions. The row-wise native-cokernel staircase should therefore stop as a primary producer, exactly as prescribed by the R25 stop rule.

Nothing below is a Keller counterexample. The displayed polynomial family deliberately fails the constant-Jacobian equation at later orders and is used only as an exact falsifier of a proposed first-boundary obstruction.

## 1. Literal raw-origin family

Work at

```text
(u,v;r,s)=(2,3;2,3),  delta=4,
z=x^2 y,
H=y^2(z-1),
Z=H-c,
```

with `b beta c != 0`. Define

```text
P0 = Z^2 + x^3/3,
Q0 = beta Z^3 + b Z + (beta/2) x^3 Z.                 (1)
```

These are honest elements of `C[x,y]`. Direct differentiation gives

```text
J(P0,Q0)
 = z(3z-2)(b + (beta/2)x^3).                         (2)
```

Hence this family is not Keller. Its purpose is to retain all literal polynomial/native information through the terminal endpoint while allowing the raw terminal origin `c` to remain visible.

In the terminal chart

```text
x=t zeta,
y=t^-2 zeta^-1,
zeta=1+t^4 W,
```

one has

```text
P0 = (W-c)^2 + t^3/3 + O(t^4),
Q0 = beta(W-c)^3 + b(W-c)
     + (beta/2)(W-c)t^3 + O(t^4).                    (3)
```

Thus the leading terminal pair is exactly

```text
A0=(W-c)^2,
B0=beta(W-c)^3+b(W-c),                               (4)
```

with the raw displacement `c` realized by original polynomials, not by an after-the-fact formal affine change of `W`.

The source-coordinate determinant is

```text
det d(x,y)/d(t,W)=t^2/zeta,
```

and therefore

```text
J_(t,W)(P0,Q0)
 = b t^2 + (beta/2)t^5 + 3bW t^6 + O(t^8).          (5)
```

For endpoint constant `kappa=b`, the exact Keller target would be

```text
b t^2/zeta = b t^2 - bW t^6 + O(t^10).              (6)
```

The first mismatch is the constant `(beta/2)t^5`; crucially it is independent of `c`.

## 2. Exact raw row-6 saturation

For the raw first-boundary native spaces already derived in `01-first-native-cokernel.md`,

```text
V6^P = span(W,W^2),
V6^Q = span(1,W,W^2,W^3),                            (7)
```

the restricted transverse operator is

```text
T6,c(u,v)
 = u[3 beta(W-c)^2+b] - 2(W-c)v.                    (8)
```

For every `b c != 0`, the constant polynomial has the explicit preimage

```text
u(W) = W/(b c),

v(W) = 1/(2c)
       - (3 beta/(2b)) W
       + (3 beta/(2bc)) W^2,                        (9)
```

because

```text
T6,c(u,v)=1.                                         (10)
```

This complements the exact maximal-minor calculation `16 b c^2` in the preceding packet: the centered missing constant is explicitly restored by the raw native spaces as soon as `c != 0`.

## 3. The saturation is realized by literal native polynomial corrections

The row-6 basis has original-ring witnesses

```text
x^2(z-1)       -> W,
y(z-1)^2       -> W^2,
x^6            -> 1,
y^3(z-1)^3     -> W^3                               (11)
```

at the fresh `t^6` coefficient. Therefore (9) is not merely an abstract one-variable solution.

Set

```text
DeltaP = - beta/(12 b c) x^2(z-1),

DeltaQ = - beta/12 [
            x^6/(2c)
          - (3 beta/(2b)) x^2(z-1)
          + (3 beta/(2bc)) y(z-1)^2
        ].                                           (12)
```

Then `P=P0+DeltaP` and `Q=Q0+DeltaQ` remain literal polynomials in the native rectangles. Exact symbolic expansion gives

```text
J_(t,W)(P,Q) - b t^2/zeta
 = 4 b W t^6
   - (3 beta^2/(8bc)) W t^8
   + O(t^9).                                         (13)
```

In particular every coefficient through `t^5`, including the former `(beta/2)t^5` obstruction, vanishes exactly. The first-boundary constant class has been killed by actual original-polynomial corrections.

Equation (13) is intentionally a negative control, not a construction claim: the family still fails the later Keller rows. It proves only that the first raw native boundary cannot be the universal contradiction producer.

## 4. Strategic conclusion

The generic first-boundary map is already saturated in the raw native coordinate. Continuing the same unrestricted row staircase is therefore low value: it risks repeatedly solving tangent/native jet equations without touching the global finite extension.

The best next producer is the global algebraization bridge exposed by R24's polynomial approximate root `H_+`:

```text
H_+ in C[x,y]  (proved in the strongest R24 sector)
        +
prove H_+ in C(P,Q)
        =>
H_+ in C[P,Q]  by the Wang field-intersection theorem.  (14)
```

The final implication is a literature theorem, not a new JC2 claim; its exact source and scope are recorded separately in `03-wang-field-intersection.md`. The first implication in (14) is the new open mathematical target.

This is materially stronger than reopening a generic conductor argument. It asks whether one *specific, globally constructed polynomial approximate root* descends to the target function field. If it does, Wang upgrades field membership to target-ring membership and makes the approximate-root subtraction a genuinely legal target-algebra operation. If it does not, a generic-fibre pair with equal `(P,Q)` and unequal `H_+` is precisely the off-diagonal collision witness that should be fed into the existing conductor/companion machinery.

## 5. Immediate target

Attack

```text
R25_APPROX_ROOT_TARGET_FIELD_MEMBERSHIP:
    prove or falsify H_+ in C(P,Q).                  (15)
```

Use, in order:

1. the explicit R24 support/divisibility formula for `H_+`;
2. the finite extension `C(P,Q) subset C(x,y)` and generic-fibre conjugates;
3. divided differences on the off-diagonal fibre product to test whether `H_+` is constant on generic target fibres;
4. the existing conductor/companion intersection packet only after a concrete collision divisor or annihilator is produced.

Do not infer (15) from approximate-root status, integral dependence, or generic polynomiality. Do not invoke conductor specializations without proved membership. Conversely, if (15) is established, consume Wang immediately rather than rebuilding the field-intersection theorem.

The checker `check_raw_shift_saturation.py` contains exact symbolic regressions for (2), (3), (10), (11), and the boundary cancellation (13). No repository-wide gate or formal proof is claimed.