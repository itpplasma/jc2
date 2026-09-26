# Independent mathematical audit (Codex; not a Luna review)

**Luna route status:** the requested `openai/gpt-5.6-luna` Max invocation returned `provider.no-route` after a local argument-length failure on the first attempt. Per instruction, there was no retry and no model-generated review. This is my direct Codex audit of the frozen packet.

**Packet:** `result.md`, SHA256 `8888e9892a86fa2f37d073a596c6ee7001b5a3831e6a10e0a66befe1714d51e3`; patch SHA256 `37bd262ab55df719a32054a7adb459bfd5d3d42caab73b48c9caa43533e5534d`; `freeze.json` SHA256 `9d8ceae6dc1f4e66ceb36e4f1acf3fd76e9a0abf8c8154d2b7cf934275972563`; frozen base `69dce916f1e872fe61059446686550cb1ce9d60f`.

**Freeze check:** all 25 input hashes in `freeze.json` match their Git blobs at the exact frozen base. The candidate and patch hashes match. `git apply --check --cached candidate.patch` succeeds. The ordinary worktree check encounters the already-present untracked candidate path. The live checkout is now at `99b75cc7fe0b3c1fa65f90432b37968971fa4a5c`; two input *worktree copies* differ from their frozen blobs (`docs/queue/row8c-geometry.yaml` is newer, and `docs/proof-graph.yaml` has a staged change). I audited the frozen base inputs and left those concurrent authority changes untouched.

## Verdict

**VERDICT: PASS** for the packet's exact scoped claims in `result.md` §§ “The two norm identities” and “Adjunction with every correction retained.” The repaired projective principal-divisor identities correctly display both pole terms. The formulas are valid with the stated source hypotheses and good-locus restrictions. This is not a new bound and does not close `NORMALIZER_DIVISOR_BRIDGE`.

**REVIEWED SCOPE:** the codimension-one surface different/discriminant norm formula (1); normalized projective curve Riemann–Hurwitz and principal-divisor formulas (2)–(3); Cartier adjunction and conductor comparison on the Gorenstein–Cartier good locus (4)–(5); the signed completed degree bookkeeping (6)–(7); and the packet's m=7/m=9 carrier conclusions, conditional on the frozen source records.

**FIRST BAD BRIDGE:** none within that scope. **First missing implication for a source bound:** the packet has no source-specific control of the complete transformed intersections, conductor divisors, and signed bad-point/resolution/infinity remainder sufficient to bound `T_{i,B}` or `δ_B`.

## Reconstruction and source applicability

1. **Surface norm.** At the generic point of a target curve `Γ`, localization gives the finite normal semilocal one-dimensional algebra over the DVR `R_Γ`; its local factors are DVRs. In residue characteristic zero the residue extensions are separable and the extensions are tame, so the different exponent at `D|Γ` is `ε_D−1`. Taking the norm to `R_Γ` weights it by the residue degree `δ_D`. The full generic rank identity `μ=Σ_D ε_Dδ_D` then gives
   `v_Γ Disc(A/R)=Σ_D δ_D(ε_D−1)=μ−Σ_Dδ_D`.
   All primes over `Γ`, including retained and missing primes, must occur. This proves (1), but supplies no bound on `μ` or the other summands and is not the pointwise different of `q_B`.

2. **Curve norm and repaired principal divisors.** For the finite degree-`δ_B` map of smooth projective normalizations `q̄_B:P¹→P¹`, `R_q=Σ_b(e_b−1)[b]` has degree `2δ_B−2`; its pushforward coefficient at `α` is `Σ_{b→α}(e_b−1)`. This includes every finite branch value and the target-infinity fiber. If `φ_i=g_i∘ν_3` has finite zero divisor `Σ_{α∈Z_i}m_i(α)[α]` and degree `d_i`, then its full projective divisor is
   `div(φ_i)=Σ_{α∈Z_i}m_i(α)[α]−d_i[∞]`,
   and pullback gives
   `div(φ_i∘q̄_B)=Σ_{α∈Z_i}Σ_{b→α}m_i(α)e_b[b]−d_i q̄_B^*[∞]`.
   The last pole divisor includes all points over infinity with their ramification multiplicities. Thus the repair at candidate lines 89–99 is correct; it does not change the finite-root sum `δ_B d_i` in (3). The distinct data `ε_D`, `δ_D`, and `e_b` remain distinct.

