# [3,1] continuation: the first full power row that sees G1

25 September 2026. This continues the sign-corrected `continuation.md` and
preserves both prior files. It derives a support-sensitive divisibility from
the exact `z^(D+1)` row. It does not solve that row with actual finite arrays.

## Exact row and support

Use the normalized arrays

```text
A(z)=sum_(i=0)^p A_i z^i, B(z)=sum_(i=0)^q B_i z^i,
B(z)^h-A(z)^k=z^D G(z), G(z)=G0+G1*z+...,
p=dh, q=dk, D=d(h+k)-2=p+q-2.
```

The first two nonzero power rows are exactly

```text
[z^D](B^h-A^k)=G0,
[z^(D+1)](B^h-A^k)=G1,
G1/G0=(w/p)*(A1/A0)+Z,
Z=eta/(sigma*Delta*(s-a)^2), Delta=b-a.
```

Only on the compatible specialization `A1=0` is `G1=G0*Z`; the derivation
below retains general `A1`.

For the second row, in full convolution notation,

```text
sum_(i_1+...+i_h=D+1) B_(i_1)...B_(i_h)
 - sum_(j_1+...+j_k=D+1) A_(j_1)...A_(j_k) = G1,
0<=i_l<=q, 0<=j_l<=p.
```

Since `D+1=p+q-1>max(p,q)`, neither sum has a term linear in a single
nonconstant array coefficient times only leading coefficients. The required
coefficient is built from at least two positive-index entries. This is a
genuine support restriction; `G1` cannot be assigned as a new coefficient
`A_(D+1)` or `B_(D+1)`.

## A two-coefficient logarithmic-derivative identity

Let `K=C(s)`, a characteristic-zero coefficient field, and set

```text
N(z)=h*A(z)*B_z(z)-k*B(z)*A_z(z).
```

The top possible coefficient of `N` at degree `p+q-1` is
`(h*q-k*p)A_p*B_q=0`. Hence `deg_z N<=p+q-2=D`. On the other hand, the exact
power identity implies `ord_z(N)>=D-1`. To see the precise leading terms,
write `V=(B^h-A^k)/A^k`. Since `A(0),B(0)` are nonzero in `K` and their
leading coefficients satisfy `B0^h=A0^k`, choose the formal root
`B=A^(k/h)*(1+V)^(1/h)` in `K[[z]]` with constant term `B0`.
Logarithmic differentiation gives

```text
N = A*B*V_z/(1+V).
```

Thus `N=z^(D-1)(n0+n1*z)` exactly: its degree and order leave only these two
coefficients. Expanding through one further order, putting
`a1=A1/A0`, `b1=B1/B0`, and using the exact `R1` relation
`b1=(k/h)*a1`, gives

```text
n0 = D*B0*A0^(1-k)*G0,
n1 = B0*A0^(1-k)*G0 * ((D+1)*Z + (D/p)*a1).
```

Here the scalar simplification is the identity
`D*(1+k/h-k)-k+(D+1)*w/p=D/p`, using `w=d(hk-h-k)+2` and `p=dh`.
Substituting the [3,1] leading profile
`A0=rho^h`, `B0=rho^k`, `G0=delta*rho^L*S`, `L=hk-h-k`, yields

```text
n0 = D*delta*S,
n1 = delta*S*((D+1)*Z + (D/p)*(A1/A0)).       (N31)
```

The polynomial array entries make `n1` a polynomial in `s`. Also
`S*Z=eta/Delta*(s-a)*(s-b)` is polynomial. Since `D/p!=0`, (N31) forces

```text
S*A1/A0 in C[s],
A1 divisible by S^(dh/2-1).                    (Div31)
```

Equivalently, let `Phi` be the unique formal hth root of `A`, with constant
term `rho`. The full power identity gives `B=Phi^k (mod z^D)`. Its first
coefficient satisfies
`Phi_1=A1/(h*rho^(h-1))` and is divisible by `S^(d/2-1)`.
This divisibility is absent from the unrestricted exact-system encoding; it
comes from the [3,1] pole form together with the finite z-degree bound.

## Does this eliminate the branch?

No contradiction follows from (Div31) plus M1 and the top membership rows.
The previous compatible low-row assignment has `A1=0`, so it satisfies
(Div31). In that assignment, `n0=D*delta*S` and
`n1=delta*(D+1)*S*Z` are both polynomials. The exact `z^(D+1)` row therefore
passes this necessary polynomiality check. This does not prove its full
convolution equation for supported arrays.

The next unresolved support bridge is explicit. Since `A_i=0` for `i>p`
and `B_i=0` for `i>q`, the common formal root `Phi` must satisfy

```text
[z^m]Phi^h = [z^m]Phi^k = 0,
max(p,q)+1 <= m <= D-1.
```

The hth root exists uniquely because `A` is a unit and the coefficient
field has characteristic zero. Since `B^h=A^k (mod z^D)`, the unit
`B/Phi^k` has hth power `1 (mod z^D)` and constant `1`; hence it is `1
(mod z^D)`. Thus the displayed zero coefficients follow from actual array
support, not from a choice of independent jets. Their number is
`D-max(p,q)-1=d*min(h,k)-3>=5`. In this interval the power whose native
array has the larger support first contributes the new vanishing equations;
the other power has already been zero since its shorter support ended.

More explicitly, for `Phi=rho+sum_(i>=1) phi_i*z^i`, the coefficient at
index `m` has the form

```text
h*rho^(h-1)*phi_m + lower_h(phi_1,...,phi_(m-1)) = A_m,
k*rho^(k-1)*phi_m + lower_k(phi_1,...,phi_(m-1)) = B_m.
```

Once `m>max(p,q)`, both right sides are zero. These two recurrences impose
one compatibility condition on the preceding `phi_i`; whether the first
such conditions contradict Div31 together with H and J remains unresolved.

The interval is nonempty: `D-max(p,q)=d*min(h,k)-2>=6`. Its first equation
already asks two power coefficients of one series to vanish at the same
index. Divisibility (Div31) constrains `Phi_1` but does not settle these
later coefficients. The full endpoint Jacobian row also remains active.
Thus the first full row seeing `G1` has a source-profile divisibility
consequence but is not yet eliminated under actual support.

## Independent exact arithmetic check

`check_dplus1_identity.py` checks the two displayed coefficients of `N` by
an independent rational square-root recurrence followed by direct
convolution. It uses `h=2,k=3,d=4`, `S=s^3(s-1)` at `s=2`, and `A1=0`.
It also reports that the resulting formal square root uses powers above the
actual `q=12` support. The script checks the coefficient formulas only; it
does not check a candidate full pair or prove feasibility for other data.

## Scope

All conclusions remain conditional on the reviewed selected `q_chart=1`
carrier and the [3,1] source-profile hypotheses, for even `d>=4`. No actual
full-array pair, contradiction, source admission, or transfer to other
charts is claimed.
