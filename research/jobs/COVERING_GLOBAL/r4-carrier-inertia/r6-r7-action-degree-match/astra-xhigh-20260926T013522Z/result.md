# R4 action compression: only sign survives below eleven sheets

**AUTHOR-LEVEL / scoped adapter no-go; independent review required.**
Worker 2.7, consumer `COVERING_R4_RESIDUAL`.
Base: `8d79d4c75b1371c08145689836c485408e20c8ab`.

## Scope and actual new delta

Keep one hypothetical original polynomial Keller pair, its nonzero constant
Jacobian, field extension `K=C(u,v) ⊂ L=C(x,y)` of degree 11, and the entire
reviewed carrier: support `D ∪ D'`, missing primes `E(3,2), E'(2,1)`, Chau
ray `(2,3)`, all retained sheets, finite marks and infinity branches. No
boundary, endpoint, polynomial-source condition or quantifier is relaxed.
Write `Γ=π₁(A² \ (D ∪ D'))` and let `ρ:Γ → S₁₁` be its actual monodromy.
The reviewed continuation proves surjectivity and the meridian types

```
a = ρ(m_D)  : (3,3,1^5),     b = ρ(m_D') : (2,1^9).
```

The new result concerns **all** actions obtained by composing this full
monodromy with a homomorphism, not just the two named adapters:

**Theorem.** If `q=φ∘ρ:Γ→S_m` is transitive and `1≤m≤11`, then:

- `m=1`: the trivial action;
- `m=2`: the sign action, with `q(m_D)=1` and `q(m_D')=(12)`;
- `m=11`: `φ` is an automorphism of `S₁₁`, and the two meridians still
  have types `(3,3,1^5)` and `(2,1^9)`.

Furthermore, in the monodromy group itself,

```
S₁₁ / <<a>> = C₂ (sign),        S₁₁ / <<b>> = 1.
```

Thus no connected nine-sheet action can be extracted from this monodromy,
and suppressing either active component cannot produce a nontrivial
sole-active action on eleven sheets. These conclusions hold simultaneously
for all five surviving `v`-profiles; they exclude none of the profiles.

## Proof

For `n≥5`, every nonidentity normal subgroup `N◁S_n` contains `A_n`.
Here is an elementary proof sufficient to avoid a classification premise.
Choose nonidentity `s∈N`. Some transposition `t` fails to commute with `s`,
since a permutation fixing every unordered pair is the identity. The
commutator `s t s⁻¹ t⁻¹∈N` is a product of two distinct transpositions.
If their supports intersect, it is a 3-cycle. Otherwise it is a double
transposition, say `(ab)(cd)`; its commutator with `(de)`, for a fifth
letter `e`, is a 3-cycle. All 3-cycles are conjugate in `S_n` and generate
`A_n`. Consequently the only normal subgroups of `S₁₁` are `1,A₁₁,S₁₁`.

If `m<11`, a homomorphism `φ:S₁₁→S_m` cannot be injective, since
`11!>m!`. Its kernel therefore contains `A₁₁`. Its image has order at most
two, so every transitive orbit has size one or two. In the nontrivial case
it is sign. The permutation `a` is even and `b` is odd, giving the stated
meridian images. For `m=11`, a nontrivial kernel again gives orbits of size
at most two, so transitivity forces injectivity; equal group orders force
`φ` to be an automorphism.

An automorphism preserves element order and centralizer size. An
involution with `k` transpositions in `S₁₁` has centralizer size
`2^k k! (11−2k)!`; for `k=1,...,5` these are respectively
`725760,40320,5760,2304,3840`, all distinct. An order-three element with
`k` 3-cycles has centralizer size `3^k k! (11−3k)!`; for `k=1,2,3` these
are `120960,2160,324`, also distinct. Hence `φ` preserves both displayed
inertia types. Finally `a` is nonidentity and even, so its normal closure
is precisely `A₁₁`; all transpositions are conjugate and generate `S₁₁`,
so the normal closure of `b` is `S₁₁`. This proves the theorem.

This also separates two notions of compression. An equivariant quotient
of the original transitive eleven-element sheet set has fibres of a
common size dividing 11, hence has size 1 or 11. In particular even the
sign two-set is **not** a quotient of those sheets. If `N/K` is the normal
closure of `L/K`, the sign subfield `N^{A₁₁}` is quadratic over `K` and
cannot lie in `L`, by the tower law. Nor can a degree-nine intermediate
field lie in `N`: its coset action would contradict the theorem. These
are statements about the same extension, not replacement plane sources.

