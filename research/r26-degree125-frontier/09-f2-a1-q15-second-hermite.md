# R26 — `a=1` Q15 second Hermite layer

18 September 2026. **AUTHOR-PROOF + exact scoped checker.** Terminal verdict: **OPEN**.

This note continues `08-f2-a1-q16-q15-first-residue.md`. It also corrects one bookkeeping point there: after writing the Q15 remainder as a formal polynomial in the squarefree factor `d`, the displayed `d^1,d^2` coefficients are not independently required to vanish. Actual divisibility by `d^3` is a local Hermite condition, so the derivative of the first coefficient couples to the next one. Carrying out that coupling gives a stronger and cleaner result.

Retain

```text
r=d^2 tau,  sigma=d tau,  gcd(d,tau)=1,
U=r u,      W=r v,
E=d tau z,
R=3 h u-v=d tau rho,
```

and the Q16 quotient

```text
Phi=9 h tau z^2-R^3+d tau z K=d^2 tau phi,
K=4374 lambda_P^4 P10/w+18uR.
```

The exact Q15 reduction from note 08 is

```text
M15=-lambda_Q d^3 tau^2 H,
Q15 polynomiality => d^3 tau | H.
```

## 1. Simple-root Q15 residue is a perfect square

Let `beta` be a root of `tau`; then `d(beta) != 0` and `R(beta)=0`. Reducing Q16 modulo `tau` gives

```text
d^2 phi = 9 h z^2 + 4374 lambda_P^4 d z P10/w   mod tau.
```

The Q15 condition `tau|H` reduces to

```text
531441 lambda_P^8 P10^2 + h phi w^2 = 0   mod tau.
```

Substitution gives the exact square

```text
(729 lambda_P^4 P10 + 3 h w z/d)^2 = 0   mod tau,
```

hence

```text
boxed:
P10 = - h w z/(243 d lambda_P^4)   at every simple root of r.
```

This is a finite value condition, not an obstruction: the literal `P10` band has degree at least twelve after removing its forced `w^2` factor.

## 2. Correct double-root Hermite conditions

Let `alpha` be a root of `d`, put `q=w-alpha`, and write

```text
d=d1 q+O(q^2),       d1=d'(alpha) !=0,
tau=t0+O(q),         t0=tau(alpha) !=0.
```

Because `H=d g1+d^2 g2+...`, divisibility by `d^3` means

```text
g1(alpha)=0,
g1'(alpha)+d1 g2(alpha)=0,
```

not `g1(alpha)=g2(alpha)=0`. This distinction matters on the zero-`z` branch.

### 2a. `z(alpha)=0`

Write

```text
z=z1 q+O(q^2),
h=h0+O(q),
P10=p0+O(q),
rho=rho0+O(q).
```

Q16 is automatically regular to order two. Expanding the *full* Q15 remainder after substituting `phi=Phi/(d^2 tau)` gives

```text
[q^1] H = -45/d1 * (alpha h0 z1 +243 d1 lambda_P^4 p0)^2.
```

Therefore

```text
boxed:
p0 = - alpha h0 z1/(243 d1 lambda_P^4).
```

After this value is imposed, the complete order-two Hermite coefficient collapses to

```text
[q^2] H = 5 alpha^2 d1^2 h0 rho0^3 t0^2.
```

Consequently

```text
boxed:
h(alpha) rho(alpha)^3=0.
```

In particular, at every double root not lying on `h=0`, one has `rho(alpha)=0`.

Define the squarefree non-contact divisor

```text
b = d/gcd(d,h).
```

Then

```text
boxed:
b | rho,
       d b tau | R.
```

This is the main new global divisibility from the second Q15 Hermite layer. It is stronger than the first lift `sigma|R` whenever a double root is not an `h`-contact root.

If `h(alpha)=0` and `z(alpha)=0`, the same formulas give `P10(alpha)=0`; the order-two Q15 condition is then automatic. Such contact-zero cells remain alive.

### 2b. `z(alpha) != 0`

The Q16 value equation and first derivative give

```text
h(alpha)=0,
P10(alpha)=-alpha h'(alpha) z(alpha)/(486 lambda_P^4 d'(alpha)).
```

The first Q15 Hermite coefficient becomes

```text
45 alpha^2 z(alpha)^2/(4 d'(alpha))
 * (4 d'(alpha)^2 tau(alpha) u(alpha)-h'(alpha)^2).
```

Thus a surviving nonzero-`z` contact root must satisfy

```text
boxed:
h'(alpha)^2
 =4 d'(alpha)^2 tau(alpha) u(alpha).
```

At the next Hermite order the coefficient of `P9(alpha)` is exactly

```text
65610 alpha d'(alpha)^2 lambda_P^5 tau(alpha) z(alpha),
```

which is nonzero. Hence `P9(alpha)` is uniquely determined. There are at most two double roots, while the literal `P9` source band has twelve free polynomial degrees after its forced `w^2` factor, so these point values cause no native interpolation obstruction by themselves.

## 3. What is genuinely left at Q15

The second Hermite layer therefore does **not** generically kill the `a=1` row. Instead it stratifies the double roots sharply:

```text
non-contact double root:
    z(alpha)=0 and rho(alpha)=0;

h-contact, z(alpha)=0:
    P10(alpha)=0, no second-order obstruction;

h-contact, z(alpha)!=0:
    h'(alpha)^2=4 d'(alpha)^2 tau(alpha)u(alpha),
    P10(alpha) fixed by Q16,
    P9(alpha) fixed by Q15.
```

The correct next producer is therefore not the raw formal `d^2` coefficient from note 08. It is the **contact residual** after the new global lift `b|rho`:

1. replace `rho=b rho1` and recompute the remaining Q15 quotient;
2. separate contact-zero from contact-nonzero roots;
3. test whether the contact discriminant can coexist with the global degree bounds `deg h<=3`, `deg u<=3`, the quartic root partitions `[2,2]`/`[2,1,1]`, and literal interpolation;
4. only if those cells remain compatible, cross to Q14, identifying any new homogeneous gauge before using it.

The adjacent checker `check_f2_a1_q15_second_hermite.py` reconstructs the literal Q15 reduction, expands the local Q16 quotient, verifies the two perfect-square identities, the `h rho^3` collapse, the contact discriminant, and the nonzero `P9` pivot coefficient. These are finite symbolic identities supporting the written universal argument; they are not a JC2 certificate.
