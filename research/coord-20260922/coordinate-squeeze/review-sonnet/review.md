# Independent review: coordinate-squeeze/proof.md

22 September 2026. Reviewer: Sonnet worker, fresh (not the author). Base
revision `40603d4d` (origin/main). Reviewed files:
`../proof.md`, `../check_tightness_controls.sage`.

**Verdict: INDEPENDENT-PASS-WITH-SCOPE**, with the same CONDITIONAL
dependency the author already names (`CHAU07-LINECOMP`), plus two exposition
gaps below that do not change the verdict.

## What I checked

1. Reran `check_tightness_controls.sage` unmodified in Sage 10.9 with
   `normal.lib`. Output matches the quoted transcript in proof.md Section 6
   byte-for-byte, ending `ALL OK`. This confirms reproducibility but is not
   an independent oracle (same script, same method) — see scope note (c)
   below.
2. Reconstructed Lemma 1(a) (non-compositeness of w=h∘F) from the
   differential argument: since Jac F ≡ 1, F is everywhere-étale, so dh∘dF
   is a nowhere-zero covector; a composite w=R∘w0 with deg R≥2 forces dw to
   vanish on the nonempty fibre w0^{-1}(r) for a root r of R'. Contradiction.
   Correct and self-contained, no external citation needed.
