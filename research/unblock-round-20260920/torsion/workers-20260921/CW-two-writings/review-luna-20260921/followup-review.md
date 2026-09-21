# Focused follow-up review: two-writings repairs

21 September 2026. Independent Luna follow-up, limited to the two repairs
requested after the first review. No author, queue, graph, ledger, or
promotion file was edited.

## Frozen input

- `HEAD`: `84f723efcc328809461cc15d68ddd2a7e3c7a6a7`.
- `02-result.md` current SHA-256:
  `9ea6837d47e15ba5e7fbbbb1de73bbed8b3e2800785759f64951913105870ed3`.
- The uncommitted `HEAD`-to-`02-result.md` binary patch SHA-256:
  `a123ec9b36499b1bbe55a82f2e0b121982eb7748c683d5a3252bb439c0869a9e`.
- `git diff --check` is clean; the diff has one author file and exactly two
  hunks, the two repairs under review.

## Verdict

**PASS (scoped).** The two previously identified bridges are repaired at the
exact bytes present in the current author file. No new first bad bridge was
found in this focused pass.

## Exact-byte and mathematical checks

1. In the large-circle proof, after proving the pole decomposition for
   sufficiently large radius, the new text explicitly enlarges any radius
   satisfying `R > max_j |v_j|` through a concentric, branch-free annulus.
   Lemma 0(c) puts every finite branch/escape value in `S_a`, so that annulus
   is disjoint from `S_a`. The resulting free homotopy in `C \ S_a`, followed
   by transport to `v_0`, changes the monodromy only by conjugacy; cycle type
   is therefore constant over the full stated radius range. This closes the
   former “sufficiently large” versus “every stated `R`” gap.

2. In (iii)(b) and its proof, the new text consistently identifies the
   missing branches with normalized branches of the **reduced** fibre
   `pi^{-1}(L_a)_red`, and replaces the degree sum by local map degrees of
   those normalized branches. Thus scheme-theoretic fibre multiplicity is
   not being mistaken for the analytic branch/escape multiplicity. The
   existing finite-flat local-degree argument then supplies
   `sum_{xi at y} e_xi = |O_y|` under the already named C/126 and C/31
   source interfaces.

The pre-existing empty-`S_a` paragraph remains the control for the vacuous
line case; the radius sentence is only substantive when the finite set has
points. This is a notation edge, not a proof failure in the repaired
nonempty case.

## Scope and controls

This PASS covers only the two repaired bridges. It does not promote the
two-writings lemma, supply a line-word realization for the frozen `mu=7`
passport, or turn the necessary condition into an exclusion. The conclusion
still depends on the named C/31, C/126, C/201/C/202 and CI-04 interfaces,
with the original common-frame and prime-orbit controls. The corrected
`b_p` statement remains the tame-normalized `max(b_p,b_q) >= 2` boundary,
not an original-coordinate `b_p >= 2` claim; the Theorem E novelty boundary
is unchanged.

No independent computational oracle is added: these repairs are geometric
proof bridges, and the existing numerical receipt does not independently
test either universal implication.
