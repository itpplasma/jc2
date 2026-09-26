# Applying reviewed adapters to the source-wide split

26 September 2026. Consumer: `W16_SCOPE_ASSEMBLY`. Fix one unchanged
`P,Q in C[x,y]`, `J(P,Q)=kappa != 0`, and its complete actual missing-prime
set `M_i`. Keep every record `(q_i,e_i,beta_i)`, all coefficient and
membership rows, both endpoints, and `K_source` versus each `K_cover`. This
application assumes no universal selector.

## Reviewed conditional results

The delay-two equality consumer is independently reviewed at
`source-delay-one-barrier-review/result.md`: under the original-source
common-leading-form/delay-two hypotheses for the same pair, its barrier gives
`e_i >= 2 q_i`; at equality the source-preserving descent reaches the
selected `q_chart=1,n=3,beta=s,delta=1` cell, whose two slope partitions are
excluded. Thus equality is conditionally excluded, and `e_i>2q_i` remains.
The higher-delay simple-root chart has independent PASS WITH SCOPE at
`higher-delay-simple-root-review/review-independent-codex-20260926/review.md`:
under its full same-source compression and simple-root hypotheses it constructs
an additional actual prime with `q_new=1,e_new=ell_i-1`. For `ell_i=3` the
chart is selected-form, but exchanged partial/residual degrees must be
recomputed before using a selected-profile exclusion. Neither result changes
or discards any original prime record.

## Singleton and `r>=2` application

* `r=1`: No beta-bearing cross-prime coupling is available. If the sole
  record has the reviewed delay-two hypotheses, equality is excluded as above;
  its strict `e>2q` part survives. If it has higher delay and a simple source
  slope root, chart entrance is proved but no whole-source contradiction
  follows. Delay one, higher delay without a simple root, and failure of the
  common-leading-form hypotheses remain uncovered. Hence singleton coverage
  is not proved.
* `r>=2`: Apply the same record-wise implications independently to every
  actual record satisfying their exact hypotheses. A simple-root construction
  adds a prime for this same source; it does not replace another chart or
  identify a cover field with the source field. For the unchanged arrays, the
  existing beta-bearing rows still impose common source functions across the
  actual primes, but their known shared-function and degree consequences do
  not eliminate the full lower rows. No branch-wide contradiction follows.
  The unresolved original records remain in scope even when another record
  meets an adapter's hypotheses.

This yields no source-quantified disjunction. The adapter hypotheses need not
hold at any actual prime, and conditional chart entrance does not imply an
excluded profile. The displayed leading selector identities
`r^ell=C A^d` and `A=C' g0/r^L` constrain multiplicities but do not force a
simple root. The hostile falsifier is precisely a hypothetical admitted
same-source array in an uncovered stratum (for example singleton with constant
or repeated-root `A`, or multiple-prime arrays whose records are all strict
higher-delay/no-simple-root or fail common-leading-form hypotheses) that still
satisfies every lower coefficient, Jacobian, membership, and endpoint row.
Leading identities alone cannot rule it out; this is a discriminator, not a
constructed Keller source.

**Disposition:** scoped narrowing only; the all-prime selector, singleton
residuals, and `r>=2` full-array elimination remain open. Next falsifier:
prove from the complete same-pair arrays either an actual-record selector into
a reviewed exclusion or a direct contradiction, with the exact first lower
row that eliminates the constant/repeated-root and strict-delay residuals.
Downstream consumer: `W16_SCOPE_ASSEMBLY` source-quantified coverage; no
W16/JC2 conclusion.
