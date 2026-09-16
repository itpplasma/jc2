# R12-16 independent Fable terminal review ledger

Date: 2026-09-16. Branch: `worker/r12-16-review-fable-terminal-20260916`.
Reviewed main: `4e547206fa4cb54efb3dbe521851959da1bd8575`.

**Verdict:** retain a small scoped theorem set, replace several proofs, quarantine the overextensions. The avoiding-line implication survives; existence of an avoiding line does not follow. The deep-escape theorem survives with an explicit generic-irreducibility proof and normalized ramification bookkeeping. Its consequence `nonautomorphism => mu>=3` needs no optional surviving-sheet assumption. H9, H10, B16, rational globalization, LINE existence, and the four-inverse mission remain unclosed.

Full replacement statements, proofs, assumptions, counterexamples, and quoted foundations are in [reviewed-theorems.md](../research/general-pq-carry-20260911/r12/16-review-fable-terminal/reviewed-theorems.md). The executable is [check_review.py](../research/general-pq-carry-20260911/r12/16-review-fable-terminal/check_review.py). A scoped dependency graph and read manifest are alongside them.

## Evidence convention

- **PASS:** the precisely scoped implication survives independent reconstruction.
- **REPAIRED:** use the replacement theorem/proof and its additional hypotheses, not the original proof as written.
- **FAIL:** an explicit counterexample defeats the stated formula or inference. Where a control is only local or violates global Keller hypotheses, the ledger says so; no global Keller counterexample is fabricated.
- **CONDITIONAL:** a potentially useful terminal application still lacks a named hypothesis or constructor.

These are independent mathematical review decisions, not a claim that the repository controller's freeze/integration gate has run. Newly written repairs have not acquired Lean certificates. Original Fable files are preserved unchanged for provenance.

## Priority ledger

| ID / source | Decision | Exact usable scope and dependencies |
|---|---|---|
| ZERO: 01; 12.A | **PASS** | T1: zero scheme of V is the finite reduced fibre; at every zero the formal field is weighted Euler and the tangent spectrum is (m,n). Positive weights and the etale formal-coordinate theorem. Choose a centre with a nonempty fibre before using a zero. No global semisimplicity conclusion. |
| DARBOUX: 02 Thm 1.1; 16.1(a) | **PASS**, scope correction | T2: polynomial f and CONSTANT lambda only; one zero required. Every eigenfunction is a finite weighted polynomial in P,Q. This is not Sol's rational-eigenfunction theorem: 1/P already gives a negative rational eigenfunction when P=x,Q=y. No rational-globalization bridge is certified. |
| LF/ACTION/INVERSES: 02 Thm 2.2 and action proof | **REPAIRED** | T2 proves A^{V-lf}=C[P,Q] and all four equivalences. Replace the incorrect claim about finite-dimensional Gm weight spaces by finite character support of each element. Positive integral weights and the given generator normalization are explicit. |
| ANGULAR: 03 Thm 3.3; 04 Thm 1.1 | **PASS** | T3: coprime POLYNOMIAL h,k of degrees mE,nE, 1<m<n coprime. Constant W iff the degree-defect equality, with squarefreeness/passport. Explicit DZ witnesses forbid angular exclusion. |
| FULL H9/H10 IDENTIFICATION: 04 Thm 2.1; 12.D | **CONDITIONAL** | The sign identity W_H10=-W_H9 is proved. A map of complete marked coefficient/source systems, including both endpoints and nonreduced structure, is not supplied. No H9/H10 promotion follows. |
| CONTACT/PLACE SEPARATION: 04 Thm 4.1; 13 | **REPAIRED** | T4 proves the intrinsic automatic order at normalized pole dicriticals. T7 proves the generic P-fibre different formula using a common resolution of P,Q,R. This is not a universal polynomial DZ statement and not equality between every escape divisor and different support. |
| PURITY: 08 Thm 2.1 and dependent handoffs | **REPAIRED** | T5 replaces the proof dependency by finite normalization, Zariski Main, affine-open complement purity, and normality. Nonproperness is a pure curve, with rational components. No one-place-at-infinity or avoiding-line conclusion. |
| SHEET LOSS: 08 Thm 4.1/5.1 and corollaries | **REPAIRED**, strengthened | T6: lambda_Gamma=sum e_E f_E, 1<=lambda_Gamma<=mu-1 for GENERAL points of each component. Openness plus the no-omitted-curve argument proves that a sheet survives. k_E=e_E-1 only for normalized divisors dominating curves. |
| DEEP ESCAPE: 15 Thm 3.1, Cor 3.2/3.3 | **REPAIRED** | T7 supplies generic P-fibre geometric integrality, Riemann-Hurwitz, and the actual finite-puncture formula. Some e_E>=2 exists for a nonautomorphism; together with T6 this gives mu>=3 unconditionally. The all-coefficient shortcut in 15 is rejected separately below. |
| AVOIDING LINE: 21 Thm 1.1 | **PASS** as an implication | T9: L disjoint from S => finite etale A1-cover => parallel coordinate lines by AMS => submersion contradiction unless mu=1 => four identities. Does not assume connected preimage. AMS is a quoted-checked external input. |
| LINE EXISTENCE: 21 Cor 2.1; 14.6d | **CONDITIONAL / OPEN** | The missing constructor remains exactly missing. The claimed projective one-place characterization is false. Rationality, smoothness of pencil members, or local boundary data do not supply L. |

