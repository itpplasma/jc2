# Quintic-root: coupled zero-shift cut for the two near-neighbor profiles

25 September 2026. **Exact same-array narrowing; the shifted tail remains open.**
This continuation goes beyond the reviewed R2/A1 bounds for `(h,k)=(2,3)` and
`(3,2)`. It combines the zero-shift power row `R3` with the same-array
Jacobian rows `E2,E3`. It does not solve the requested shifted rows
`R_D,...,R_(D+w)` or the full membership/end-point system.

## Frozen scope

Keep the selected `q_chart=1,n=3,beta=s` carrier and the reviewed
quintic-root profile. Let `x=s-a`, let `d>=6` be even, and keep the same
polynomial arrays `A,B,G` from one unchanged pair `P,Q` with `kappa!=0`:

```text
p=dh, q=dk, w=d(hk-h-k)+2, D=d(h+k)-2,
A0=alpha*x^M, B0=beta*x^N, G0=c0*x^C,
M=5p/2, N=5q/2, C=5w/2,
G1=(w*c0/(p*alpha))*x^(C-M)*A1
   -(c0*eta/(3*sigma))*x^(C-4), alpha*beta*c0*eta*sigma != 0.
```

For both profiles, `w=d+2` and `D=5d-2>3`, so `R3` is an exact zero-shift
row. All coefficients are polynomials in the same marked variable. The full
`R/J/H` system and both lowest-`t` endpoints remain required throughout.

The imported bounds are the reviewed G1/R1 and R2 results: for `(2,3)`,
`ord_x(A1)>=5(d-2)/2`; for `(3,2)`,
`ord_x(A1)>=5(d-1)`. The new conclusions below are conditional on those
reviewed inputs and do not change their scope.

## Pair `(h,k)=(2,3)`

Here `p=2d`, `q=3d`, `M=5d`, `N=15d/2`, and `C=5d/2+5`. The zero-shift
power equations through `R3` give, in the rational function field,

```text
B3=(3/2)(B0/A0)A3 +(3/4)(B0/A0^2)A1*A2
                         -(1/16)(B0/A0^3)A1^3.
```

Write `v=ord_x(A1)` and `n=ord_x(A2)`, with infinite order for a zero
coefficient. The three displayed terms have orders at least
`5d/2`, exactly `v+n-5d/2`, and exactly `3v-15d/2`, respectively. If
`v<5d/2`, put `delta=5d/2-v>0`. The cubic term has order `-3*delta`, the
mixed term has order at least `-delta`, and the linear term has nonnegative
order. Its nonzero cubic coefficient is therefore the unique lowest term,
contradicting polynomiality of `B3`. Thus

```text
A1=0  or  ord_x(A1)>=5d/2.                         (1)
```

There is a further coupled cut. Assume `A1=a*x^v+...` is nonzero and write
`v=5d/2+epsilon`, `epsilon>=0`. Suppose `epsilon<5d/6`. The E1 identity
above makes the first term of `G1` uniquely lowest, with

```text
ord_x(G1)=5+epsilon,
[G1]_(5+epsilon)=(w*c0/(p*alpha))*a.
```

In `E2`, the `(A0,G2)` term has order at least `M-1`; the right side
`2*kappa*B1` has order `M+epsilon`. The `(A1,G1)` term has order
`C-1+2*epsilon`, strictly below `M-1`. Its only possible cancellation
below `M-1` is the `(A2,G0)` term. If `A2=b*x^n+...`, its leading
coefficient factor is `F2(n)=w*n-(p-2)*C`; its kernel order is `5(d-1)`,
above `2*epsilon` in this range. Therefore cancellation forces
`n=2*epsilon`. At that order the derivative factors are

```text
L2=(d-2)*(5*(d-1)/2-epsilon),
F2(2*epsilon)=(d+2)*(2*epsilon-5*(d-1)),
```

and matching leading coefficients forces

```text
ord_x(A2)=2*epsilon,
[A2]_(2*epsilon)=(d-2)/(4*d*alpha)*a^2.          (2)
```

Now use `E3`. Its `(A2,G1)` term has order `3*epsilon+4` and nonzero leading
coefficient: the derivative factor is `4*epsilon-10*(d-1)`. Every other
left term has strictly higher order: the `(A1,G2)` term is bounded below by
`5d/2+epsilon-1`, the `(A3,G0)` term by `C-1`, and the `(A0,G3)` term by
`M-1`. The right side `2*kappa*B2` has order at least `5d/2+2*epsilon`,
also higher. These comparisons use `epsilon<5d/6` and `d>=6`. Hence `E3`
cannot hold. Combining with (1), every full same-array solution in this
profile must satisfy