## What the assigned comparison already settled

The reviewed `r4-r7-adapter` already rejects the sole-active one-cycle
entrance: both `D,D'` are active, and `D` contributes two nontrivial
cycles. Repeating that conclusion would not advance this capsule.

The reviewed Q4 simultaneous-cap contract assumes degree nine and two
missing `(e,f)=(2,1)` primes, with outer meridian `(2,2,1^5)`.
Its **first** mismatch is therefore `μ=9≠11`; it is a conditional action
contract, not an exhibited action to relabel. No source-derived map
identifies its outer meridian with either R4 divisor. Even if one were
proposed, its two transpositions match neither R4 inertia type. Adding
two fixed letters leaves an intransitive action and does not repair it.
The theorem additionally rules out *every* transitive degree-nine action
factoring through `ρ`, not merely that particular contract.

## Hostile controls and the exact limit

1. **Sign is a surviving control.** It really has one active component and
   one nontrivial cycle. Calling this an R7 source would be the first invalid
   step: its two sheets are neither the original source nor its subcover.
2. **A peripheral restriction is different.** The subgroup `S₉≤S₁₁`
   fixing two letters has a nine-element orbit. The theorem concerns full
   `Γ` actions; it does not prohibit this restricted orbit or authorize
   deleting the other two sheets.
3. **Kernel information matters, even with normal generation.** Take the
   abstract group `Γ*=S₁₁×A₉`, with `ρ*` projection to the first factor and
   `q*` the natural nine-point action of the second. Set
   `a*=((123)(456),1)`, `b*=((12),(12)(34))`.
   Then `ρ*` has exactly the required R4 inertia types, while `q*` is
   transitive, kills `a*`, and sends `b*` to the Q4 double transposition.
   Moreover `a*,b*` normally generate `Γ*`: `a*` normally generates
   `A₁₁×1`; with `δ=(12)(34), s=(345)`, `[δ,s]=s`, so conjugating `b*`
   supplies `1×s` and hence `1×A₉`. Every 3-cycle is conjugate to `s` in
   `A₉` (adjust conjugator parity on two unused letters). Then `b*`
   supplies the odd first-factor generator. Nevertheless `q*` does not
   factor through `ρ*`, since `(1,s)∈ker ρ*` acts nontrivially under `q*`.
   This is an abstract control, **not** an actual curve complement,
   normalizer or Keller source. It refutes extending the theorem to
   arbitrary other actions using only inertia and normal generation.

Equivalently, if `N_D=<<m_D>>_Γ`, the proved quotient is
`Γ/(N_D ker ρ)≅C₂`, not `Γ/N_D≅C₂`. For `D'`, the analogous quotient is
trivial. Forgetting `ker ρ` is exactly the over-transfer defeated by control 3.

## First gap, surviving suffix and next action

**First gap:** nothing currently supplies a source-derived consumer on
this unchanged eleven-sheet, two-active, common-end carrier. A proposed
alternative nine-sheet action would necessarily detect `ker ρ`, and
would still need a lawful source/field adapter; it cannot be obtained
from the normal closure `N` or by forgetting the inactive-looking labels.
There is no claim that such a different action exists on the actual `Γ`.

**Surviving conditional suffix:** the reviewed Q4 peripheral, simultaneous
restoration and shared-edge-lattice formulas remain valid under their own
nine-sheet contract. The reviewed R7 prime-count/root-capacity deductions
remain valid under their sole-active contract. None is refuted or imported
into R4. All five `v`-profiles and all node-only R4 passports remain open.

**Strongest next discriminator:** for any proposed adapter `q`, first prove
or refute `ker ρ⊆ker q`. Inclusion rules out degree nine immediately; a
claimed exception must supply a word `γ∈Γ` with `ρ(γ)=1`, `q(γ)≠1`, and
the actual-source reason that its new action is relevant. More directly,
seek a full-complement relation contradicting this marked `S₁₁` action
while retaining both components, all eleven sheets and all infinity data.
No further quotient, padding or sole-active relabelling search is warranted.

The exact finite oracle `oracle.py` checks the commutator witnesses,
centralizer arithmetic and positive/negative controls. It does not prove
the universal group statements, whose proof is above. `freeze.json`
pins the exact inputs, result, oracle and scoped patch; no shared state
was edited. Suggested cross-profile transfer: apply this admission test
unchanged to each of the five `v`-profiles, not as a profile exclusion.
