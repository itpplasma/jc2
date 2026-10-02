# REVIEW / RESULT — same-source consumer

**Review status: PASS WITH SCOPE** for the one-orbit algebra and conditional stabilization theorem. **No source-wide exclusion is admitted.** The author-level dependency rows remain evidence, not fresh Luna admission of each sibling lemma; this review independently checks how the stated normalization and contact inputs combine in the terminal consumer.

## Frozen inputs

- Review base: `d46fc18d652f2a6f57e1b1d9c25c9ca5264896fa`.
- Tracked worktree patch digest: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` (empty tracked diff).
- `result.md`: SHA256 `1e1fab0b389f67b3c4f3447259e4ad46fe9c419926b7d6dfca6028e377eb9b2c`.
- `evidence-table.md`: SHA256 `edf51ce97a4bb4348d6bbfc716d9be55e8603f89f74c22cb3d7ce750a65b31ef`.
- `evidence-freeze.json`: SHA256 `3680901389707826717a6e24f1c41de035bddd4591b759f86c61add0b5d6e082`; it records the frozen author-input patch as `c6ea4cbf2553d70587325ec73073df637c63b9e87e09566729a2cb3d11036e26`, the six dependency-result hashes, and no changed inputs since freeze.
- The archive formula is in commit `c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7`, `research/keller-iteration-discrepancy-20260909.md`, section “A bounded curve repair and its own endpoint” (section SHA256 `5a1916ff590ae9dd8824a8dfaeca3a694a7d17bde4093d3eae371fbec5ae3397`; full-file SHA256 `53505c58e6a85589ca5f6501763e7e4455bcd64b2fc8f9aac751cc4823fbf897`). At that commit, `docs/route-ledger.md` does not state the displayed formula; the frozen archive pointer identifies the historical note that does.

## Quantified claim before and after

**Before:** For a fixed Keller map `F` and one irreducible curve `C` with normalization `A¹`, the author result proposed the common-normalization inclusions, nonnegative collision increments, and a bounded-δ / collision alternative. It did not establish either a uniform bound or recurring collisions for an admitted nonproper source, and it did not show that every map with `μ>1` supplies a component with these hypotheses.

**After:** Fix this same `F,C` and put `C_n=F^n(C)`, with primitive normalization parametrizations `γ_n` in one `T=C[t]` and `A_n=C[a_n,b_n]`. Full-curve étaleness and the A¹ normalization lemma at every iterate give `A_{n+1}⊂A_n⊂T`; finite colength gives

`c_n=δ_{n+1}−δ_n=dim_C(A_n/A_{n+1})≥0`.

The branch partition/contact identity makes `c_n>0` exactly when `F` identifies two distinct points of this `C_n`; `c_n=0` means equality of the actual coordinate algebras and hence an isomorphism of these affine curves. Consequently, for this orbit only, the following are equivalent: `sup_n δ_n<∞`; only finitely many collision indices; `A_n=A_N` for all `n≥N`; and an isomorphic, collision-free tail. Equivalently, collisions at arbitrarily late indices are equivalent to `δ_n→∞` and to nonexistence of such a tail.

Thus, conditional on **both** (i) a finite `B(F,C)` with `δ_n≤B(F,C)` for every `n`, and (ii) actual collisions arbitrarily late on this same orbit, this admitted pair `(F,C)` is impossible. A finite contact sum exceeding `B−δ_0` would also contradict (i). Neither producer is proved. One collision alone yields only a positive increment and no contradiction.

## Exact gain and archived route

The consumer gains an exact stabilization criterion and a complete conditional contradiction, retaining the same source and all collision/contact contributions. It does not gain `U` (a source-derived orbit-uniform affine-δ bound), `R` (recurring actual collisions), or a theorem selecting/covering an A¹-normalized component of `S_F` from `μ>1`.

The archived derivative-gcd invariant has `a(C)=r·a(F(C))`; multiplying along an orbit bounds the product of normalization degrees and forces `r=1` eventually. The separately established A¹ normalization rigidity gives the stronger per-step statement `r=1` at every step for this Keller orbit. Neither statement compares the singular curve algebras `A_n`, controls their colengths/contact increments, or forces a point collision. Therefore the archive route—even sharpened to every-step normalization degree one—does **not** discharge the same-source `U_curve/R_curve` obligation. Degree growth in `deg(F^n)`, `μ^n`, or a moving compactification is not a uniform `B(F,C)`.

## Cases and source-wide scope

- If `C_m=C_0` for some `m>0`, monotonicity around the cycle forces every increment in that cycle to vanish, hence no collision on the periodic orbit. If periodicity starts only at `C_N`, the tail increments vanish; earlier collisions remain possible.
- A wandering orbit can have an isomorphic tail. The Hénon cusp control has constant `A_n=C[t²,t³]`, `δ_n=1`, and unbounded plane degree, but it is an automorphism (`μ=1`, empty nonproper set), so it does not settle the target source class. Wandering alone gives no `R`.
- `G=(x,xy²+y)` is a useful failed-transfer control: its line `x=0` is fixed and orbitwise étale while `μ=2`, but `G` has off-orbit critical points and is not Keller. It shows that orbitwise étaleness and nonproperness data alone cannot force a collision. The Hénon and `G` controls do not combine into a source for an actual Keller map.
- The quantifier cannot be promoted from “for an admitted actual component `C⊂S_F` with normalization `A¹`” to “for every `F` with `μ>1`.” No source-wide admission/coverage theorem is supplied, and `μ>1` alone has not selected a component with these properties. Preserve the original source, retained/missing sheet labels, and this exact orbit in any proposed incidence argument.

## Surviving conditional suffix, first gap, and next distinct target

Surviving suffix: for every actually admitted pair `(F,C)`, uniform `U` plus arbitrarily-late same-orbit collisions `R` gives a contradiction. The first gap is the first source-derived producer: either a fixed-source uniform affine-δ defect bound, recurring actual collisions on that orbit, or a reviewed source-wide exclusion/coverage theorem. Missing sheets over a point of `C` are not two retained points of `C_n`, and `C_n⊂S_{F^{n+1}}` does not imply `C_n⊂S_F`.

Next distinct target: establish one source-wide admission/coverage result for an actual `A¹`-normalized component together with a genuinely uniform bound or collision producer that keeps the same source and retained labels through iteration. The exact incidence test `K_n=I_{n+1}:I_n^∞` from the candidate is a valid discriminator only if its equations are formed from the same primitive `γ_n` and the saturation removes all old source equivalences; it is not itself an intersection theorem. Falsifiers for an overclaim are the wandering Hénon cusp (degree growth without collisions, though `μ=1`) and `G` (orbitwise étale fixed source without collision, though not Keller). No census or degree cutoff follows.

**Result:** narrowed conditional theorem passes; unrestricted terminal exclusion remains blocked at source admission and `U`/`R`. No graph promotion or source-wide theorem is claimed.
