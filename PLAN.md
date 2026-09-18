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

R26 (`(75,125)` Family F2, S211/S22 passports) is demoted from primary to the bounded construction and reference-check lane R27-D: it is fixed-degree, conditional on an external reduction, duplicated by two public projects, and unreviewed. Its research note 23 (universal endpoint ODE `d c A'+c' A=K`, `(d,e)=(2,2)` residue obstruction) is retained as a control lemma pending a literal chart crosswalk. Full record: `docs/route-ledger.md`, section "R26 demotion".

The one mechanism that has closed sectors is the residue mechanism: exactness of `Q dP + kappa x dy = dR` turned into one local scalar per branch at infinity. R27 extends it to the trace of `F`, where the target geometry of the non-proper set `A_f` (Chau, Jelonek) is attached to the same local data.

## Exact next work

Priority list, not a queue. One chunk per item in flight; at most two dashboard retargets per day.

1. **R27-A q=3 submersion-coupled closure** (`R27_Q3_SUBMERSION_COUPLED`, primary; native-chain, trace-residue and R28 time data are supporting observables). Packets in `research/r24-common-prefix/`, `research/r27-trace-residue/` and `research/r28-integrable-systems/`; the dashboard carries conclusions only.

   - Identity `Tr(f)(c,d) = -sum_gamma Res_gamma(f dQ/(Q-d))` proved twice (packet 00, master, Groebner reference checker; packet 01, lane B, finite trace detector). Both AUTHOR-PROOF; cross-review later.
   - Packet 02: weight-only pole bound, first visible power `k>=ceil((v-u)/u)`; cannot close JC2 by itself.
   - Packet 04 (negative control): the local Keller identity plus `Res(x dy)=0` leaves the simple-pole trace coefficient free, and the rational Kummer control realizes the `(mr,ms)` orbit. The load-bearing input is simultaneous original-source polynomiality of `P` and `Q`.
   - Packet 05 (negative): the two-sided `P`-fibre versus `Q`-fibre comparison of packet 00 is automatic at a smooth component point; only the coupled native rows can violate it.
   - Packet 07: the simple coefficient of one face-root cluster is `-kappa B Res_(X=alpha) H_(j_ell) dX` with `H_j` from the raw reciprocal recurrence; the all-cluster sum vanishes by the residue theorem, so any derivation that collapses all finite punctures to one scalar is retired.
   - Packet 06 checker repaired: the previous replay failure came from an unreduced SymPy resultant sign pathology in Kummer controls. Reducing `Q` modulo the monic cluster polynomial `W` before taking the resultant is mathematically equivalent and gives the stable norm reference checker. The packet is available again, subject to the normal repository-level replay rather than the earlier failing reference checker.
   - Packet 08 (AUTHOR-PROOF): in the R24 reduced chart with `Delta=2v-u`, the branchwise target-pole-resolved coefficient is
     `c_(ell,i)=-kappa [t^(2ell-Delta+1)](z^(-ell-1) P_W^(-1))|_(P=p)`.
     At the first visible branchwise layer, odd `Delta` gives the canonical weight `-kappa alpha^(-ell-1)/A'(w_i)`, exactly Kummer-compatible. In the strongest even-`u` sector it gives
     `c_(ell,i)=kappa alpha^(-ell-1) ((h_1/g)'(w_i))/A'(w_i)`, where `A'=g a` and `A_1=a h_1` are the R24 first transverse row. If `g|h_1`, degree support makes `h_1/g` affine, so the orbit is again only a scalar canonical push-forward. The only noncanonical first-layer datum is exactly the existing R24 ramification residual class `g not| h_1`.
   - Packet 09 (negative control): target-side pole counting cannot detect the residual class; the cusp control `A=W^2,B=W^3` absorbs the `g`-pole of `(h_1/g)'` into the target equation `D^2=p^3`.
   - R24 packet 03 (master, AUTHOR-PROOF, exact checker; **scope corrected after audit**): in the finite reduced system the row operator `L(X,Y)=XB'-YA'` has `ker L/gauge = coker L = C[W]/(g)`, so the residual is a class in `C[W]/(g)`. The first nonlinear self-interaction of a first residual-bearing row `m` is `m h_m^2 Wr(a,b)` at row `2m-1`. Necessarily `2m-1<=Delta-2`. If `2m-1<Delta-2`, the row is homogeneous and `g | h_m^2 Wr(a,b)`; at a simple common critical point this forces `(A'',B'')` parallel to `(A''',B''')`, a higher-degeneracy common critical point. If `2m-1=Delta-2` (only odd `Delta`), the correct condition is instead the endpoint congruence `[m h_m^2 Wr(a,b)]=[kappa/alpha]` in `C[W]/(g)`. The current strongest even-`u` R24 sector has even `Delta`, so the homogeneous divisibility case is the relevant one there. The `Delta=4` controls are unchanged: `(W^2,W^3)` and `(W^2,W^5+W^3)` have no solution of the reduced system, while `(W^2,W^4+W^5)` has nonzero endpoint class `15c^3=kappa/alpha`. The second foreign-field sweep is a bounded diagnostic recorded in `docs/unorthodox-ideas.md`; its only promoted conceptual language is resonance/obstruction (L3), not a new proof route.
   - R24 packets 04-06: literal native residual class survives the endpoint. Packet 05's difference identity is valid, but packet 06 refutes its unconditional trap: the actual next obstruction is the TOTAL class `Theta_n=E_n+h_1*((E_(n-1)/g)')/n`. A literal native control has old next residual `-2` and forced change `+2`, so both rows are solved. The particular packet-04 row-11 application survives because its old next residual is zero; the separate fixed-rectangle row-11 theorem is unchanged.
   - Latest native-chain packet (AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED): for the fixed control `P=H^2+2cx` in the `(u,v;r,s)=(2,3;2,5)` cell, the literal toric recurrence splits into a nine-step congruence chain `q_-29,q_-20,q_-11,q_-2,q_7,q_16,...`. Matching all earlier Keller rows forces a nonzero `z^8` coefficient in `q_7`, while the native rectangle has `q_16=0`. Hence every allowed `Q` matching through `k=10` fails at `k=11`, with forced residual `R_9=-(315/11)c^4 z^9`. An explicit `Q_*` achieves all rows through `k=10`, so the wall is sharp for that fixed `P`.
   - R24/R27 packet 06 (AUTHOR-PROOF + sharp exact controls): at a **simple** root of the reduced derivative gcd supporting the first residual-bearing row `m`, the local Keller fibre and `C(A,B)=C(W)` force
     `m | (Delta-1)`, `q=(Delta-1)/m`, and a normalization collision of order `2q-1`. The divided-difference curves `S_A=(A(X)-A(Y))/(X-Y)` and `S_B=(B(X)-B(Y))/(X-Y)` are coprime and meet there with multiplicity `2(q-1)`, hence
     `2(q-1) <= (r-1)(s-1)`. In the strongest even-`Delta` sector, `q` is odd and `3<=q<=floor((r-1)(s-1)/2)+1`. Therefore `(2,3)` has **no simple-root residual class at any row**; `(2,5)`, `(2,7)` and `(3,4)` allow only `q=3`; `(2,9)` and `(3,5)` allow only `q=3,5`. The comparison family `P=W^2+t^m`, `Q=(1/m) int_0^W(P-X^2)^(q-1)dX` has `J=t^(mq-1)` and saturates the Bezout bound, so native support is still essential. The literal packet-04 control is exactly the extremal `q=3` case.
   - R24/R27 packet 07 (AUTHOR-PROOF): put `e=ord_omega g>=2`, `ell=ord_omega h<e`, `q=(Delta-1)/m`. For `ell=0`, weighted primitive solvability and collision Bezout give `e(e+1)(q-1) <= (r-1)(s-1)`. For `ell=1`, one also needs `e+1` not dividing `q-1`, and `e(e(q-1)-1) <= (r-1)(s-1)`. Hence the `(2,3)` reduced sector has **no nonzero residual class at all** (all roots are simple and packet 06 already excludes them). For `(3,4)`, the unique double-root passport is `(e,ell,q)=(2,1,3)`, and a sharp comparison family realizes it, so native support must handle it.
   - R24/R27 packet 08 (AUTHOR-PROOF + scoped exact checker): the packet-07 list is now exhaustive at every multiplicity. For `P0=W^(e+1)+W^ell t^m`, the binomial is indecomposable for every `0<=ell<e`, hence `ker D0=C[P0]` even though `gcd(P0_W,P0_t)=W^(ell-1)` for `ell>=1`. After the same legal weighted target shears as packet 07, the endpoint equation is `D0 Q*=K t^(Delta-2)`. If `ell>=2`, every image of `D0` is divisible by `W^(ell-1)`, contradiction. Therefore **only `ell=0` or `ell=1` can occur**. The zeroth-jet Bezout budget is sharp for every `e` via `P=W^(e+1)+t^m`, `Q=(1/m) int_0^W(P-X^(e+1))^(q-1)dX`.
   - R24/R27 packet 09 (AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED): specializing the packet-07 saturation family to `k=2` gives a fixed source `P=(y^2(x^2y-1))^r+lambda x` on the live `Delta=4`, `q=3`, `ell=0` passport and literal mates with `s_N=(4r+1)N+2r+1`. For infinitely many `N`, `gcd(r,s_N)=1`, and the reduced Keller equations are matched through every row `<4N+6`. Thus no bounded-depth contradiction depending only on the fixed source/local residual class algebra can be uniform in mate degree. The control is not Keller: its exact critical algebra is nonzero, with critical locus `3z-2=0`. This isolates the missing global input as the mandatory Keller-component submersion condition.
   - R27 packets 11-12 (AUTHOR-PROOF + scoped exact checkers): every separable/rank-one first transverse band in the simple q=3 ell=0 source has an affine critical point. At the smallest source exponent `r=2`, the exclusion extends to the **complete first band** `Phi(H,z)=A+B H+C z` with nonzero residual class. Thus an r=2 critical-free escape must use genuinely later native source bands.
   - R27 packet 13 (AUTHOR-PROOF + scoped exact checker): keeping **all** native source bands in the complete normalized smallest cell `(u,v;r)=(2,3;2)`, the q=3 infinity point contributes a fixed gradient-polar intersection `27`. At the opposite infinity point the contribution is `30` whenever the degree-six opposite-face polynomial `A0` is squarefree. Projective Bezout then leaves affine critical length `81-27-30=24` (or a common polar component, which also fails submersion). Hence every critical-point-free source in this full normalized cell must lie on the codimension-one discriminant `Disc(A0)=0`.
   - R28 packet 05 (AUTHOR-PROOF): for the canonical generic-time form `eta_P`, a compact local Newton edge in projective chart coordinates `(i,j)`, from `(i0,j0)` to `(i1,j1)`, has
     `ord eta_P=R_E/h-1`, `R_E=(D-2-i0)Delta_j-(j0-1)Delta_i`, `h=gcd(Delta_i,Delta_j)`, at a simple nonzero edge root. If `R_E=0`—equivalently the edge line passes through `(D-2,1)`—the residue is forced nonzero, so no rational Hamiltonian time and no polynomial mate can exist. This is now the first cheap P-only filter for any critical-free q=3 witness before full de-Rham reduction.

   Exact next calculation: keep `q=3` primary and stay global/P-only. In the complete normalized smallest `r=2, ell=0` source cell, stratify the repeated-root locus `Disc(A0)=0` of the opposite degree-six face and compute the **extra** polar intersection beyond the base `30`. A critical-free source would have to supply all remaining `24` units at that same infinity point. Prove the maximum compatible with nonzero q=3 residual class is <24, which closes the entire smallest source cell, or construct an exact repeated-root source reaching the required budget and test it immediately with R28 packet 05's Newton-edge time-residue filter and then the full generic-time/vertical-polar criterion. Only after the r=2 discriminant strata are decided move to r>2 or `ell=1`. Do not return to a bounded finite-depth staircase. The immersed `g=1` endpoint and odd-`Delta` endpoint resonance remain separate.

   Owner: coordinator (this session). Lane B works this item as a research agent: packets and checkers only, its own Status line only, no rewriting of this item and no retargeting.
   Status (coordinator, 18 Sep): submersion coupling has now eliminated all separable first bands, the complete r=2 first band, and the **entire squarefree opposite-face branch** of the full normalized r=2 source. The smallest critical-free q=3 survivor, if any, must lie on `Disc(A0)=0`. R28 now supplies an independent Newton-edge no-rational-time filter for any such witness.
   Status (R28, 18 Sep): packets 01-05 are pushed and registered in the canonical graph. Finite variational orders are polynomially gauged; complete componentwise polar torsion gives the exact descent obstruction once a rational time exists; the canonical generic-time differential separates rational-time exactness from vertical descent; its residue is silent on the split R24 face-root branches; and packet 05 gives a general Newton-edge criterion forcing a nonzero time residue when an infinity-edge line passes through `(D-2,1)`. The remaining R28 work is other-edge/higher-pole/second-kind de-Rham analysis on actual critical-free RNS survivors.

2. **R27-B Residue method beyond slope one** (`R20_RESIDUE_AB_RELATION`, secondary). Feed the coupled `A<B` relation `Delta=p_1 C''-p_1' C'=0`, survivor `p_1=lambda C'`, into the all-row recurrence with the inhomogeneous endpoint. First repair and independently replay the R21 coupled checker; then either incompatibility with `kappa!=0` or the classified surviving family.

   Owner: coordinator, research-agent computation allowed with exact checker.

