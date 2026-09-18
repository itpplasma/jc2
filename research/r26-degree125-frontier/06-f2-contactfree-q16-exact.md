# R26 — contact-free Q16 is exact and closure-compatible

18 September 2026. **AUTHOR-PROOF + exact scoped checker.** Terminal verdict: **OPEN**.

This note closes the immediate `Q16` question posed in
`05-f2-contactfree-q17.md`.  The answer is negative in the hoped-for form:
`Q16` does **not** force the Q17 defect to lift from `sigma` to `r`.  Instead it
reduces to one explicit cusp/Hermite congruence.  On its nonzero-defect branch
the remaining derivative equation has a unit `P10` pivot; on its zero-defect
branch that derivative vanishes automatically.

The calculation is still useful because it replaces an open row by a small,
exact original-source condition and identifies precisely why the contact-free
route survives through depth nine.

## 1. Contact-free variables

Retain the notation of notes 04--05.  In the contact-free class
`gcd(d,h)=1`,

```text
r=d^2 tau,
sigma=d tau,
gcd(d,tau)=1,
r | U,
r | W.
```

Write

```text
U=r u,
W=r v,
```

and put

```text
X = 81 lambda_P^3 P11,
E = h v-X.
```

The exact Q17 theorem is

```text
sigma | E.
```

Hence introduce the polynomial quotient

```text
E=sigma z=d tau z.
```

The transported depth-five resonance remains exact through depth nine, so no
unrecorded homogeneous coefficient enters `Q16`.

## 2. Exact reduced Q16 numerator

Start from the literal depth-nine expression

```text
Q16=lambda_Q w r^5(
      [T^9]Ahat^(5/3)
      -eta/(3wr)[T^4]Ahat^(4/3)).
```

After substituting `U=ru`, `W=rv`, the raw denominator `r^4` cancels by two
powers.  Up to the harmless nonzero global scalar used in the preceding
notes, write

```text
Q16 = M16/(unit * r^2).
```

The first two `r` layers of `M16` collapse exactly to

```text
boxed:
M16
 = 9 h E^2
   + r[-R^3+E K]
   + r^2 C2,
```

where `C2` is polynomial in the literal source-band variables and

```text
R = 3 h u-v,
```

```text
K =
 4374 lambda_P^4 P10/w
 +54 h u^2
 -18 u v.
```

The factor `1/w` is harmless at every root of `r` because `r(0)!=0`.
No far endpoint of the `P10` band has been used.

Substitute

```text
r=d^2 tau,
E=d tau z.
```

Then

```text
M16
 = d^2 tau [
      9 h tau z^2
      -R^3
      +d tau z K
   ]
   + r^2 C2.
```

Therefore polynomiality of the actual literal `Q16` is **equivalent** to the
single reduced congruence

```text
boxed:
d^2 tau |
Phi,
```

with

```text
Phi =
 9 h tau z^2
 -(3hu-v)^3
 +d tau z(
     4374 lambda_P^4 P10/w
     +54 h u^2
     -18 u v).
```

This is the exact contact-free Q16 Hermite condition.

## 3. Simple roots

At a simple root of `r`, `tau=0` and `d` is a unit.  Reducing `Phi` modulo
`tau` leaves

```text
-(3hu-v)^3.
```

Since `tau` is squarefree, the simple-root content of Q16 is exactly

```text
boxed:
tau | 3 h u-v.
```

This is a genuine new source congruence in the `S211` partition.  It is empty
for `S22`, where `tau=1`.

## 4. Double roots: cusp value and Hermite derivative

Let `alpha` be a root of the squarefree double-root divisor `d`.  Since
`h(alpha)`, `tau(alpha)`, and `w=alpha` are nonzero in the contact-free class,
the zeroth part of `d^2|Phi` is

```text
boxed:
(3h(alpha)u(alpha)-v(alpha))^3
 =9 h(alpha)tau(alpha) z(alpha)^2.
```

Thus Q16 gives another cusp equation, now for the transported Q17 defect.
It does **not** imply `z(alpha)=0`.

The first derivative supplies the second condition needed for `d^2|Phi`.
There are two exact subbranches.

### Nonzero defect

If

```text
z(alpha)!=0,
```

then the coefficient of `P10(alpha)` in `Phi'(alpha)` is

```text
boxed:
4374 lambda_P^4
 d'(alpha) tau(alpha) z(alpha)/alpha,
```

which is nonzero.  Hence the derivative equation determines a unique required
value of `P10(alpha)`.  This is a local unit pivot, not a global interpolation
theorem: legal realization still depends on the native depth-five `P10`
support.

### Zero defect

If

```text
z(alpha)=0,
```

the cusp value equation forces

```text
3h(alpha)u(alpha)-v(alpha)=0.
```

Every term of `Phi'(alpha)` then vanishes automatically.  Thus the derivative
layer imposes no `P10` condition at that root.

Consequently the hoped-for implication

```text
Q16 => d|z
```

is **refuted**.  Both `z=0` and `z!=0` local branches are compatible with the
exact Q16 multiplicity condition.

## 5. Exact status of the contact-free class

Through depth nine, the contact-free class is reduced to

```text
U=r u,
W=r v,
E=h v-81 lambda_P^3 P11=sigma z,
tau | 3hu-v,
```

and, at every double root,

```text
(3hu-v)^3=9h tau z^2,
```

plus the explicit `P10` value on the `z!=0` branch.  There is no contradiction
at this row.

The next independent homogeneous resonance enters at depth ten.  Continuing
this one class blindly into that new free parameter is lower leverage than
first consuming the Q16 information already available on the remaining
`h`-contact / U-simple classes.  If the contact-free lane is resumed, the
proper target is the depth-ten resonant row with the displayed Q16 cusp packet
held fixed; do not continue the one-resonance formula past its validity.

The checker `check_f2_contactfree_q16_exact.py` verifies the exact reduced
numerator, the cube factor, the `d^2 tau` reduction, and the two double-root
branches.  It does not prove native `P10` interpolation, the imported
complete-chain classification, the external `(72,108)` exclusion, or
unrestricted JC2.
