# R26 — exact F2 toric recurrence and first-resonance crosswalk

18 September 2026. **AUTHOR-PROOF.** Terminal verdict: **OPEN**.

This note takes the next mathematical step after the degree-frontier reset. It isolates an exact source-level identity from the Family-F2 support geometry and proves that the first four F2 common-power rows are forced by the literal Keller equation in the rational function field. Their polynomiality therefore forces the K2/K3/K4 divisibility conditions. The first genuine homogeneous freedom occurs exactly at depth five and is `span(R^4)`.

The recurrence and the K1--K4 common-power skeleton are therefore no longer part of the attachment gap. What remains is the legal standardization/support transport from an actual degree-`(75,125)` Keller pair to the normalized F2 band packet, followed by the invariant depth-five-and-later conditions.

## 1. Literal toric chart for the F2 edge

The corrected F2 source-band dictionary uses

```text
w = x y^5.
```

Take

```text
t = y,
x = w t^-5,
y = t.
```

For the degree-`(75,125)` F2 bands the leading P and Q faces have pole orders `15` and `25`. Define

```text
p(t,w) = t^15 P(w t^-5,t),
q(t,w) = t^25 Q(w t^-5,t),
```

so

```text
P=t^-15 p,
Q=t^-25 q,
p=sum_{i>=0} p_i(w)t^i,
q=sum_{j>=0} q_j(w)t^j.
```

The coordinate determinant is

```text
det d(x,y)/d(t,w) = -t^-5.
```

Thus `J_xy(P,Q)=kappa` becomes

```text
J_tw(P,Q)=-kappa t^-5.
```

## 2. Exact all-row Keller recurrence

Direct differentiation gives

```text
J_tw(P,Q)
=t^-41[-15p q_w+25p_w q+t(p_tq_w-p_wq_t)].
```

With prime denoting `d/dw`, put

```text
E_k=sum_{i+j=k}[(i-15)p_i q_j'+(25-j)p_i' q_j].
```

Then the complete literal source system is

```text
E_k=0       for k<36,
E_36=-kappa.
```

The first nonzero Keller endpoint is therefore row `36` for the structural reason

```text
(15+25+1)-5=36.
```

This independently explains the `OMEGA36` source-band label.

## 3. Leading common power

The F2 leading edge has

```text
p_0=lambda_P R(w)^3,
q_0=lambda_Q R(w)^5,
```

with `lambda_P lambda_Q !=0` and `deg R=4` in the normalized F2 packet.

For normalized formal series

```text
PH=1+a_1T+a_2T^2+...,
QH=1+b_1T+b_2T^2+...,
```

the common-power branch is

```text
PH^5=QH^3,
QH=PH^(5/3).
```

Its first coefficients are

```text
b_1=5a_1/3,

b_2=5(a_1^2+3a_2)/9,

b_3=-5(a_1^3-18a_1a_2-27a_3)/81,

b_4=5(a_1^4-9a_1^2a_2+54a_1a_3+27a_2^2+81a_4)/243.
```

Through depth four the literal F2 dictionary has

```text
a_1=P14/(lambda_P R^3),
a_2=P13/(lambda_P R^3),
a_3=P12/(lambda_P R^3),
a_4=P11/(lambda_P R^3).
```

Therefore the common-power rational particulars are

```text
Q24 = 5 lambda_Q R^2 P14/(3 lambda_P),

Q23 = 5 lambda_Q(3 lambda_P R^3 P13+P14^2)
      /(9 lambda_P^2 R),

Q22 = 5 lambda_Q(
          27 lambda_P^2 R^6 P12
         +18 lambda_P R^3 P13 P14
         -P14^3)
      /(81 lambda_P^3 R^4),

Q21 = 5 lambda_Q(
          81 lambda_P^3 R^9 P11
         +54 lambda_P^2 R^6 P12 P14
         +27 lambda_P^2 R^6 P13^2
         -9 lambda_P R^3 P13 P14^2
         +P14^4)
      /(243 lambda_P^4 R^7).
```

The point of the next section is that these are not optional carrier choices: the actual Keller rows force them in `C(w)`.

## 4. Homogeneous residual operator and rational uniqueness

Assume rows below depth `d` agree with the common-power particular. Keep `p` fixed and change only `q_d` by a residual `h(w)`. The row-`d` change is

```text
-15p_0 h'+(25-d)p_0'h
=-3 lambda_P R^2[5Rh'-(25-d)R'h].                 (1)
```

Hence every homogeneous residual satisfies

```text
5Rh'-(25-d)R'h=0,                                  (2)
```

and in an algebraic extension its nonzero solutions are

```text
h=c R^((25-d)/5).                                  (3)
```

For `d=1,2,3,4`, the exponents are

