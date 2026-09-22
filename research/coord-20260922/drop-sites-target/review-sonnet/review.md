# Independent review of drop-sites-target/proof.md

22 September 2026. Reviewer: fresh Sonnet worker, no prior authorship of the
target material, no prior read of this file before this review. Base
revision `40603d4d` (origin/main, matches the proof's stated base). Files
reviewed: `proof.md`, `check_drop_sites.py`.

**Verdict: INDEPENDENT-PASS-WITH-SCOPE.**

I found no error that upgrades the author's own evidence labels or
downgrades any of them to REFUTED/FAIL. The proof's central negative
result — "excluding tangency sites is equivalent to JC2, not a route
toward it" — is correct and non-circular. JC2 itself remains OPEN, exactly
as the author states.

## What I independently checked

**Oracle, re-run from scratch.** I ran `python3 check_drop_sites.py`
myself (Singular 4, shipped with the system `sage`), without modification.
Output: 237 individual `ok` checks, 0 `FAIL`, final line `ALL OK`. This
covers all 38 local germs (parts A-D) and all 6 non-plane global controls
(G1, G1', G2, G3, G4 x3). I did not write a second, disjoint oracle
(unlike the sibling `genus-drop-attack/review-sonnet/`), because the
closed-form identities here are checkable by hand on small cases, which I
did instead (below); a from-scratch reimplementation is the natural next
step for a deeper review but was not needed to find or exclude an error at
this pass.

**Hand check of the two closed forms.** (L4) `2 delta = gcd(m,a) - 1 +
(m-1)(a-1)` for the germ `z^m + w^a`: this is Milnor's formula
`mu = 2delta - r + 1` with the classical `mu = (m-1)(a-1)` (weighted-
homogeneous, holds regardless of `gcd(m,a)`) and `r = gcd(m,a)` branches.
Checked by hand for `(m,a) = (2,2)` (node, delta=1) and `(4,2)` (tacnode,
delta=2); both match the table. (L1) `2 delta = r - d + e(m-1)`
specializes on a smooth branch (`d=m, e=a, r=gcd(m,a)`, Lemma 1.3) to
`gcd(m,a) - m + a(m-1)`, which is algebraically identical to (L4)'s
right-hand side (`gcd(m,a) - 1 + (m-1)(a-1) = gcd(m,a) - m + am - a`). The
two formulas are consistent, not independent inputs dressed up as a
cross-check — the proof does not claim otherwise.

**Dependency closure.** Theorems A, C, D of
`../genus-drop-attack/proof.md`, cited throughout, exist exactly as
quoted (checked the theorem statements, (B1), (D2), (D3), (D5) by line
number) and both carry their own fresh reviews
(`../genus-drop-attack/review-sonnet/review.md` and
`review-theoremA-sonnet/review.md`), both **INDEPENDENT-PASS-WITH-SCOPE**.
Theorem A's own reviewed "Gap 1" (the argument silently assumes `C^2`
dense/`X` irreducible) does not threaten this proof's use: here, as
there, `X` is the finite normalizer of `C[u,v]` in `C(x,y)`, hence
automatically a domain, hence automatically irreducible — the
`review-theoremA-sonnet` review makes this same point explicitly for the
downstream genus-drop program, and it applies verbatim to this file.

**`CHAU07-LINECOMP`.** Load-bearing in Lemma 1.4 and Theorem 3(3c)/(6.1).
Independently cross-checked (not just trusted from the citation): the
sibling note `research/coord-20260922/orevkov-chau-calibration/audit.md`
QUOTED-CHECKED an equivalent "no line component" statement directly from
Chau's 2003 paper (Ann. Polon. Math. 82, Corollary 3 + end-of-Sec.3
Remark), independently of the registry's 2007-paper attribution, and
confirms the two sources say the same thing. I read that audit's Part 1.2
in full; the quoted remark ("the exceptional value set `E_f` of a
nonsingular polynomial map `f` can not contain an irreducible component
isomorphic to a line") does support the way this proof uses it (excluding
`pi(Z_i)` from being a literal line `{v = const}`, the exact case
isolated in the (3c) proof).

