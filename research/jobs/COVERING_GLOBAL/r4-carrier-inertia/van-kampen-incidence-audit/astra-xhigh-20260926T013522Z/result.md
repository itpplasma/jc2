# R4 incidence audit: the exact carrier is already conditionally excluded

**AUTHOR-LEVEL scope reconciliation and incidence lemma; independent Astra
review required.** Worker 2.4, consumer `COVERING_R4_RESIDUAL`.
Base: `8d79d4c75b1371c08145689836c485408e20c8ab`.
No shared state is promoted. This is not an unconditional R4 or JC2 proof.

## Result and first gap

The assigned van Kampen mechanism is dominated, at its full actual-source
scope, by the existing reviewed six-passport exclusion. The September 25
`two-output-geometry/result.md` and its review preserve only the earlier
triple-fibre exclusion and report three node-only passports as remaining.
The September 24 `r4-carrier-closure/review-luna-low.md` already composes
reviewed exclusions of **all three** of those passports. The frozen proof
bytes still match. This is a mismatch between evidence scopes carried
forward, not a new contradiction in the mathematics.

The new bridge established here is that the capsule's original-plane,
degree-eleven carrier, including its stipulated three-polar source adapter,
enters that older exclusion **conditional on the same named imported source
inputs**. No full-complement presentation is needed for this exact carrier
once those inputs are accepted. The graph's broader R4 residual stays open.

If those source inputs are not admitted, the first gap is their validity and
applicability on the same original polynomial pair. Merely choosing a curve
pair or an abstract degree-eleven cover cannot fill that gap. In particular,
proving an exclusion of hypothetical sources does not require constructing
a counterexample source first.

## Same-source admission, with fixed sheets preserved

Let `(u,v)` be the unchanged polynomial Keller pair, with nonzero constant
Jacobian, `L=C(x,y)`, and `Z` the normalization of `A1_u x P1_v` in `L`.
Use the capsule's `mu=11`, `D:v^2=u^3`, `E(3,2)`, `E'(2,1)`, polynomial
normalization of `D'` of u-degree four, and generic u-profile `(0,3)`.

1. The conditional C3 result gives the actual residue map of E as a square.
   Since its selected image branch is the ordinary cusp, its cost in BUDGET
   is `6+2=8`: `m0=2`, and every other selected branch of D is smooth.
   E' costs at least `2`. The entire-boundary identity therefore reads
   `11=1+8+2+nonnegative remainder`. Every additional missing prime costs
   at least one, and every correction is nonnegative. Thus there are exactly
   these two missing primes, and all E' corrections vanish. This also
   resolves any weaker reading of the continuation's phrase “exactly the
   ramified primes”: additional index-one *missing* primes are impossible
   under this budget, not silently forgotten.
2. BUDGET gives disjoint boundary components with A1 normalizations; C3 and
   the index-two source contract supply the smoothness used by the old
   packets. The actual maps are `u|E=w^4, v|E=w^6` after the allowed affine
   normalization of w, and `u|E'=U(z)` with `deg U=4`. Since E' has local
   residue degree one and correction zero, its local length equals two.
   The reviewed same-normalizer Orevkov equality adapter then gives smooth
   individual image branches of D'. It does not forbid collisions of them.
3. The reviewed three-polar residue adapter starts from this very original
   pair and `(g_u,k_u)=(0,3)`. Complete support is finite over u (degrees
   two and four), so its exterior-cover construction supplies all three
   disjoint sections on this same Z, with positive pole orders totaling 11.
   Its polynomial unit ideal, residue identity, and birational coordinate
   yield the five-horizontal adapter on the unchanged field. Thus the
   old full-family hypotheses are supplied, rather than inferred from a
   bare numerical Hurwitz tuple.
4. The existing composition now applies:

   | Necessary count passports | Reviewed exclusion |
   |---|---|
   | `(2,0,1,5),(0,1,1,5),(0,0,2,6)` | `r4-joint-global-mate/proof-v2.md` |
   | `(0,2,0,4)` | `r4-node-only-mate/proof.md` |
   | `(2,1,0,4)` | `r4-last-two-passports/proof.md` |
   | `(4,0,0,4)` | `r4-four-double/proof.md` |

   The complete six-element list comes from `a+2b+2s=4`, `n=4+s` in the
   reviewed triad-incidence theorem, not from a finite experimental cutoff.

All paths in the table are under `research/coord-20260924/`. All eleven
sheets remain: E has inertia `3^2 1^5`, E' has `2 1^9`; the five and nine
fixed letters are retained in their respective divisor decompositions.
The budget argument labels omitted primes; it does not reduce the cover.

