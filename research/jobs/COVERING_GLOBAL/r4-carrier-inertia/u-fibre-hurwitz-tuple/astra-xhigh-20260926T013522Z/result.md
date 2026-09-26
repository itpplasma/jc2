# Every three-pole partition passes the R4 u-fibre Hurwitz test

**AUTHOR-LEVEL — scoped no-go for the isolated-fibre obstruction.**
Consumer: `COVERING_R4_RESIDUAL`. Worker 2.6, 26 September 2026.
Base: `8d79d4c75b1371c08145689836c485408e20c8ab`.

The assigned existence question has a positive answer for **every** partition
of eleven into three positive pole orders. More strongly, one fixed pair of
`(3,3,1^5)` permutations satisfying the cusp braid relation extends to all ten
partitions using four transpositions. Every resulting group is `S_11`.
The proof is a uniform attachment-and-splitting construction, not a search
cutoff. Thus neither the prescribed inertia types, full symmetric monodromy,
three poles, nor this additional local cusp relation can exclude the carrier.

## Exact source scope and what was already established

The reviewed inputs concern one unchanged hypothetical original-plane Keller
pair `(u,v)` with constant nonzero Jacobian, degree eleven, complete support
`D union D'`, missing primes `E(3,2), E'(2,1)`, cusp `D:v^2=u^3`, and the
reviewed `(g_u,k_u)=(0,3)` completion. The directional ledger supplies two
`(3,3,1^5)` branch factors and four `(2,1^9)` factors on a generic u-fibre.
The newest reviewed continuation already forces full source monodromy
`S_11`. It does not supply a Hurwitz tuple, and the assigned output directory
had no prior result. Re-proving only full monodromy would be dominated work.

All eleven labels are retained below, including every fixed label in each
factor. Labels are not newly assigned to actual retained or missing primes.
The result is a consistency certificate for necessary permutation data;
it neither replaces the polynomial source by this certificate nor constructs
a Keller source. No coordinate change, completion, or R6/R7 transfer is made.

## Uniform combinatorial theorem

For every integer `n>=11` and every unordered triple of positive integers
`(p,q,r)` with sum `n`, there are permutations

    A, B, T_1, ..., T_(n-7), P in S_n

with the following properties: `A,B` each have type `(3,3,1^(n-6))`;
all `T_i` are transpositions; `P` has cycle lengths `(p,q,r)`;
`A B T_1 ... T_(n-7) P = 1`; and the generated group is `S_n`.
In addition `ABA=BAB`, and `AB` has type `(6,2,1^(n-8))`.
Products act right to left. This is a permutation theorem; `n` is not a
claimed parameter range for actual Keller carriers.

**Proof.** On labels 1 through 8, set

    A = (1 2 3)(4 5 6),
    B = (1 7 4)(2 6 8).

Both fix all other labels. Direct multiplication gives

    AB = (1 7 5 6 8 3)(2 4),       ABA = BAB.

Their common orbit on the first eight labels is all eight: the A-cycles
are linked by B, which also reaches labels 7 and 8.

Select any part `k>=2` of `(p,q,r)`. Necessarily `k<=n-2`. The two intervals
`[2,n-6]` and `[6,n-2]` cover `[2,n-2]` when `n>=11`.
If `k` lies in the first interval, designate the 2-cycle of `AB` to remain
unsplit; otherwise designate the 6-cycle. Call its initial length `h`.
Attach exactly `k-h` of the `n-8` new labels to this cycle and attach every
remaining new label to the other original cycle. Each attachment is right
multiplication by a transposition between the new label and one original
label of the selected cycle. It joins a singleton to that cycle, increasing
its length by one. The inequalities above give `0<=k-h<=n-8`.
After these `n-8` operations the cycle lengths are `k` and `n-k`.

Write the latter cycle as `(c_0 ... c_(n-k-1))`, and let `p',q'` be the two
remaining requested parts. Right multiplication by `(c_0 c_(p'))` splits
it into cycles of lengths `p'` and `q'`; both are positive. This is the last
transposition, so there are `n-7` in total. Define `P` to be the inverse of
the resulting product. It has exactly the requested three cycles and gives
the sphere relation.

The first attachment joins a new label to the transitive eight-label group
`<A,B>`. Conjugating that transposition by `<A,B>` gives every transposition
joining that fixed new label to a member of the eight-label orbit. These
star transpositions generate `S_9`. Each later attachment then enlarges the
symmetric group by its new label, yielding `S_n`. The last splitting
transposition does not diminish this subgroup. This proves the theorem.

