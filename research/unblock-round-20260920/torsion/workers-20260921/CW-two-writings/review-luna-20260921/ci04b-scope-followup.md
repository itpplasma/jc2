# CI-04b scope follow-up

21 September 2026. Focused audit of the Chau-scope propagation in CI-04b and
the already passed CW-two-writings repair. Review-only; no author, PLAN,
graph, ledger, commit, or promotion file was edited.

## Frozen inputs

- `HEAD`: `84f723efcc328809461cc15d68ddd2a7e3c7a6a7`.
- Current SHA-256 values:
  - CI-04b `02-result.md`:
    `519d014c0ce226117cbaa1eaa66339d631102fbd2689bf3ebdbbefa58f2d53d0`.
  - CI-04b `README.md`:
    `aba8201cd25f38a11b171b1cc194686a6a37d8c35a51c6e01949c069aa81c23d`.
  - CW `02-result.md`:
    `9ea6837d47e15ba5e7fbbbb1de73bbed8b3e2800785759f64951913105870ed3`.
- CI-04b two-file `HEAD`-to-worktree patch digest:
  `5cd6af46ba59126bc0868dcfa215177cf4f3d172b9478127fd6e4cb22295bc39`.
- Combined CI-04b plus CW repair patch digest:
  `182b77f346994427cf3e65f8bb58ab33cbd8a52b00a28820510ce79dcb1d94ad`.
- The previously passed CW repair patch remains:
  `a123ec9b36499b1bbe55a82f2e0b121982eb7748c683d5a3252bb439c0869a9e`.
  `git diff --check` is clean on the reviewed paths.

## Separate verdicts

**STRUCTURAL SKELETON / IDENTITIES: PASS (scoped).** The correction removes
only the unsupported inference `b_p >= 2` and `b_q >= 2` for every original
coordinate ordering. The attachment, crossing, WLOG VF contraction, and
identity-system arguments do not use that inference: the crossing argument
finishes before the final pole-count paragraph, and the equations retain only
their actual fibre sums and section attachments. Chau's per-pair implication
is now stated at the correct strength: after lawful tame target reduction a
`mu > 1` endpoint has `max(b_p,b_q) >= 2`; it does not force both counts.
The current CW large-circle homotopy and reduced-fibre-normalization repairs
are still present byte-for-byte, so this scope correction does not reopen
their former bridges.

**ENUMERATION SCOPE: PASS-WITH-SCOPE (both-large subcase only).** The exact
reported runs use `BP_MIN=2`, and the search loops impose both
`b_p >= 2` and `b_q >= 2`. The new caveat calls this an additional subcase
restriction, the residual names the omitted class `min(b_p,b_q)=1`, and the
README says explicitly that the enumeration does not cover that class. Thus
the zero counts and determinant observations remain bounded evidence for the
both-large subcase, not a universal exclusion. The caps (`r`, weights, VF
size, and `mu`) remain genuine caps. The receipt's relaxed `BP_MIN=1` run has
different caps and slack and is only a bounded control; it does not enumerate
the omitted one-section class universally.

## First bad bridge and controls

No new load-bearing bad bridge was found in the changed scope. One
non-load-bearing wording remnant remains in the §4 search-space sentence:
`b_p, b_q >= 2 (S.3)` still labels the explicit both-large filter as if it
were supplied directly by S.3. The immediately following caveat correctly
calls it an additional subcase restriction, so this is not a scope overclaim
in the result; it should be relabelled if the enumeration paragraph is later
made self-contained.

The residual is therefore correctly split: the both-large class is outside
the printed finite caps, while the `min(b_p,b_q)=1` class is an additional
unresolved branch not covered by those exact runs. No source contradiction,
universal discriminant theorem, or promotion follows.

No new behavioral oracle is added: this follow-up audits quantifier and scope
propagation, while the existing independent CI-04b arithmetic oracle remains
the control for the identities and determinant formula.
