# Residue-two and reducible-support audit of the two-prime trace

**Disposition: scoped no-go for transferring the archived author proof.** The
proof remains AUTHOR-PROOF and is not independently reviewed. This audit makes
no source existence or exclusion claim, and derives no per-prime cap after
removing either prime.

## Source comparison

The archived candidate assumes one complete reduced irreducible nonproper
curve with finite birational polynomial normalization of coprime degrees
`2 <= r < s`, smooth actual `Y`, and exactly two smooth actual missing primes,
each with residue degree one. The current conditional R4 carrier instead has
complete image support `D union D'` and actual components `E(3,2)` and
`E'(2,1)`. In particular, `E -> D` has residue degree two. The source-geometry
packet and its scope review correctly stop before a trace or `c1` pairing.

## Clause audit

1. **One irreducible complete divisor and one coprime polynomial end — fails
   for `D union D'`.** There is no single curve `C` with the candidate's
   finite birational normalization or one pair `(r,s)` describing the whole
   support. Thus the positively marked `(r,s)` torus-knot exterior and its
   single regular-fibre class are not supplied.
2. **Exactly two smooth missing primes, each `f_i=1` — fails at `E(3,2)`.**
   `E` is not a degree-one corner over the normalized end. The theorem's
   quantified source contract is false even if `E'` is smooth and degree one.
   The current R4 packet supplies a conditional complete support ledger, not
   these hypotheses.
3. **Exterior group and central-fibre argument (proof §1) — unavailable under
   reducible support.** The inclusion of the single coprime torus-knot exterior
   into `A2-C`, and the resulting central regular fibre `h_t`, use the one
   irreducible coprime end. With `D union D'`, neither that exterior nor its
   asserted surjectivity is established. Consequently the order `o`, its
   divisibility of `mu,d,n_p`, the Euler divisibility conclusion `o=1`, and
   the count `d+2` of boundary tori cannot be imported. The original-source
   Euler identity itself is not the failed step; its divisibility inputs are.
4. **Common residue-one corner coordinates and equations (proof §2) — fail at
   `f_E=2`.** The same end parameter `u` and same function `A0(u)` on both
   missing corners depend on each residue map being degree one. The proof's
   corner expression, common target isotopy fixed at both corners, and exact
   tube equation `eta=u^(k_i) w_i^(e_i)` therefore do not follow for `E`.
   The actual `E` map has degree two (`psi=t^2` under the conditional C3
   result), so its two generic points over the image curve cannot be relabelled
   as a degree-one corner. For reducible support there is likewise no single
   `A0` and coprime end isotopy serving both image curves.
5. **Cap slope and framing transfer (proof §§2, 4) — unavailable, not merely
   numerically changed.** The identity `lambda_i=a_i m_i-h` with
   `a_i=(r+s-1)/e_i` uses those corner coordinates, the one fibre `h`, and
   degree-one residue marking. It gives no slope for `E(3,2)`. The subsequent
   transfer relation, Seifert filling presentation, sign of `E_fill`, integral
   link matrix `Q`, and Chern vector `c` consequently have no established
   source inputs for this carrier.
6. **Literal `B4` plus two actual handles and Stein class (proof §3) — not
   supplied.** These are conclusions of the complete-boundary construction,
   not consequences of a matching outgoing boundary or of the degree ledger.
   No simultaneous oriented trace, framing matrix, Stein structure on the
   trace, or original complex `c1` pairing has been constructed for the
   residue-two carrier.
7. **Link-pattern and adjunction cases (proofs §§5–6) — conditional consumers
   only.** The annulus sphere, exceptional-core sphere, and two-exceptional
   integrality contradiction use the specific `Q,c` just derived. Their
   arithmetic/topological deductions would remain conditional if those exact
   trace data were independently established, but they prove no contradiction
   here. Adjunction cannot be applied to a hypothetical matrix or to two
   separate one-prime caps.

The smooth-normalizer, finite-normalization, and distinct-prime facts cited
from C/201–202 and C/126 may remain useful on their stated actual-source
scopes. They do not repair the irreducible-coprime-end or `f_i=1` failures.
Likewise the C3 map/marks for `E(3,2)` are conditional component data, not a
substitute for the missing trace adapter. None of these premises is certified
by the archived author proof's lack of independent review.

## Weakest surviving trace contract

For this carrier, **no nontrivial source-to-trace contract survives from the
author proof**. The weakest usable statement is only the downstream conditional
consumer: if a separate argument on this same unchanged actual source
constructs its oriented relative Stein trace, identifies every handle and
framing, computes the inherited complex `c1`, and supplies the embedded
surfaces and their classes, then test Stein adjunction on those actual data.
The archived two-prime matrix and its cap-pattern conclusion cannot be assumed.
No cap inequality for `E'` follows by deleting `E`; no per-prime cap is claimed.

Provenance: archived README and proof at
`1d158120919107a036054249cea324539d4253e7`,
`research/frontier-prompts-20260921/R1-TUBE/multi-prime-stein-e7d79aad-astra/`.
Current scope cross-check: `source-geometry-imports/stein-trace/result.md` and
its PASS-WITH-SCOPE review. That review validates the scope block only; it does
not review the archived author proof.
