# Same-source image-configuration capacity: scoped block

2 October 2026. Worker result; no independent review performed.
Consumer: `W16_SCOPE_ASSEMBLY`. Universal target: U2.
Assigned capsule: `W16_GLOBAL/boundary/same-source-image-capacity`.
Read base: `d46fc18d652f2a6f57e1b1d9c25c9ca5264896fa`.
Tracked worktree patch SHA256: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

## Quantifiers and source kept fixed

The requested scope is one arbitrary hypothetical source

    P,Q in S=C[x,y], J(P,Q)=kappa in C*,
    R=C[P,Q] literally, K=Frac(R), L=Frac(S), mu=[L:K],
    A=integral closure of R in L, Y=Spec(A), X=Spec(S) subset Y.

It retains the complete actual missing-prime set `M_i`, all target-infinity
places, the full generic pencil, and every image `Gamma_i=pi(M_i)` in this
same source. It must cover `r=1` and `r>=2` without a two-prime premise.
No source-degree, chart, branch, or image-separation bound is assumed.

Before this investigation, the obligation was a source-derived capacity for
that complete image-curve configuration. After it, no new capacity theorem or
source exclusion is established. The remaining concrete candidate is the
all-prime source-degree inequality recorded in the U2 assembly map:

    d <= mu + sum_i q_i f_i deg(Gamma_i),  d=max(deg(P),deg(Q)),

under the exact actual-source hypotheses and enlarged generic source frame
specified there. The same map records the complementary all-prime infinity
identity `d = sum_i q_i f_i deg(Gamma_i) + sum_j F_j m_j`, with
`m_j >= E_j+1` and `sum_j E_j F_j=mu`. If both statements held, then
`d >= sum_i q_i f_i deg(Gamma_i)+mu+sum_j F_j`, contradicting the proposed
upper bound since `sum_j F_j>0`. This would handle singleton and multiple
prime cases together. This packet does not prove its upper bound.

## First unsupported implication

The missing bridge is a comparison of the *whole polynomial source degree*
with the complete same-source image-degree sum and the field degree. The
finite-normalizer rank, generic-pole orders, total conductor, and
Riemann–Hurwitz data do not currently supply that comparison. The genus-cover
packet proves that aggregating the complete-pencil local conductor/Jacobian
identities and plane adjunction gives exactly Riemann–Hurwitz. Its formal
control satisfies those scalar equations but is not a curve or a source, so
it cannot falsify a stronger inequality under the full Keller-source
hypotheses. The first point where a proof must add information is therefore
an actual-source estimate controlling `d`; replacing this with another
combination of those aggregate identities repeats the closed mechanism.

The fixed-field-degree node construction is not a contradiction to such a
same-source estimate: it inserts automorphisms and produces different
polynomial sources `K_N`. It shows conditionally that a bound on affine node
counts depending only on field degree would imply JC2, while source polynomial
degree can grow with the node count. It preserves selected `e,f` and recorded
budgets, but does not add nodes to the unchanged `P,Q` or establish a capacity
contradiction for its normalizer. Consequently neither node count nor
`sum_i e_i f_i c(Gamma_i)` yields the requested bound by the cited transport
identities alone.

## Falsifier and residual

The first falsifier for any proposed derivation of the candidate inequality is
the exact formal conductor/Riemann–Hurwitz ledger in
`genus-cover-defect/result.md`: it has nonnegative assigned conductors and
satisfies the listed scalar identities while violating the proposed
upper-bound comparison. It is expressly **not** an actual Keller source and
does not refute the candidate theorem. A valid proof must identify the
additional source property that excludes this ledger, then prove that
property for arbitrary actual sources, including `r=1`, mixed profiles,
singular images, all branches, and all W-places. The source-degree upper-bound
candidate and that adapter remain open; no finite example can settle them.

Surviving conditional suffix: if an independently proved actual-source
upper bound of the displayed form is obtained, the existing all-prime
infinity identity gives the contradiction above, after its recorded
independent review. No suffix is promoted here.

Non-claims: no capacity theorem; no JC2 or W16 exclusion; no proof that such a
capacity is impossible; no new conductor or genus constraint; no use of
`r>=2`, an extra prime, separated image curves, bounded source degree, or an
abstract curve ledger as a source model. The complete pencil and all actual
places are required by any future attempt.

## Inputs and review status

Decisive inputs read at the base (SHA256):

- `fixed-degree-node-amplification-20260926.md`:
  `1541d862223b63bf04928d17d815cdb3acb8cd89871b1f3d5fdfbbada134827b`
- `amplification-point-defect-20260926.md`:
  `3782b84529c2794e31133006280de4fc5b203c1f765e5678492f84894988f553`
- `genus-cover-defect/result.md`:
  `45a7980a67f052e9c289a8eb7f2cd7d80baf91674cf8cec53e08dc076036115b`
- `proof-paths/w16-assembly.md`:
  `9830e9b197dcf5cbac48eb528e576ad84e85ef0c443e53da2156f7658e8a5d10`
- `docs/agent/mathematical-contract.md`:
  `9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5`

No additional uncommitted decisive inputs were used. The cited evidence is
author-level where its packets say review is pending; this result is also
unreviewed. It changes no shared state, proof status, or review status.
