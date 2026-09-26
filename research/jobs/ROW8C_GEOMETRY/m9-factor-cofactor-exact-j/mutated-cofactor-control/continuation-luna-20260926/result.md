# Mutated-cofactor control: precise logical block

26 September 2026. **No requested control exists for the current job-1 constraint.** The constraint that this task asks the control to violate is the origin coefficient of the Jacobian equation, while the control is also required to satisfy that coefficient equation. This is a contradiction before any factorization or chart condition is imposed. The block diagnoses a vacuous discriminator; it is not evidence for an exact-J factor/cofactor theorem.

## Algebraic identification

The corrected shortlist-08 projection and the source-cone calculation identify job-1's only nonzero projection as
\[
L(P,Q)=[x]P\,[y]Q-[y]P\,[x]Q.
\]
Direct differentiation gives
\[
J_{xy}(P,Q)(0,0)=[x]P\,[y]Q-[y]P\,[x]Q=L(P,Q).
\]
Thus the task simultaneously requires `L(P,Q)=1` (the origin coefficient equation) and `L(P,Q) != 1` (violate job-1). No source-polynomial pair can meet both. Requiring one actual factorization `G(P,Q)=hC`, the two identities `H_i(h)H_i(C)=G_i` for the same `h,C`, or exact `J(P,Q)=1` cannot remove this contradiction. A chart-only pair of product identities also cannot serve as a source control unless it comes from this same source factorization.

The shortlist-01 signed-factor example is a useful hostile *near miss*, not a falsifier: it uses one source pair and its factorization, but `J(P,Q)(0,0)=0`, so it fails the required origin equation. Conversely, any claimed successful control that gives separate `P_i,Q_i` or unrelated factors in the two charts is rejected by the same-source requirement.

## Missing implication, falsifier, and oracle

The exact missing implication for the intended package is still
\[
dP\wedge dQ=dx\wedge dy\quad\Longrightarrow\quad
\text{a new relation on the common Laurent tables of one actual }h,C,
\]
where `G(P,Q)=hC` in `C[x,y]`, and the relation must add information beyond the full coefficient tower `J(P,Q)=1`, both chart product identities, the signed valuation ledger, and order-zero boundary values. It must then assign the double root or restrict the seven-root grouping. The identity `C dh\wedge dP=-2Q\,dx\wedge dy` on `h=0` is available, but this capsule derives no such consequence from it.

A hostile same-source falsifier for any repaired factor relation must be a single polynomial pair `P,Q`, one actual irreducible factor `h` and full cofactor `C` with exact `G(P,Q)=hC`, exact `J(P,Q)=1` on the source ring, and both chart restrictions computed from that same factorization; it must violate the proposed common-table relation or root consequence. A chart-only construction, a pair satisfying only `J(0,0)=1`, or the shortlist-01 non-Keller example does not falsify an exact-J claim. None is produced here because the current requested violation is algebraically impossible.

The independent behavioral oracle is exact coefficient extraction on the original source polynomials: differentiate `P,Q` and compare the constant coefficient of `J_xy(P,Q)` with `L(P,Q)`; separately expand `hC-G(P,Q)` in `C[x,y]` and substitute that same `h,C` into both chart maps. It confirms the coincidence causing this block and would reject split-source or chart-only impostors. No candidate reaches the factor-relation test.

## Scope and disposition

This is a narrowed result for `ROW8C_GEOM_CONSUMPTION`, which is one required input to `ROW8C_DISTINCT_IMAGE_SECTOR`; `ROW8C_CONTACT` is the other required input. It neither closes the distinct-image sector nor the contact input. `COVERING_GLOBAL` remains a separate AND goal requiring both `COVERING_SOURCE_COVERAGE` and `COVERING_CASE_ASSEMBLY`; this capsule supplies neither.

**Next test:** replace job-1's origin scalar with a nonvacuous source constraint not already imposed by that scalar, then test it against a hostile candidate built from one complete source pair and the same factor/cofactor on both charts. No factorwise exact-J conclusion or JC2 conclusion follows here.
