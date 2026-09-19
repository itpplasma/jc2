# R30 note 16 — q=3 `[2,2,2]` one-zero genus/delta exclusion

19 September 2026. **AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED.** The q=3
lower multiplicity-two frontier and JC2 remain **OPEN**. Companion checker:
`check_q3_two-two-two_one_zero_genus_delta.py`.

This note applies the compactified-fiber genus/delta mechanism to the literal
packet-13 `[2,2,2]` support when the nonzero quadratic `B0` vanishes at
exactly one of the three distinct double roots. The simple-zero and
double-zero cases are both treated. The argument is conditional on the
literal packet reconstruction, the submersion hypothesis, and the fixed
24-unit opposite-face budget; it does not address two `B0` zeros or the full
`[2,2,2]` partition.

## 1. Literal position-honest setup

Let

```text
W=(u-a)(u-c)(u-d),       A0=W^2,
Psi=A0+s*B0+s^2*C0+s^3*D0+s^4*E0,
P(x,y)=x^4*Psi(1/x,y),   lambda=b1+d0 != 0.           (1)
```

The packet bands are

```text
B0=b0+b1*u+b2*u^2,
C0=c0+c1*u+c2*u^2-2*a4*u^3-2*a5*u^4-2*u^5,
D0=d0-b2*u,
E0=u^4+a5*u^3+a4*u^2-(c2+a3)*u-(c1+a2),
```

where the `a_i` are coefficients of the actual factored `A0`; no source
translation is used. The root-separation divisor is

```text
Delta=(a-c)*(a-d)*(c-d) != 0.                       (2)
```

Assume `B0` is nonzero and has exactly one zero among `{a,c,d}`. The zero is
called `alpha`; it is either simple (`B0'(alpha)!=0`) or double
(`B0'(alpha)=0`, hence the quadratic coefficient `b2!=0`). At the other two
roots `B0` is nonzero.

## 2. Fixed budget forces one high-contact branch

At every root `rho` of `W`,

```text
A0'(rho)=0,   A0''(rho)=2*W'(rho)^2 != 0.             (3)
```

The smooth critical graph exists uniquely. Its first Euler coefficient is

```text
[s]G(s,rho+t(s))=3*B0(rho).                          (4)
```

Thus the two nonzero `B0` roots each contribute exactly one local polar unit:
`I_rho=1`. Under the fixed packet-13 opposite-face budget,

```text
I_a+I_c+I_d=24,
```

so the unique zero root must satisfy

```text
I_alpha >= 24-1-1 = 22.                              (5)
```

No later `g_n` formula is used in this forcing step.

## 3. The compactified fiber and its corner

Choose the critical value coefficient

```text
phi(s)=Psi(s,alpha+t(s)),
K=[s^4]phi(s),
f_K(s,u)=Psi(s,u)-K*s^4.                              (6)
```

Under submersion, `P-K` is reduced: a repeated factor would divide both
partial derivatives. The same holds for `f_K`. Its closure `C_K` in
`P1_s x P1_u` has exact bidegree `(4,6)`: the `s^4` coefficient is the monic
degree-four polynomial `E0-K`, and the `u^6` coefficient is one. There are no
boundary components. Therefore

```text
p_a(C_K)=(4-1)*(6-1)=15.                            (7)
```

At the only point over `u=infinity`, use `X=1/s`, `V=1/u`. The literal
packet identity is

```text
H(X,X^2)=X^12*(-K+lambda*X+(a1+c0)*X^2+b0*X^3+a0*X^4),
H_V(X,X^2) in X^8*C[X],
H_VV(0,0)=2.                                         (8)
```

The critical graph is `V_*(X)=X^2+O(X^8)`, so its critical value is

```text
eta(X)=-K*X^12+lambda*X^13+O(X^14).                  (9)
```

Because `lambda!=0`, the local Morse forms are `Y^2+X^12` when `K!=0` and
`Y^2+X^13` when `K=0`. In both cases

```text
delta_infinity=6,
number of local branches at infinity <=2.              (10)
```

No division by `lambda` is made.

## 4. No horizontal component on either one-zero stratum

Suppose a horizontal component `u=rho` occurred in the fiber. Then
`P(x,rho)=K` identically, hence `P_x(x,rho)=0`. If `P_y(x,rho)` were
nonconstant, it would have a complex zero and produce an affine critical
point, contradicting submersion. It is therefore enough to exhibit one
nonconstant coefficient in `P_y` at each possible root.

At the two roots where `B0` is nonzero, `P(x,rho)-K` already has nonzero
`x^3` coefficient `B0(rho)`, so they cannot be horizontal components.

At the unique zero `alpha`:

```text
simple zero:  [x^3]P_y(x,alpha)=B0'(alpha) != 0;
double zero:  [x]P_y(x,alpha)=D0'(alpha)=-b2 != 0.    (11)
```

The second line uses the literal packet relation `D0=d0-b2*u`; the double
zero of a nonzero quadratic forces `b2!=0`. Hence no horizontal component is
present in either legal one-zero stratum.

Every remaining projective component has nonconstant `u`, so its normalization
has a pole and meets the unique point at `u=infinity`. Distinct global
components give distinct local branches there, hence the number `R` of global
components satisfies `R<=2`. The normalization exact sequence gives

```text
sum_(p != infinity) delta_p <= p_a + R - 1 - delta_infinity
                         <= 15 + 2 - 1 - 6 = 10.     (12)
```

## 5. The high-contact branch spends at least eleven delta units

Along the smooth critical graph,

```text
G(s,alpha+t(s))=4*phi(s)-s*phi'(s).                  (13)
```

Its order is `I_alpha`. It is finite under submersion; otherwise the graph
would give a common algebraic component of `Psi_u` and `G`, hence affine
critical points away from `s=0`.

With `K` from (6), `I_alpha>=22` implies

```text
f_K(s,alpha+t(s))=s^I_alpha*unit.                    (14)
```

Indeed all coefficients below `I_alpha` vanish in (13), except the resonant
`s^4` coefficient represented by `K`. Since `Psi_uu(0,alpha)` is a unit,
parameter Morse splitting changes the completed local fiber to
`Y^2+s^I_alpha*unit=0`. Its normalization quotient has

```text
delta_alpha=floor(I_alpha/2) >= floor(22/2)=11.       (15)
```

This contradicts the away-from-corner upper bound (12).

Therefore, under the stated packet-13 submersion and 24-unit hypotheses, the
literal `[2,2,2]` strata with exactly one simple or exactly one double zero of
`B0` are excluded.

## Scope and nonclaims

The checker verifies the exact packet bidegree and corner identities, the
position-honest `B0'`/`D0'` horizontal pivots, the smooth-root first contact,
and the numerical genus/delta inequalities. The normalization exact sequence,
reducedness from submersion, and Morse/delta statements are the displayed
characteristic-zero arguments, not black-box CAS conclusions.

This note does not treat two simple zeros, a quadratic with two-root support,
other multiplicity-two partitions, other passports, or the unrestricted JC2
problem. It makes no finite-field or generic-dimension inference and claims
no full `[2,2,2]` closure beyond the two one-zero strata stated above.

## Verification

```text
python3 research/r30-general-polar-rules/check_q3_two-two-two_one_zero_genus_delta.py
```
