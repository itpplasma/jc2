# Independent Luna Low review: m=9 all-prime ledger

**VERDICT: PASS WITH SCOPE (NARROWED).** The frozen packet supports the complete all-prime divisor ledger and the stated missing-prime exclusions under their cited source hypotheses. It does not exclude every actual m=9 profile. The forced marked simple-root incidences are retained-prime incidences, and neither the missing-prime boundary tree nor the missing-prime source-order bound applies to those retained primes.

## Freeze and input audit

I independently recomputed the hashes from the current checkout. The checkout HEAD equals the pinned base `742043426588a88c79c7b669a161ac49a3980de1`. The candidate `result.md`, `candidate.patch`, `source-pins.json`, and cited exploratory answer match their freeze digests. `source-pins.json` contains 48 entries; every pinned input exists and matches its SHA-256 digest (0 mismatches). The candidate patch is add-only and contains the frozen result. I reviewed those frozen contents; I made no changes to graph, queue, plan, or candidate files.

## Reconstructed identities

The frozen frame gives
\[
\varphi_0=\tfrac7{16}z^2(8z^2+1),\qquad
\varphi_1=\varphi_0+\tfrac1{16},
\]
with disjoint finite root sets of total multiplicity \(d_0=d_1=4\): \(Z_0\) has one double and two simple roots, and \(Z_1\) has four simple roots. Thus \((K_0,n_0)=(1,3)\), \((K_1,n_1)=(0,4)\) for the stated smooth-branch polar orders \(k=m-1\).

For each actual prime \(B\mid\Gamma_3\), the complete divisor restriction is
\[
S_{i,B,b}=\sum_D c_{i,D}I_b(C_B,D)=e_bm_i(\alpha),\quad b\mapsto\alpha,
\]
where all retained, missing, and exceptional components and their coefficients remain in the sum. Since each root fiber has total residue ramification \(\sum_{b\mapsto\alpha}e_b=\delta_B\), summing over all finite roots gives \(4\delta_B\). Weighting by the generic coefficient \(\epsilon_B\) and summing every actual prime yields the exact identity \(4\mu=\sum_B\epsilon_B(4\delta_B)\), equivalently the displayed complete weighted contact identity. The finite-root sum does not absorb points over infinity.

For missing \(B\), summing the reviewed pointwise source-Jacobian relation gives
\[
\delta_B(d_i-K_i)=\rho_{i,B}+\nu_{i,B}-\beta_{i,B}.
\]
The full RH partition is also correctly stated: root preimages, finite nonroot values (including singular-target fibers), and all points over infinity account for the total \(2g_B-2+2\delta_B\). Here \(g_B=0\) is supplied for missing primes only; retained genus remains unspecified. The compactified divisor correctly retains the degree-four pole over target infinity. For the disjoint union of root sets, each point is counted once.

The source packets support the local adapter at each marked simple root: a unique component through the chart point has \((\epsilon,I,e,\rho,\beta,T)=(1,1,3,2,0,0)\), is retained, and has \(\delta\ge3\). The chart fixes only this local data; it does not settle whether \(B_0=B_1\), the full fibers, or the global degrees. The known DVR contribution is therefore at least 3 if the marked points lie on one prime and at least 6 if they lie on distinct primes, with no upper bound for the remaining sum.

## Missing-prime scope and tree theorem

The pinned source results establish that distinct actual missing primes cannot meet over the affine target under the stated normalizer/completion hypotheses. The separate source-order argument excludes a missing prime over \(\Gamma_3\) carrying a marked \(M_i\) crossing: its boundary coefficient would be at least four, while restriction of the effective pullback to \(M_i\) has order one. The older tree argument excluding a single missing prime carrying both marks also has an explicit boundary/missing-prime hypothesis.

The retained chart has generic point in \(X\); it is not a vertex of the boundary tree. Accordingly, neither the tree exclusion nor the \(r_C\ge3\), \(\epsilon_B\ge4\) argument transfers to the forced retained \(B_i\). The packet keeps this distinction explicit. Its statement that the two-missing-prime \(\mu\ge24\) antecedent is unavailable is correct; the lower bound cannot be reassigned to retained primes with \(\epsilon=1\).

## Hostile curve controls

The degree-two map \(q(u)=(\eta u^2+\gamma)/(u^2+1)\), with branch values outside both root sets, has two unramified preimages above every listed root, two units of finite nonroot ramification, and no ramification at infinity. Its full contact totals are \(8=\delta d_i\) for both outputs, including the double root. With its explicitly numerical/aggregate residual assignment, it satisfies the displayed curve-level identities. It does not specify actual components or a source prime.

The degree-three controls also use the full RH total \(4=2\delta-2\): the paired map has index three over each selected finite mark and three unramified points over infinity; the split maps put the other index-three ramification at infinity. They retain complete root fibers and are correctly labeled equation-level controls, not realizations in the fixed normalizer.

## First defect and exact disposition

**First defect: none in the claimed bookkeeping or scope.** The first unsupported inference would be to use these necessary identities and curve controls to conclude that every remaining actual source profile is impossible, or to apply the missing-prime tree/source-order theorem to a retained \(B_i\). The result expressly declines both inferences.

**Disposition:** PASS WITH SCOPE for the exact all-prime accounting and the reviewed missing-prime marked-crossing no-go. Preserve the narrowed status. Retained-prime global maps, remaining component-resolved contacts, and the full weighted capacity remain open; no m=9 exclusion or JC2 conclusion follows.
