# Resonant off-line top-support rows

**Disposition: all-degree narrowing; no exclusion.** In the dispatched selected
`q_chart=1,n=3,beta=s` simple-root profile, the known top coefficient forces a
whole block of higher normal Taylor support rows. For every even `d=2m>=6`
and coprime `h,k>=2`, let `L=hk-h-k` and `w=dL+2`. If
`W=Q^h-lambda*P^k=sum_{i>=0} x^i W_i(t)` with `x=s-a`, then

```text
[t^w] W_i = 0                    for 0 <= i <= mL,
[t^w] W_(mL+1) = c0 != 0.
```

Here `c0` is the nonzero scalar in the reviewed leading coefficient
`[t^w]W(s,t)=G_0(s)=c0*(s-a)^(mL+1)`. In particular the minimal surviving
profile `d=6,h=2,k=3` has the new rows `[x^2 t^8]W=[x^3 t^8]W=0`, where
`x=s-a`; the first off-line packet recorded only the first-normal
row. These are exact same-pair support conditions required by the full power
identity, not a new condition on an independently chosen mate.

## Proof

The exact finite identity is `Q^h-lambda*P^k=t^w G(s,1/t)` with
`deg_z G<=w`. Its coefficient of `t^w` is exactly `G_0(s)`, and the reviewed
simple-root calculation gives `G_0(s)=c0*(s-a)^(mL+1)`, `c0!=0`. Taylor
expansion in the unchanged marked coordinate gives

```text
[t^w]W_i = (1/i!)*(d^i/ds^i)G_0(a).
```

The displayed rows follow by differentiating this monomial. The first
nonzero coefficient occurs at `i=mL+1`, where it is `c0`. Since `m>=3` and
`L>=1`, this always includes the second and third normal support rows. No
change from `s` to `x` is made in any membership row.

## First gap

This gives no contradiction with the Jacobian or membership equations. The
first possible contradiction from this particular coefficient is at normal
order `mL+1`, where the required coefficient is nonzero, and would need an
independent consequence of the other same-pair rows forcing it to vanish.
The current exact prefix does not impose that consequence. In the minimum
case, the specific earlier extension already fails at global `t^33` and
`[s^2 t^0]J`; those failures cannot be used to conclude that every extension
violates the new `t^8` rows. I found no uniform elimination of the resonant
off-line branch and no full compatible array.

The exact unresolved bridge is to derive from all `R_n`, `E_n`, and literal
`H^P_j,H^Q_j` rows either a forced zero for `[t^w]W_(mL+1)` or a compatible
nonzero value, with the same `P,Q` and `kappa!=0`. Nothing here uses zero-J
evidence. No chart admission, source admission, universal W16 coverage, or
JC2 conclusion follows.

## Reproduction

Run `python3 verify_support_rows.py`. It checks the derivative/Taylor
coefficient formula with exact SymPy arithmetic over coprime `h,k` and
`m>=3`, including `(m,h,k)=(3,2,3)`. The uniform claim itself follows from
the displayed monomial differentiation; the script is an exact arithmetic
sanity check, not a substitute for the reviewed leading-coefficient lemma.

Inputs, output, and verifier hashes are frozen in `freeze.json`.
