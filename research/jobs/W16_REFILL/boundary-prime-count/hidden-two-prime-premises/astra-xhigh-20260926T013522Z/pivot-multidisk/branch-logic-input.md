# Conditional multi-prime exclusion does not need a prime-count producer

26 September 2026. Lead 5 logical audit; controller review pending.
Frozen base: `8d79d4c75b1371c08145689836c485408e20c8ab`.
Exact input hashes are in `branch-logic-freeze.json`.
This note changes no authoritative state and proves no source exclusion.

## Exact present gate

`docs/queue/w16.yaml`, job
`W16/uniform-chart-exact-j/two-prime-coefficient-coupling`, is `state: blocked`.
Its note says:

> none of the coverage, common-frame or overlap theorems supplies the
> r>=2 premise for a hypothetical W16 source, and
> W16_MULTIPRIME_COMMON_LEADING_FORM_BOUNDS assumes two primes.
> Release: a source theorem proving at least two actual missing primes
> conditional on a hypothetical W16 source, or an all-row theorem not
> requiring r>=2.

`docs/proof-graph.yaml` metadata mechanism row labels the missing-prime-count
premise `r>=2` as admitted and says that two-prime-coefficient-coupling is
blocked on it. `docs/lane-queue.yaml` lines 6-8 repeats this dependency in
its explanation of the current prior. The continuation result is correctly
cautious about arbitrary tuple realization, but its last section makes the
universal prime-count theorem the first remaining implication for the route.

These statements conflate a prerequisite for *universal assembly using only
multi-prime work* with a prerequisite for proving a *conditional multi-prime
exclusion*. The former prerequisite is real; the latter is unnecessary.

## Correct conditional obligation and adapter

Let `Source(P,Q)` mean one unchanged polynomial pair in `C[x,y]` with
`J(P,Q)=kappa in C*`, together with its actual normalization
`A` of `R=C[P,Q]` in `L=C(x,y)`, and its complete nonempty missing boundary
`{M_1,...,M_r}`. Retain the fixed source/target conventions.

The conditional branch theorem is

```text
For every Source(P,Q), r>=2 implies a contradiction.
```

Its producer/consumer factorization is

```text
Source(P,Q) AND r>=2
  ==> there exists the admitted same-source chart system C(P,Q,{M_i});
C(P,Q,{M_i})
  ==> contradiction.
```

The first implication uses the reviewed coverage and common-frame results
under the expressly conditional assumption `r>=2`. For every actual `M_i`,
keep its own `q_i,e_i>=1`, `n_i=q_i+e_i`, admitted `beta_i`, and all endpoint
conditions. Express `P,Q` on the same coefficient arrays in the same linear
source frame. In particular, for `F=sum_j f_j(x)y^j`, retain every row

```text
H_(i,l,F)(w) = sum_(j=l)^D binom(j,l) f_j(w^q_i)
                         (-beta_i(w))^(j-l) w^(n_i(D-j)),
deg_w H_(i,l,F) <= n_i D,
```

and the complete equation `J_(x,y)(P,Q)=kappa!=0`, with finite polynomial
termination. A common Kummer field is an auxiliary cover when some `q_i>1`;
only the proved source/cover maps can be used. Distinct actual valuations
are part of the conditional source data, not a consequence of different
labels or of a permutation action.

No existence proof of a source with `r>=2` is needed to reason under that
hypothesis. More generally, one may prove inconsistency of an explicit
*superset* of these necessary equation systems, provided the adapter from
every conditional source to that superset is proved. Such an exclusion is
valid even if no abstract tuple is known to be realized.

Conversely, a compatible abstract tuple or polynomial array does not produce
a Keller source unless the actual-source adapter is supplied in the reverse
direction. It can refute a claimed algebraic contradiction at that stated
superset scope. A contradiction for a narrower hand-picked profile does not
exclude other profiles and must keep its profile hypothesis in the conclusion.

## Assembly and minimal queue change proposed to the controller

With nonempty boundary, `r=1 OR r>=2`. Universal source exclusion can use
separate exclusions of these two branches. A proof of `Source ==> r>=2`
would be an alternative way to discharge the singleton branch, but is not
needed to start or finish the conditional second branch.

Proposed smallest state change:

1. Reword the two-prime job as an explicitly conditional universal mechanism
   for `Source AND r>=2`, keeping the exact same-source adapter and every
   `q>1`, endpoint, polynomial-termination and exact-J requirement.
2. Remove the *prime-count-only* block on that job. Other genuine gates,
   such as an unproved restriction to a particular chart profile, remain.
   A runnable job still needs a new named discriminator; the reviewed
   beta-free lower-row subtraction remains retired.
3. Replace the graph mechanism annotation with “singleton branch remains
   open; conditional multi-prime exclusion does not depend on a universal
   r>=2 producer”, and align the scheduling comment if touched.
4. Keep `boundary-prime-count` responsible for singleton consequences and
   any actual prime-count theorem. Do not close `W16_SCOPE_ASSEMBLY`, infer
   `r>=2`, promote chart coverage, or raise the consumer prior on this
   logical correction alone.

Falsifier of this audit: a required implication in the conditional chart
adapter that needs more than `Source AND r>=2`, or a proof that the currently
blocked job's claimed output was exclusively universal source exclusion.
The current task explicitly asks for same-array coefficient elimination,
so the blanket prime-count release condition is too strong for that scope.
