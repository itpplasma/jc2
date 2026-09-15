# R8-8 handoff: alpha=1, K>=3

AUTHOR PROOF only; independent referee required. The all-K, all-Q completion-emptiness target is NOT proved. No reduction of every label to C_d, no gauge-fixed CI theorem and no maximal-rank theorem is claimed. This handoff is for the alpha-one lane/controller; the B16 finite-colength and global-divisor lanes were not duplicated.

Branch: worker/r8-alpha1-completion-gpt-6-astra-pro-20260916.

## Delivered results

All paths below are under research/general-pq-carry-20260911/.

1. r8-alpha1-label-repair-gpt-6-astra-pro-20260916.md: fixes the determinant-one gap in the cited R7 fixed-K proof. The exact determinant is +/-t, not always +/-1. The all-K bound b<=K^2-1 and both K=3 types have proofs retaining t>1. In particular the b=4 type has determinant -2 and Q even; the b=8 type has determinant -1 and 5 does not divide Q. Neither is excluded arithmetically.

2. r8-alpha1-gauge-slice-gpt-6-astra-pro-20260916.md (commit 685c1bbc51933e6cdf99fdc4eb2cb9c431ade1e5): an exact polynomial target-gauge slice for the UNMARKED completion envelope. For q=floor((n-1)/m), the raw coefficient scheme is the slice times A^(q+2), and the same holds for every collection of Jacobian rows. Explicit Hilbert factors and the full bilinear coefficient presentation are supplied. Both K=3 types have four gauge variables, uniformly Q. The raw N-row CI claim fails before gauge removal; this does not refute a properly gauge-fixed CI approach. The physical alpha=1 fiber is not homogeneous in the natural defect weights; the note introduces both source homogenization variables explicitly.

3. r8-alpha1-long-prefix-control-gpt-6-astra-pro-20260916.md (commit ad104f82d309662eb23e11f98a2ea8635bf3f64f): for a=1,e=1, all b>=4 and admissible Q, proves bottom-row rigidity and excludes a specific additive source repair. Starting from any ACTUAL profile, Fstar=F0+u*v*(v+1), Gstar=G0+w*((r+v+1)^(b-2)-r^(b-2)) retain every tie and every highest transverse row, match every v-row below ell*(bQ+1), and fail exactly at that row. The noncancellation coefficient is explicit and uniform, with all earlier middle-zero strata retained. The assertion about long prefixes is CONDITIONAL ON PROFILE EXISTENCE at the label; no existence theorem for arbitrarily large Q is supplied. The control covers the b=4,K=3 type, not the b=8,a=2 type.

4. checks/r8_alpha1_completion_check.py (commit 56a02d399aa211261b986dff05680fd329c3e401). Exact derivative-based validation, an independent central-equation label enumeration, gauge normalization/reconstruction, full indexed Jacobian/source rows, and the delayed-defect identity. The sparse profile jets used by the checker are explicitly NOT advertised as exact full profile solutions: their profile residual is retained in the checked identity.

## Reproduction and content integrity

Run from repository root:

    python3 research/general-pq-carry-20260911/checks/r8_alpha1_completion_check.py

Observed here:

    PASS: 241233 exact checks in 0.631 s; no Groebner bases

Most assertions check possible monomial-pair weights; the count is not 241233 independent mathematical theorems. Uniform claims rest on the paper proofs, not on case enumeration. No repository-wide gate, Lean build, cluster elimination or independent referee was run here.

SHA256 of the complete UTF-8 files:

    label note  30c594f680321827834005f703ab220e5125718f3ebdbf02f3a00145e9c4fcf1
    gauge note  3fba4af6f8d68769979f8ce37cb629ef986bc005d425ff618108b2957301df73
    prefix note 103d8975996c72ee0cb98e93123f4d40689418736fba3bc09ccef99c713ca9a1
    checker     c39f7ff8881f8ac5b6446cac352df979edc24abaa886f1cc3a3d9238210a4644

The GitHub blob hashes were fetched after writing and matched the local bytes for all four files. All writes used plain UTF-8 contents, not user-provided base64 or compressed payloads.

## Hostile controls: executable versus hypothesis audit

Executed by direct differentiation: Jacobian-zero compositions; P=x+y^3,Q=y+P^2; Abhyankar C=x^2*y*(y+1)^3,D=x*y*(y+1), including J(C,D)=C. The new tied-profile repair is itself an exact symbolic control against bounded-prefix exclusion; its all-profile statement is a paper proof with a separate derivative checker.

The repository-specific f+alpha*w, Max finite-row and (32,48) near-Keller fixtures were NOT replayed as executable tests. Their implications are respected as follows. No unmarked polynomial envelope is asserted to imply literal descent; extra marks must be pulled back through the gauge reconstruction. No finite-row family is asserted to satisfy the entire source: the full indexed system is kept, and the new control explicitly fails a later row. No near-Keller polynomial is accepted by matching its early rows: every coefficient E_uw is required. These are hypothesis audits, not substitutes for replaying the original fixtures. The controller can run those fixtures against the provided coefficient-row producer.

No claim about a perfect-power leading coefficient is made. No B16 root or mu_3 stratum is selected or removed. The b=8 intermediate-zero stratum remains in the gauge theorem and outside the narrower prefix theorem.

## Precise remaining proof obligation

After applying the explicit slice to the unmarked system, rule out every solution of ALL E_uw=0 at sigma=tau=1 for every label K>=3 and every allowed profile. Additional marks must either be proved gauge invariant or retained with the reconstructed gauge parameters. A new candidate could prove an appropriate gauge-fixed regular-sequence/maximal-rank theorem, or supply a faithful reduction to a specific C_d. Neither follows from the raw variable count.

For the a=1 family, an arbitrary completion may add genuine interior compensators to the failed repair. The nonzero coefficient in the prefix note excludes that repair only; a uniform theorem must prove that every compensator sequence fails. That implication is the current first gap, not a missing finite-case computation.

## Integration scope

Only this worker branch was changed. During delivery, the comparison with main reported a merge base 3beeb81fe5a716c186877a84fd9625b3b006ac06 and main at 4a98d94ac3fbdbed7f4b4995c687e3870386e9bc, five commits ahead of that base. The delivered changes are additive, with no edits to PLAN, the proof graph, main or max. Reconcile with the controller's current main and independently review before promotion; the supplied prompt's main 5d318ba was not assumed to be the actual read snapshot.
