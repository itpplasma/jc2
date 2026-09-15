# R8-7 handoff: native R2, eigenform and ramified corner obstruction

Hypotheses and evidence: all results below are AUTHOR PROOF, independent controller review pending, on worker/r8-assembly-r2-coverage-gpt-6-astra-pro-20260916 based on main 5d318ba7f4a2e9122596464bc1573449ae78a9a3. No main/max status is promoted. Recipients: Lean assembly, JC2 bridge, H6/H9/H10 and numerical corner-table lanes.

Committed proof sections, relative to research/general-pq-carry-20260911/:

- r8-assembly-r2-common-power-20260916.md: homogeneous commuting faces of coprime positive weight ratio are common powers in the NATIVE Laurent lattice; leading-bracket equality case retained. Latest correction a0607b0 fixes an intermediate exponent sign in the root-translation proof, without changing its displayed endpoint formula.
- r8-assembly-r2-eigenform-20260916.md (74fa104): eigenform existence [E,A]=A with native/polynomial membership proved by a local pole valuation argument, not an imported divisibility theorem; every binary eigenform root is simple, with (h*r-a)f'(xi)=rho; strict large nonzero multiplicity; chart-scope translation standardization.
- r8-assembly-r2-starting-corner-20260916.md (359e16): positive weight/ratio synchronization along (1,-t), 0<=t<=1, and unique diagonal-crossing starting edge; all nine needed GGV 6.1 outputs. Native L_1 is ESSENTIAL for the divisibility-by-x argument. This is not asserted for arbitrary fractional lattices.
- r8-assembly-r2-ramified-obstruction-20260916.md (6ea2db0): native ramified obstruction l-a/b>1 OR gcd(a,b)>1, proved by the noncommuting/multi-root/single-root trichotomy. Single-root continuation terminates because each such normal has rho dividing the fixed l and the slopes strictly increase. Supplies the next-corner existence and GGV 6.4(8) implication.
- r8-assembly-r2-arithmetic-contract-20260916.md (47dfcf2): assembles the nine GGV 6.4 assertions and exact all-strata polynomial equation (s-r)fp+(rho-q)wfp'-Wwf'p=p. Includes an explicit five-tuple negative control showing these assertions alone do NOT imply 7.11.

Do not duplicate the eigenform/root-translation proofs. The finite coefficient equation is suitable for exact symbolic checks in any corner; all partitions and zero internal coefficients are retained.

Still imported, not discharged: GGV 4.7/5.21 for the B-attaining prepared witness; 6.5/6.7/6.9 and 7.6/7.8/7.9/7.11 for the narrower numerical envelope and d=4 unique triple root; Section 8 family restrictions. The current R7 opposite-endpoint bridge on main remains AUTHOR PROOF / review pending, so this lane does not consume it as an independently passed theorem.

For the formal track: these proofs can replace several interfaces in Corner/GGVCorner.lean once checked and formalized, but no Lean files or kernel checks have been delivered by this lane. In particular do not erase the 7.11 interface merely because 6.1 and 6.4 now have author proofs.

The checker and complete assembly document are delivered on the same worker branch; the controller should read its tip and independently review before integration.
