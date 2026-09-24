# G18 continuation: transitive fibre subsets are still unaffordable

24 September 2026. **AUTHOR-PROOF; fresh independent review pending.** This
packet is separate from the reviewed full-fibre no-go packet; that packet is
unchanged. The result is a scoped impossibility for the literal row-8c
split-first-free carrier, not an exclusion of that carrier or of JC2.

## Claim and exact scope

Assume the same actual-source hypotheses as the reviewed G18 full-fibre
result: the split first-free source has two distinct missing primes
`M,N` with `(e,f)=(3,1)`; the complete active support has `P`-projection
degree at least two on each distinct active image component; all active
components and all index-one omissions are retained in the same finite
normalizer; and the source degree is `mu>1`. Keep the full complement
`D = D_fin union V`, including inactive nonvertical components and every
vertical line. The generic fibre `P=x0` and its basepoint/arcs are chosen as
in the reviewed full-fibre result.

Let `S` be any subset of the based meridians at the generic `P`-fibre
punctures lying on active components. For each distinct active image
component `B_i`, let `c_i` be the number of its selected punctures and let
`w_i` be the support size of one positive generic meridian on `B_i`. Let
`u` count every index-one missing prime once, and put
`Delta = sum_y Delta_y` over the finite singular points of the complete
active support. If the actual image `rho(S)` is transitive, then

```text
sum_i (c_i - 1) w_i >= u + Delta + K_S >= u + Delta + 2,
K_S = sum_(gamma in S) kappa(rho(gamma)),
```

where `kappa` counts nontrivial cycles. At every selected point the local
defect is zero. Therefore `S` cannot satisfy the reviewed affordable-core
condition

```text
sum_i (c_i - 1) w_i <= sum_(y notin T0) Delta_y = Delta,
```
for `T0` the selected smooth fibre punctures. In particular no proper
subset of these meridians can itself generate the actual transitive source
image and be affordable for this consumer. The same obstruction also holds
for the full family.

This statement allows `c_i=0` and does not identify transported clusters at
different punctures. It does not assert that no proper subset can generate
the source image; it rules out that generation together with affordability.

## Full-complement presentation and pointwise action

Write `X=P`, `Y=Q`. For every nonvertical component `C_j` of the complete
reduced divisor, active or inactive, choose its distinct punctures
`p_{j,k}` on `X=x0`, the positive small meridian `m_{j,k}`, and the chosen
noncrossing arc `alpha_{j,k}` from the common fibre basepoint. Retain

```text
gamma_{j,k} = alpha_{j,k} m_{j,k} alpha_{j,k}^{-1}
```

for every such puncture. For every vertical component `X=a`, also retain a
based large-`Y` lasso

```text
lambda_a = delta_a m_a delta_a^{-1},
```
with its connector `delta_a` and positive meridian `m_a`. The reviewed
monic-fibre/van Kampen argument says the whole family `{gamma_{j,k}} union
{lambda_a}` generates `pi_1(A^2 minus D)`. No vertical lasso is filled or
dropped in this presentation.

After applying the actual source representation, every inactive
nonvertical meridian and every vertical lasso has identity image: those
components have only index-one local branches under the complete active
`P`-projection gate. The active `gamma_{j,k}` therefore generate the same
transitive image, but only after this evaluation in the source. At a generic
smooth point of `B_i`, each actual prime `R` above it with indices
`(e_R,f_R)` contributes `f_R` disjoint `e_R`-cycles. The local remaining
labels, including every index-one omission and every label in the saturated
etale fibre, are fixed pointwise. For a based `gamma_{i,k}`, its own arc
transports these local cycles to the basepoint by conjugation; it fixes the
complement of those transported clusters pointwise. This is a separate
statement for each `k`; no clusters at different punctures are equated.

If `tau_{i,k}` is a component-tube connector to the same local meridian,
the exact comparison is

```text
c_{i,k} = alpha_{i,k} tau_{i,k}^{-1},
gamma_{i,k} = c_{i,k} (tau_{i,k} m_{i,k} tau_{i,k}^{-1}) c_{i,k}^{-1}.
```
The source does not currently provide a word for this correction in a
selected meridian presentation, nor factorwise pointwise checks on every
transported cluster. This missing information is not needed for the
impossibility above, which assumes the selected meridians themselves
already generate.

## Proof of the cycle-cost obstruction

The reviewed same-normalizer identity on the complete active support is

```text
sum_i w_i + Delta = mu - 1 - u,        Delta_y >= 0, u >= 0.
```

