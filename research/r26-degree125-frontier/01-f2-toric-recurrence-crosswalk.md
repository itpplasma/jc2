# R26 — exact F2 toric recurrence and first-resonance crosswalk

18 September 2026. **AUTHOR-PROOF.** Terminal verdict: **OPEN**.

This note takes the next mathematical step after the degree-frontier reset. It does not assume that a normalized carrier model is already attached to an actual Keller pair. Instead it isolates an exact source-level identity that can be checked directly from the Family-F2 support geometry and shows that the public F2 depth-five resonance is precisely the homogeneous resonance of the literal Keller row recurrence.

The calculation narrows the missing attachment theorem: the recurrence itself is not the gap. The remaining gap is the legal standardization/support transport and the polynomial divisibility needed to make the common-power particular coefficients live in the original source ring.

## 1. Literal toric chart for the F2 edge

The corrected F2 source-band dictionary uses the carrier monomial

```text
w = x y^5.
```

Take

```text
t = y,
x = w t^-5,
y = t.
```

For the degree-`(75,125)` F2 source bands, the leading P and Q faces have pole orders `15` and `25` in this chart. Define

```text
p(t,w) = t^15 P(w t^-5,t),
q(t,w) = t^25 Q(w t^-5,t).
```

Thus

```text
P=t^-15 p,
Q=t^-25 q,
p=sum_{i>=0} p_i(w)t^i,
q=sum_{j>=0} q_j(w)t^j.
```

The chart is an actual monomial substitution on the torus. Its source determinant is

```text
det d(x,y)/d(t,w) = -t^-5.
```

Therefore `J_xy(P,Q)=kappa` is equivalent to

```text
J_tw(P,Q) = -kappa t^-5.
```

## 2. Exact all-row Keller recurrence

A direct derivative gives

```text
J_tw(P,Q)
 = t^-41 [
     -15 p q_w + 25 p_w q
     + t(p_t q_w - p_w q_t)
   ].
```

Hence, with prime denoting `d/dw`, define

```text
E_k = sum_{i+j=k}
      [ (i-15) p_i q_j' + (25-j) p_i' q_j ].
```

Then the complete literal source system is

```text
E_k = 0       for k<36,
E_36 = -kappa.
```

The number `36` is therefore not a model label or numerical accident. It is the exact first row at which the nonzero Keller constant can enter in the F2 toric chart:

```text
41 - 5 = 36.
```

This explains the `OMEGA36` nomenclature of the independent source-band calculation from the original Jacobian equation itself.

## 3. Leading common power and normalized binomial law

The F2 leading edge has the standard common-power form

```text
p_0 = lambda_P R(w)^3,
q_0 = lambda_Q R(w)^5,
```

with `deg R=4` in the normalized F2 carrier. Introduce normalized formal series

```text
PH = 1 + a_1 T + a_2 T^2 + ...,
QH = 1 + b_1 T + b_2 T^2 + ... .
```

The exact common-root relation is

```text
PH^5 = QH^3,
```

or `QH=PH^(5/3)` at the chosen leading branch. The first coefficients are

```text
b_1 = 5 a_1/3,

b_2 = 5(a_1^2+3a_2)/9,

b_3 = -5(a_1^3-18a_1a_2-27a_3)/81,

b_4 = 5(a_1^4-9a_1^2a_2+54a_1a_3+27a_2^2+81a_4)/243.
```

For the literal F2 bands through depth four,

```text
a_1 = P14/(lambda_P R^3),
a_2 = P13/(lambda_P R^3),
a_3 = P12/(lambda_P R^3),
a_4 = P11/(lambda_P R^3).
```

Consequently the first two forced Q bands are

```text
Q24 = (5/3)(lambda_Q/lambda_P) R^2 P14,

Q23 = 5 lambda_Q
      (3 lambda_P R^3 P13 + P14^2)
      /(9 lambda_P^2 R).
```

The second formula exposes the first nontrivial original-ring condition:

```text
R | P14^2.
```

This is exactly the divisibility reported as the K2/source-band condition in the independent F2 calculation. The higher displayed binomial coefficients similarly reproduce the rational common-power particulars whose polynomiality becomes the K3/K4 root-jet problem.

Thus the early F2 carrier equations are not a separate heuristic ansatz. They are the common-power particular solution of the literal toric Keller recurrence.

