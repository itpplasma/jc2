# Luna Max review: terminal self-interaction and resonance

20 September 2026. **PASS WITH SCOPE / SCOPED REPAIR.** Frozen against
`main@849a9c607faaef6670948d5cb90ce477e12ca3ff`.

## Frozen inputs and replay

The candidate note before the scoped repair had SHA-256

```text
3ef78a4b44be842cbc0ac28b74fdadb71d87df72a13c6deb2d2e60ff1433b4d7
```

The repaired note and checker are:

```text
note    e8d9a60daf78bc8a1ade1700e017de052d3518970dcbf90cc3a132a6de563062
checker 26eb63805e084a7e18fda6a68a5bcfa23e4109c5c5d30eff305de0fd277e9567
packet02 e1dfdd31110482b21de01ae5b90ff6057dc5c2618ffe54e1dfd3a2c5f695dfa0
```

Replay:

```text
PYTHONDONTWRITEBYTECODE=1 python3 \
  research/r24-common-prefix/check_terminal_self_interaction.py
```

Output: `8/8 PASS`.

## Passed mathematics

For the finite reduced recurrence, the row operator has

```text
ker L / gauge = coker L = C[W]/(g),
```

and the first leakage row produces no forcing through row `2m-2`. At row
`2m-1` the first self-interaction is exactly
`m*h_m^2*Wr(a,b)`. If this row is strictly before the Keller endpoint, the
solvability condition is divisibility by `g`; if it is the endpoint itself,
the condition is the inhomogeneous class
`[m*h_m^2*Wr(a,b)] = [kappa/alpha]`. The equality case requires odd `delta`,
so the stated even-`delta` parity restriction is correct. The Wronskian
calculation and the P1--P4 controls replay exactly.

## Scoped repair

The original Corollary D said that strict pre-endpoint timing alone implied
`g=1`. That omitted the already-stated squarefree and
`gcd(g,Wr(a,b))=1` hypotheses. The note now says that the same conclusion
requires those hypotheses as well, and that strict timing alone yields only
the divisibility condition (4b). This is a textual repair of the quantifier;
the checker and the valid even-`delta` application are unchanged.

## First unsupported implication and nonclaims

The first unsupported bridge remains

```text
terminal resonance/divisibility constraints
  => native RNS exclusion of leakage
```

In particular, degenerate-cusp cases with vanishing Wronskian and the
odd-`delta` endpoint-resonant branch remain open. The result is reduced-chart
evidence only: it does not prove native source coverage, an immersed-node
exclusion, a polynomial inverse, or JC2.
