# Independent Luna Max audit: m7/m9 literal split-chart coverage

25 September 2026. Fresh independent review of the frozen synthesis.

## Verdict

**VERDICT: REPAIR.** The central source-scoped reduction is sound, but the m=7 CAP display must explicitly restrict its sum to missing primes. The packet otherwise correctly keeps the live m=7 and m=9 residuals open and does not promote the parent.

## Frozen object and scope

Reviewed `research/lane-depth/ROW8C_GEOMETRY/geometry-scope/m7-m9-cover/result.md` at base commit `286aa91d74e69f8725c4f5f8ad7f40e85d690210`. The current HEAD equals that base. The result digest is `a36d3cb565234d0a2fb892081059f6a6a647a87ca047072e468120a1424febdc`; the add-only candidate patch digest is `79135f6a488d543acbbe1006175fb6c4361893ecf44343e5383c304eff147b73`. Both match the assigned freeze. All 36 explicitly listed input-file SHA-256 pins match current bytes. The candidate patch adds only this result file.

One unrelated tracked edit is present at `research/lane-depth/ROW8C_GEOMETRY/m9-all-source-obstruction/root-support/result.md`; it is outside the candidate patch and the 36 frozen inputs. I left it untouched. The dispatch-wide untracked-file census digest was not independently reconstructed; it is not one of the source-input pins used below.

Reviewed scope: one unchanged polynomial Keller pair, its full finite normalizer and common target frame, under the literal split-chart, exact pole-order, leading-coefficient and same-output active-projection hypotheses. The distinct-image branch is covered conditionally by the common-chart coefficient gluing. This audit does not admit arbitrary row-8c sources, cover coincident image cubics, exclude either endpoint, or promote a parent claim.

## First unsupported bridge

The m=7 discussion quantifies over every actual prime B over Γ₃, then displays
`C(P) ≥ 4 + 2n Σ_{B: a_B>0} a_B δ_B`
without restricting that sum to missing primes. The cited CAP identity sums only over missing divisors. Read under the packet’s broad all-prime quantifier, the display is unsupported for retained B; in particular a retained prime Bᵢ is not a term in C(P). This is a scope defect in the displayed estimate, not a bound on the residual.

## Replacement argument

Use two separate m=7 statements.

1. The complete divisor-degree identity `δ_B d_i = 3I_iB + T_iB` can be used for any actual prime over Γ₃: the restriction of gᵢ composed with π to its normalization is (gᵢ composed with ν₃) composed with q_B, of zero-divisor degree δ_B d_i. On a common resolution, restrict the full effective divisor of gᵢ composed with π to that curve; split off the actual coefficient-three component Mᵢ, and put every other retained, missing and exceptional contact in T_iB. Thus the same nonnegative identity and the bound `T_iB ≤ (6n−1)δ_B − 3I_iB` extend by direct restriction. They still scale with δ_B.

2. The CAP statement is only:
```
C(P) ≥ 4 + 2n Σ_{B missing over Γ₃, a_B>0} a_B δ_B.
```
Indeed, M₀ and M₁ are missing, each has a_B=1, residue degree 1, and n_P(Γᵢ)=2, contributing 2+2=4. Each positive-a_B missing prime over Γ₃ contributes 2n a_B δ_B; all remaining CAP terms are nonnegative. This gives no estimate for nonpositive-a_B missing primes or for retained-prime residuals, and C(P) has no reviewed upper bound.

With that index correction, the m=7 scheme statement is valid: polynomial division gives `(hᵢ, Δ_B)=(R(Q_B), Δ_B)` and `(h₀,h₁)=(R(Q_B), Δ_B)` on each actual curve. It fixes the full common line scheme, including multiplicity, but not either individual off-line zero divisor. The complete T_iB remains unbounded by the reviewed degree cap, resultant, line scheme, CAP, or Wronskian identities.

## m=9 source-scope audit

The source distinctions in the synthesis are correct:

- M₀ and M₁ are the two actual **missing** first-exceptional primes. At each marked simple-root point the unchanged-normalizer chart gives a unique Bᵢ over Γ₃ with (ε,I,e,δ)=(1,1,3,≥3), and the full local terms (ρ,β,T)=(2,0,0). Its generic point lies in the original affine source, so Bᵢ is **retained**.
- The boundary-neighbor estimate ε≥4 and the boundary-tree common-neighbor argument apply to missing/boundary components. Missing-prime separation forbids the required finite marked crossing for a missing B. Neither argument applies to retained Bᵢ. Therefore the older conditional μ≥24 branch, which requires two distinct degree-three missing primes with those marked crossings, is inactive. It cannot be transferred to the retained adapter.
- The two marked points are distinct. If B₀=B₁=B, the two index-three points spend four RH units, leaving 2g_B+2δ_B−6≥0. If B₀≠B₁, each prime spends two units, leaving 2g_Bᵢ+2δ_Bᵢ−4≥2 on each, since δ_Bᵢ≥3. These are exact nonnegative residuals, not exclusions; finite unmarked, singular-target, boundary, and infinity ramification remains to be determined.
- The all-root contact identity extends to retained primes by the same direct divisor restriction: locally, ord_b(gᵢ restricted to B̃)=e_b mᵢ(α); summing over the four finite roots gives 4δ_B, with every component coefficient and intersection retained. Weighting the per-prime identities by ε_B and summing all actual primes is consistent with μ=Σ_B ε_Bδ_B. For a missing B, reviewed separation removes its Mᵢ and other-missing finite contacts, leaving 4δ_B = T_ret,iB + T_exc,iB; both terms remain unrestricted.
- The valid marked contribution to the generic degree sum is at least 3 if B₀=B₁, and at least 6 if B₀≠B₁. Neither gives an upper bound on μ. The retained branch-support result correctly keeps all finite ramification over boundary centers and all infinity terms in RH.

## Surviving residual and reopening condition

After the m=7 CAP index repair, the packet’s narrowed disposition survives. The first m=7 gap is a same-source, componentwise bound on the full transverse/different/incidence divisor sufficient to control every T_iB, with all retained, missing, exceptional, conductor, finite/infinite and signed contributions included. The first m=9 gap is the actual relation between B₀ and B₁, their full residue maps and branch data, coupled to every actual prime and the complete retained-plus-exceptional contact ledger; no μ ceiling is supplied.

**CONDITIONAL SUFFIX THAT SURVIVES:** The literal distinct-image chart has only the m=7 and m=9 endpoints; the exact m=7 common line scheme and complete but unbounded residual ledger hold; the m=9 marked points lie on retained primes with the stated local indices; both same-prime and separate-prime RH configurations remain compatible.

**UNNECESSARY DEPENDENCIES:** No abstract degree-three curve control is needed for the actual retained-prime adapter or the all-root divisor restriction. Such controls test compatibility only; they are not source realizations.

**NON-CLAIMS:** No arbitrary-source coverage, coincident-image result, m=7 or m=9 exclusion, finite-intersection upper bound, Keller-source construction/counterexample, or JC2 conclusion follows.

**REOPENING CONDITION:** Clarify the m=7 CAP index as missing-only. Resume either residual only with the source-valid complete divisor/incidence bound stated above; do not use the boundary estimate or tree argument on retained Bᵢ.
