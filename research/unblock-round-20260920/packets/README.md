# Executed idea round: packets, scripts and verdicts

Twenty-three Opus executor packets from the 20 September unblock round (twelve coordinator seeds S01-S12 and eleven inventor ideas that survived a hostile screen; the idea and screening files are in `../ideas/`). Each packet carries its own status per statement (PROVED-HERE / EXACT-COMPUTATION / PARTIAL / CONJECTURE / REFUTED) and its scripts (`P-<key>-*.py`) with pasted commands and outputs. The verification stage was stopped by the coordinator at the user's request after all executors had finished; four packets received two Opus adversarial verdicts (in `../verifier-reports/`), the other nineteen are unverified author packets. None of the Opus reports is a Luna review. Everything here is AUTHOR-PROOF for the repository until Luna reviews it.

| packet | headline (author's own status) | Opus verdicts |
|---|---|---|
| S01-E1-identity | (E1) proved hypothesis-free for Keller maps; general ramified version proved and tested on non-Keller controls | none |
| S02-escape-identity | (FIB), (ESC) and their localisation proved; singular-point corrections PARTIAL | none |
| S03-monodromy-cusp | filling test for the cusp run to the end: empty for every mu <= 9 (consistent with Chau 1999, which already excludes the cusp); reduction lemmas proved; all-mu statement CONJECTURE | none |
| S04-passport-enumeration | exploratory: at the Heitmann minimum K = 16 no cell (mu <= 12, k <= 2) is empty under RET + E2 + ESC + Jelonek + no-line + nontrivial monodromy; (E2) is the binding constraint; the enumeration is finite only after K is fixed | none |
| S05-kaliman-escape-bound | PARTIAL: (ESC) upgraded to an unconditional identity whose local term at any point q of S_F is the fibre-count defect mu - |F^(-1)(q)|, valid at singular and special points; the framework's generic local model is only the generic picture | none |
| S06-trace-residue-bridge | K1 identity proved self-contained with explicit genericity hypotheses (no Keller assumption needed); dictionary escaping puncture = point of the fibre on a missing divisor with multiplicity e_j; relation to R17 recorded in its section 9 | none |
| S07-degree-arithmetic | PARTIAL: one exact inequality linking mu to the degree data not in the degree ledger | CONFIRMED-WITH-SCOPE (mathematics, replication) |
| S08-sigma-components | mixed: local-isomorphism structure of Sigma, Riemann-Hurwitz on its components against the retained-companion packets; B3 gap named | none |
| S09-infinity-asymmetry | mixed: exact intersection account of the two pencils at the common point at infinity; correction to the framework: the excess m'_i (s - r) is the multiplicity of the branch, not a tangency; Puiseux-versus-fibre-branch item OPEN | none |
| S10-x-resultant | PARTIAL: {R_0 = 0} = S_F re-proved in a refined x-degree form; T1-T4 proved; discriminant structure recorded | none |
| S11-B0-bezout | identities I_X = (P,Q), det Hess(S) - (r+s) S_xy = rs and N = deg F deg G - I_inf verified and the passport dictionary proved: N is mu minus the escape count over the origin; route adds no constraint beyond (ESC) | CONFIRMED-WITH-SCOPE (mathematics, replication) |
| S12-unit-fibre | PARTIAL: puncture/unit dictionary with the one-puncture case proved; repairs the first unsupported bridge of D0/20 | none |
| INV-A-topology-1 | integral homology of the etale cover as a passport filter: one lemma proved, exact computations; not useless | none |
| INV-A-topology-2 | van Kampen generation bound: the sheet monodromy is generated (not only normally generated) by a bounded set of meridian conjugates | CONFIRMED-WITH-SCOPE (mathematics, replication) |
| INV-A-topology-5 | fibre-product descent: elementary polynomial certificate for X x_T X = Delta + Z via the divided-difference determinant; nonproper locus of the residual etale surface | none |
| INV-B-fibres-1 | A^1-component rigidity: all escape of every fibre sits on components with chi(C) <= 0; in Kaliman form a fibre isomorphic to A^1 forces mu = 1 | CONFIRMED (mathematics, replication; "stronger than claimed") |
| INV-B-fibres-5 | period obstruction: the 2g_C period coordinates of [x dy] on fibre components (the repository used only its residue coordinates); claimed exclusions of superelliptic families and of genus 1, 2 one-place fibres | none (UNVERIFIED; treat with care) |
| INV-C-algebra-1 | the affine-boundary discrepancy row k_Z - 3a_Z, which the blocked inference `inequality_z_e_z_1_applies_divisors` left open, proved; the R25 parity route cannot run on that row | none |
| INV-C-algebra-6 | norm ledger: mu = sum_C deg(Q|_C) and mu = chi(F_c) + E(c) for every c from the Dedekind e f identity; a second derivation of (ESC) | none |
| INV-D-construction-1 | PARTIAL: v_j(P) = v_j(Q) = 0 on every missing divisor with the Chau input isolated; deg(Q|E_j) : deg(P|E_j) = s : r uniformly | none |
| INV-D-construction-3 | integral torsion test of the cover by Fox calculus, run; sees what Betti numbers cannot; one equality guess refuted by the run | none |
| INV-D-construction-6 | one-puncture fibre components carry no escape, five-line proof from two Keller facts; strengthening recorded | none |
| INV-D-construction-8 | REFUTED as a route: the Frobenius decomposition is Nousiainen 1981; two small theorems proved (exact determinant J^(p^n (p-1)/2)); literature-gated close | none |

Scripts: 87 Python files next to the packets; each packet lists its own commands and outputs. `python3 <script>` from this directory; sympy 1.14.0; GAP optional where stated.
