# G05: first reduced-word falsifier

24 September 2026. Scoped exact substitution; no full stabilizer theorem.
Base commit: `de4c2a107186eeec260021c83740fa3a409a2290`.

## Result

I tested the shortest reduced alternating word with a lower factor between
upper factors, so the composite has a chance to restore markings changed by
the lower factor:

```text
U_a(x,y)=(x+a*y^2,y)
L_b(x,y)=(x,y+b*x^2)
phi = U_a o L_b o U_c       (rightmost applied first), a*b*c != 0.
```

This is a genuine nonlinear reduced Jung word: each shear has degree two and
the factors alternate between the upper triangular subgroup and its
swap-conjugate. It is a polynomial automorphism with Jacobian one. The result
is a **scoped falsifier**: this word does not restore even the D0 valuation,
and its E/M residue coordinates have poles. This excludes neither longer
reduced words nor every automorphism outside the upper-shear subgroup.

## Exact chart calculation

Use the marked chart `t=xy`, `B=x^3*y^2`, so `x=B/t^2` and `y=t^3/B`.
Write `U_c`'s first coordinate as `u=x+c*y^2`, then `L_b`'s second as
`v=y+b*u^2`, and the final coordinates as `X=u+a*v^2`, `Y=v`. For any
nonzero residue value `B0`, direct substitution gives

```text
alpha = c*t^8/B^3
beta  = t^7/(b*B^3)
C = (1+alpha)^2 + beta
eta = (1+alpha)*t^6/(a*b^2*B^3)
A = C^2 + eta

u = B*t^-2*(1+alpha)
v = b*B^2*t^-4*C
X = a*b^2*B^4*t^-8*A
Y = b*B^2*t^-4*C
t' = X*Y = a*b^3*B^6*t^-12*A*C
B' = X^3*Y^2 = a^3*b^8*B^16*t^-32*A^3*C^2.
```

Here `A,C` are units with residue one at `t=0`. On D0, `B0` is the free
nonzero residue coordinate; hence `ord(t')=-12` and `ord(B')=-32`, instead
of the required D0 orders/residue behavior. On E put `B=1+t*s`; then `B0=1`
and

```text
s'=(B'-1)/t' ~ a^2*b^5*t^-20.
```

Thus E's residue coordinate is not finite. On `M_i`, put
`B=1+i*t+t^2*w`, `i=0,1`. Since
`w_i'=(B'-1-i*t')/(t')^2 = X - 1/(t')^2 - i/t'`,

```text
w_i' ~ a*b^2*t^-8,       i=0,1.
```

The chart expressions use the same ordered `D0/E/M0/M1` parameters as the
source packet. The leading terms are exact Laurent terms, not just values of
the valuations of `X` and `Y`. In particular this composite cannot restore
the `s=0,1` centers or either `w` residue after the lower shear.

The general-degree version has the same obstruction. For
`U_c=(x+c*y^r,y)`, `L_b=(x,y+b*x^m)`, and
`U_a=(x+a*y^n,y)`, with `m,n,r>=2`, set

```text
alpha = c*t^(3r+2)/B^(r+1)
beta  = t^(2m+3)/(b*B^(m+1))
C = (1+alpha)^m + beta
eta = (1+alpha)*t^(2mn-2)/(a*b^n*B^(mn-1))
A = C^n + eta.
```

Then exactly

```text
u = B*t^-2*(1+alpha)
v = b*B^m*t^(-2m)*C
X = a*b^n*B^(mn)*t^(-2mn)*A,       Y=v
t' = a*b^(n+1)*B^(m(n+1))*t^(-2m(n+1))*A*C
B' = a^3*b^(3n+2)*B^(3mn+2m)*t^(-6mn-4m)*A^3*C^2.
```

All correction terms in `A,C` have positive t-order, so the D0 orders are
`-2m(n+1)` and `-6mn-4m`. At E, `s'` has order `-4mn-2m`; at either M_i,
`w_i'` has order `-2mn`. These are poles for every `m,n,r>=2` and every
nonzero `a,b,c`. This exact family still has only the `U L U` word shape.