3. **R27-C Approximate-root low digits** (`R19_APPROXIMATE_ROOT_FRAME`, `R21`, tertiary). From the independently passed scalar-Faber classification, compute the first low digit among `C_0..C_(r-1)` on which the literal RNS rectangle imposes a nontrivial restriction; quotient resonant strata by the legal target shear. Success is a support contradiction or a strictly decreasing polynomial invariant; new high-channel identities do not count.

   Owner: coordinator.

4. **R27-D F2 construction and reference check** (`R26_F2_CONSTRUCTION_ORACLE`, bounded). Work the R26 F2 system as a construction attempt: fix a passport, solve the row system exactly (msolve, modular replay), lift any row survivor to literal `P,Q`. An actual Keller pair satisfying the noninvertibility condition meets the completion criterion. An empty system is `EXACT-COMPUTATION-SCOPED`. Use the same system as the reference checker for any identity proposed in items 1-3.

   Owner: research agent under a frozen packet; coordinator reviews.

5. **R27-E `A_f` minimal model** (`R27_AF_MINIMAL_MODEL`, scoping, idea K2). Decide whether Chau's constraints on `A_f` components are equivariant under target automorphisms or yield one condition per automorphism. One packet; then rank or retire.

   Owner: coordinator.

6. **Tidy chunk** (Opus, 18 Sep). Consolidate the graph to `docs/proof-graph.yaml` with R18-R27 nodes, move sibling graphs to `docs/history/`, add the `review:` drift check, archive the stale continuation prompt, rebuild the proof map, freeze the gate.

   Done 18 Sep 09:45: merged into `main` (225-node canonical graph, review field enforced, gate exit 0).

