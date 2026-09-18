# R26 — Q15 kills every `deg a>0` class by one unavoidable U-simple pole

18 September 2026. **AUTHOR-PROOF + exact scoped checker.** Terminal verdict: **OPEN**.

This note consumes the complete Q16 class table of note 13. Every `deg a>0` class contains at least one U-simple double root. At such a root the next literal row, Q15, has an unavoidable `q^-5` pole whose coefficient is incompatible with the Q17 quadratic. Therefore

```text
boxed: deg a>0 is impossible,
boxed: a=1.
```

This closes all three remaining Q16 survivor classes at Q15. It does not close the `a=1` Family-F2 survivor, and it does not prove unrestricted JC2.

## 1. Local U-simple packet

Let `alpha` be a U-simple double root. Choose a local coordinate `q` and write the leading units as

```text
r=R0 q^2+O(q^3),
h=H q+O(q^2),
U=U1 q+O(q^2),
W=Z0 q^2+O(q^3),
```

with

```text
R0,U1 !=0.
```

The first inequality follows from the double root, and `U1!=0` is exactly the definition of U-simple. Since `r|hU`, `h` has at least one zero; taking `h=Hq+...` includes the possibility `H=0` when the order is higher.

Put

```text
X=81 lambda_P^3 P11.
```

At the root,

```text
A=U^2/r -> U1^2/R0 !=0.
```

The already-proved Q17 quadratic therefore gives

```text
t := X(alpha)/A(alpha),
boxed: t^2-3t+3=0.
```

Q16 additionally gives `3Y=2Z`, but the contradiction below is even earlier in the Q15 pole order and does not need that relation.

## 2. Pole table at depth ten

Use the literal transported coefficient

```text
Q15 = lambda_Q w^2 r^5 (
        [T^10] Ahat^(5/3)
       -eta/(3wr) [T^5] Ahat^(4/3)
       +xi/(w^2r^2)
      ).
```

At the U-simple root the normalized source coefficients have pole bounds

```text
ord a1 >= -1,
ord a2 =  -3,
ord a3 >= -4,
ord a4 =  -6,
ord ai >= -6, 5<=i<=10.
```

For partitions of depth ten, the maximal pole weight is exactly `15`. It is attained only by

```text
10=2+2+2+2+2,
10=2+2+2+4,
10=2+4+4.
```

Hence the complete `q^-5` coefficient after multiplication by `r^5` comes only from `a2` and `a4`. In particular it is independent of `P10`, all later native bands, and both resonance scalars.

The first-resonance correction cannot compete: at depth five its maximal coefficient pole weight is `7`; division by `r` adds two, while `r^5` removes ten, so it starts at order `q^1`. The depth-ten shear term starts at `q^6`.

## 3. Exact leading coefficient

Keeping all local units, direct coefficient extraction gives

```text
boxed:
[q^-5] Q15
 = - U1 lambda_Q alpha^2
     /(3^12 R0^5 lambda_P^10)
   * (5 R0^2 X0^2
      -20 R0 U1^2 X0
      +21 U1^4),
```

where

```text
X0=X(alpha).
```

Now use

```text
X0=t U1^2/R0.
```

The bracket becomes

```text
U1^4 (5t^2-20t+21).
```

Modulo the Q17 equation `t^2-3t+3=0`,

```text
5t^2-20t+21 = 6-5t.
```

The two polynomials have resultant

```text
Res_t(t^2-3t+3,6-5t)=21 !=0.
```

Therefore `6-5t` is nonzero at either Q17 root. All remaining factors in the displayed Q15 coefficient are units, and `U1!=0`. Thus

```text
boxed: [q^-5]Q15 !=0.
```

Polynomiality of the literal Q15 band is impossible at a U-simple double root.

## 4. Global consequence

Recall

```text
U=sigma u,
a=d/gcd(d,u).
```

The roots of `a` are exactly the U-simple double roots. The local contradiction shows that `a` has no root, hence

```text
boxed: a=1.
```

Thus all three nontrivial classes are eliminated:

```text
S22,  deg a=2  impossible at Q15,
S22,  deg a=1  impossible at Q15,
S211, deg a=1  impossible at Q15.
```

The explicit Q16 survivors of note 13 remain useful hostile controls: they demonstrate that the new contradiction genuinely appears first at Q15 rather than having been silently assumed at Q16.

## 5. New frontier

Family F2 has now collapsed back to the global full-lift class

```text
boxed: a=1,
boxed: r|U,V,W.
```

That class has already been pushed through Q15, Q13 and Q12. Note 12 shows that the mechanical pre-endpoint zero-row staircase reaches a structural dead end there: nonsingular cells have native pivots, singular cells lift rather than contradict, contact cells survive, and an exact simultaneous-polynomial common-power control survives every zero row while having Jacobian zero.

Accordingly the next producer should **not** be another blind descent to Q11/Q10. The highest-leverage missing ingredient is a relation that visibly uses the first nonzero Keller row

```text
E_36=-kappa,
```

or another instance-varying endpoint invariant that distinguishes a genuine Keller pair from the common-power zero-Jacobian control. Any proposed a=1 closer that uses only the zero rows is now required to explain why it does not also eliminate that control.

The adjacent checker verifies the complete leading coefficient with all units, the partition/pole audit, the resonance separation, and the resultant `21`.

JC2 remains **OPEN**.
