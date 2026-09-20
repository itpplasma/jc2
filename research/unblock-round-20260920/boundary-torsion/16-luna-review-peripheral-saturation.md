# Luna review: peripheral saturation obstruction

Status: `INDEPENDENT-PASS-WITH-SCOPE`.
Review base: `2d8046fd`.

## Theorem

Let `G` be the full marked complement group of a complete two-component
nonproper divisor, with component meridians `m_i` and tracked pushed-off
peripheral words `w_{i,l}`. Put

```text
Gamma_i = <m_i, w_{i,1}, ..., w_{i,t_i}> <= G.
```

If `Gamma_i = G` for either component, then no transitive monodromy
`rho:G -> S_mu` with `mu>1` can come from an actual Keller source. The same
conclusion holds for a fixed action when `rho(Gamma_i)` is transitive.

## Proof at scope

The reviewed retained-peripheral-orbit theorem makes the retained sheet set
`R_i` nonempty and `Gamma_i`-invariant. If `Gamma_i=G`, transitivity forces
`R_i` to be all sheets. A genuinely nonproper component has a missing generic
sheet, so `R_i` is a proper subset, contradiction. No C4, PB, or S3 filling
assumption is needed for this implication.

## Controls and boundary

The noncyclic trigonal example has saturated peripheral image as a sanity
check. The new cusp samples labelled `c2` are two-cusp irreducible curves,
not two-component divisors, and their computations do not supply peripheral
words or retained labels. The two-component samples have abelian `Z^2`
complement and are already covered by the abelian-complement theorem.

The first unsupported adapter is

```text
admissible two-component nonmonic/nonabelian marked factorization
    => Gamma_i=G for some component
```

or the weaker representation-specific assertion that some `rho(Gamma_i)` is
transitive. This is not claimed universally; all bounded computations remain
input-specific evidence.

## Finite Luna task

For one frozen full factorization, compute the tracked peripheral words and
give exact subgroup-membership certificates for `Gamma_i=G`. If equality
fails, enumerate declared-degree transitive actions and test
`rho(Gamma_i)`-transitivity, retained labels, C3P, C4 and PB. Unresolved
actions remain bounded evidence only.
