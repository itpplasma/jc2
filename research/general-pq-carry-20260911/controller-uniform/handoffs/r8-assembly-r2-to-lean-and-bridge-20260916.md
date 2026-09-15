# R8-7 handoff: native R2, eigenform and ramified corner obstruction

Hypotheses and evidence: all NEW R8 results below are AUTHOR PROOF, independent controller review pending, on worker/r8-assembly-r2-coverage-gpt-6-astra-pro-20260916 based on main 5d318ba7f4a2e9122596464bc1573449ae78a9a3. Latest main READ for the assembly: 4a98d94ac3fbdbed7f4b4995c687e3870386e9bc. No main/max status is promoted. Recipients: Lean assembly, JC2 bridge, H6/H9/H10 and numerical corner-table lanes. Existing reviewed inputs keep their own evidence classes.

Committed proof sections, relative to research/general-pq-carry-20260911/:

- r8-assembly-r2-common-power-20260916.md: homogeneous commuting faces of coprime positive weight ratio are common powers in the NATIVE Laurent lattice; leading-bracket equality case retained. Correction a0607b0 fixes an intermediate exponent sign in the root-translation proof, without changing its displayed endpoint formula.
- r8-assembly-r2-eigenform-20260916.md (74fa104): eigenform existence [E,A]=A with native/polynomial membership proved by a local pole valuation argument, not an imported divisibility theorem; every binary eigenform root is simple, with (h*r-a)f'(xi)=rho; strict large nonzero multiplicity; chart-scope translation standardization.
- r8-assembly-r2-starting-corner-20260916.md (359e16): positive weight/ratio synchronization along (1,-t), 0<=t<=1, and unique diagonal-crossing starting edge; all nine needed GGV 6.1 outputs. Native L_1 is ESSENTIAL for the divisibility-by-x argument. This is not asserted for arbitrary fractional lattices. Its positive-weight eigenform at normal (rho,-q) is automatically polynomial because every term has nonnegative y-exponent and positive integral x-exponent; this clarification is also in docs/jc2-assembly.md.
- r8-assembly-r2-ramified-obstruction-20260916.md (6ea2db0): native ramified obstruction l-a/b>1 OR gcd(a,b)>1, proved by the noncommuting/multi-root/single-root trichotomy. Single-root continuation terminates because each such normal has rho dividing the fixed l and the slopes strictly increase. Supplies the next-corner existence and GGV 6.4(8) implication.
- r8-assembly-r2-arithmetic-contract-20260916.md (47dfcf2): assembles the nine GGV 6.4 assertions and exact all-strata polynomial equation (s-r)fp+(rho-q)wfp'-Wwf'p=p. Includes an explicit five-tuple negative control showing these assertions alone do NOT imply 7.11.
- r8-assembly-uniform-coverage-20260916.md (bd8e0ae): the exact H6/U1/translated-bridge composition on every prepared actual starting corner, without alpha=1 or A0=T. All inverse source marks and both endpoints are retained.

Do not duplicate the eigenform/root-translation proofs. The finite coefficient equation is suitable for exact symbolic checks in any corner; all partitions and zero internal coefficients are retained.

## Updated bridge status: the earlier pending-review sentence is superseded

During this lane main acquired 17df06392b04125b6ff92dbf9012905360b02c09. The R7 node r7-jc2-universal-bridge-author-proofs is now PROVED-HERE-scoped-independent-review, with Opus CONDITIONAL-PASS under reviewed H6 section 1 and U1 sections 2,3,5, an independent 87-check oracle, and review controller-uniform/reviews/r7-jc2-universal-bridge-opus.md. The old pending-review header of docs/jc2-universal-bridge.md is stale; the current graph, review and PLAN give the scope used here.

Consequently the final coverage and assembly notes DO consume the translated endpoint theorem at that reviewed scope. On x=1+u*t^rho, y=t^-h the bottom of F_r is the nonzero constant tau_r at degree -hrV, and the inverse binomial marks reconstruct the original polynomial source. This replaces the original-chart corner-only U1 form; it does not prove that old form in unchanged coordinates, H9's AS(c;E_-), H10 emptiness, or the H5 polygon at every corner.

## Exact remaining obligations

Still imported, not discharged: GGV 4.7/5.21 for the B-attaining prepared witness; 6.5/6.7/6.9 and 7.6/7.8/7.9/7.11 for the narrower numerical envelope and d=4 unique triple root; Section 8 family restrictions. Thus the request for a completely self-contained replacement of every R2 import is NOT completed. The new proofs close the native structural/multiplicity/arithmetic core; the stronger successor-power/numerical elimination remains to be supplied for a fully self-contained treatment.

For the formal track: these proofs can replace several interfaces in Corner/GGVCorner.lean once checked and formalized, but no Lean files or kernel checks have been delivered by this lane. In particular do not erase the 7.11 interface merely because 6.1 and 6.4 now have author proofs.

## Final delivered assembly and checker

- docs/jc2-assembly.md (105f395): complete A0--A9 dependency ledger, exact H9 and H10 universal contracts, source/cover/mode definitions, remaining imported foundations, and the B16/Lean interface map. Its statement that H9 and H10 are the two OPEN research arrows is explicitly relative to those reviewed/quoted foundations, not a claim that the self-contained or formal proof has no other assumptions.
- check_r8_assembly_r2_coverage.py (23589fa): PASS, 389 exact checks in the initial 12.822-second run; 55-second hard cap, no rational Groebner bases, no imported project checker. Definition-based checks cover d=4, (alpha,beta)=(3,5), inverse markings and all requested hostile controls.
- Checker SHA256: c125e73214dcbf46e570a28052898596bb27718ba43b3e6366add09d11a46da9.
- Checker Git blob SHA1: 3ec0d645681bc92bc82694a7f2caf89afc351c67; matched against the connector readback after deposition, so the tested local checker and deposited checker are byte-identical.

A repository-wide scripts/gate.py run, --freeze entry, or independent R8 referee pass is NOT claimed. No global graph status was changed. The controller should independently review the mathematical proofs, run and freeze the integration gate, and only then promote any accepted statements.