```text
A1=0  or  ord_x(A1)>=5d/2+ceil(5d/6).              (3)
```

## Pair `(h,k)=(3,2)`

Here `p=3d`, `q=2d`, `M=15d/2`, `N=5d`, and `C=5d/2+5`. Start from
the reviewed bound `ord_x(A1)>=5d-5`. If `A1` is nonzero, write
`ord_x(A1)=5d-5+delta`. We show `delta` cannot be `0,1,2,3,4`.

For any such `delta`, `G1` has order `delta` and leading coefficient
`g=(w*c0/(p*alpha))*a`, where `A1=a*x^(5d-5+delta)+...`. In `E2`, the
`(A0,G2)` term has order at least `M-1`; the right side `6*kappa*B0*B1`
has order `M-5+delta`, which exceeds the `(A1,G1)` order
`5d-6+2*delta` by `5d/2+1-delta`. The latter is below `M-1`, so at its
order only the `(A1,G1)` and `(A2,G0)` terms can cancel. Thus cancellation
forces

```text
ord_x(A2)=5d/2-10+2*delta,
[A2]_(5d/2-10+2*delta)=(d-1)/(3*d*alpha)*a^2.      (4)
```

For an `A2` leading order `n`, the `(A2,G0)` term has coefficient factor
`F3(n)=w*n-(p-2)*C`, whose kernel order is `15d/2-5`; this exceeds the
matching order `5d/2-10+2*delta` for `delta<=4`. At the matching order the
factor is `w*(2*delta-5*(d+1))`, nonzero in this range.

The exact `R3` coefficient is

```text
B3=(2/3)(B0/A0)A3 -(2/9)(B0/A0^2)A1*A2
                         +(4/81)(B0/A0^3)A1^3.
```

Using (4), its mixed and cubic terms have the same order
`-5d/2-15+3*delta`, which is strictly below the linear term's lower bound
`-5d/2`. Polynomiality of `B3` therefore forces their leading coefficients
to cancel, giving

```text
[A2]_(5d/2-10+2*delta)=(2/(9*alpha))*a^2.          (5)
```

Equations (4) and (5) would imply `d=3`, contrary to even `d>=6`. Therefore

```text
A1=0  or  ord_x(A1)>=5d.                            (6)
```

## What this does and does not test

These are necessary same-array cuts from `R3,E2,E3`; no coefficient is
introduced independently from its `A,B,G` array. They are not contradictions
for `A1=0` or for the higher orders in (3),(6), and they do not use the
shifted power rows.

## Exact arithmetic check

Run `python3 research/jobs/W16/delta-one-survivor-lifts/quintic-root/children/shifted-power-precut-20260925/verify_shifted_power_precut.py`.
It reconstructs `R1`--`R3` by raw power-coefficient convolution, then evaluates
the defining Jacobian sums and right sides in sparse Laurent polynomials with
exact SymPy coefficients. It checks the displayed `B3` formulas, the leading
`E2` cancellations, and the `E3` / `R3` nonzero coefficients for even
`d=6,8,10,12,14`, over every admissible tested `epsilon` and
`delta=0,...,4`. A deliberate change to one `E2` derivative weight is
detected. Output: `PASS: 193 exact raw-convolution/Jacobian cases; mutation
rejected`.

This is a bounded algebra check, not a proof of the order inequalities for all
even `d`; those use the exact comparisons in the argument above. It does not
verify any shifted power row, membership row, or endpoint.

The first shifted row is the coefficient of `t^w` in the ordinary power
identity. Writing `P=sum a_l(s)t^l`, `Q=sum b_l(s)t^l`, it is

```text
(2,3):  sum_(i+j=w) b_i*b_j - lambda*sum_(i+j+k=w) a_i*a_j*a_k = G0,
(3,2):  sum_(i+j+k=w) b_i*b_j*b_k - lambda*sum_(i+j=w) a_i*a_j = G0.
```
The remaining shifted rows are its lower-`t` coefficients. This packet has
not eliminated those rows against all `H^P_j,H^Q_j` or the lowest-`t`
conditions. Those endpoint equations still include

```text
G_w=b_0^h-lambda*a_0^k,
a_0'*b_1-a_1*b_0'=kappa,
```
with the corresponding last `E` row following from these identities.

**First remaining gap:** relate the high-`t` root-order data in (3),(6) to
the low-`t` coefficients in the shifted rows using the complete membership
system, and then test both endpoints. No all-degree full-array verdict,
chart-admission claim, literal-integrality conclusion, or JC2 conclusion is
obtained.