## 4. The homogeneous residual operator

The crucial point is what remains after subtracting a common-power particular at row `d`.

Keep `p` fixed and change only the depth-`d` coefficient of `q` by a residual `h(w)`. Since all lower coefficients are unchanged, the row-`d` change is exactly

```text
-15 p_0 h' + (25-d) p_0' h.
```

Using `p_0=lambda_P R^3`, this is

```text
-3 lambda_P R^2
 [ 5 R h' - (25-d) R' h ].                       (1)
```

Therefore every homogeneous residual satisfies

```text
5 R h' - (25-d) R' h = 0,                         (2)
```

whose rational solutions are

```text
h = c R^((25-d)/5).                                (3)
```

This is the exact F2 analogue of the homogeneous row modes isolated repeatedly in R23/R24.

## 5. First resonance occurs exactly at depth five

For `d=1,2,3,4`, the exponent in (3) has denominator five:

```text
24/5, 23/5, 22/5, 21/5.
```

Since `R` is a nonconstant polynomial of degree four, it cannot have every root multiplicity divisible by five. Hence no nonzero polynomial `h` exists at those depths. Once the common-power particular is polynomial, the literal row has no additional polynomial homogeneous freedom.

At `d=5`, however,

```text
(25-d)/5 = 4,
```

and the homogeneous kernel is exactly

```text
h = c R^4.
```

This matches the independently reported depth-five kernel

```text
span(R^4)
```

with no coordinate guessing. The five-periodic resonance is forced by the literal source recurrence.

## 6. The depth-five support shift and the corrected shear

The F2 native support changes at the same depth. Through depths `1..4`, the band points have the form

```text
P: (3+k, d+5k),
Q: (5+k, d+5k),
```

so extraction of `x^3 y^d` and `x^5 y^d` leaves ordinary polynomials in `w=xy^5`.

At depth five the first points move to

```text
P10: (2,0),(3,5),...,(13,55),
Q20: (4,0),(5,5),...,(23,95).
```

Relative to the old carrier normalization this is one extra factor `w^-1` on both sides. Therefore the literal depth-five substitutions are

```text
a_5 = P10/(lambda_P w R^3),
Q20 = lambda_Q w R^5 b_5.
```

If the first-resonance parameter `tau_1` is introduced by

```text
[T^5](PH^5-QH^3)
 = tau_1 lambda_Q/(lambda_P^2 w R),
```

then exact algebra gives

```text
Q20(tau_1)-Q20(0)
 = - tau_1 lambda_Q^2 R^4/(3 lambda_P^2).
```

There is **no `1/w` pole** in the corrected literal band. Therefore depth-five source polynomiality does not kill the resonant scalar; the invariant object is indeed the quotient by `span(R^4)`. This reproduces the later repaired F2 support-shift result and rejects the older, stronger claim that `tau_1` is forced to zero by a spurious `w=0` pole.

## 7. What is now attached and what remains open

The following interface is now exact at the level of the literal source equation:

```text
F2 edge w=xy^5
 -> toric chart (x,y)=(w t^-5,t)
 -> pole orders (15,25)
 -> endpoint row 36
 -> common-power law PH^5=QH^3
 -> no homogeneous modes at depths 1..4
 -> first homogeneous mode span(R^4) at depth 5
 -> corrected depth-five support shift leaves that mode polynomial.
```

This is already enough to rule out a false strategy: one must **not** try to remove the depth-five scalar by local polynomiality or by a noncanonical target shear.

What remains genuinely load-bearing is narrower:

1. prove the standard-pair-to-literal-band support dictionary for the actual `(75,125)` Keller pair under the published F2 coordinate changes;
2. prove the divisibility/polynomiality conditions making the common-power particulars at depths `2..4` actual source polynomials, rather than rational carrier expressions;
3. carry the quotient class at depth five, not a chosen representative, into the K5/K7 Hermite conditions;
4. identify which of those later conditions is invariant under the legal coordinate changes used in standardization.

The recurrence and the location/nature of the first resonance are no longer part of the gap.

`check_f2_first_resonance_crosswalk.py` independently verifies the displayed binomial coefficients, the exact homogeneous operator, the resonance pattern, the native support shift, and the corrected polynomial shear term.
