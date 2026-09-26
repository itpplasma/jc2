# Independent review: global-inequality/proof.md

22 September 2026. Reviewer: Sonnet worker, fresh (not the author). Base
revision `40603d4d` (origin/main) as stated by the author; the reviewed files
are untracked in this worktree, reviewed as they stand on disk. No PLAN,
graph, ledger or frozen-check file touched; nothing outside this directory
written.

**Verdict: INDEPENDENT-PASS-WITH-SCOPE.**

## Reviewed scope

The claim under review is negative: for a hypothetical noninvertible plane
Keller pair with `u` a Kaliman direction, every Hurwitz/adjunction/Hodge-index/
Noether/Euler relation in any linear direction is local or reduces to (B)
(Orevkov 1986 Lemma 4.2), two further global inequalities (S) [Xiao] and (E)
[local monodromy] do not close either, and an explicit coarse numerical datum
(mu=3, g=g'=2, and the family mu=4,5,6) satisfies every one of these coarse
relations simultaneously. Conclusion: no argument built only from these coarse
relations can prove JC2, or even exclude mu=3. No plane-curve counterexample,
and no claim that the control is realized by an actual Keller pair, is made
(the Non-claims section is explicit about this, and matches how I read
Section 6 throughout).

## What I checked

**Computation (independent oracle).** I copied `control_predict.py` and
`control_oracle.sage` into a scratch directory and reran both from scratch,
without consulting the checked-in `control_predict.json` or `oracle_out.txt`
until after the fact.

- `control_predict.py` produced a JSON file structurally identical
  (`json.load` equality) to the committed `control_predict.json`, and printed
  `ALL OK` for m = 2,3,4,5.
- `control_oracle.sage` (Sage 10.9 + Singular normal.lib/sing.lib/elim.lib),
  reading that regenerated JSON, printed 81/81 `ok` lines and `ALL OK`,
  textually identical to the committed `oracle_out.txt` (the only diff is a
  trailing `EXIT 0` line in the committed log from whatever wrapper produced
  it, not a computational difference).

This is a genuine independent oracle in the sense the repo rules require: the
Sage side re-derives the curve's implicit equation by elimination, its Milnor
numbers by `milnor()`, and the genus drops by `genus()` on the actual model
curves w^m = h|_line, over Q at the rational critical value and over two
primes of good reduction at the irrational ones; it never imports the
prediction side's formulas (G = r - d + e(m-1), critical points of W∘nu). The
two sides agreeing, and my rerun reproducing both, is solid evidence the
arithmetic in Theorem 6.1/Corollary 6.2 is correct as stated.

**Algebraic re-derivation, spot-checked by hand (not just re-run):**
- Theorem 3.1(b): I redid the substitution turning the Suzuki identity into
  (B) term by term (using RH_w and the polynomial-map Riemann-Hurwitz for
  w∘nu_i on each Z_i ≅ C); it is exactly the stated cancellation, no slack
  hidden.
- Proposition 4.1 (S): I redid the chain K_{Y/P^1}^2 = K_Y^2+8(g-1) →
  Xiao ⇒ K_Y^2 ≥ -4(g-1) → K_Y^2 = 10-rho(Y) (Noether, Y rational) →
  rho(Y) ≤ 4g+6, and then the bookkeeping rho(Y_0) = s+n+n'+Σk_q+k_{P_inf},
  rho(Y)=rho(Y_0)-t, c_inf = n'+k_{P_inf}-t_inf, t=t_inf+t_fin. It telescopes
  to exactly s+n+c_inf+Σk_q ≤ 4g+6+t_fin. Xiao's slope inequality itself
  (K_{S/B}^2 ≥ (4-4/g)χ_f for a relatively minimal, non-locally-trivial genus
  g≥2 fibration) is standard and correctly quoted; I did not re-read the
  original paper (matching the author's own CONDITIONAL tag), but the
  non-locally-trivial hypothesis is exactly Corollary 3.2 (≥2 drop fibres),
  which follows from (D5) of `genus-drop-attack/proof.md` — a dependency
  already carrying an independent PASS-WITH-SCOPE (see below).
- Corollary 6.2's logic: the mu=3 control datum is *not* silently swept under
  the rug — the proof itself says (lines 535-542) that this particular datum
  IS excluded, but only by Corollary 5.3, which is explicitly flagged as a
  pi_1 statement, not a coarse relation. That is consistent: showing a datum
  survives every listed *coarse* relation, while a separate non-coarse
  argument still kills it, is exactly evidence that the coarse relations
  alone are insufficient — it does not contradict Corollary 6.2, and I did
  not find a place where the two claims are conflated.

**Dependency and citation spot-checks.**
- `../genus-drop-attack/proof.md` Theorems A and C, cited as
  INDEPENDENT-PASS-WITH-SCOPE and feeding Lemma 2.1: confirmed —
  `research/coord-20260922/genus-drop-attack/review-sonnet/review.md` and
  `review-theoremA-sonnet/review.md` both exist and both read
  "Verdict: INDEPENDENT-PASS-WITH-SCOPE." This is not a fabricated citation.
- `docs/literature.md` line 331 (Zaidenberg-Lin, used in Proposition 5.2):
  confirmed present, states exactly "An irreducible simply connected affine
  plane curve is equivalent to u^a = v^b, coprime a,b" — matches the usage.
- `CHAU07-LINECOMP` (used repeatedly in Lemma 2.1/Theorem 3.1): confirmed
  present in `docs/literature-statements.yaml`.
- `literature/orevkov-1986-degree-2-3.pdf` and
  `literature/orevkov-1990-example-ramanujam.pdf`: both files exist.

## Gaps / unverified inputs (why not a plain PASS)

1. Theorem 3.1 in full (parts c, d, e, f) is AUTHOR-PROOF and I did not
   re-derive every line by hand — only (b) fully and (e)'s s=1 inequality
   chain by inspection; I read the rest for internal consistency but did not
   independently reconstruct every step. A hidden slack term anywhere in (c)
   or (f) would only *strengthen* the result (a genuinely new global
   relation), so this gap threatens novelty claims, not soundness of the
   negative conclusion under review.
2. Xiao's slope inequality (Prop 4.1) and the Lin-Zaidenberg classification
   (Prop 5.2) are both explicitly CONDITIONAL, not re-read by the author. I
   independently checked their *use* is algebraically consistent (item
   above) but not the *theorems themselves* against a primary source. As
   argued above, this does not threaten Corollary 6.2 as reviewed here: (S)
   is one more relation checked against the control (and passes), and
   Corollary 5.3/Lin-Zaidenberg is explicitly kept outside the "coarse"
   ledger, so its correctness is not load-bearing for the claim "no coarse
   argument closes."
3. Only 4 values of m and 3 directions were tested; Corollary 6.2's universal
   phrasing ("no coarse numerical inequality can prove JC2") is the author's
   own extrapolation from this finite family plus the general collapse
   argument of Section 3-4, not from the finite computation alone — correctly
   scoped by the author as I read it (Section 6 scope paragraph is explicit
   that the boundary lattice/corner germ is *not* tested and is strictly
   stronger, and flags this as the genuine open gap).

## Conditional suffix that survives

Every claim here — Theorem 3.1's collapse, (S), (E), (B*), and the explicit
control — survives conditionally on: Theorem A/C of `genus-drop-attack`
(already independently passed with scope), Xiao's slope inequality as
standard-quoted, and Lin-Zaidenberg as recorded in `docs/literature.md`. None
of these conditions, if they failed, would flip the negative result under
review into a positive (JC2-proving) one; at most they would remove one item
from the "coarse relations tested" list, which only weakens Corollary 6.2's
scope, not its correctness on the relations it does establish.

## Reopening condition

A route through the boundary lattice / corner germ (Xbar, P_inf) (Section 7,
next step 2) or a solved (B*) monodromy squeeze over non-simply-connected S_F
(next step 1) would be new information beyond this proof's scope and is not
addressed here.

JC2 remains OPEN; I found no contradiction in this negative result and no
fabricated computation or citation.
