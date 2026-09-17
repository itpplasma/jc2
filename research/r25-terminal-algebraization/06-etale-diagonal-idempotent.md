# R25 explicit étale diagonal idempotent and off-diagonal collision algebra

17 September 2026. **PROVED ALGEBRAIC REDUCTION.** Terminal verdict **OPEN**.

The flatness/equalizer reduction has one more exact consequence. Because a Keller map is not only flat but unramified, the source algebra is étale over the target algebra. On the doubled source, the divided-difference determinant from `04-field-descent-certificate.md` becomes an explicit idempotent separating the diagonal from every off-diagonal collision component.

This gives a concrete quotient in which the R24 approximate-root collision must be tested.

## 1. Keller implies étale at the ring level

Set

```text
A=C[P,Q],
B=C[x,y],
J(P,Q)=kappa in C*.
```

The 1990 Miyanishi–Robbiano–Wang theorem gives that `B` is flat over `A`. The algebra is finitely presented. Moreover

```text
Omega_(B/A)=0,                                       (1)
```

because `dP,dQ` generate the free `B`-module `Omega_(B/C)` with transition determinant `kappa`, a unit. Hence `A -> B` is unramified. Flat + finitely presented + unramified gives

```text
A -> B is etale.                                     (2)
```

No finiteness/properness of `B` as an `A`-module is asserted.

## 2. Doubled source and divided-difference determinant

Let

```text
M=B tensor_A B
 = C[x1,y1,x2,y2]/(Delta_P,Delta_Q),
```

and use the sequential divided-difference matrix

```text
Delta_P=A_P Delta_x+B_P Delta_y,
Delta_Q=A_Q Delta_x+B_Q Delta_y,
D=A_P B_Q-A_Q B_P.                                   (3)
```

The exact adjugate identities give in `M`

```text
D Delta_x=0,
D Delta_y=0.                                         (4)
```

On the diagonal `Delta_x=Delta_y=0`,

```text
D=kappa.                                             (5)
```

Because étaleness is stable under base change, `M` is an étale `B`-algebra through either source projection. In particular `M` is reduced.

## 3. Exact idempotent

### Proposition

In `M`,

```text
D^2=kappa D.                                         (6)
```

Therefore

```text
e=D/kappa                                            (7)
```

is an idempotent. It is exactly the characteristic idempotent of the diagonal component.

### Proof

The diagonal morphism of an étale separated morphism is both open and closed. Equivalently `Spec M` splits into the diagonal component and its open-and-closed complement.

More concretely, on the diagonal component (5) gives `D=kappa`. At every prime of the complement, at least one of `Delta_x,Delta_y` is nonzero in the residue field. Equation (4) then forces `D=0` at that prime. Hence `D(D-kappa)` vanishes at every prime of `M`. Since `M` is reduced, (6) follows. The values of `e` are `1` on the diagonal and `0` on its complement, so it is the diagonal idempotent. QED.

Thus

```text
M = eM  x  (1-e)M,
eM isomorphic to B,                                  (8)
```

where the first factor is the diagonal and the second factor is the collision algebra.

## 4. Explicit off-diagonal collision algebra

Since `e=D/kappa`, the off-diagonal factor is

```text
C_off := (1-e)M
       isomorphic to M/(D)
       isomorphic to
       C[x1,y1,x2,y2]/(Delta_P,Delta_Q,D).           (9)
```

The diagonal factor is equivalently `M/(D-kappa)`.

For every polynomial `h in B`, `Delta_h` vanishes on the diagonal, hence

```text
e Delta_h=0.                                         (10)
```

This also follows from the universal identity `D Delta_h=0` in `M`.

Therefore `Delta_h` lives entirely in `C_off`.

## 5. Equalizer test becomes one collision-quotient test

For the R24 polynomial approximate root `H_+`, the exact equalizer criterion can now be written

```text
H_+ in C[P,Q]
iff
Delta_H+=0 in C_off                                  (11)
```

or equivalently

```text
Delta_H+ in (Delta_P,Delta_Q,D).                     (12)
```

Because `Delta_H+` already lies in the off-diagonal factor, (12) is equivalent to the stronger-looking membership `Delta_H+ in (Delta_P,Delta_Q)` from `05-flatness-equalizer-collapse.md`; the idempotent decomposition explains why adding `D` does not weaken the test for this particular diagonal-vanishing element.

This is a useful computational form: one may impose the three exact equations

```text
Delta_P=0,
Delta_Q=0,
D=0                                                   (13)
```

from the start and ask whether `Delta_H+` survives.

## 6. Geometric meaning and boundary

`C_off` is an étale `B`-algebra (a direct factor of the étale `B`-algebra `M`). If the Keller map is not injective, this factor is nonzero. It cannot be replaced by an arbitrary abstract collision scheme: it is the actual off-diagonal collision algebra of the polynomial map.

The map `Spec C_off -> Spec B=A^2_C` is étale and quasi-finite, but need not be finite. This is where nonproperness remains essential; no contradiction with the absence of nontrivial finite étale covers of affine space may be inferred without proving finiteness/properness.

## 7. New exact producer

The primary computation is now

```text
Delta_H+ mod (Delta_P,Delta_Q,D).                    (14)
```

Use the RNS/native support at infinity to decide whether this class is zero.

- If zero, `H_+ in C[P,Q]` and the legal-degree-descent branch activates.
- If nonzero, it is already an element of the genuine étale off-diagonal collision algebra; compute its valuations at the RNS nonproper ends and feed those exact data into the conductor/companion packet.

The universal source separator has therefore been fully consumed: `D` is not a mysterious denominator but the explicit diagonal idempotent `kappa e`. The unresolved information is entirely on the off-diagonal étale factor.