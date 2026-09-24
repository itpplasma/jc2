# Row-8c source intersection budget: route audit

24 September 2026. **AUTHOR ANALYSIS; no new source exclusion.**
Base checkout: `e6fb098a5fe70c4ef5fcb75f86e20593569e0a4b` (`main`, fetched
from `origin/main` before work). This packet audits three proposed consumers
of the reviewed joint-contact theorem. It does not change authority files.

## Claim, carrier, and checkpoint

The carrier is exactly one hypothetical original polynomial Keller pair in
the reviewed split first-free source, its completed active P-projection gate,
and a third actual active component on the common Chau `(2,3)` ray, in the
same `(P,Q)` frame and same finite target normalizer. The two actual marked
components have equations

`g_i(X,Y)=(Y-c_i(X-β_i)-ε_i)^2-λ²(X-β_i)(X-β_i+δ_i)^2`.

For a birational third-component normalization `(p,q)` of degrees `(2n,3n)`,
write `h_i=g_i(p,q)` and `R=q²-λ²p³`. The reviewed theorem gives, when
`c_0 != c_1`,

`max_i deg h_i = max(5n,deg R)`,

and hence at least `5n` finite affine intersections with one marked cubic.
When `c_0=c_1`, distinctness gives only `5<=m<=9` and
`max_i deg h_i>=n(9-m)`. First checkpoint: can the full original source force
an upper bound below `5n`, or exclude the common-coefficient `m=9` endpoint?

## Route 1: pullback to the original plane and complete fibres

Pullback gives the actual polynomials `g_i(P,Q)` on `A²`. Since the original
map is etale, at a source point mapping to a smooth point of `Γ_i`, the
pullback divisor is smooth and has the target's local multiplicity. This
local fact does not identify a source divisor whose normalization is
`Γ_3`: `Γ_3` is a component of the **target nonproper-value set**, not an
image component of a known affine source curve under `F`. In particular,
`deg(g_i(p,q))` counts target-curve intersections in the parameter of the
missing-value component. It is not the degree of a component of
`g_i(P,Q)=0` in source coordinates.

The original polynomial degrees bound `deg g_i(P,Q)` in terms of
`deg P,deg Q`, but the reviewed Chau parameter `n` is not bounded in terms
of those degrees by the cited source results. More basically, no reviewed
map from the finite divisor of `g_i(P,Q)` to the finite intersection
divisor of `Γ_3` is supplied. Complete-fibre accounting for `P` and `Q`
counts their own fibres and boundary poles; without that missing map it does
not count zeros of `g_i` along `Γ_3`. The exact unsupported bridge is

`zeros of g_i(P,Q) on the affine source  ->  zeros of g_i(p,q) on Γ_3`.

Using etaleness to assert this bridge would silently treat a missing-value
curve as an affine source curve. Thus this route gives no source-side upper
bound under the stated hypotheses.

## Route 2: intersections on the common normalizer boundary

The existing projective contact computation is already sharp for the
available data. A cubic section on the normalization `P¹` of `Γ_3` has
degree `9n`; its finite zero divisor has degree
`deg h_i=9n-I_∞(Γ_3,Γ_i)`. When `c_0!=c_1`, the minimum of the two infinity
contacts is `min(9n-deg R,4n)`, giving exactly `max_i deg h_i=max(5n,deg R)`.
Bezout therefore supplies only the upper bound `9n`, which is compatible
with the required lower bound `5n`.

Keeping the complete normalizer adds every other missing prime and every
other active component to the boundary divisor ledger. The reviewed
root-multiplicity and positive-`xy` capacity identities weight those primes
by pole orders, residue degrees, or projection degrees. Neither identity
contains the intersection multiplicity of two distinct target components.
To turn that ledger into an intersection bound requires a new relation
between the restriction of `g_i` to `Γ_3` and the same prime's local data
over the original plane. No such relation is present in the reviewed
source results. The all-component joint Newton/link theorem G17 also cannot
fill this slot: its row-8c adapter lacks both the joint link of the two
fixed original zero fibres and the Newton polygon of the **complete**
nonproper set in that same frame. The two marked cubics cannot replace that
complete set. The closest link control likewise warns that component
linking vectors need not identify a global weighted loop or its based
meridians; it supplies no intersection budget.

For `c_0=c_1`, the local contact order `m` can reach the Bezout maximum 9,
where the reviewed inequality becomes `max_i deg h_i>=0`. The full source
hypotheses currently give no bound on `m` and no reason that `m<9`; treating
the two cubics' common coefficient as forbidden would be an added
hypothesis. This subcase remains fully open at this consumer.

## Route 3: literature adapter

The relevant available joint Newton-edge/source-link result is the checked
Artal Bartolo–Cassou-Noguès–Maugendre theorem audited in G17. It applies to
the Keller pair only after computing, from that one original plane source,
the joint link at infinity of `P^{-1}(0) union Q^{-1}(0)` and the reduced
equation/Newton polygon of the complete nonproper-value set. The row-8c
source packet has neither joint input. The theorem is a signed set condition,
not a degree bound for `g_i(p,q)`. The rational full-J control and the
two-cubic same-normalizer Kummer control are not polynomial original-plane
Keller sources and cannot supply the missing adapter. No precise literature
transfer currently yields the requested intersection inequality.

## Algebraic curve control (not a Keller source)

This confirms that the common-frame degree data and the two split equations
alone do not improve the `5n` bound. Take `n=1`, `β_i=δ_i=ε_i=0`,
`c_0=0`, `c_1=1`, and

`g_i(X,Y)=(Y-c_i X)^2-λ²X³`,
`p(v)=v²`, `q(v)=λv³+2v²`, with `λ!=0`.

The parametrization is birational (`C(p,q)=C(v)`), has degrees `(2,3)` and
weighted invariant `λ²`, and its image differs from both split cubics.
Direct substitution gives `deg g_0(p,q)=5` and
`deg g_1(p,q)=5`; hence the joint maximum is exactly 5, as predicted.
This is only a curve control: it has no original source pair, Jacobian,
complete nonproper set, or missing-prime normalizer, so it excludes no
actual Keller source. In the equal-coefficient stratum the reviewed
`m=9` endpoint already records why the contact inequality alone can be
vacuous; this packet does not claim a source realization of that endpoint.

## Disposition and first unsupported bridge

No source-qualified inequality, contradiction, or source countermodel was
obtained. The distinct-coefficient consumer is compatible with the sharp
curve control and with the `9n` Bezout budget; the equal-coefficient case
with `m=9` remains unisolated. The first unsupported bridge is the proposed
conversion of original-source pullback/fibre divisor counts into the finite
intersection divisor on the missing-value component `Γ_3`. Route 2 has the
equivalent gap at the normalizer level: a new source theorem must link
intersection multiplicities to the all-prime boundary ledger. Route 3
still lacks its two actual joint inputs.

This is a scoped route audit, not a proof that every possible source-side
intersection theorem is impossible. No model satisfying the full actual
Keller hypotheses, and no equivalence with unrestricted JC2, is claimed.
The actual consumer remains OPEN. A useful next theorem-sized checkpoint
must produce, on one original source and its complete normalizer, an exact
formula for `deg g_i(p,q)` in terms of marked prime/contact data, including
all other missing primes; only then can an upper budget be compared with
`5n` or the common-coefficient `m=9` stratum be addressed.

## Frozen input hashes

See `freeze.json`. The base is the fetched `main` commit stated above; this
packet is a new uncommitted research artifact and does not modify shared
authority state.