3. **Adjunction and signs.** On the stated good locus, `K_{B_i}=(K_Y+B_i)|_{B_i}` and `q_i^*K_Γ=(π^*(K_T+Γ))|_{B_i}`. Subtraction gives (4) with `D_π+B_i−C_Γ`. Pulling through the source and target normalizations, using `ν_i^*ω_{B_i}=ω_{B̃_i}(C_i)` and the corresponding target conductor identity, rearranges to
   `R_q ∼ ν_i^*((D_π+B_i−C_Γ)|_{B_i})−C_i+q_i^*C_Γ^cond`,
   which is (5). The signs of both conductor terms are correct. This use is local to the verified Gorenstein, Cartier, and conductor locus; it does not extend itself across omitted points or infinity.

4. **Completion terms.** With chosen extensions, `Xi_B` is explicitly signed and absorbs what (5) does not establish away from `U_i`, including omitted conductor data and bad-point, resolution, and infinity corrections. Therefore (6) is a valid completed degree identity *when those full terms are supplied*; as currently presented it is bookkeeping with unknown `deg Xi_B`, not an estimate. In (7), the selected generic fiber coefficient cancels as `(ε_B−1)+1−ε_B=0`; each other component in the same fiber contributes `−1`, and a component over another target curve contributes its different coefficient `ε_E−1`. Exceptional coefficients are signed full-transform residuals. None can be dropped to get an upper bound. The only convention worth keeping explicit in downstream use is that `a_F` is the coefficient of the full transformed expression used in (6)–(7); the packet treats it as signed and unknown, so no conclusion depends on choosing it optimistically.

5. **Carrier/source checks.** The frozen `m7-source-bound` ledger gives `δ_B d_i=3I_{i,B}+T_{i,B}`, with retained, missing, and exceptional contacts in `T`; the line identity and the two-output Wronskian do not bound that residual independently of the other source data. The target-only curve control `(p,q)=(z²,z³+z)` prevents replacing the cubic divisor by the line divisor. For m=9, the frozen actual-prime separation result justifies `I_{i,B}=0` for the named finite incidence, but only removes that term; the retained, other-missing, exceptional, branch, and infinity data remain. The abstract two-missing-prime profile is correctly not promoted to an actual-source statement. The rational degree-three RH control is also correctly scoped: it obeys the full degree budget while having selected unramified roots, so RH alone gives no all-root triplicity.

The exact cited source records support those uses: `finite-flat-basechange/result.md` and its review support finite flatness and the distinction between Kähler and duality differents; `source-boundary-rh/result.md` and its review support the completed curve map and full RH accounting; `normalizer-residue-budget` and `m9-endpoint/source-divisor` support the local coefficient-3 statements; `m7-source-bound` supports the full m=7 ledger; `m7-global-incidence/two-output-coupling` supports the Wronskian limitation; and `m9-prime-admission-astra` plus `m9-split-prime` support only the stated actual-prime separation and its boundary. I checked these against the exact frozen inputs. The packet does not invoke Stacks' flat dualizing-module base-change statement to identify the two differents without lci hypotheses: (1) is the DVR norm computation, while the good-locus comparison is Cartier adjunction. The Stacks citations for Kähler different/Fitting base change are ancillary and do not supply missing carrier data.

## Proof-audit disposition

**REPLACEMENT ARGUMENT:** none needed; the repair is the explicit source and target pole terms above.

**CONDITIONAL SUFFIX THAT SURVIVES:** (1)–(7), the completed m=7 and m=9 contact ledgers, and the named hostile controls, all with their stated scopes.

**UNNECESSARY DEPENDENCIES:** the external Kähler-different base-change statements are not needed for the displayed DVR norm identity or for good-locus adjunction; they do not invalidate either formula.

**NON-CLAIMS:** no bound on `μ`, `δ_B`, `T_{i,B}`, branch count, conductor order, or complete transformed residual; no all-root triplicity; no closure of `NORMALIZER_DIVISOR_BRIDGE`; no unrestricted JC conclusion.

**REOPENING CONDITION:** supply a fresh, same-source computation or theorem controlling every retained, missing, and exceptional intersection, conductor term, and bad-point/infinity correction in (6)–(7), and show that its complete signed residual yields a source-valid bound beyond (2)–(3) and the displayed carrier ledgers.