```text
24/5, 23/5, 22/5, 21/5.
```

There is no nonzero solution of (2) in `C(w)`. Indeed, if `h in C(w)^*`, then at every finite root `alpha` of `R`,

```text
ord_alpha(h)=((25-d)/5) ord_alpha(R).
```

Because `5` is coprime to `25-d` for `d=1..4`, every root multiplicity of `R` would have to be divisible by five. Their sum is `deg R=4`, impossible.

This rational-function argument is stronger than a polynomial-mode statement: it does **not** require the common-power particular to be polynomial first. The difference

```text
actual q_d - rational common-power particular
```

lies in `C(w)` and solves (2), so it must vanish.

Therefore the literal Keller recurrence forces

```text
q_d = q_d^(common power)
```

for every `d=1..4`.

## 5. Original-ring divisibility is forced, not assumed

The actual toric coefficients `q_d(w)` come from the literal polynomial source band and are polynomials in `w`. Since the rational common-power expressions above are equal to the actual `q_d`, they must be polynomial.

At depth two this immediately gives

```text
R | P14^2.                                          (K2)
```

At depths three and four it gives the exact higher divisibility conditions

```text
R^4 |
  27 lambda_P^2 R^6 P12
 +18 lambda_P R^3 P13 P14
 -P14^3,                                            (K3)
```

and

```text
R^7 |
  81 lambda_P^3 R^9 P11
 +54 lambda_P^2 R^6 P12 P14
 +27 lambda_P^2 R^6 P13^2
 -9 lambda_P R^3 P13 P14^2
 +P14^4.                                            (K4)
```

These are precisely the kind of original-ring root-jet/divisibility conditions that had been treated as part of the carrier attachment. Once the normalized F2 leading/support packet is legally reached, K1--K4 follow directly from the actual Keller equation and polynomiality of its literal source bands.

This is the main new mathematical gain of the note.

## 6. First resonance occurs exactly at depth five

For `d=5`, equation (3) becomes

```text
h=cR^4.
```

Thus the first homogeneous kernel is exactly

```text
span(R^4).
```

The five-periodic resonance is forced by the literal source recurrence; it is not a carrier convention.

## 7. Depth-five native support shift and corrected shear

The support changes at the same depth. For `d=1..4`, band points have

```text
P: (3+k,d+5k),
Q: (5+k,d+5k).
```

At depth five they begin

```text
P10: (2,0),(3,5),...,(13,55),
Q20: (4,0),(5,5),...,(23,95).
```

Relative to the previous carrier normalization, both sides acquire one `w^-1` shift. Hence

```text
a_5=P10/(lambda_P w R^3),
Q20=lambda_Q w R^5 b_5.
```

If the resonance parameter `tau_1` is introduced by

```text
[T^5](PH^5-QH^3)
=tau_1 lambda_Q/(lambda_P^2 w R),
```

then exact algebra gives

```text
Q20(tau_1)-Q20(0)
=-tau_1 lambda_Q^2 R^4/(3 lambda_P^2).
```

There is no `1/w` pole. Literal depth-five polynomiality therefore does **not** force `tau_1=0`; the invariant datum is the quotient by `span(R^4)`. This agrees with the repaired F2 support-shift calculation and explicitly rejects the older spurious-pole inference.

## 8. Exact attachment achieved, and the remaining gap

At the level of any source pair already in the normalized F2 support packet, the following chain is now proved:

```text
w=xy^5
 -> toric chart (x,y)=(w t^-5,t)
 -> exact endpoint row 36
 -> leading (3,5) common power
 -> actual rows 1..4 equal the rational common-power particulars
 -> polynomial source bands force K2/K3/K4 divisibility
 -> first homogeneous freedom is span(R^4) at row 5
 -> corrected row-5 support leaves that freedom polynomial.
```

So the missing theorem is **not** the K1--K4 source recurrence anymore.

What remains load-bearing is:

1. prove that the published standardizing coordinate changes take an actual degree-`(75,125)` Keller pair into exactly this normalized F2 literal support packet, with all coefficient guards used above;
2. transport the row-five quotient class modulo `R^4`, not a chosen representative, into the corrected K5/K7 Hermite conditions;
3. prove that the later obstruction consumed is invariant under every legal standardization choice;
4. if that later obstruction has survivors, lift one survivor back through the actual coordinate chain and record the first exact source equation that fails or succeeds.

`check_f2_first_resonance_crosswalk.py` verifies the displayed binomial coefficients, `Q24..Q21`, the homogeneous operator, resonance exponents, depth-five support shift, and corrected polynomial shear term by exact symbolic algebra. Finite symbolic replay is evidence for these identities only, not for the published reduction or unrestricted JC2.
