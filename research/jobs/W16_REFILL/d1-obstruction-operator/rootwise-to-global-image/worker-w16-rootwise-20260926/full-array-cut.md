# Degree-3 endpoint cut: exact residual finite array

26 September 2026. Consumer `W16_INTEGRALITY`. This is an exact narrowing of
the degree-`3d` endpoint block, not a full-array exclusion or source pair.
The scope remains the unchanged strict-membership source pair over `C`, with
all literal membership rows. No division by a possibly zero array coefficient
is used below.

## Exceptional stratum and scalar cut

In the overlap `p=2,q=3` with `deg(r)=3d`, the strict formulas force
`d=1,h=2,k=3,w=3`, and `r` has degree 3. Use the complete arrays

```text
A=A0+A1*z+X*z^2,       B=B0+B1*z+Y*z^2+B3*z^3,
P=X+A1*t+A0*t^2,        Q=B3+Y*t+B1*t^2+B0*t^3.
```

Here `A0=alpha*r^2`, `B0=beta*r^3`, and `alpha,beta` are nonzero. The exact
low rows of `R` are most safely kept cross-multiplied:

```text
B0^2=lambda*A0^3,
2*A0*B1=3*B0*A1,
B1^2+2*B0*Y=lambda*(3*A0^2*X+3*A0*A1^2).       (R0--R2)
```

Thus the existing second-layer fiber gives, for one particular compatible
solution and a nonzero scalar `u2`,

```text
X=Xstar+u2*T,   Y=Ystar+(3/2)*(beta/alpha)*r*u2*T,
T in C,         B1=(3/2)*(beta/alpha)*r*A1.
```

The last display for `B1` is shorthand for the cross-multiplied R1 row above.
The low Jacobian coefficient `X'Y-A1*B3'=kappa` is therefore exactly

```text
Xstar'*Ystar-A1*B3'-kappa
       +(3/2)*(beta/alpha)*u2*T*Xstar'*r = 0.    (E0-cut)
```

This is a polynomial identity in the marked variable `s`. It constrains the
same `B3` that occurs in R3 and the remaining Jacobian rows. If `Xstar'` is
zero, it reduces to `-A1*B3'=kappa`; no division by `Xstar'` is made. If it
is nonzero, the displayed identity is still retained as a polynomial
identity; no quotient is assumed constant or formed.

## Remaining full finite array

Since `W=Q^2-lambda*P^3`, the full relation `R` defines all four `G_i` from
the coefficients of `B^2-lambda*A^3` at orders 3 through 6 once R0--R2
hold:

```text
G0 = 2*B0*B3+2*B1*Y-lambda*(A1^3+6*A0*A1*X),
G1 = Y^2+2*B1*B3-lambda*(3*A1^2*X+3*A0*X^2),
G2 = 2*Y*B3-3*lambda*A1*X^2,
G3 = B3^2-lambda*X^3.                           (R3--R6)
```

These are polynomial definitions, not free choices of `G_i`. In particular,
the other low endpoint is the retained identity `G3=B3^2-lambda*X^3`.
Together with E0-cut, the positive-degree coefficients of the same Jacobian
`J(P,Q)=kappa`, named by ordinary `t` degree, are

```text
2*X'*B1+A1'*Y-A1*Y'-2*A0*B3' = 0,             (K1)
3*X'*B0+2*A1'*B1+A0'*Y-A1*B1'-2*A0*Y' = 0,   (K2)
3*A1'*B0+2*A0'*B1-A1*B0'-2*A0*B1' = 0,       (K3)
3*A0'*B0-2*A0*B0' = 0.                        (K4)
```

K3 vanishes identically after the cross-multiplied R1 row
`2*A0*B1=3*B0*A1` is differentiated and combined with
`A0=alpha*r^2`, `B0=beta*r^3`; K4 also follows directly from those leading
forms. Thus only K1 and K2 remain beyond the low endpoint. This `J(P,Q)`
form is equivalent to the required full `J(P,W)=2*kappa*Q`: substituting
`W=Q^2-lambda*P^3` gives
`2*Q*(J(P,Q)-kappa)=0`, and `Q` is nonzero since `B0` is nonzero. This
argument divides by no coefficient that might vanish.

## Corrected membership row and supersession

The canonical formula is `H^Q_j = sum_ell (-1)^(ell-j) C(ell,j) u^(2*ell+j) B_ell(1/u)`. Thus for `q=3,j=2`, the exact row is

```text
H^Q_2 = u^6*B1(1/u) - 3*u^8*B0(1/u) in C[u].
```

The earlier frozen version `full-array-cut-v1-superseded.md` transcribed `u^4*B1`. Under R1 and `H^P_1`, the leading terms of the corrected row both have exponent `u^-1` and cancel; it supplies no contradiction. The fixed-profile exclusion and its earlier PASS WITH SCOPE review are withdrawn. The remaining same-pair test is the complete R0--R6, K1--K2, E0-cut, and all seven literal membership rows below. The reviewed correction and its independent review are in `worker-global-image-correction-20260926/`.

## Complete literal membership rows

For the same ordinary coefficients, all rows required for `P,Q in I` are
the following polynomial-in-`u` conditions, with every coefficient evaluated
at `1/u`:

```text
H^P_0 = X - u^2*A1 + u^4*A0 in C[u],
H^P_1 = u^3*A1 - 2*u^5*A0 in C[u],
H^P_2 = u^6*A0 in C[u],

H^Q_0 = B3 - u^2*Y + u^4*B1 - u^6*B0 in C[u],
H^Q_1 = u^3*Y - 2*u^5*B1 + 3*u^7*B0 in C[u],
H^Q_2 = u^6*B1 - 3*u^8*B0 in C[u],
H^Q_3 = u^9*B0 in C[u].
```

Membership of `W` follows because `I` is a ring and `W=Q^2-lambda*P^3`;
these conditions impose every nonredundant `P,Q` row, not just the top degree
bounds. Polynomial termination is the requirement that `X,Y,B3` are
polynomials and that R3--R6 define the same polynomial `G`; it is not
replaced by any finite prefix.

## Status

After imposing E0-cut, the exact residual system is R0--R6, K1--K2, and all
seven displayed membership conditions, with the scalar `T` and `B3` shared
throughout. This identifies the exact same-pair finite-array test that the
prior endpoint calculation left open. The cut alone does not establish
compatibility or contradiction: no elimination of this residual system is
claimed. In particular this gives no J2 residue obstruction or
local-to-global obstruction when `deg(r)=3d`.
