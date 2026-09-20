# C0 integration note and independent-review contract

20 September 2026. **All new mathematical results below remain AUTHOR-PROOF.**
This note proposes integration; it does not change a shared dashboard, graph, registry or literature file. No independent review of these new C0 packets is claimed.

Pre-write live main: `c16e44d862fbf2d54bee601b6f2a908aceb0b5dc`. Comparison from C0 checkpoint `9fea85c0d81b9332af7fa31e211e1168025fc8db` is ahead by two commits, adding B0/06 and D0/06 only; no C0 dependency was changed by that comparison.

## 1. Delivered mathematical chain

### Packet 01: exact nodal trace image

File: `01-nodal-trace-image-and-point-defect.md`.
Commit: `dd8c97e6526291f5e6261933c8b870b37de99201`.
Remotely fetched blob: `10e3ab3b5bc000f20afec48d5a79f258e7cbb9a4`.

At an actual ordinary node of the complete missing image,

    Tr(S)_completed = C[[u,v]][1/u]+C[[u,v]][1/v].

The mixed pole is in the local-cohomology cokernel, not the trace image. If every finite singularity is a node, the global order-k numerator ideal has local form (u^k,v^k) at each node and total colength (#nodes)*k^2. It gives actual global polynomial trace preimages for precisely the admissible numerators. The elementary proof uses the complete actual finite normalization and original open source, including unramified missing branches.

### Packet 02: all-singularity source-section theorem

File: `02-universal-trace-sections-and-kernel-classes.md`.
Commit: `a9a62c0438e5736c318b19b1ee633c160c79ae9a`.
Remotely fetched blob: `444113d39f2a532242f9415acef31b7a68aa64b0`.

For the actual complete missing image D=(d), write T=Tr(S) and D_R for the target differential-operator ring. Then

    T=R+D_R*(d_U/d)+D_R*(d_V/d),
    R[1/d]/T ~= direct_sum_p delta_p^(r_p-1).

Here r_p counts all analytic branches at every finite singular p. This replaces the ordinary-node restriction of the first packet by an exact all-singularity statement. Its short mechanism is: polynomial top de Rham exactness makes T have no nonzero point-supported quotient; generic actual missing-sheet trace saturation puts the minimal intersection module inside T/R; their only possible difference is point-supported.

For K0=ker(Tr:S->T), logarithmic target forms have actual polynomial coefficient lifts and define canonical nonzero classes

    K0/(D_U K0+D_V K0) ~= C^(# irreducible components of D).

The classes live in the trace kernel, NOT in the vanishing H^2 of the original plane. The proof retains the normalized-curve infinity contribution 2g+s-1, and separates it from finite identification-graph cycles and P-fiber genus.

### Packet 03: polynomial multiplication and actual off-diagonal transport

File: `03-trace-square-and-off-diagonal-source.md`.
Commit: `9fea85c0d81b9332af7fa31e211e1168025fc8db`.
Remotely fetched blob: `5311fcbdb9e064294f9e3b2892d6a88bbd4095fd`.

The R-span of products of TWO traces satisfies

    T*T=R[1/d].

For the literal fiber product Z=U x_Y U, a polynomial divided-difference determinant constructs its diagonal idempotent e. On the complete off-diagonal complement Z_off, if mu>1,

    Tr_off((1-e)*(a tensor b))=Tr(a)Tr(b)-Tr(ab),
    Tr_off Gamma(Z_off,O)=R[1/d],
    H^2_dR(Z_off) ->> H^2_dR(Y minus D).

Consequently

    dim H^2_dR(Z_off) >= sum_p(r_p-1).

The reviewed finite-cycle consumer makes this positive for a hypothetical noninvertible actual Keller source. Every ordered-sheet factor is included. No abstract group is substituted for the actual fiber product.

A full attempted contraction was analyzed and fails exactly: the deformation (F(z+h w)-F(z))/h=0 has off-diagonal part Z_off times G_m, with h a unit there. Its off-diagonal classes escape at h=0 rather than contract onto the original plane. This is a proved negative control against a false cohomology-vanishing step.

## 2. Exact graph effect: no terminal red parent is closed

Keep the programme red parent **C0 OPEN**. Keep `R25_GLOBAL_BRANCH_MONODROMY_CONSUMER` conditional and its same-map infinity-relation producer open. Keep `R30_SOURCE_COHOMOLOGY_SC4_SOURCE_LABELLED_TRANSFER` at its existing conditional scope. The new map from Z_off is NOT a map from U=A2 and must not be used to promote original-source SC-4.

Proposed new child nodes, names provisional until coordinator integration:

1. `C0_ACTUAL_TRACE_IMAGE_MINIMAL_MODULE`: AUTHOR-PROOF. Removes the missing implication from an arbitrary actual polynomial Keller source to its complete scalar trace-image/section module. Includes higher finite singularities, not merely node-local bounds.
2. `C0_TRACE_KERNEL_LOGARITHMIC_CLASSES`: AUTHOR-PROOF. Supplies the exact trace-zero polynomial lifting obstruction and r canonical classes; does not annihilate them.
3. `C0_TRACE_SQUARE_OFF_DIAGONAL_TRANSPORT`: AUTHOR-PROOF, depends on item 1. Supplies all target-complement H^2 classes as traces of regular classes on the complete actual off-diagonal fiber product.
4. `C0_OFF_DIAGONAL_POLYNOMIAL_REALIZATION`: OPEN. Needs a genuine source-polynomial constraint that contradicts that trace-visible cohomology, not merely smoothness, complete-intersection equations, a diagonal projector or the failed deformation.

No existing terminal red parent was removed. The narrowed algebraic target is now exact:

    polynomial Keller source and complete retained/infinity data
       -> vanishing of the trace-visible H^2 map from Z_off,

which would contradict the proven surjectivity and the actual finite multibranch point. An alternative exact closer is multiplicative closure of T: packet 03 proves that this would make T=R[1/d], contradicting the point cokernel in the noninvertible case. Neither closer is proved.

For the original-source trace-kernel route the first missing implication is equally explicit: a nonzero logarithmic boundary class would have to admit a CLOSED polynomial lift with fixed trace, contradicting packet 02's canonical kernel classes. Ordinary H^2(S)=0 does not preserve the trace-zero restriction and cannot supply this lift.

The R25 abelian/intransitive-kernel consumer is untouched: the diagonal/off-diagonal identities are invariant under arbitrary simultaneous permutations and do not falsify the abstract S_(2e) control. No selected meridian, conjugate meridian or infinity word has been dropped.

## 3. Source adapters and control crosswalk

The immutable geometric object is always the actual factorization

    Spec C[x,y] open in Spec(integral closure of C[P,Q] in C(x,y))
       -> Spec C[P,Q].

The exact image of the complete omitted set supplies d. E is never replaced by the ramification divisor. The generic trace proof includes e*f on every local field factor and e=1 missing factors. The tensor-square source is derived functorially from the SAME S/R. No specific hypothetical polynomial pair has been invented, so no source-pair digest or realized Y1 fixture is fabricated.

Read/consumed distinctions:

* Y1 schema 155 and review 156 are synthetic-interface controls, not source witnesses. Actual control 171 is non-Keller; it is not promoted.
* Endpoint review 154 supplies only q in E intersect C_ret. No smoothness or e>1 is added. Packet 02 avoids endpoint smoothness entirely.
* Retained ideal note 01 and review 131 distinguish symbolic/reflexive powers from ordinary powers. Actual-source controls 175--176 and reviewed section packet 180 were read; none gives global principality or a branch selector.
* Source-labelled filling note 05 and the Y3/Y4 literal control 167 with its review keep H as a based sheet stabilizer, not ker rho, and distinguish source and target infinity words. The new proof does not alter these groups.
* SC-4 note 157/review 158 and Y5 note 159/review 161 separate closed lifted tubes from nonbounding classes and full-source extension. The new off-diagonal transport is a different, explicit object; it is not passed off as the missing original-plane extension.
* SC-3 packet 173 and its review were read with all three traces and four ends. Packet 174 and its review CLOSE the omitted second chart for that Kulikov instance. Do not repeat packet 173's older statement that this instance chart is still missing. The universal polynomial-source transfer remains open there.
* Y6 note 156/review 158 reject deleting negative chart powers; Y7 note 157/review 158 reject elementary chart-identification shortcuts. No such projection or coordinate identification occurs in the new trace proofs.
* Packets 186--189 and all four Luna reviews were read. The Picard identity's legacy missing-component count is not mu. Own/cross companion and infinity terms are not collapsed. The all-branches condition of smooth-companion rigidity is not invoked or weakened.
* R25 notes 13--16 and the requested 20260920 consumer review were read. Local finite-flat, unit-jet and symmetric-group saturation controls remain valid. Our mechanism replaces the preferred monodromy attack with source-section/tensor-square algebra, without claiming an infinity relation.
* The localized cusp, the reviewed localized quartic two-section source, and Kulikov remain nonplane controls. The nonzero source H^1/H^2 that invalidates the respective polynomial-plane steps is explicitly identified.
* Concurrent packet 190 refutes naive dicritical terminality under blowups. No compactification valence assertion is used in the C0 packets.

## 4. Primary literature and novelty proposal

Propose a canonical literature entry for:

    Tristan Torrelli,
    Intersection Homology D-Module and Bernstein Polynomials
    Associated with a Complete Intersection,
    Publ. RIMS 45 (2009), 645--660,
    DOI 10.2977/PRIMS/1241553132; arXiv:0709.1578v2.

Read scope: primary Introduction, printed pp. 645--646, Theorem 1.1 and its following complete-intersection formula; checked the minimality and hypersurface derivative generators. Classical underlying constructions are due to Brylinski--Kashiwara and Barlet--Kashiwara, as attributed by that paper. The algebraic/analytic adapter and duality convention are explicit independent-review obligations in packet 02.

The official PDF parsed successfully; screenshot attempts returned cache-miss/internal errors. Do not record a successful visual inspection of those pages. The de Cataldo--Migliorini exposition `arXiv:0712.0349v2`, especially the intermediate-extension discussion, was also checked, including a successful screenshot of that discussion. The final short proof does not use a decomposition-theorem claim about the finite normalizer or assume intermediate extension is exact in general.

Chau's `arXiv:math/0408048v1` was checked in primary HTML for the finite-cycle input's exceptional/nonproper and simply-connected-curve scopes. This is the Ann. Polon. Math. 82 (2003), 39--44 paper, despite its 2004 arXiv posting. The disconnected-curve step stays attached to the separately reviewed full finite-cycle adapter, not to Chau alone.

Friedland's 2001 primary paper on finitely generated modules/cohomologies and JC was screened; its displayed module is a Hamiltonian/fiber module, not the scalar field-trace module identified here. This is not an exhaustive novelty audit. Classical module theory, the A1-normalization consequence, and the diagonal separability idempotent are not claimed as new. Novelty of the complete source-trace/kernel/off-diagonal package remains UNRESOLVED pending dedicated comparison.

The canonical `docs/literature.md`, `docs/literature-statements.yaml` and `docs/state-of-art-and-novelty.md` were inspected at the relevant available scopes. No canonical novelty or literature record was rewritten by this lane.

## 5. Independent Luna contract

The individual packets contain the complete obligations N-L1--N-L6, U-L1--U-L7 and P-L1--P-L6. The critical finite review sequence is:

1. Independently prove the actual-open DVR trace saturation, the polynomial de Rham top-degree identity, and the elementary point-module lemma. Check all e,f and unramified missing labels.
2. Verify the imported minimal-module formula, algebraic/analytic descent and Verdier-dual shifts; then rederive the full point cokernel. A cusp, a tangential two-branch germ and a triple-branch germ must preserve branch count rather than intersection multiplicity.
3. Reconstruct the canonical trace-kernel classes and their independence from polynomial lift choices. The localized cusp's closed lift d log E must expose the missing H^1(S)=0 hypothesis.
4. Prove the two-factor localization reduction with unbounded pole order. Verify the multiplication image descends globally; do not replace this proof by finitely many denominator tests.
5. Independently derive the divided-difference projector, the off-diagonal trace formula, the mu-1 factor and the cohomology surjection. Include mu=1 as the excluded off-diagonal case and retain all off-diagonal components.
6. Verify the deformation escape at h=0. Reject any promotion from nonzero H^2(Z_off) to nonzero H^2(U), or from a quotient class in K0 to a class in S.

Suggested exact mutations: delete one actual missing/retained label; relabel an e=1 missing sheet as retained; replace T*T by T; omit the term Tr(ab) from the pair identity; replace r_p-1 by an intersection multiplicity; kill the selected meridian instead of retaining the cyclic-cover kernel; or extend the off-diagonal h-family across zero as if proper. Each mutation breaks a stated proof step, not merely a numerical test.

Review priority belongs to mathematical validity and scopes. No new orchestration, local-model referee or invented receipt is requested. A PASS would certify only the stated theorems; it would not certify the open vanishing/closed-lift/multiplicative-closure closer.

## 6. Live synchronization and execution record

Actual observed main SHAs, in order, with repeated unchanged refreshes omitted:

    f18ef30dd71a1b213d1c99669025e546682a2992
    1cf68a48dfe6f7d2c3a504630993811192ee238e
    72c138c322007c263042350196efa5e2219c4039
    87802390459787e3087105f937149e2b8cb41c16
    cc46c7fbacfe8883fdf34857dca2f3637542cc21
    33a38cdbc37166321b371a668c277231a94923b1
    c16e44d862fbf2d54bee601b6f2a908aceb0b5dc

Core AGENTS/PLAN/workflow were refreshed after their initial concurrent change at 1cf68a48. Mathematical graph slices, route controls, the mandatory packets and the listed later reviews were read at pinned commits through 9fea85c0. Later comparisons were used to avoid restarting unchanged dependencies. Reads were targeted, not a claim to have audited every repository file or every checker.

The GitHub connector exposed actual create/update capabilities. Three mathematical packets were created directly on main in this authorized scope, and each was fetched remotely at its returned commit to verify its content prefix and blob identity. This integration note is a fourth scoped create. No existing shared file was overwritten, no force-push or ref reset was used, and no concurrent lane file was edited. The connector's contents API supplied the commits; no local git-push execution is claimed.

No CAS, numerical experiment, new checker implementation, gate, Lean proof or independent review was executed in this session. Repository review receipts cited above are existing upstream records, not new runs. External command-line download/checkout access was not relied upon; an earlier direct raw-GitHub attempt failed, while the GitHub connector remained available. Primary web reading and the successful/failed PDF rendering attempts are distinguished above.

Final response must perform one more actual-main refresh and compare any later changes. That later SHA cannot be truthfully recorded in this already-authored file before the refresh exists.
