# Controller erratum: second-order power support

This corrects the interpretation of the frozen prefix in `result.md`; the
original result, verifier, freeze, and review remain unchanged.

For its displayed second jets

```text
P = p + s*r + s^2*U + ...,
Q = q + s*v + s^2*V + ...,
```

the coefficient of `s^2` in `Q^2-P^3` is

```text
W2 = v^2 + 2*q*V - 3*p*r^2 - 3*p^2*U.
```

Exact expansion gives

```text
[t^10]W2 = -107639447832/18420660721,
[t^9] W2 = -754224614190/18420660721.
```

Thus these jets satisfy `J1` but fail the full coefficientwise power-support
condition `deg_t(Q^2-P^3) <= 8` already at order `s^2`. By `s`-order, this is
the first failed support row, with leading offending `t`-degree 10. The cited
`t^33` term remains the first nonzero term when scanning the full constructed
extension by descending `t`-degree. The first-order checks remain valid: `J0`,
`J1`, `C0`, `deg_t(W0)=7`,
`deg_t(W1)=5`, and `[t^8]W1=0`. The failure is specifically the bridge from
`J1` to a second-order power-supported extension.

An independent Luna review reconstructed both coefficients from the displayed
polynomials and confirms this scope. The corrected fixed collision prefix and
its order-six repair obstruction are recorded in
`research/jobs/W16_REFILL/resonant-line-thickenings/collision-full-support-control/result.md`;
they apply only to that fixed `d=6,h=2,k=3` prefix and do not exclude the
uniform resonant branch or establish an actual Keller source.
