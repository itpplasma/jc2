# Independent review: G06 simultaneous full-normalizer extension

24 September 2026. Fresh Luna Low audit of the frozen author synthesis. **PASS-WITH-SCOPE.**

## Frozen inputs and integrity

The freeze base is `de4c2a107186eeec260021c83740fa3a409a2290`. The candidate `research/coord-20260924/strategy-execution/G06-global-extension/result.md` has SHA-256 `de9c7dafc9f61143d28c765d70a52646dd48f0cc84ccd1ca3aac3f4d1418f65a`; its prescribed new-file patch digest is `f6c8222a15325ea3eaf831ca461d4fac4d4f048b435daddce7a852cc308439fc`. Both match `review-freeze.json`. I verified every listed source hash, including `docs/proof.md`, the current full-normalization ruling and its fresh review, S04, S20 and its review, the G06 strategy card/source index, and results registry. The candidate remains byte-for-byte unchanged.

The startup frontier and plan identify G06 as a simultaneous all-prime extension producer question. I consulted the exact actual-normalizer contract and mathematical-contract transfer rules. The latter's relevant rule is to preserve the actual carrier and not synthesize a source from unrelated controls.

## Reconstructed argument

Put `X=Spec(A)`, where `A` is the full integral closure of `R=C[P,Q]` in `L=C(x,y)`, and let `U=A²_{x,y}⊂X` be the actual-source open immersion. Since `A` is a normal Noetherian domain,

`A = ⋂_{ht(p)=1} A_p` inside `L`.

At every height-one point in `U`, both source coordinates are regular. The remaining height-one points are exactly the missing boundary primes `E_i`. Thus the criterion `x,y∈A ⇔ v_{E_i}(x),v_{E_i}(y)≥0 for every i` is correct. It depends on the actual open immersion and its complete complement, not a partial boundary list.

If `x,y∈A`, then `S=C[x,y]⊆A`; the actual-normalizer theorem gives `A⊆S`, hence `A=S`. Conversely `A=S` gives the membership. Under `A=S`, `X=U=A²` and the finite normalization map `π:X→Spec(R)≅A²` is the original map on all of the source. Its Jacobian is the nonzero constant, so it is étale; the map is finite by definition of the actual normalization. Analytically it is a proper local biholomorphism and therefore a finite covering. The source is connected and the target `C²` simply connected, so the covering has one sheet. This gives `μ=1`. The exact descent in Theorem 2 of `docs/proof.md` then supplies, separately, all four polynomial inverse identities.

For the converse, an automorphism makes `R=S`, and the full integral closure is `A=S`. Also, `A=S`, the equality `U=X`, and empty boundary are equivalent through the actual open immersion. Thus the full chain is valid, including the empty-boundary direction. The finite étale argument is applied only after equality with the whole source plane is obtained; no singular-normalizer smoothness assumption is used.

## Full-normalization ruling and controls

The reviewed ruling states, for a generic `t=ax+by`, a morphism `τ:X→P¹` with `τ⁻¹(A¹)=U`, and `−v_{E_i}(t)=m_i>0` at every missing prime. If both coordinate valuations were nonnegative at some `E_i`, then `v_{E_i}(ax+by)≥0` (including the possibility of cancellation); this contradicts the strict negative valuation. So at each missing prime at least one coordinate has a pole. Which coordinate has the pole can vary with `i`. No assertion that either individual coordinate has a pole on every component follows. The ruling explicitly covers the unchanged full normalizer and permits singular points and arbitrary contracted exceptional fibres; G06 does not silently replace that contract by a smooth or selected completion.

The cited controls are kept to their actual scopes. S04 has a three-dimensional actual constant-Jacobian source, smooth finite-free full normalization, one source coordinate in that ring, and a lifted derivation with a pole. It blocks the unchanged dimension-free shortcut from those properties, not the ruling's plane-specific pencil argument. S20 is a rational full-J model with arbitrary negative local `v(xy)` at fixed index-three nodal data and a rational primitive; the reviewed construction has poles on the original plane and meeting omissions. It refutes the indicated pointwise rational-data bounds, not an implication retaining global polynomiality on one original source. Neither control is imported as a synthetic plane example.

## Verdict, surviving suffix, and non-claim

**PASS-WITH-SCOPE.** No invalid bridge found in the exact characterization or its use as a terminal-strength no-go. The all-coordinate, all-missing-prime condition is equivalent on this carrier to `A=S`, empty boundary, and hence JC2 for this map. The reviewed positive-pole ruling makes clear that this condition cannot be inferred from its projection theorem when the boundary is nonempty.

The valid suffix is: normality gives the full valuation test; actual-source containment `A⊂S` makes simultaneous membership equivalent to `A=S`; equality makes the actual finite map a connected finite étale cover of simply connected `C²`, so `μ=1`; and the exact polynomial-descent theorem gives all four identities. Independently, the reviewed ruling supplies the common `P¹` projection and strictly positive pole order at every missing prime.

**First unsupported bridge in any attempted proof:** producing `v_{E_i}(x),v_{E_i}(y)≥0` simultaneously for every missing prime from the Keller hypothesis and the cited local, trace, or projection information. The characterization itself does not produce these inequalities.

**Precise non-claim:** G06 supplies no extension producer, no new unconditional JC2 proof, and no counterexample. It establishes that this proposed all-coordinate extension criterion is terminal-strength. Any weaker intermediate producer needs a separately stated nonterminal consumer.

## Scope and provenance

This review covers only the frozen G06 synthesis, the cited actual-normalizer contract, the reviewed `P¹`-ruling, and the exact S04/S20 controls. It does not review other normalization arguments or promote graph/status evidence. The candidate and all frozen inputs are unchanged.

