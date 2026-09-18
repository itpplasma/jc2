# JC2 — R27 uniform lanes

18 September 2026. **OPEN.** Work on `main`. No polynomial inverse and no genuine characteristic-zero plane Keller counterexample has been obtained. The coordinator session owns mathematics, strategy, tactics and every item line of this file; research session B (the second session pushing to `main`) works research notes and exact checkers under frozen evidence bundles and edits only its own Status line. The coordinator record `docs/critical-review-20260918.md` is the ruling behind this dashboard.

## Evidence contract

Completion criterion: a polynomial inverse with all four identities of `docs/target.md`, or an explicit polynomial Keller nonautomorphism with an independently checkable noninvertibility certificate. Keep `PROVED HERE`, `INDEPENDENT-PASS`, `AUTHOR-PROOF`, `EXACT-COMPUTATION-SCOPED`, `QUOTED-CHECKED`, `CONDITIONAL` and `OPEN` distinct. Fixed-degree exclusions are not JC2. Author proofs are the working currency of the graph: build on them, mark them AUTHOR-PROOF, and review later; the `review:` field only records whether that later pass has happened.

The canonical graph is `docs/proof-graph.yaml`. Every other graph file is history.


## Hard core, unchanged

After the reviewed U5/C0 reduction a hypothetical survivor has

```text
H=x^u y^v, u,v>0, u!=v, 1<r<s, gcd(r,s)=1,
P=H^r+U, Q=beta H^s+V,
H^(r-1) J(H, rV-beta s H^(s-r) U) + J(U,V) = kappa,
```

with `U,V` in the literal closed rectangles minus the northeast corners, `g=u+v=gcd(deg P,deg Q)>=16` composite, and max degree at least 125 conditional on the GGHV reduction. Lang's positive-slope formulation is equivalent to JC2, so this is the full-scope normal form of the hard core.

Independently passed structure: shared signed face (`f=H_E^r`, `g=H_E^s` in the original ring), first-face simple nonzero root excluded by the escaping-branch and Chau line-component argument, normal-cofactor rigidity, slope-one sector closed by the Liouville residue (`Res(x dy)=0` on every fibre branch, forced nonzero by the face), branchwise finite `Q`-limits on every split cluster.

## Ruling of 18 September

R26 (`(75,125)` Family F2, S211/S22 passports) is demoted from primary to the bounded construction and reference-check lane R27-D: it is fixed-degree, conditional on an external reduction, duplicated by two public projects, and unreviewed. Its `r26-degree125-frontier/23-universal-endpoint-ode-and-d2-resonance.md` (universal endpoint ODE `d c A'+c' A=K`, `(d,e)=(2,2)` residue obstruction) is retained as a control lemma pending a literal chart crosswalk. Full record: `docs/route-ledger.md`, section "R26 demotion".

The one mechanism that has closed sectors is the residue mechanism: exactness of `Q dP + kappa x dy = dR` turned into one local scalar per branch at infinity. R27 extends it to the trace of `F`, where the target geometry of the non-proper set `A_f` (Chau, Jelonek) is attached to the same local data.

## Exact next work

Priority list, not a queue. One chunk per item in flight; at most two dashboard retargets per day.

