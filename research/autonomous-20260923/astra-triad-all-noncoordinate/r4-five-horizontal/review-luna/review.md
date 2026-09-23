# Independent Luna review: five horizontal curves in the actual R4 r=4 source

23 September 2026. Fresh independent review of the frozen actual-source adapter.

## Verdict

**PASS-WITH-SCOPE.** Under the reviewed actual μ=11, r=4 R4 carrier and the
reviewed three-polar residue adapter, the five horizontal divisors in the
open-image complement are exactly three degree-one sections and two distinct
degree-four curves. Any additional divisorial omissions are whole vertical
fibres and are retained in the rank balance: if there are `s` such fibres and
`n` distinct irreducible components of `AB(B-A)`, then `n=4+s`. The generic
mate differential has the stated divisor and quartic expression.

**FIRST BAD BRIDGE:** none in this scope. This does not exclude or realize the
r=4 carrier. In particular it proves neither `s=0` nor a global R4
contradiction.

## Frozen inputs and dependency scope

- Candidate base: `45b3fd8d73c77e7577536949998fcc677f58bed7`.
- Candidate patch SHA-256: `c18be3c9135178dcdee4e1052b92cd538a6c38df6f8f04f3cc58971b0ada9e88`.
- Proof SHA-256: `460919031de5eb526dda907eab7ccbe39d45076e4eccb2e5b75db6d94f122a06`.
- Every dependency content hash in `freeze.json` matches the reviewed input.

Two direct dependencies, the R4 r=4 proof and its Luna review, are not present
at the stated base; they were added in commit `8c98d2f031d285936dbcc16b82a3e6c203a1c6b1`.
Their exact content hashes match the receipt, and the source proof has its own
base-and-patch receipt. I used those frozen contents and the unchanged scoped
reviews of the directional ramification result, elliptic one-polar exclusion,
three-polar adapter, and marked-component calculation. This is a dependency
provenance caveat, not a mathematical gap in the conditional claim.

## Reconstruction

Let `N` be the normalization of `C[u,v]` in the actual source field and `Z`
the normalization of `A1_U x P1_v` in that same field. The finite-v chart of
`Z` is `N`: normalization commutes with localization to that chart. The
reviewed R4 source reduction supplies exactly the two missing horizontal
primes `E,E'` in this finite chart. The three-polar construction supplies
three distinct degree-one points over `v=infinity` on the same normalizer.
Vertical and isolated omissions disappear on the generic `u`-fibre; no
horizontal divisor does.

Put `k=C(u)`. The adapter gives `k(t)=C(a,b)`, and the three polar sections
are the points labelled `t=0,1,infinity`. The induced map from the smooth
proper normal generic curve `Z_k` to `P1_k` has degree one, hence is an
isomorphism. This same-field identification is the key reason points cannot
merge during the change of chart.

At the generic points of the two missing primes, the residue-field towers are
`[C(E):k]=[C(E):C(D)][C(D):k]=2*2=4` and
`[C(E'):k]=[C(E'):C(D')][C(D'):k]=1*4=4`. The first projection degree is two
from the cusp normalization `(x,y)=(z^3,z^2)`; the second is the stipulated
r=4. Distinct horizontal primes give distinct generic-curve points. The
isomorphism `Z_k -> P1_k` preserves both points and their residue fields, so
their closures are two distinct irreducible horizontal curves of degree four.
They are distinct from the three rational polar sections. This establishes
the claimed horizontal exhaustiveness, rather than merely counting eight
geometric points.

For the open-image step, `(B,B-A)=(A,B)=1` defines `[B:B-A]` on the whole
source. On `V=D(AB(B-A))`, `t=B/(B-A)` is finite and avoids `0,1`, while direct
differentiation of the adapter identity gives
`Jac(u,t)=AB/(B-A)`, a unit on `V`. Also `C(u,t)=C(a,b)`. Thus `V ->
T=A1_U x P1_t` is separated, birational and etale; since `T` is normal, the
birational quasi-finite lemma makes it an open immersion. The same identity
and comaximality make each irreducible component of `V(AB(B-A))` vertical for
`u` (the reviewed marked-component argument). Therefore deleting this divisor
does not remove any point of the generic source fibre. Its exact complement
there is `{0,1,infinity,p_E,p_E'}`, proving there can be no further horizontal
divisor in `T-O`.

If there are `s` omitted vertical fibres, the complement has `q=5+s` prime
divisors. Since `Cl(T)=Z`, the three sections generate its class group;
`Cl(O)=0` because `O` is the localization
`Spec C[a,b,1/(AB(B-A))]`. The divisor localization sequence therefore gives
`rank O(O)^*/C*=q-1`. The units of this source localization are freely
generated modulo constants by the `n` distinct irreducible factors of
`AB(B-A)`, so `n=q-1=4+s`. The argument correctly leaves vertical omissions
open; an entire fibre is omitted exactly when every component of the smooth
source fibre `u=c` lies in `V(AB(B-A))`.

Finally, `v` has degree 11 on `P1_k`, so its three pole orders sum to 11.
At generic points of `E,E'`, the target divisor is transverse to a generic
`u`-fibre; the normal indices 3 and 2 therefore give ramification indices 3
and 2 for the actual restricted mate. In characteristic zero `dv` has zero
orders 2 and 1 there. On the retained source fibre it has no zero, by the
Keller equation. Hence
`div(dv)=2[p_E]+[p_E']-(alpha+1)[0]-(beta+1)[1]-(gamma+1)[infinity]`.
Its degree is `8+4-(11+3)=-2`. Let `R,S` be the monic irreducible
quartics over `k` for `p_E,p_E'`. The quotient
`R(t)^2S(t)/(t^(alpha+1)(t-1)^(beta+1))` has this divisor as a differential
after multiplication by an element of `k*`; the coefficient at infinity is
`t^(gamma-1)`, so the differential order there is `-(gamma+1)`. This verifies
the displayed generic dictionary without replacing the actual mate by an
arbitrary degree-eleven function.

No computer algebra is needed for this geometric adapter: the checks above
are exact field-degree, localization, divisor, and rank computations. The
degree-nine submersion control has only one rational puncture and a cubic
multisection, while the three-hyperbola control has an extra horizontal
component and a vertical omission; neither satisfies the five-horizontal
source contract. These controls do not falsify this conditional adapter.

The first unresolved implication remains a global argument using the five
horizontal curves, all possible vertical omissions, the polynomial triad,
and its actual mate. No R4 exclusion follows from this review.