## Standing controls

Every argument must survive: the reduced-system cusp controls `(W^2,W^3)` (no solution of the reduced system) and `(W^2,W^4+W^5)` (residual-class survivor in the reduced system; R24 packet 03), the **literal native degenerate-cusp residual class control** of R24 packet 04 (after `+(2/7)x^7`, it shadows the Keller reduced rows through `k<10` but has the exact nonconstant Jacobian defect recorded there), the packet-09 **fixed-source q=3 arbitrary-depth shadow** (literal coprime mate rectangles, but affine critical points), the completion control `f+alpha w`, the finite-row family, the `(32,48)` near-Keller control, the extreme-row control, the Jacobian-zero compositions, `P=x+y^n, Q=y+P^k`, the Abhyankar weight-`(1,0)` control, the rational Kummer control `P=C^r, Q=C^s+Z/(rC^(r-1))`, the common-power control `P=H^3,Q=H^5`, the node-meeting and affine-disjoint nodal target pairs, the local cyclic finite-flat model and the `S_(2e)` abstract monodromy family. `docs/route-ledger.md` section 3 is the complete list.

## Stop list

Retired routes in `docs/route-ledger.md` section 2; the blocked inferences of `docs/proof-graph.yaml`; new edge or row identities as closers; further fixed-support CAS enumeration; another minimal-counterexample reduction; any fixed-degree computation promoted to an all-degree conclusion. The R26 Hermite chain is not resumed as an exclusion route. Also retired: any R27 derivation that first sums the simple finite-escape coefficients over all face-root clusters while discarding their distinct target pole locations; that scalar vanishes coefficientwise by the global residue theorem for `dX/Phi`. Packet 09 also retires any **bounded-depth q=3 finite-depth contradiction independent of the actual mate degree**: a single fixed residual-bearing source has literal native shadows of arbitrary depth as `s` grows.

## Fallback

If R27-A and R27-B both reach a proved closed route, the pool in `docs/unorthodox-ideas.md` (K2-K6) is re-ranked before anything else is started. The `(2,3)` fallback cell after F2 is `g=42`, packet `(u,v,e)=(10,32,53)`, `106<=mu<=116`; it is a construction cell, not an exclusion target.

Stop only for a full polynomial inverse or a genuine polynomial Keller counterexample with rigorous noninvertibility.