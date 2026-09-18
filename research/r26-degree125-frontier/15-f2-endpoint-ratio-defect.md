# R26 — first nonzero Keller endpoint as a scalar ratio defect

18 September 2026. **AUTHOR-PROOF + exact scoped checker.** Terminal verdict: **OPEN**.

The Family-F2 zero-row mechanism has now been exhausted at the current scope: note 12 gives an exact simultaneous-polynomial common-power control for the `a=1` class, and note 14 kills every `deg a>0` class at Q15. The surviving mechanism must therefore use information which the common-power control does not satisfy. This note isolates that information in the first nonzero Keller row

```text
E_36=-kappa.
```

The result is not a closure of Family F2. It does, however, compress the endpoint from two coupled toric series to one scalar ratio defect, identify the exact resonance ladder, and remove a misleading endpoint subproblem: the constant term of `E_36` at `w=0` is only the affine Jacobian at the origin and is therefore tautological. The first useful endpoint object is the nonconstant reduced row `(E_36+kappa)/w`, or its residue at the nonzero roots of `r`.

## 1. Exact endpoint identity

Retain the literal F2 toric chart

```text
w=x y^5,
t=y,
x=w t^-5,
y=t,
p=t^15 P,
q=t^25 Q.
```

Set

```text
F(t,w)
 = -15 p q_w +25 p_w q
   +t(p_t q_w-p_w q_t).
```

Then the Keller equation is exactly

```text
F(t,w)=-kappa t^36,
```

and `F=sum_k E_k(w)t^k`.

Introduce the scalar target/source ratio defect

```text
L = log(q^3/p^5).
```

This is used only as a formal logarithmic derivative, so no choice of a global logarithm is involved. Direct differentiation gives the exact identity

```text
boxed:
F
 = p q [
      -5 L_w
      +(t/3) ((log p)_t L_w-(log p)_w L_t)
   ].
```

Equivalently, the complete Jacobian defect is carried by the single rational ratio

```text
q^3/p^5 = Q^3/P^5.
```

In particular, on the common-power control `q^3/p^5=constant`, both logarithmic derivatives vanish and therefore `F=0` identically. This makes precise why no argument using only identities shared with the common-power control can supply the nonzero Keller endpoint.

## 2. First-defect transport and the resonance ladder

Write

```text
p_0=lambda_P c^3,
q_0=lambda_Q c^5,
c=w r,
r(0)!=0.
```

Suppose the first nonzero coefficient of `L` occurs at depth `m`:

```text
L=L_m(w)t^m+O(t^(m+1)).
```

At that first depth, the exact identity above has no contribution from lower `L`-coefficients. Since

```text
(log p_0)_w=3c'/c,
```

the coefficient is

```text
E_m
 = -lambda_P lambda_Q c^8
     (5 L_m' + m c'/c L_m).
```

Thus for every zero row `m<36`,

```text
5 c L_m' + m c' L_m=0,
```

so

```text
L_m = gamma c^(-m/5).
```

Because `c=w r` has a simple zero at `w=0`, rationality of `L_m` forces

```text
boxed: 5 | m.
```

Hence a first departure from the common-power branch can occur only at

```text
m=5,10,15,20,25,30,35
```

before the endpoint. This is the scalar-ratio explanation of the five-step resonance spacing seen in the coefficient recurrence. It uses the literal simple `w`-factor in `c`; dropping that factor would lose this argument.

At `m=36` the same transport operator is the principal endpoint operator. After all already-determined lower ratio-defect terms are moved to the known side, the new coefficient `L_36` enters only through

```text
boxed: D_36(L_36)=5 c L_36'+36 c' L_36.
```

The nonzero `kappa` therefore enters a one-dimensional inhomogeneous transport problem rather than a new two-series row problem. Lower resonance data still contribute to its forcing, so this statement alone is not a contradiction.

## 3. The endpoint constant at `w=0` is affine and tautological

The literal source support gives, for every depth,

```text
ord_w p_i >= max(0,ceil((15-i)/5)),
ord_w q_j >= max(0,ceil((25-j)/5)).
```

For `i+j=36`, a term in

```text
E_36=sum_{i+j=36}[(i-15)p_i q_j'+(25-j)p_i' q_j]
```

can have a nonzero constant value at `w=0` only if the sum of the two lower bounds is at most one. The only candidate pairs are

```text
(i,j)=(10,26),(11,25),(15,21),(16,20).
```

The row prefactors kill the middle two candidates, while the undifferentiated vanishing factor kills one term in each of the remaining pairs. Therefore

```text
boxed:
E_36(0)
 = -p_10'(0) q_26(0)
   +p_16(0) q_20'(0).
```

Returning to the original polynomial coefficients,

```text
p_10'(0)=P_x(0,0),
p_16(0)=P_y(0,0),
q_20'(0)=Q_x(0,0),
q_26(0)=Q_y(0,0).
```

Hence

```text
boxed:
E_36(0)=-J(P,Q)(0,0)=-kappa.
```

So evaluation of the endpoint at `w=0` contains no high-edge information at all. It merely recovers local invertibility at the affine origin. An endpoint attack based on that scalar cannot close F2.

## 4. The reduced endpoint is the first useful target

For an arbitrary polynomial Jacobian

```text
J(P,Q)=sum_{a,b} j_ab x^a y^b,
```

the toric identity gives

```text
F(t,w)
 = -sum_{a,b} j_ab w^a t^(36+b-5a).
```

Therefore

```text
boxed:
E_36(w)=-sum_{a>=0} j_(a,5a) w^a.
```

For a Keller pair this entire weight-zero slice must be the constant `-kappa`. Since the constant coefficient is already the affine determinant, the genuinely new endpoint equations are exactly

```text
boxed:
Ehat_36(w):=(E_36(w)+kappa)/w = 0.
```

Moreover `deg J<=198`, so `6a<=198` on the weight-zero line and

```text
boxed: deg_w E_36<=33,
boxed: deg_w Ehat_36<=32.
```

Thus the first nonzero Keller row contains at most 33 nonconstant scalar equations after the tautological affine coefficient is removed.

## 5. Consequence for the live attack

The zero-row staircase is no longer the correct producer. The endpoint calculation should be organized as follows.

1. Keep the already-proved `a=1` full-lift relations and the five-step ratio resonances.
2. Eliminate the known lower ratio-defect coefficients from the exact scalar identity for `F`.
3. Compute the reduced endpoint `Ehat_36`, not merely `E_36(0)`.
4. First reduce `Ehat_36` modulo `r` (and, if necessary, modulo its squarefree factors `d,tau`). The roots of `r` are nonzero, so the affine-origin tautology is absent there.
5. A contradiction must be a nonzero residue/degree obstruction in this reduced endpoint. If native late bands interpolate every residue modulo `r`, record that as the endpoint analogue of the Q12 dead end rather than descending blindly to Q11/Q10.

This packet changes the frontier but does not claim Family-F2 exclusion. In particular, it does not show that the lower resonance forcing in `D_36(L_36)` is incompatible with a polynomial pair.

The adjacent checker verifies the exact logarithmic identity, the first-defect transport coefficient, the `w=0` support audit, and the endpoint degree bound.

JC2 remains **OPEN**.