For a permutation `g`, set `ind(g)=mu-#cycles(g)`, counting fixed points
among cycles. If `kappa(g)` is its number of nontrivial cycles, then
`support(g)=ind(g)+kappa(g)`. Every selected meridian on `B_i` has support
`w_i`, invariant under its own based conjugation. Thus

```text
sum_i c_i w_i = sum_(gamma in S) support(rho(gamma)).
```
If `rho(S)` is transitive, decompose each selected permutation into
`ind(gamma)` transpositions. Their edge graph on the `mu` sheet labels is
connected, so `sum_S ind(rho(gamma)) >= mu-1`. It follows that

```text
sum_i c_i w_i >= mu - 1 + K_S,
sum_i (c_i - 1) w_i >= u + Delta + K_S.       (1)
```

The subtraction in (1) is over every distinct active component, whether or
not `S` meets it, so the formula remains valid when `c_i=0`.

It remains to see strictness. The identity and nonnegative terms give
`w_i <= mu-1` for every active component. A single permutation of support
at most `mu-1` fixes a sheet and cannot generate a transitive action on
`mu>1` labels. A transitive selected family therefore contains at least
two nonidentity permutations, each with at least one nontrivial cycle;
hence `K_S>=2`. The right side of (1) is at least `Delta+u+2`, strictly
above the affordable ceiling `Delta`. This proves the claim.

## Marked-prime ledger: both image cases

The two split primes remain distinct and each has `(e,f)=(3,1)`; each
contributes its own 3-cycle cluster at every generic point of its image.
Other ramified primes on the same component contribute their own disjoint
cycles and are included in `w_i`, `kappa`, and `K_S`. Every index-one
omission contributes fixed labels (with residue-degree multiplicity) but
is counted once in `u` in the same-normalizer identity.

* If `M,N` have distinct images, each selected meridian on either marked
  component has at least one nontrivial cycle. The reviewed actual adapter
  forces a third active component, also retained in all sums. For the
  complete family, the projection degrees `r_i>=2` give `K>=6`. For a
  subset, the marked primes strengthen `K_S` only when it meets their
  components; they do not justify a full-family `K>=6` bound on arbitrary
  subsets.
* If `M,N` have the same image `B_*`, they give two disjoint 3-cycles to
  each selected meridian on `B_*`, so
  `K_S >= 2c_* + sum_(i != *) c_i`. For the complete family `r_*>=2`
  gives `K>=4`. Other active components and their cycles remain included.

The conditional G16 coincident nodal packet's four-orbit assertion is not
used. Neither marked case identifies clusters from different fibre points.

## Based-braid route and its first missing bridge

A distinct attempt is to use projection braids to make some fibre
meridians redundant. In the split cubic parametrization
`X=v^2+B_i`, `Y=L_i v^3+C_i v^2+D_i v+E_i`, the point `v=0` is a simple
projection fold. If `D_i/L_i != 0` and a small ball there is isolated from
the complete divisor, it is a smooth point with a local half-twist; standard
arcs give equality of the two local based fibre meridians. This is only a
conditional local relation. The split-face source hypotheses do not ensure
fold isolation or give the marked braid of the complete divisor over all
critical values. The cusp case has a different local braid relation, and
additional active or inactive punctures may enter the global Hurwitz words.

The six-sheet correction control rules out replacing these words by normal
generation or linking data: for every factor `a b^epsilon a^{-1}` of an
actual correction, one must check that `rho(b)` fixes
`rho(a)^{-1}(S_cluster)` pointwise. The current source package supplies no
complete based braid/connector words with these checks for all transported
clusters. That is the first gap for any broader based-frame construction.
Even if actual relations make a selected subset transitive, (1) proves it
cannot also be affordable. A nontransitive selected set supplemented by
other connector words lies outside this theorem and still needs its own
source presentation and cluster certificate.

## Evidence boundary

The proof uses the reviewed G18 complete-complement presentation and
same-normalizer budget, the reviewed multi-active affordable-core consumer,
the exact split-face source application, and the reviewed distinct-image
adapter. The coincident-image case needs only the two distinct marked
primes; the conditional G16 global/nodal suffix is unused. The six-sheet
control is diagnostic of the connector gap, not a source countermodel.
No Q54 identification, two-cubic sub-complement, local-tube generation, or
normal-generation inference is used.

**Result:** no subset of generic active `P`-fibre meridians can jointly be
(1) an actual transitive source-image generating family and (2) an
affordable input to the reviewed fixed-core consumer. The broader based
frame task remains open for source-derived nontransitive subsets plus
additional connector words.
