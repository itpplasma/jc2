# Independent review: degree-realizability/proof.md

Reviewer: Sonnet (fresh, not author). Base revision `aeebf746`; proof.md's
recorded base and current repo HEAD match (no consumed file changed).
Reproduced: `python3 check_degree_realizability.py` -> `ALL OK`.

## Verdict: INDEPENDENT-PASS-WITH-SCOPE

## Reconstruction summary

- Lemma 1 (A(v_E) = -1-theta_E): re-derived the chart Jacobian order
  independently; matches (chart x=tau^-N, y=phi+xi tau^-N theta gives
  ord_tau(dx^dy) = -N-1-N theta, divide by r alpha_E = N). Controls (L_oo,
  first blow-up) check.
- Theorem 1(i): re-derived beta_E = alpha_E(1+theta_E) from dx^dy=F*(du^dv),
  w=1/v: ord_E(dx^dy) = (beta_E-1) - 2 beta_E = -beta_E-1, so A(E)=-beta_E;
  combined with Lemma 1 gives the identity exactly as claimed. Algebra checks.
- Theorem 1(ii) depends on external "Theorem A" (div(dx^dy)=sum(m_i-1)Z_i),
  confirmed independently reviewed INDEPENDENT-PASS-WITH-SCOPE in
  `../drop-sites-target/review-sonnet/` and `review-theoremA-sonnet/`. Used
  correctly (log-discrepancy plug-in only).
- Lemma 2: standard Taylor-termination-of-a-polynomial argument via a
  Vandermonde inversion on D_h+1 generic xi values; correct and uses neither
  Jac=1 nor a mate, as claimed.
- Theorem 2 (G): re-derived by hand. The theta_E=0 exclusion step is the
  load-bearing move — I re-checked it: theta_E=0 for some horizontal E forces
  (via Lemma 2(iii)) q_E delta_E = D, hence delta_E alpha_E = n_E D >= D;
  plugging into (Id1) forces sum zeta_i alpha_i <= 0, i.e. Z empty, i.e. F
  proper, i.e. F invertible — contradicting the standing noninvertibility
  hypothesis. So theta_E<0 strictly on every horizontal E, giving the integer
  bound beta_E <= alpha_E-1, and summing (Id2)+(Id1) gives exactly (G). This
  step is correct and is the genuine new content beyond Zhang/Makar-Limanov.
- Corollaries 2.1-2.4: direct substitutions from (G)/(RH)/(star); spot-checked
  2.1 (comparison to Jelonek, `JEL93-T15`, strictly sharper since n>=1) and 2.2
  (RH substitution) by hand; both correct.
- Section 7 tuple: this is a *numeric feasibility* instance, not a
  realizability construction, and is honestly labeled as such in the text
  (line 323-325) and in the T3 self-answer. It is not claimed, and is not, a
  counterexample or partial construction — it only shows the proved
  inequalities (G), (star), (RH), (RH-star), Corollary 2.4, Jelonek admit a
  common integer solution, so none of them alone or combined excludes the
  regime "mu small relative to degrees." I re-checked the arithmetic against
  the script (part C) rather than by hand only, since it is many linked
  identities; script and text agree.

## T1-T5 self-answers: audited, correct

- T1: bound is a Zhang-type refinement (SECONDARY quote, quotation only,
  novelty of the n + sum alpha_i zeta_i terms not independently verified
  against Zhang's actual thesis — correctly flagged as unread/unclaimed).
- T2: hypothesis list (a)-(d) is complete for the proof as given; the claim
  that Briancon fails at (a) and punctured-plane fails at (a)-at-infinity is
  correct — Part B of the script shows (G) fails for m=3..6, consistent with
  "this control lacks the hypothesis, not a counterexample to (G)."
- T3: correctly identifies that a satisfying tuple exists (Section 7), so (G)
  and its corollaries cannot alone refute JC2; needs a further, independent
  lower-bound input. Correct and honestly scoped.
- T4: no certificate grows with degree beyond the linear terms already in (G);
  agreed, nothing here is an asymptotic/limiting argument.
- T5: exactness audit correct — (Id1),(Id2),(RH) are identities; the only
  inequality content is theta_E<0 (Lemma 2(i) + the exclusion argument above)
  and J(1-theta_E)<=D (Lemma 2(ii)). This matches the reconstructed proof.

## Scope / residual risk

- Theorem 1(ii)'s dependency on "Theorem A" is accepted on the strength of
  its separate review, not re-derived here from scratch.
- Zhang 1991 novelty comparison (T1) is SECONDARY (quoted via Makar-Limanov
  p.10, not read directly) — flagged correctly by the author, not
  independently resolved by this review either.
- Section 9's proposed next checkpoints (Orevkov combinatorial test,
  Newton-polygon link) are forward-looking and not checked here; they are
  correctly labeled as open, not as part of this proof's claim.

## Conclusion

The chain Lemma 1 -> Theorem 1 -> Lemma 2 -> Theorem 2 (G) -> Corollaries is
valid, the "no contradiction" claim in Section 7 is correctly supported (a
satisfying tuple exists and is honestly not claimed to be a realization), and
the controls (Briancon / punctured-plane / C3) are each shown to fail a named
hypothesis of (G), consistent with the playbook. This does not contradict
(star)/(RH-star); JC2 remains OPEN. Nothing here unblocks any prior open node.
First bad bridge: none found within the stated scope (external Theorem A
dependency and the SECONDARY Zhang citation are the two accepted, correctly
flagged, non-self-contained inputs).