## What the thin curve contract does and does not fix

For an incidence audit that discards the source adapters, write the actual
normalization of D' as `(U(z),V(z))`, with degrees `(4,6)` and birational
image. Put `R(z)=V(z)^2-U(z)^3`, which is nonzero since D' differs from D.
There is a uniform exact identity

    sum_affine I_p(D,D') = deg R <= 12,
    I_[0:1:0](Dbar,D'bar) = 18-deg R >= 6.                 (1)

Proof: a generic affine line pulls back to a polynomial of degree six, so
`deg D'bar=6`. Each finite normalization point contributes `ord_z R` to
intersection with the cusp, including separate points above a collision.
Both closures have only the point `[0:1:0]` at infinity. Bezout gives total
intersection `3*6=18`. Polynomial normalization has one point at infinity;
no branch or endpoint is deleted in (1). This is a common identity, not a
common exclusion and not a determination of the infinity braid.

| Presentation input | Fixed by the thin carrier record? |
|---|---|
| D cusp and its own infinity branch | Yes, from `v^2=u^3` |
| D' normalization, projection degrees, single infinity point | Yes |
| Individual D' branches immersed | Only via the source equality adapter |
| D-D' affine intersections, cusp membership, local contacts | Need the zeros of R and the actual local parametrizations |
| D' self-collisions and their contacts | Need `U(z)=U(w), V(z)=V(w)`, `z!=w`, and jets |
| Total intersection at infinity | Formula (1); exact value and germ are not fixed |
| Projection-critical values and collisions | Need the actual U,V and their derivatives |
| Based braid factors and connectors on all eleven sheets | Not supplied by numerical inertia or intersection counts |

The following exact controls separate these missing data even with immersed,
birational A1 parametrizations on the required degree ray. In each row
`U=z^4+z`; they are curves only, **not** Keller-source or cover realizations.

| V | R | Affine / infinity intersection | Through cusp? |
|---|---|---|---|
| `z^6` | `-z^3(3z^6+3z^3+1)` | `9 / 9` | Yes, order 3 |
| `z^6+1` | `-3z^9-z^6-z^3+1` | `9 / 9` | No |
| `2z^6` | `z^3(3z^9-3z^6-3z^3-1)` | `12 / 6` | Yes, order 3 |

`incidence-check.py` verifies over Q the generic-fibre gcd `x-z`, hence
birationality, and `gcd(U',V')=1`, hence immersion; monic U makes the
normalization map finite. It separately rejects the mutation `(z^4,z^6)`,
whose generic fibre has degree two. These exact controls falsify only the
claim that the curve-degree/immersion data determine cusp incidence or
infinity contact. They do not satisfy the old full source contract.

## Evidence, limits, and next action

All five old packet manifests' artifact hashes were checked successfully.
The archived five-horizontal and Orevkov adapter bytes were recovered at
explicit commits and matched their recorded hashes. Scratch copies of the
old four-double and double-plus-chain checkers passed under 120-second
limits; they were copied because their output routines would otherwise
rewrite somebody else's evidence. This is a replay, not fresh independent
mathematical review. The new control checker also passes; all computations
are exact and make no universal inference from a sampled degree range.

The existing hostile line-cover control has the cusp braid and all eleven
letters but no full source or complement adapter. The stronger generic
rational-mate control has the wrong affine normalization for D' (three
punctures). The normal double-cover cusp control fails the original-plane
boundary-chain hypothesis of Orevkov's adapter. None defeats the conditional
composition above, and none may be spliced into an actual source.

**Surviving conditional suffix:** accept the named source adapters, and the
old six-passport exclusion eliminates this exact carrier uniformly over all
five v-profiles. Accept only degree/inertia data, and (1), the incidence
requirements, and the existing S_11 restriction survive without exclusion.

**Strongest next discriminator:** independently audit this same-source
admission bridge against the imported C3/QS/QSE/ZC/BUDGET and marked-family
hypotheses. If it passes, reconcile the stale three-passport statement and
retire further van Kampen enumeration for this exact carrier. The genuinely
different open implication within R4 is whether a general actual `(e,f)=(3,2)`
source is forced into this excluded carrier, or which exact source condition
fails (degree 11, ordinary cusp frame, partner u-degree four, or rational
three-polar family). C3's lower bound `mu>=11` does not provide that producer.
That broader producer is proposed to the lead, not pursued by changing this
worker's frozen carrier. Fresh independent Astra review and controller
promotion remain required.
