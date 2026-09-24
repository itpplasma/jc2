VERDICT: PASS
REVIEWED SCOPE:
The exact frozen packet `vertical-incidence/result.md` (SHA-256 `d6a542c305920bab7b08f1483675f58c57e74eed1a4547e47d5c2969ac2ff250`), its candidate patch (`63da0a72e4f889e88c16f5fdd9b56e0034df1213a71dcb5e7454486aef1f1aa8`), and the accompanying hostile-control note (`64c0ae4c5cb022fbb64d0ac30cc5af75a43d2812e93b0bda1b870fa1095b7358`). The freeze file, candidate files, all 12 listed input files, and both authority snapshots at base `06d08b08e42b43ca7d16b8492f40c9781ff07461` were hash-checked. The audited result is conditional on the already admitted m=7 source carrier and reviewed branch-correspondence and actual-prime identities; it makes no carrier-admission or JC2 claim.

FIRST BAD BRIDGE: none

EVIDENCE:
1. At a line point b, put s = ord_b(Delta_B) > 0, r = ord_b(R(Q_B)), and alpha_i = ord_b(h_i). The frozen actual-prime identity gives min(alpha_i, s) = min(r, s) for each output. If r < s, this forces alpha_i = r. If r >= s, it forces both alpha_i >= s. The full same-source equation h_1 - h_0 = c Delta_B, with ord_b(c) = 0, then gives ord_b(h_1 - h_0) = s, so the two orders cannot both exceed s. This proves exactly the stated trichotomy. It also proves the leading-coefficient assertions: in the first case the order-r terms agree since the difference has order s > r; in the saturated case the order-s initial terms differ by the nonzero initial term of c Delta_B. The stated signed identities in the two unequal saturated cases follow by setting the higher-order term's order-s coefficient to zero.

2. The complete cubic ledger gives alpha_i,b = 3 m_i,b + tau_i,b, with the named marked-prime coefficient three and all remaining divisor terms retained in tau. Thus the deductions 3 m_i,b <= r and tau_i,b = r - 3 m_i,b in the unsaturated case, and the corresponding saturated lower bounds, follow without identifying vertical contact with a cubic component or dropping residual terms.

3. The frozen branch-correspondence formula states that s is the sum of all completed-fibre branch intersections plus the full vertical-missing and exceptional correction. Under the packet's explicit empty-branch condition, this reduces to equation (1), with every such correction included. No equality between s, a vertical coefficient, a map degree, a residue degree, a ramification index, or a contact order is inferred.

4. For a nonexceptional prime divisor V in Y over L_*, finiteness of pi makes V -> L_* finite and dominant: its image is closed and has dimension one. Normalization of this finite type curve is finite, so q_V: V-tilde -> A^1_Q is finite of a well-defined positive degree d_V. Restriction to P = x_* gives (g_i composed with pi)|V-tilde = R(q_V), which is nonzero as a function because q_V is dominant and R is nonzero. Thus no cubic divisor contains V. Pulling back each root with its multiplicity mu_omega, and using that a finite map of normal curves has total fibre degree d_V over each point, gives the displayed zero divisor and total degree sum_omega mu_omega d_V = 2 d_V. The result correctly keeps this degree distinct from nu_V, branch contact, and the orders on B-tilde; it makes no comparison between those quantities. Exceptional curves are excluded from this finite-map assertion.

5. The hostile-control example is an abstract DVR/divisor model only. Its stated purpose is limited to showing that the displayed local identities alone give no uniform bound on marked contact or a single-point residual. The result does not use it as a Keller pair, finite normalizer, or source counterexample.

CONDITIONAL SUFFIX THAT SURVIVES:
All of (1)–(4), the valuation trichotomy and its coefficient consequences, and the stated scope limitations survive under the frozen m=7 carrier premises. In particular, these statements provide local restrictions and the degree-2d_V divisor on each actual nonexceptional vertical prime. The packet correctly leaves the actual B/V/E incidence table and any aggregate bound on T_iB unresolved.

UNNECESSARY DEPENDENCIES:
The hostile-control model is not needed to prove the trichotomy or the finite-map divisor formula. It is relevant only to the separately stated no-uniform-bound conclusion from the local identities alone. The CAP inequality and the equation-level degree-4k family are contextual and are not used in the proof of (1)–(4).

NON-CLAIMS:
No actual incidence table; no numerical or uniform bound for the full T_iB; no equality between vertical coefficient, map degree, residue degree, ramification, or contact; no conclusion for exceptional curves from the finite-map formula; no m=7 carrier exclusion, row-8c closure, m=9 result, or unrestricted JC2 conclusion. The hostile DVR model is not a Keller source.

REOPENING CONDITION:
Supply an actual same-resolution incidence table for every B-point over P = x_*, retaining every vertical and exceptional component, its coefficient, all local intersections, root values and residue-map data, and both complete cubic ledgers. To obtain a full residual bound, also control all off-line and other retained, missing, and exceptional terms while preserving every signed a_B.
