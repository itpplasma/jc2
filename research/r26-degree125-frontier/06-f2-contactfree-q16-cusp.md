# R26 — contact-free F2 Q16: the expected multiplicity lift is a new cusp

18 September 2026. **AUTHOR-PROOF + exact scoped checker.** Terminal verdict: **OPEN**.

This continues `05-f2-contactfree-q17.md`. The hoped-for automatic upgrade

```text
sigma | E  =>  r | E,
E=h v-81 lambda_P^3 P11,
```

does **not** follow from the first `Q16` residue. Instead the depth-nine row produces another exact cusp equation. This is useful because it identifies the correct next Hermite variables and prevents an invalid divisibility promotion.

## 1. Substitute the Q17 quotient before taking the Q16 residue

In the contact-free class we already have

```text
r=d^2 tau,
sigma=d tau,
U=r u,
W=r v,
E=sigma z=d tau z.
```

Thus

```text
s=(h^2+r u)/(3 lambda_P),
P12=[h^3+r(v+3hu)]/(27 lambda_P^2),
P11=[h v-d tau z]/(81 lambda_P^3).
```

The exact resonance transport from note 05 remains valid at depth nine:

```text
Bhat
 = Ahat^(5/3)
   - eta/(3wr)t^5 Ahat^(4/3)
   + O(t^10).
```

Use the literal depth-nine dictionary including

```text
a9=P6/(lambda_P w r^3).
```

Before inserting `E=sigma z`, the corrected `Q16` denominator is `r^2`. After the Q17 divisibility is inserted and common factors are cancelled, one obtains

```text
Q16 = -lambda_Q N16
       /(1594323 lambda_P^9 d^2 tau).
```

So the remaining denominator is exactly one copy of

```text
r=d^2 tau.
```

## 2. First Q16 residue at the double-root divisor

Reducing `N16` modulo `d` gives the exact identity

```text
N16 mod d
 = 5 w [
      (v-3hu)^3
      + 9 h tau z^2
   ].
```

All roots of `r` are nonzero, hence `w` is a unit at the relevant root values. Therefore every double root `alpha` must satisfy

```text
boxed:
(v-3hu)^3 + 9 h tau z^2 = 0
at alpha.
```

Because the class is contact-free, `h(alpha)` and `tau(alpha)` are nonzero. This is a genuine cusp relation; it does **not** force `z(alpha)=0`.

Thus the tempting implication

```text
Q16 => d|z
```

is false at the level of the first residue. Any proof of `r|E` would need the derivative layer or additional global degree/support information.

## 3. Simple-root residue

At a simple root of `r`, `tau=0` and `d` is a unit. The same exact numerator reduces to

```text
N16 mod tau = -5 w (3hu-v)^3.
```

Polynomiality therefore forces

```text
boxed:
tau | v-3hu.
```

This is a new global source congruence on the simple-root divisor.

For partition `S22` one has `tau=1`, so this condition is vacuous. For `S211`, where `deg tau=2`, it constrains the two simple-root values exactly.

## 4. Canonical cusp variable

Define

```text
q=v-3hu.
```

Then the Q16 first layer is simply

```text
q^3 + 9 h tau z^2 = 0   mod d,
q = 0                    mod tau.
```

This has the same structural signature as the earlier robust cusp, but now it couples the Q17 quotient `z` to the next lower source correction. The right next target is therefore the **double-root derivative of this cusp**, not another raw divisibility guess.

## 5. Next producer

Since the residual denominator contains `d^2`, polynomiality requires both the value and first derivative at each root of `d`. Differentiate the fully reduced `N16` before imposing the cusp value. The derivative contains the first new `P10` coupling and should be reduced modulo

```text
q^3+9 h tau z^2=0.
```

For `S22` and `S211` separately:

1. impose `tau|q` in `S211`;
2. impose the double-root cusp above;
3. compute the derivative residue modulo the cusp ideal;
4. solve for the allowed `P10` Hermite value or derive an exact obstruction;
5. use actual degree bounds before advancing to `Q15`.

The checker `check_f2_contactfree_q16_cusp.py` verifies the exact resonance-transport depth-nine formula, denominator cancellation after `E=sigma z`, and both residue identities. No claim here proves the imported complete-chain classification or unrestricted JC2.
