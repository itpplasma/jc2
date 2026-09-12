# Two-column closure of the p=2, beta=3 moving-D carrier control

12 September 2026. AUTHOR-PROOF / exact scoped family theorem. Original
unrestricted plane JC2 remains OPEN.

## Frontier packet

The common-Magnus source-root control exhibited `R_1=0` with a nonzero scalar
carrier `R_2` in the `p=2,beta=3,q=3` case. The next question was whether this
could extend to the complete pre-scalar equations in the full two-column
moving-D family.

## Theorem

Let

```text
D=t^3+d*t,
C_0=c*t^2+f,
A=D^2+C_0,
S=a*A^(1/2)+b*A^(3/2),
```

with `b*c*d != 0`. Exact canonical division of the complete two-column
Magnus expansion gives, from `R_1=0`,

```text
a/b=(3*c*d-6*f)/4,
c^3=6*c*d*f-6*f^2,
R_2=(b*c^3*d/32)*t != 0.
```

After that substitution, the constant part of `R_3` is

```text
-b*f^2*(3*c*d-4*f)/32.
```

If `R_3=0`, either `f=0`, which forces `c^3=0`, or `3*c*d=4*f`. In the
second case the `R_1` relation gives `c^3=2*f^2`, and the `t^2` coefficient
of `R_3` is

```text
46*b*c*f^2/1152 != 0.
```

Both alternatives contradict `R_3=0`. Hence this full two-column family
cannot have all pre-scalar rows zero together with a nonzero `R_2` carrier.

The recorded source-root member is the specialization

```text
c=z*u,  d=2/(z*u^3),  f=u^(-2)-2/3,
```

so the earlier `R_1=0`, `R_2=z^2*t/16` control is eliminated by this theorem.
No endpoint or plane-descent premise was used.

## Boundary

This closes one exact moving-D family, not the universal producer problem.
Arbitrary higher Magnus columns, several active digits, general beta and
moving lower coefficients, endpoint coupling, and original-plane attachment
remain open. The result is a family theorem and a discriminator for those
broader mechanisms, not unrestricted JC2 progress.

Replay: `check_g0_p2_beta3_two_column_closure.py`.