The total permutation defect is

    4 + 4 + (n-7) + (n-3) = 2n-2.

Thus the tuple has the genus-zero Riemann--Hurwitz defect with exactly three
poles. This is an exact defect calculation, not a claim of polynomial-source
realization. At `n=11`, it uses exactly the four transpositions requested.

## Explicit degree-eleven certificate and local hostile control

`certificate.json` contains the permutations for all ten pole partitions:

    (1,1,9), (1,2,8), (1,3,7), (1,4,6), (1,5,5),
    (2,2,7), (2,3,6), (2,4,5), (3,3,5), (3,4,4).

For example, for `(1,1,9)` take

    T_1=(1 9), T_2=(1 10), T_3=(1 11), T_4=(2 4),
    P=(1 3 8 6 5 7 9 10 11)(2)(4).

The extra eight-label cusp structure is motivated by an exact local model
compatible with the reviewed rank-zero leading terms:

    u=ab,    v=-a^2/2-ab^3+b^6/6,
    J(u,v)=(a-b^3)^2,
    (u,v)|_(a=b^3)=(b^4,-4b^6/3).

On `u=1` the rational function is

    h(z)=z^6/6-z^2-1/(2z^2),
    h'(z)=(z^4-1)^2/z^3,
    6z^2(h+4/3)=(z^2-1)^3(z^2+3),
    6z^2(h-4/3)=(z^2+1)^3(z^2-3).

It has two branch values, each containing two index-three points, and poles
of orders six and two. This confirms that the eight-sheet pattern has an
exact curve-model control. The model has nonconstant Jacobian and is NOT
an original-plane Keller pair. No analytic equivalence of this model to
every actual normalizer germ, and no identification of its based cycles
with the displayed A,B, is needed or asserted. In particular the new packet
does not silently promote the added braid relation to a source theorem.
The tuple no-go already holds under the weaker assigned conditions, and
continues to hold when that relation is additionally imposed.

## Independent behavioral oracle and provenance

Run from the repository root:

    timeout 120s python3 research/jobs/COVERING_GLOBAL/r4-carrier-inertia/u-fibre-hurwitz-tuple/astra-xhigh-20260926T013522Z/verify.py

The verifier reads explicit permutations, imports no construction code, and
checks complete partition coverage, each individual image of the sphere
word, cycle types, transitivity, the braid relation and genus-zero defect.
It rejects deliberately mutated products, dropped-sheet degree data and an
identity substituted for a required transposition. Exact symbolic checks
also verify the local model's Jacobian and both critical-fibre identities.
All checks passed. The elementary construction, not these ten checks, proves
the uniform theorem. `freeze.json` pins exact input/result hashes and the
new-file patch digest at the stated base; the input sources match that base.

## First gap, surviving suffix, and next discriminator

**First gap:** a compatible isolated u-fibre tuple does not supply the
family over the u-line on the same original source. Neither the tuple nor
its pole orders determine the actual based transport around every special
u-value, the two degree-four boundary multisections, their intersections,
the three marked polar sections, or the polynomial mate and its nonzero
constant Jacobian. These must come from one `(u,v)` and its actual completion.
The absence of a constructed source is not itself a contradiction.

**Surviving conditional suffix:** every actual carrier satisfying the
reviewed hypotheses still has `S_11` monodromy, `(g_u,k_u)=(0,3)`, and the
five reviewed v-profiles from `2g_v+k_v=9`. The reviewed node-only special
fibre passports and every boundary/endpoint condition remain requirements.
No v-profile, pole partition or node-only passport is excluded here.

**Strongest next discriminator:** derive the actual braid transport of the
six generic branch values around each special u-value, together with its
lift fixing the three labelled polar sections and respecting both actual
missing multisections. Test whether ONE degree-eleven tuple extends through
all these transports and the reviewed nodal degenerations on the same
polynomial source. Independent permutations chosen for separate fibres or
separate branch curves are insufficient. Actual polynomial termination and
constant nonzero Jacobian remain mandatory even if this transport test passes.

**Changed next action / cross-profile transfer:** retire further bare tuple
existence searches and pole-order-only exclusions for this capsule. Reuse
the attachment-and-splitting lemma as a hostile control for the five
v-profile and same-carrier adapter investigations; it transfers an exhausted
inference, not a source, a v-fibre tuple, or a new exclusion. The controller
should seek a source-derived transport or global family condition absent
from these controls. Independent Astra xhigh review is required before
promotion; no shared state was edited.