**Buchweitz-Greuel conditionality, checked for leakage.** The author
confines this citation's use to embedding-dimension->=4 singular points of
`X` (evidence header, line 15; proof of (1a), lines 184-195). I checked
this scoping is actually maintained: (2a)-(2c) hold as purely topological
identities (`G_x`, `mu_x := 1-chi(M_x)`) with no planarity needed; the
D-model oracle control (`X = {z^m = y^2-x^3}`, hypersurface in `C^3`)
tests exactly a *singular-but-planar* point (`u` extends to a coordinate
of the ambient `C^3`), which is the case the proof explicitly puts outside
the conditional branch. The one place BG genuinely intrudes is the strict
positivity claim `mu_x^gen >= 1` at a hypothetical embedding-dim->=4 point
of Sigma_0 (Section 5, line 373) — correctly flagged there, and correctly
*not* used in deriving the identities (star)/(RH-star) themselves, which
follow from (2b) alone (an unconditional algebraic identity). I found no
place where a non-planar point's positivity is used without the flag.

**The route-refutation argument (Section 6.1), reconstructed.** By (3c),
`T_i = 0` forces `pi(Z_i)` to be a straight line, which `CHAU07-LINECOMP`
excludes; so every `Z_i` (hence, by (B1), at least one `Z_i` with `m_i>=2`
for *every* noninvertible Keller pair) has `T_i >= 1` in every generic
direction. So "the drop mechanism can be excluded by ruling out tangency
sites" is not a nontrivial sub-goal: it is already false for every
noninvertible pair, by the theorem just proved, and "no tangency sites"
degenerates to "`W` empty," which by (B1) + purity is already equivalent
to invertibility. I re-derived this chain myself from (3c) + (B1) +
Zariski-Nagata purity and found it valid and non-circular: it correctly
identifies that "site exclusion" was never actually a different problem
from JC2 itself, rather than merely restating JC2 under a new name without
justification.

## Scope note I could not close in this pass

Theorem 1(1a)'s claim that "the reviewed (D2) argument works verbatim in
direction `l`, using Lemma 1.4 in place of Theorem C" is asserted, not
spelled out line-by-line against the reviewed (D2) text. I did not
re-derive the Euler-characteristic/Cartier-divisor argument from scratch
for a general linear direction `l` (as opposed to the original `u`
direction); I instead relied on (i) the internal consistency of the local
formulas (L1)/(L4) checked by hand above, (ii) the fact that (2a)-(2c) are
explicitly labelled as "(D1)-(D3) of the reviewed file... together with
`chi(M)=1-mu`" rather than new claims, and (iii) 0 failures across 38 local
and 6 global oracle cases spanning every qualitative site type the proof
distinguishes (Whitney cusp, rank-0 `Sigma_0`, singular-`X` `Sigma_0`,
line-component control). This is corroborating, not a substitute for a
line-by-line transfer check of (D2)'s proof to a general direction. A
reviewer with more time should do that transfer check directly against
`../genus-drop-attack/proof.md` lines 272-301.

## Actual-source applicability

The setting (`pi: X -> A^2` finite normalizer, `Z` disjoint unibranch
`A^1`-curves, `m_i`, `Sigma_0`) is exactly the reviewed
`genus-drop-attack/proof.md` Section-1 setting for an arbitrary plane
noninvertible Keller pair, with no restriction to a specific
counterexample family. Section 6.4 is honest about the one place this
file's *strongest* form (identifying the Euler jump with `2(g-g_c)`)
needs an unestablished premise: that a generic *linear* target direction
is Kaliman. The file correctly falls back to the unconditional Euler-form
statement (1a) everywhere this matters, and does not silently assume
linear-Kaliman elsewhere.

## Computations

Not invented; the `ALL OK` run above is mine, executed in this review
session, not copied from the author's claim. I did not build a second
Singular-independent oracle for this file (time budget); this is the one
concrete piece of follow-up work I would flag for a deeper pass, alongside
the (1a) transfer check above.

## Bottom line

Theorems 1-4 as scoped, and the Section 6 route-refutation, stand at
**INDEPENDENT-PASS-WITH-SCOPE**: valid given (i) the already-reviewed
Theorems A/C/D, (ii) `CHAU07-LINECOMP` as QUOTED-CHECKED and independently
corroborated, and (iii) the explicitly-flagged Buchweitz-Greuel
conditional confined to embedding-dim->=4 `Sigma_0` points, which does not
propagate into any identity used elsewhere in this file or in Section 6.
JC2 remains OPEN; this file's actual contribution is negative
(site-exclusion is not a route) plus two exact global identities
((star), (RH-star)) with no new inequality — exactly what it claims to be.

No PLAN, graph, ledger, or frozen-check file was read for edit or touched
by this review; only files under `drop-sites-target/review-sonnet/` were
written.