3. Traced Theorem T's dependency chain against the cited source theorems
   (read in full, not just grepped):
   - `../genus-drop-attack/proof.md` Theorem A (chi(X)=1+s, Z_i disjoint
     unibranch, X birational to C^2 hence any smooth projective model is a
     rational surface) — unconditional, no Keller hypothesis, verified.
   - Theorem B there = identity (B) — verified independently by re-deriving
     it from the Euler-characteristic integration argument as written.
   - Theorem C there (properness of the target's first coordinate) —
     correctly reused for Lemma 1(c); its own hypothesis is
     `CHAU04-T1` OR `(A3)+CHAU07-LINECOMP`, same citation already invoked
     for Lemma 1(b).
   - `../no-slack-genus-drop/proof.md` Theorem A (H^0(U,Lbar)=0) and
     Theorem B(i)-(ii) (injectivity + b_1 formula for T_c) — read in full.
     Their proofs are local over a disc Δ (Theorem B) or depend only on the
     ambient compactification being a rational surface (Theorem A). Both
     transpose validly from "u on C^2" to "w on X" because X's own
     compactification is rational (shown inside genus-drop-attack Theorem
     A's proof, since X is birational to C^2). proof.md relies on this
     transposition but does not restate the rationality fact inline —
     exposition gap (a) below.
   - Corollary C there (sum rank(T_c−I) ≥ 2g) — correctly invoked for (T4),
     conditional on Lemma 1(a) giving w an irreducible generic fibre, which
     is exactly what Lemma 1(a) supplies.
4. Re-derived (T1)'s local formula
   `rank(T_c−I) = sum_p mu_p^h − (kappa_c−1)` from the normalization exact
   sequence for a (possibly reducible) compact curve with kappa_c
   components and r_p branches at each singular point p: Euler-characteristic
   count on `0→H^0(C)→H^0(Ĉ)→⊕(C^{r_p−1})→H^1(C)→H^1(Ĉ)→0` gives exactly
   `b_1 = 2G_c + Σ(r_p−1) − (kappa_c−1)`, matching the text. Correct.
5. Re-derived (RH_h) in (T5) from Riemann-Hurwitz for k on Fhat_t: F is
   everywhere-étale on C^2 (Jac F≡1), so k∘F is unramified on the finite
   part of the cover F^{-1}(L_t)→L_t, ramified index m_i at the zeta_i^h
   points of Z_i∩Chat_t, with n_h points over the line's point at infinity
   carrying total ramification mu−n_h. This reproduces the quoted RH
   identity exactly.
6. Checked Corollary N's claim that supply(h)−demand(h) is affine in
   zeta_i^h with matching coefficients (m_i−1) on both sides, using (T5):
   the sum_p mu_p^h term and the 2g_h term both carry
   `Σ_i (m_i−1) zeta_i^h`, so they cancel in the difference. This is a
   correct algebraic identity, not merely asserted.
7. Checked the Kaliman-specialization cross-check against (D5) of
   genus-drop-attack: substituting kappa_c=1 into (T3) and adding
   Σ_p(r_p−1) reproduces (D5) exactly as claimed (I re-did the substitution
   by hand).

## Scope notes (do not change the verdict, but are worth recording)

(a) **Exposition gap, not a bug.** Theorem T's proof of (T1)/(T4) reuses
no-slack-genus-drop's Theorem A/B, whose original statement is for a
polynomial on **C^2**, not on the finite-normalizer surface X. The
transposition is valid — X is birational to C^2, so any smooth projective
model of X is rational (H^1=0), which is exactly the input Theorem A needs
— but this fact is established in a *different* file
(genus-drop-attack Theorem A's proof) and is not restated or
cross-referenced at the point of reuse in proof.md. A reader who does not
already know genus-drop-attack's proof could mistake this for an
unjustified generalization. Recommend an explicit one-line citation at
Section 3's (T1)/(T4) proof.

(b) **Labeling looseness.** The evidence-status header marks only Lemma
1(b) as CONDITIONAL on `CHAU07-LINECOMP`. Lemma 1(c) borrows
genus-drop-attack's Theorem C, whose own header is "conditional on
`CHAU04-T1`, or on (A3) plus `CHAU07-LINECOMP`" — i.e. Lemma 1(c) carries
the same conditional dependency, just not restated. Since it is the same
hypothesis already flagged for (b), this does not add a new unstated
assumption, but the per-item evidence table undercounts by one item.

(c) **Control independence.** Section 6 is scoped as
EXACT-COMPUTATION-SCOPED, correctly, and I only re-ran the same script
(same Singular `milnor()`/`genus()` calls, same Kodaira-type classification
via (ordΔ, ordI, ordJ)) rather than building an independent oracle. I did
not have time in this pass to write an independent Milnor-number check
(e.g. Gröbner-basis colength over QQ instead of Singular's `ds`-local
`milnor()`) or an independent genus computation for the m=2..6 family. This
control is therefore *reproduced*, not independently re-verified, matching
the author's own EXACT-COMPUTATION-SCOPED label rather than upgrading it.

(d) **Proposition P(P2)** cites "Scott's inequality (1977)" from memory,
flagged honestly by the author as unverified and explicitly unused
elsewhere in the argument. I did not chase this citation; it does not
affect Theorem T, Corollary N, or the Section 5 argument, which are the
load-bearing results.

(e) **Section 5's "no counting squeeze exists" claim** is a meta-argument
(any combination of the three named ingredients — chi(X)=1+s, RH for
F^{-1}(L)→L, RH for w∘nu_i — is itself an identity given (B)) rather than a
formal exhaustive impossibility theorem over all conceivable counting
arguments. Read literally, "no count over lines of the target can produce
[a squeeze]" is broader than what is proven; read as "no combination of
these three specific bookkeeping identities can produce one," it is
correctly established by Corollary N's algebraic cancellation. The
author's own closing sentence ("a forecast, not evidence") already flags
the informal part (the polar-theory/monodromy-compatibility alternative),
so this is a rhetorical overreach in the summary/Section-5 framing rather
than a hidden logical gap.

## First (and only) potential bridge concerns

No invalid bridge found. The chain Lemma 1 → (T0)-(T2) → (T1) → (T3)/(T4)
→ Corollary N is each step correctly derived from the cited source
theorems, which I read in full rather than trusting the citation. The one
substantive external input (Theorem A/Corollary C of no-slack-genus-drop,
applied to X rather than C^2) transposes correctly for the reason in (a).

## Conclusion

The claimed checkpoint — "the exact tightness identity holds in every
target coordinate" — passes independent reconstruction, at the same scope
the author states: AUTHOR-PROOF conditional on `CHAU07-LINECOMP` (via
Lemma 1(b), and transitively via Lemma 1(c)). The negative claim ("no
squeeze found, and no counting squeeze can exist") is correctly established
for the three enumerated identities (Corollary N is a genuine, checked
algebraic cancellation), with the caveat in (e) about the informal
generalization in the summary language. The Section 6 controls reproduce
exactly but were not independently re-oracled in this pass (c).

No files outside this directory were written. Nothing was staged,
committed, or pushed.