## Exact replay

`oracle.py` independently substitutes the degree-two word into all four
literal rational charts with exact rational coefficients and residues. It
checks the Jacobian and Laurent orders directly. Command:

```sh
timeout 120 python3 research/coord-20260924/strategy-execution/G05-full-marked-stabilizer/oracle.py
```

The replay exits zero. For `(a,b,c)=(2,3,5)`, its leading terms are:

| Chart specialization | `t'` order / lead | `B'` order / lead | `s'` order / lead | `w_i'` order / lead |
|---|---:|---:|---:|---:|
| D0, `B=7` | `-12 / 6353046` | `-32 / 1744330059737217288` | `-20 / 274565942028` | — |
| E, `s=2` | `-12 / 54` | `-32 / 52488` | `-20 / 972` | — |
| M0, `w=4` | `-12 / 54` | `-32 / 52488` | `-20 / 972` | `-8 / 18` |
| M1, `w=-1` | `-12 / 54` | `-32 / 52488` | `-20 / 972` | `-8 / 18` |

This specialization is a calibration of the symbolic substitution, not the
proof of the general formulas and not a search over all coefficients or
degrees.

## Closest reviewed scope and first gap

The exact marked-shear proof is
`research/connector-20260924/marked-shear-normal-form/proof.md`; its fresh
Luna review accepts only the high-tail upper-shear subgroup and explicitly
leaves full-stabilizer classification open. S17's reviewed shear orbit
preserves the actual split source conditionally but gives no full-stabilizer
or reduced-width result. S18's reviewed affine calculation classifies only
the affine stabilizer, with nonlinear composites open. T06's exact checks
cover `N=1,2,5` upper shears and the swap-conjugate lower shear; this packet
tests one longer nonlinear alternating word through all four charts.

The first remaining gap is to control **every** reduced Jung word containing
a lower factor. A plausible route is a monotone invariant of the D0
valuation under reduced alternation, with an exact argument excluding
leading-term cancellation at affine steps. I have not proved that invariant.
The finite calculation above is not an all-word cancellation lemma.

## Hypotheses, nonclaims, and provenance

The chart computation is purely about the literal source coordinates
`t=xy`, `B=x^3*y^2`, `E:B=1+t*s`, `M_i:s=i+t*w`; it assumes no Keller pair.
It excludes the displayed reduced `U L U` family from the marked stabilizer.
It proves no full marked stabilizer theorem, no counterword restoring all
marks, no width descent or minimum-width bound, and no JC2 conclusion.
Since no stabilizer word or theorem was obtained, I did not compute output
capacity transport.

Source hashes (SHA-256):

```text
marked-shear proof       604d7458464c9153faccfdf975bd80f1d80b74c9e517991b41db908f552224ec
marked-shear review      00e08ab6b93cdd909a36fa4bd0aceb7356c26408370666c1dc5a2aaccb7fb919
S17 proof                ce02e79f8cbcd2ad43083d25ac640d625bf162036217aa4e8dea75780b926812
S17 review               962d2756c26f18b706e40e2f870f1e095175d50fc98dc47d9505c7295d4f87bb
S18 orbit result         b0ac132e74db1fd46194defccc5a0b6f56672e8a40b578069af726c76e8d04b5
S18 review               e3566faa199dbb0ad565594a85b71bbf524548ecad7aff58792fd021c2757951
T06 result               703ace79353c78a66095138cd4cef1000f53a08b4085be1f776af8e3b732ef01
T06 oracle               93417529f5fbecda479e6092d6417ae63bcad39ff84c10230035ff8721b7992c
G05 oracle script        8f9a9e33c436431d3ed2737bace5b2c93fc42009ba7a0e7cc13c96b24a816d43
G05 oracle output        b6c28307f807a3020fae605e78aaef9f67de76af2b2f200816b793c8d5fef503
```

The exact replay files `oracle.py`, `oracle.out`, and `oracle.err` are local
to this packet. No PLAN, graph, registry, route-ledger, or status file was
changed.