1. **R27-A q=3 submersion-coupled closure** (`R27_Q3_SUBMERSION_COUPLED`, primary; trace-residue and R28 time data are supporting observables). Detailed derivations live under `research/r24-common-prefix/`, `research/r27-trace-residue/`, `research/r28-integrable-systems/`, `research/r29-local-repeated-root-polar/`, and `research/r30-general-polar-rules/`.

   - Trace/residue structure remains the principal global complement: the trace-residue identity has two AUTHOR-PROOF derivations; simple residual escape obeys the collision/Bezout quotient filter; multiple-root jets reduce to `ell=0,1`; and arbitrary-depth q=3 shadows rule out any bounded-depth row-only closure.
   - P-only submersion in the complete normalized smallest `q=3, ell=0, r=2` source gives the fixed polar budget `27` at the selected infinity point and `30` on a squarefree opposite face, leaving `24` affine critical units. The translated `[6]` and `[5,1]` partitions are closed.
   - Fourfold audit: notes 03/04 remain valid only on their stated treated branches. Exact legal `C0=0` examples have local intersections `7` and `9`, so the omitted chart and every quadratic-`B` zero distribution must be included. Complete `[4,2]` and `[4,1,1]` remain OPEN.
   - **R29 triple-root local bundle** (`05-triple-root-newton-reduction.md`, `06-triple-root-perfect-cube-bound.md`, `07-triple-root-simple-tangent-special-strata.md`, `08-triple-root-generic-contact-compression.md`, `09-triple-root-A2-curve-exclusion.md`, `14`--`17` and their checkers; EXACT-COMPUTATION-SCOPED, independently reviewed): the historical `z=infinity` omission is repaired with local contribution `8`, the corrected `A2=0` projection gcd includes and excludes the legal-factor `Y^2+1` stratum, and the generic simple-tangent `A2!=0` chart is filtered through `k7` with `msolve [-1]`, giving local `I<=13`; together with the perfect-cube bound, the reviewed local triple-root bundle has worst contribution `I<=14`. This is local evidence only; the remaining shared-band/double-root coupling is tracked by the partition nodes below.
   - **R29 `[3,1,1,1]` partition accounting** (`16-triple-root-3-1-1-1-accounting.md`, `18-triple-root-3-1-1-1-luna-review.md`, and checker; EXACT-COMPUTATION-SCOPED, independently reviewed): at each of the three simple roots `F(0,alpha)=A0'(alpha)` is a unit, so their contributions are zero. The imported reviewed triple-root bound gives total `<=14<24`, closing this fixed packet-13 `q=3, ell=0, r=2` partition only.
   - **R29 `[3,3]` partition accounting** (`20-triple-three-three-Bzero-coupling.md`, `21-triple-three-three-nonzero-B-accounting.md`, `21-triple-three-three-Bzero-luna-review.md`, `22-triple-three-three-nonzero-B-luna-review.md`, and checkers; EXACT-COMPUTATION-SCOPED, independently reviewed): every nonzero quadratic-band allocation has total at most `16<24`; on `B=0`, the coupled `k2` saturation shows at least one root has `I<=8`, while the other has `I<=14`, so the total is at most `22<24`. This closes the fixed normalized packet-13 `q=3, ell=0, r=2` `[3,3]` partition only.
   - **R29 `[3,2,1]` position-honest partial reduction** (`19-triple-two-one-double-root-partial.md`, `20-triple-two-one-double-partial-luna-review.md`, `21-triple-two-one-double-exceptional-staircase.md`, `22-triple-two-one-double-exceptional-luna-review.md`, `23-triple-two-one-simple-zero-first-contact.md`, `24-triple-two-one-simple-zero-first-contact-luna-review.md`, `25-triple-two-one-simple-zero-later-filter.md`, and checkers; note 25 review pending): the remaining simple root is a unit contribution; `B=0` and allocations `(0,0),(1,0),(2,0)` are below the `24`-unit budget, and the complete double-zero allocation `(0,2)` is now bounded by the `C1=0` and `C1=2h^3q` branches (the latter has `I_c<=10` and coupled total `<=12`). The simple-zero first-contact reduction separates the legal `H5!=0` pivot from the undivided `H5=0` stratum. Note 25 adds an exact later-contact filter: on `H5!=0`, the post-`g5` `g6,g7` residuals have gcd `1` (also after the shared allocation `m=b*h`), while `H5=0` reduces `g5=0` to `J5=0` and leaves a genuinely quadratic `C2` pivot at `g6`. Later contacts remain OPEN for allocations `(0,1),(1,1)`; no `[3,2,1]` closure is claimed.
   - **R30 general-polar programme** (AUTHOR-PROOF elementary identities + EXACT-COMPUTATION-SCOPED tests; uniform claims OPEN): on a normalized polar branch `s=tau^n`, `G|gamma=M phi-(tau/n)phi'`; first-band values satisfy `B(a)!=0 => I=h-1` and, for `h>=3`, `B(a)=0,B'(a)!=0 => I=h`, so high-contact roots compete for the finite zero budget of the same band. Exact tests on complete deformation samples support the candidate selected-infinity formula `10r^2-6r-1` for `r=2,3,4` (values `27,71,135`). Sparse toric seeds support `I=M(D-k-1)-b`, including the larger-weight `(a,b,k,r)=(2,9,10,2)` case with measured `I=115`. These formulas are research hypotheses until their source-to-normal-form bridges and exceptional strata are proved.
   - R30's proposed global mechanism is **Hermite compatibility of shared native bands**: local high-contact jet requirements at distinct roots are coupled by finite-degree coefficient polynomials. A dimension count is not a proof; the target is an explicit nonzero compatibility relation or a forced `lambda=0`. The all-branch reference is `Res_v(Psi_v,M Psi-s Psi_s)`.
   - **R30 prior-art audit:** polar/intersection geometry at infinity is classical (Lê--Weber; Cassou-Noguès--Dimca; Gwoździewicz--Płoski; Joe; Teissier and later polar-invariant work). No exact shared-band/Hermite-jet compatibility theorem was located; this is a negative search only, so novelty is explicitly unclaimed pending full statement-level comparison.
   - **R30 `[4,2]` allocation compression** (`03-four-two-open-allocation-compression.md`, `04-four-two-simple-at-double-reduction.md`; AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED): the allocation ledger is branch-complete. `(0,0)`, `(1,0)`, `(0,2)` and `B0=0` are below budget. The audited `(2,0), C0=0` chart has `I_a=7+nu`; `rho=0` gives `I_a=9`, while the legal `rho!=0` branch is now filtered by the independently reviewed characteristic-zero `P2,...,P7` system. The split-simple `(1,1)` system is excluded by the next contact and an exact characteristic-zero projection gcd. For `(0,1)`, the exceptional leading-coefficient divisor `H=0` is excluded by the exact certificate `gcd_q(Res_a(J67,J68),Res_a(J67,J69))=q^15`; the generic branch is reduced to `R6=R7=R8=R9=0`, and its necessary `R10` extension has no legal characteristic-zero solution in the independently reviewed fixed system. Thus the normalized smallest q=3, ell=0, r=2 `[4,2]` allocation ledger is closed at the stated exact-computation scope.
   - **R30 `(0,1)` next-contact filter** (`05-four-two-simple-at-double-r10.md`, `06-four-two-simple-at-double-r10-luna-review.md`; AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED, independently reviewed): extending the literal smooth branch by the next nonresonant coefficient gives primitive `R10` of degree `21` with `1366` terms. Saturation by `q*u*(u+1)*H*L` is the unit ideal over `F_32003` (exponent `3`), and the expanded characteristic-zero auxiliary system returns `[-1]` under `msolve`, excluding the displayed fixed legal `R6,...,R10` system. This is not a complete `[4,2]` exclusion.
   - **R30 `(2,0)` `C0=0` P7 filter** (`07-four-two-c0-next-hensel-p7.md`, `08-four-two-c0-next-hensel-p7-luna-review.md`; AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED, independently reviewed): extending the literal branch gives primitive `P7` of degree `21` with `200` terms and `F27` of degree `40` with `793` terms. The expanded characteristic-zero legal system `P2=...=P7=0`, `z*b*rho*(rho^2-a)-1=0` returns `[-1]`, so the legal branch has `nu<=7`; the inherited `rho=0` branch has `I_a=9`. This removes the remaining high-contact `C0=0` subchart, without claiming unrestricted JC2.
   - **R29 `[4,1,1]` `C0=0` filter** (`research/r29-local-repeated-root-polar/12-four-one-one-c0-hensel.md`, `13-four-one-one-c0-hensel-luna-review.md`; AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED, independently reviewed): the position-honest general quadratic-cofactor chart restores the omitted `v=s*w` branch. Generic `C0` strata and the reviewed `C0=b^2/(4e)` controls are below budget; on `C0=0`, `rho=0` gives `I=9`, while the legal `rho!=0` branch has no characteristic-zero solution to `P2,...,P7` after saturating by `b*rho*e*(d^2-4e)*(rho^2-a)`. Thus the fixed q=3 `[4,1,1]` cell is closed at this exact-computation scope.

   Exact next work: finish the remaining `[3,2,1]` simple-zero contacts on both `H5!=0` and `H5=0`, using the retained position-honest source and branch-complete polar accounting. The fixed `[3,3]` partition is closed at the scope above. Any exact survivor is reconstructed in the literal packet-13 source and sent through the R28 Newton-edge/generic-time and vertical-polar filters. In parallel, continue the independent audit of R30's selected-infinity formulas and seek a uniform Hermite-compatibility theorem. Do not promote these fixed q=3 closures to a general R30 theorem.

   Generalization targets recorded for the post-q=3 phase: reinterpret every high-contact computation as a saturated contact ideal `(E_1,...,E_N):Lambda^infty=(1)` on the legal nonzero-residual-scalar divisor; seek a native contact-capacity theorem for `A=v^m R(v)` with `R(0)!=0`; prove a finite-determinacy alternative in which sufficiently long nonresonant contact forces a common polar component; and formulate the pivot/rank-drop induction in terms of successive affine-linear native jets and determinantal exceptional strata. Combine the resulting local capacities with shared-band confluent Hermite compatibility and the toric/global polar budget. These are OPEN strategy targets, not q=3 closure claims, and must be tested against the completed multiplicity-three and multiplicity-four systems before promotion.

   Owner: coordinator. Lane B may produce scoped notes/checkers but does not retarget this item.
   Status (coordinator, 19 Sep): `[6]`, `[5,1]`, `[4,2]`, `[4,1,1]`, `[3,3]`, and `[3,1,1,1]` are closed in the normalized smallest q=3, ell=0, r=2 cell at their exact-computation scope, with independent Luna review; the `[3,3]` and `[3,1,1,1]` closures are conditional on the reviewed triple-root local bundle and fixed 24-unit budget. The position-honest triple-root local bundle is independently reviewed with worst local contribution `I<=14`. `[3,2,1]` remains the live q=3 frontier: note 25 is an author exact later-contact filter whose independent review is pending, and the H5 branches remain open. R30 general rules remain scoped evidence/open hypotheses.
   Status (R28, 18 Sep): the P-only generic-time dichotomy and Newton-edge residue filter remain available for every exact critical-free survivor.

