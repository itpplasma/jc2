# q=2 positive-weight subdiagonal: exact row deficit and lowest-J repair

26 September 2026. This packet treats only the strict range `d/2 < R < d`
for the admitted chart `X=w^2`, `Y=w^-3(c-w^2)`, with the terminal data
`D=dh`, `a_top=hR` (or `D=dk`, `a_top=kR`) and `gcd(h,k)=1`, `h,k>=2`.
It is conditional on that chart/profile and proves no chart admission or
source-wide W16 statement.

## Exact row deficit for one leading weight

Fix an output of `Y`-degree `D`, and a monomial `c X^a Y^D` in its top
coefficient, with positive weight `nu=2a-D>0`. Put

```text
epsilon = D mod 2 = nu mod 2,
T = (D-epsilon)/2,
M = ceil(nu/2),
N = T-M.
```

The exact all-row q=2 membership condition and parity imply that the full
weight polynomial has the unique form

```text
C_nu(z) = z^epsilon (z^2-1)^M H_nu(z^2),   deg H_nu <= N.
```

The coefficient of `z^D` is the leading coefficient of `H_nu`, so fixing
the top-row monomial fixes that leading coefficient. The remaining `N`
coefficients of `H_nu` are free. In descending row order, the coefficients
on rows `Y^D,Y^(D-2),...,Y^(D-2N)` can be prescribed successively (the
change from the coefficients of `H_nu` is triangular with diagonal 1);
rows below `Y^(D-2N)` are then determined. Thus the sharp first forced
row is `t=N+1`, i.e. `Y^(D-2N-2)`, not a separate independent deficit at
each row.

For the top monomial `a=hR`, this becomes

```text
N = h(d-R)       if D=dh is even,
N = h(d-R)-1     if D=dh is odd.
```

The same formula with `k` applies to `Q`. In the strict positive range,
`d-R>=1`, so `N>=1` in both parities. In fact the minimum row degree in
the canonical completion `H_nu=z^N` is `D-2M`, at least `2h(d-R)` when
`D` is even and `2h(d-R)-1` when `D` is odd. Hence these canonical top
completions have zero coefficients at `Y^0` and `Y^1`.

This count is per full weight block. Coefficients in its successive rows
are linked by the same polynomial `H_nu`; their deficits cannot be added
as though they were independent variables. Different weights occupy
different `X`-degrees in each fixed row, so their coefficient blocks are
separate.

## The low Jacobian coefficient is not forced to vanish

Although the canonical completion has zero bottom rows, the free constant
coefficient of `H_nu` is available because `N>=1`. Adding a constant to
`H_nu` changes the row `Y^epsilon` without changing the top coefficient.
Thus membership does not force the low coefficient used in the constant
Jacobian row to vanish.

There is also a uniform exact repair at that one Jacobian row. Starting
with canonical all-row members `P0,Q0` having the required terminal top
coefficients and zero `Y^0,Y^1` rows, set

```text
B = X^2 Y^2 - X,       P = P0 - kappa B,       Q = Q0 + Y.
```

`B` is a q=2 chart member: its only weight polynomial is `z^2-1`, divisible
by `(z+1)`; `Y` has nonpositive weight. Neither changes the prescribed top
coefficient since `D>=dh>=6` and `s>=dk>=6`. The constant-in-`Y`
coefficient of `P_X Q_Y-P_Y Q_X` is exactly `kappa`: the bottom rows are
`p0=kappa X`, `p1=0`, `q0=0`, `q1=1`, so `p0' q1-p1 q0'=kappa`.
Direct substitution verifies all-row membership for the canonical
completion and these repairs in the sample verifier.

This is only an exact repair of the lowest Jacobian coefficient. The
higher `Y`-coefficients of the bracket are generally nonzero and are not
claimed to cancel. Therefore the result rules out a proposed cumulative
membership-deficit argument for forcing the coefficient needed by
`J=kappa` to vanish, but it does not produce a bracket-one pair or close
the full same-array system. The remaining problem is to couple these
weight-block parameters to all higher Jacobian rows (and, for an actual
source, to chart admission and source constraints).

## Scope and non-claims

The calculation uses source variables `X,Y`; the cover parameter `w` is
used only to test the admitted chart. `C(X,Y)=C(w^2,Y)` remains a proper
subfield of `C(w,Y)`. No q=1 formula, actual chart realization, full
Keller pair, W16 conclusion, or JC2 conclusion is asserted.