## Rejected inferences and explicit controls

| Source / claim | Decision | Counterexample or repair |
|---|---|---|
| 07 Thm 2.4; copies in 12.B: automorphism iff every boundary k_E<0 | **FAIL** | Actual identity Keller map in the birational chart x=1/u,y=z u^2: k_E=0 but x has a pole. Further blowups also invalidate a sign-only characterization. Keep only the valid one-way escape implication in T6. |
| 13: automatic order makes unrestricted leading angular data a DZ pair | **FAIL** as that unrestricted inference | Actual identity Keller chart x=z/u^2,y=z/u^3, weights (2,3): h=k=z,W=z,R|E=1/z,k_E=-6. The order is correct; the unrestricted polynomial angular conclusion is not. Special H9 chart hypotheses remain separate. |
| 07/checker diagnostic: one constant nonzero source row suffices | **FAIL** unless its index is retained | P=x,Q=y^2/2 in x=z/u,y=u^2 has only W_3=2, whereas the required source is W_1=2. J=y is not constant. T4 retains every row and the exact source index. |
| Raw H-R equals normalized e_E; raw orders equal divisorial invariants | **REPAIRED** | With v_u|K=r v_E, H-R=r e_E and k_raw=r(k_E+1)-1. The cover x=u^-2,y=z u^4 has raw differential order 1 over a normalized k_E=0 valuation. Residue degrees are separate. A general escape need not come with a proved positive-H radial chart. |
| 15 higher coefficient formula W_nu/(nu p0') for all nu | **FAIL**; deep theorem repaired | Local EXACT-source P=z(1+u)^3,Q=u^2/[2(1+u)^2] has determinant u but fibre coefficient [u^3]Q=-1, not zero. The chain-rule quotient proves the first-nonzero-order formula only. This is a local counterexample, not a global Keller map. |
| 17; 12.E2: first normal bracket equals entire Keller equation | **FAIL** if read as full equivalence; **REPAIRED** at first-jet scope | P=z,Q=u^2/2+u^3 has the required leading bracket and an unwanted higher determinant term. Straightening is formal/generic, can introduce poles, and changes higher rows. One target infinity place does not imply polynomial jets. |
| 09 first Newton coefficient selection | **FAIL** as a chart/valuation inference | K=xy^2-y-1, f=xK^2+x^3y^2K^4, x=t^4+t^2+zt,y=t^-2: v(f)=2, actual [t^4]f=0, selected-leading-row formula gives 1. Higher initial-weight rows contribute lower terms. No actual global Keller source is asserted by this control; any extra Keller restriction remains to be proved. |
| 12.D bare-Mason characterization, without retaining the degree/passport data | **FAIL**, even with squarefree h,k | h=z^2-1,k=z^3+3z are coprime and squarefree; C=(3z^2+1)^2 and W=6(3z^2+1). Mason equality holds but W is not constant. C is not squarefree. This strengthens the weaker warning in T3. The actual T3 degree-defect equivalence and its resulting passport survive. |
| 18 Thm 2b.1: uncorrected sum over entire intersecting components | **FAIL** as the stated accounting step | Two crossing strata give corrected value 2 and advertised value 4. T10 gives the exact disjoint-stratum formula and signed intersection correction. This is a countermodel to the bookkeeping, not a Keller counterexample. |
| 14/18 submersion => nonnegative generic Euler characteristic | **FAIL** as an external/general-submersion shortcut | f=x+x^2y^2 is a submersion; its generic fibre is A1 minus two points, chi=-1. No Keller companion is asserted. Full pencil constraints remain unexploited. |
| 21 projective avoiding-line iff whole curve has one infinity place | **FAIL** | xy=1 has two infinity places but avoids x=0. Use the total intersection divisor criterion of T9, not the number of all infinity places. The parabola remains a control against arbitrary rational-curve avoidance. |
| 16: the rectangle degree bound must fail for non-Keller maps | **FAIL** | The same bound is supplied by bidegree Bezout. Retain it only with actual rectangle hypotheses; it produces no Keller-specific scalar contradiction. |
| 10 B16 coefficient counts interpreted as independent constraints | **CONDITIONAL** source reduction; codimension inference rejected | The constant and linear residual rows vanish under u(0)=1,u'(0)=-3, in addition to the top relation. Counts do not prove emptiness. No Res_j or B16 sector is promoted. |
| 02/12 local spectrum => global algebraic semisimplicity | **CONDITIONAL**, not established by local linearization | This stronger conclusion requires local finiteness, hence the inverse theorem by T2. The local spectrum is PASS; the global finiteness constructor is still absent. |

The auxiliary basin/completeness assertions are not dependencies of this freeze candidate: the purity/properness argument has been replaced by T5. Source statements not explicitly retained at the scope above are not blanket-promoted because their source file carries AUTHOR-PROOF.

## Small reusable set for R12

Use T1-T2 for the Euler algebra; T3 only for the literal angular identity; T4 for source indexing and normalization; T5-T7 for finite completion, normalized sheet loss and deep escape; T8 only for a formal first jet; T9 for avoiding-line sufficiency; T10 for corrected Euler accounting.

In particular:

    nonautomorphism => some normalized e_E>=2,
    e_E f_E<=mu-1 => mu>=3;
    L intersect S empty => mu=1 => all four inverse identities.

Neither antecedent needed to close JC2 is newly manufactured. There is no universal upper bound mu<=2, no LINE constructor, and no complete marked-source separator. The reviewed results do not erase literal-ring nilpotents or justify passing to closed points in the H9/H10 schemes.

The five explicitly forbidden routes remain closed: Delta_y=0, fixed formal correction, local escape exclusion, contact-only selection, and simple scalar divisorial budget. This review adds counterexample fences rather than reviving any of them.

## Verification and provenance

Complete read: all 36 files in the pinned Fable directory (23 Markdown, 13 Python), `docs/r11-integration-20260916.md`, and `docs/proof-graph.yaml`; also AGENTS.md and PLAN.md. Source pins are in source-manifest.json.

The independent checker uses exact rational/symbolic arithmetic, imports no Fable test, and raises on failure even under Python -O. Local execution produced **75/75 PASS assertion groups**. These include intentional counterexample checks, not 75 theorem proofs. Python 3.13.5, SymPy 1.14.0. See verification.json. The new checker, rather than the original scripts, was executed; the original scripts were read completely. Syntax compilation and an intentionally failing check under Python -O were also tested successfully. The pushed checker blob is byte-identical to the locally tested file.

Evidence defects found in the source tests include a literal `or True` in check_r11_escape_descent.py, tautological divisibility diagnostics, failure counts printed without a failing process status, and a purported P-fibre parametrization in check_r11_H_bound.py that sets x=a+tau^m even for P=x+y^3. Checkers advertised for notes 17-19 and 21 are absent from the pinned directory. Such claims of computation cannot serve as proof certificates.

**Full repository gate: NOT RUN.** This was a connected-file review without a complete local checkout. No claim is made about the global gate, Lean, or CI. Source changes outside this review are untouched.

## Controller / graph handoff

This worker adds an isolated scoped review graph rather than silently rewriting centralized mission statuses. Suggested controller integration:

1. Bind `FABLE_LINE_IMPLIES_MU1` to T9 and quoted-checked AMS, with `reviewPASS_freeze_pending`, not an unconditional inverse theorem.
2. Keep `NONPROPERNESS_LINE`, `H9_FULL_SOURCE`, `H10_ALL_STRATA`, `STABLE_LATTICE_BRIDGE`, `FORMAL_TO_RATIONAL_EIGENFUNCTION`, and `B16` OPEN; keep `INVERSE_THEOREM` BLOCKED. The polynomial Darboux result supplies no independent confirmation of the rational Sol statement.
3. Introduce separately scoped normalized sheet-loss/deep-escape nodes with dependencies T5-T7. Do not attach raw H-R or every-divisor canonical-sign statements to them.
4. Quarantine the exact failed inferences listed above in any derivative constraint sheet or strategy. Original source prose is retained for audit provenance.
5. Run the actual repository gate, inspect the repair proofs, and perform the repository's SHA256 freeze procedure before any centralized PROVED promotion.

The companion review-graph.yaml records these permitted and forbidden dependencies explicitly.