2. **R27-B Residue method beyond slope one** (`R20_RESIDUE_AB_RELATION`, secondary). Feed the coupled `A<B` relation `Delta=p_1 C''-p_1' C'=0`, survivor `p_1=lambda C'`, into the all-row recurrence with the inhomogeneous endpoint. First repair and independently replay the R21 coupled checker; then either incompatibility with `kappa!=0` or the classified surviving family.

   Owner: coordinator, research-agent computation allowed with exact checker.

3. **R27-C Approximate-root low digits** (`R19_APPROXIMATE_ROOT_FRAME`, `R21`, tertiary). From the independently passed scalar-Faber classification, compute the first low digit among `C_0..C_(r-1)` on which the literal RNS rectangle imposes a nontrivial restriction; quotient resonant strata by the legal target shear. Success is a support contradiction or a strictly decreasing polynomial invariant; new high-channel identities do not count.

   Owner: coordinator.

4. **R27-D F2 construction and reference check** (`R26_F2_CONSTRUCTION_ORACLE`, bounded). Work the R26 F2 system as a construction attempt: fix a passport, solve the row system exactly (msolve, modular replay), lift any row survivor to literal `P,Q`. An actual Keller pair satisfying the noninvertibility condition meets the completion criterion. An empty system is `EXACT-COMPUTATION-SCOPED`. Use the same system as the reference checker for any identity proposed in items 1-3.

   Owner: research agent under a frozen note; coordinator reviews.

