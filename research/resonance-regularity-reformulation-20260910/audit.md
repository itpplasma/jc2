# Independent audit of reformulation.md (frozen first version)

Reviewer: fresh general-purpose agent, 10 September 2026, given only the note
and two definitional inputs; no web access. Frozen input SHA256 of the audited
version: 835f2fbfffa713b595a8b69645ccd4490c6e178890dd2fd2fccfe52c37a170ee.
The repairs below were applied afterwards; the repaired note was NOT re-audited.

VERDICT: FAIL (narrowly). Theorems A, A', B, B' correct up to minor slips.
The equivalence "(SECTOR) <=> boxed statement", listed as PROVED HERE, rested
on an implication the note disowned.

FIRST BAD BRIDGE: Corollary A' shows regularity of k AND every u_j AND every
v_r is impossible. The boxed first alternative is regularity of the resonance
parameters only. It is empty only if it implies full regularity, which is the
relative-finiteness-plus-normality bridge of noncoprime-resonance-algebra.md.
Repair applied: cite that reviewed bridge as an explicit input.

Other findings and repairs applied:
- Theorem A verified in both directions, including a cancellation attempt
  (alpha=1,beta=2,p=2, P=x^2y^4+f x^2y^3+e y^2+...: k regular, u_2 keeps e/z^2).
- Ranges [1-p,q] (chart Y) and [ceil(2/alpha)-p,q] (chart X) confirmed; the
  note's "l_0<=-p" was wrong for alpha=1 (l_0<=1-p) though its conclusion
  stood. Repaired.
- Finite y-rows of R need (RA_y). Repaired.
- (B2) sign and uniqueness of the contributing pair verified; consistent with
  pole-local (10). B' sign verified.
- (STRIP) half-strips equal the complement of the two quadrants only when
  alpha p>=2; exact in (SECTOR) since p>=2. Repaired by stating p>=2.
- Direction (SECTOR)=>(STRIP) needs P itself above the diagonal; closed by the
  closed-cone argument. Repaired.
- For alpha=1, (STRIP) equivalence requires (RA_x), which the reductions supply
  only for alpha>=2. Repaired by restricting the statement.
- Section 4 attributions (surviving pair (72,108), gcd != 2p, Appelgate-
  Onishi vs Nagata vs Magnus, Lee-Li equivalence from dictionary.md, the
  three-variable counterexample and Tao's phrase) rest on abstracts and search
  summaries, not source texts. Repaired by explicit caveats.

Non-claims confirmed: no (SECTOR), no degree-lowering construction, no new
necessary condition, no novelty, no unrestricted JC2.
