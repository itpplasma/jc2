# E1 eliminates the first non-top coefficient when D>=2

## Scope

Retain the exact selected strict q-chart=1 same pair and notation of
`continuation-lead6-20260926-result.md`: `p=dh`, `q=dk`,
`a_0=alpha*r^h`, `b_0=beta*r^k`, and
`B^h-lambda*A^k=z^D G`, with `J(P,Q)=kappa!=0`. This note continues the
first non-top-row test and does not change chart scope.

## Exact first Jacobian coefficient

The coefficient of `z^1` in

```text
E=A_s*(q*B-z*B_z)-(p*A-z*A_z)*B_s=kappa*z^N
```
is, since `N=dh+dk-1>=4`, exactly zero:

```text
q*a_0'*b_1 - a_0'*b_0 + q*a_1'*b_0
 - p*a_0*b_1' - (p-1)*a_1*b_0' = 0.                 (E1)
```
For `D>=2`, the `z^1` power row is exactly

```text
b_1 = (k*beta/(h*alpha))*r^(k-h)*a_1.                (C1)
```
Substitution in (E1) cancels the coefficient of `a_1'` identically and
leaves

```text
k*beta*r^(k-1)*r'*(a_1-alpha*h*r^h)=0.                 (E1')
```
This is a same-array identity and requires neither division by `r` nor
specialization at its roots. Consequently:

* If `r` is nonconstant,
  `a_1=alpha*h*r^h`, hence `b_1=k*beta*r^k`.
* If `r` is constant, E1' gives no restriction on `a_1`; this is a real
  boundary of the argument.

At any content root these forced first corrections have orders `h*ord(r)`
and `k*ord(r)`, respectively, so they meet the vertical endpoint lower
bounds (at least 2 and 1, in either endpoint orientation). The endpoint data
therefore do not contradict E1'.

## What remains after E1'

For nonconstant `r` and `D>=3`, the next power row is

```text
h*b_0^(h-1)*b_2 + binom(h,2)*b_0^(h-2)*b_1^2
 - lambda*(k*a_0^(k-1)*a_2 + binom(k,2)*a_0^(k-2)*a_1^2)=0. (R2)
```
For `D=2`, its right hand side is instead `gamma`; R2 must not be used as a
zero equation. For `D=1`, neither C1 nor E1' follows: the exact first power
row is

```text
h*b_0^(h-1)*b_1-lambda*k*a_0^(k-1)*a_1=gamma,
```
and E1 remains the independent equation displayed above.

When `D>=2` and `r` is nonconstant, `a_1,b_1` are now fixed multiples of
`a_0,b_0`. The first non-top membership rows from the inherited capsule
therefore reduce to explicit tests on the leading quotients
`L_P=alpha*r^h/U_P`, `L_Q=beta*r^k/U_Q`:

```text
[u^v](c_P*u^(3p-3)*L_P(1/u)-p*u^(3p-1)*L_P(1/u))=0, 0<=v<K_P,
[u^v](c_Q*u^(3q-3)*L_Q(1/u)-q*u^(3q-1)*L_Q(1/u))=0, 0<=v<K_Q,
```
where `c_P=h` and `c_Q=k`. These identities do not
immediately contradict the already-required top rows: they compare distinct
coefficients of the leading quotient. The lower `H_0,H_1` rows remain
separate, as do R2, all later power/Jacobian rows, and polynomial
termination. The empty-content case `U_P=U_Q=1` has no low-u tail equations.

## Disposition

This is a genuine narrowing of the `D>=2`, nonconstant-r branch: the exact
first Jacobian row forces both first non-top coefficients to scalar multiples
of their leading coefficients. It is not an exclusion. The precise next test
is compatibility of this forced pair with R2 (using RHS `0` for `D>=3` and
`gamma` for `D=2`), `E_2`, the indicated H tails, and the exceptional lower
membership rows. The constant-r boundary and all `D=1` arrays remain open;
no content budget, chart admission, source coverage, W16, or JC2 conclusion
follows.