5. **R27-E `A_f` minimal model** (`R27_AF_MINIMAL_MODEL`, scoping, idea K2). Decide whether Chau's constraints on `A_f` components are equivariant under target automorphisms or yield one condition per automorphism. One note; then rank or retire.

   Owner: coordinator.

6. **Tidy chunk** (Opus, 18 Sep). Consolidate the graph to `docs/proof-graph.yaml` with R18-R27 nodes, move sibling graphs to `docs/history/`, add the `review:` drift check, archive the stale continuation prompt, rebuild the proof map, freeze the gate.

   Done 18 Sep 09:45: merged into `main` (225-node canonical graph, review field enforced, gate exit 0).

## Standing controls

Every argument must survive: the reduced-system cusp controls `(W^2,W^3)` (no solution of the reduced system) and `(W^2,W^4+W^5)` (residual-class survivor in the reduced system; `r24-common-prefix/03-terminal-self-interaction-and-resonance.md`), the **literal native degenerate-cusp residual class control** of `r24-common-prefix/04-native-degenerate-cusp-control.md` (after `+(2/7)x^7`, it shadows the Keller reduced rows through `k<10` but has the exact nonconstant Jacobian defect recorded there), the note-09 **fixed-source q=3 arbitrary-depth shadow** (literal coprime mate rectangles, but affine critical points), the completion control `f+alpha w`, the finite-row family, the `(32,48)` near-Keller control, the extreme-row control, the Jacobian-zero compositions, `P=x+y^n, Q=y+P^k`, the Abhyankar weight-`(1,0)` control, the rational Kummer control `P=C^r, Q=C^s+Z/(rC^(r-1))`, the common-power control `P=H^3,Q=H^5`, the node-meeting and affine-disjoint nodal target pairs, the local cyclic finite-flat model and the `S_(2e)` abstract monodromy family. `docs/route-ledger.md` section 3 is the complete list.

## Stop list

Retired routes in `docs/route-ledger.md` section 2; the blocked inferences of `docs/proof-graph.yaml`; new edge or row identities as closers; further fixed-support CAS enumeration; another minimal-counterexample reduction; any fixed-degree computation promoted to an all-degree conclusion. The R26 Hermite chain is not resumed as an exclusion route. Also retired: any R27 derivation that first sums the simple finite-escape coefficients over all face-root clusters while discarding their distinct target pole locations; that scalar vanishes coefficientwise by the global residue theorem for `dX/Phi`. `r27-trace-residue/09-leakage-pole-cancellation-control.md` also retires any **bounded-depth q=3 finite-depth contradiction independent of the actual mate degree**: a single fixed residual-bearing source has literal native shadows of arbitrary depth as `s` grows.

## Fallback

If R27-A and R27-B both reach a proved closed route, the pool in `docs/unorthodox-ideas.md` (K2-K6) is re-ranked before anything else is started. The `(2,3)` fallback cell after F2 is `g=42`, note `(u,v,e)=(10,32,53)`, `106<=mu<=116`; it is a construction cell, not an exclusion target.

Stop only for a full polynomial inverse or a genuine polynomial Keller counterexample with rigorous noninvertibility.
