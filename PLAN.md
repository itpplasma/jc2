# JC2 — R27 uniform lanes

18 September 2026. **OPEN.** Work on `main`. No polynomial inverse and no genuine characteristic-zero plane Keller counterexample has been obtained. Lanes: the master session owns mathematics, strategy, tactics and every item line of this file; lane B (the second session pushing to `main`) works packets and checkers under the frozen packets and edits only its own Status line. The master `docs/critical-review-20260918.md` is the ruling behind this dashboard.

## Evidence contract

Terminal success means a polynomial inverse with all four identities of `docs/target.md`, or an explicit polynomial Keller nonautomorphism with an independently checkable noninvertibility certificate. Keep `PROVED HERE`, `INDEPENDENT-PASS`, `AUTHOR-PROOF`, `EXACT-COMPUTATION-SCOPED`, `QUOTED-CHECKED`, `CONDITIONAL` and `OPEN` distinct. Fixed-degree exclusions are not JC2. Author proofs are the working currency of the graph: build on them, mark them AUTHOR-PROOF, and review later; the `review:` field only records whether that later pass has happened.

The canonical graph is `docs/proof-graph.yaml`. Every other graph file is history.


## Hard core, unchanged

After the reviewed U5/C0 reduction a hypothetical survivor has

```text
H=x^u y^v, u,v>0, u!=v, 1<r<s, gcd(r,s)=1,
P=H^r+U, Q=beta H^s+V,
H^(r-1) J(H, rV-beta s H^(s-r) U) + J(U,V) = kappa,
```

with `U,V` in the literal closed rectangles minus the northeast corners, `g=u+v=gcd(deg P,deg Q)>=16` composite, and max degree at least 125 conditional on the GGHV reduction. Lang's positive-slope formulation is equivalent to JC2, so this is the terminal normal form of the hard core.

Independently passed structure: shared signed face (`f=H_E^r`, `g=H_E^s` in the original ring), first-face simple nonzero root excluded by the escaping-branch and Chau line-component argument, normal-cofactor rigidity, slope-one sector closed by the Liouville residue (`Res(x dy)=0` on every fibre branch, forced nonzero by the face), branchwise finite `Q`-limits on every split cluster.

## Ruling of 18 September

R26 (`(75,125)` Family F2, S211/S22 passports) is demoted from primary to the bounded construction and oracle lane R27-D: it is fixed-degree, conditional on an external reduction, duplicated by two public projects, and unreviewed. Its packet 23 (universal endpoint ODE `d c A'+c' A=K`, `(d,e)=(2,2)` residue obstruction) is retained as a control lemma pending a literal chart crosswalk. Full record: `docs/route-ledger.md`, section "R26 demotion".

The one mechanism that has closed sectors is the residue mechanism: exactness of `Q dP + kappa x dy = dR` turned into one local scalar per branch at infinity. R27 extends it to the trace of `F`, where the target geometry of the non-proper set `A_f` (Chau, Jelonek) is attached to the same local data.

## Exact next work

Priority list, not a queue. One chunk per item in flight; at most two dashboard retargets per day.

1. **R27-A Native leakage-chain closure** (`R27_NATIVE_LEAKAGE_CHAIN_CLOSURE`, primary; trace-residue remains a supporting observable). Packets in `research/r24-common-prefix/` and `research/r27-trace-residue/`; the dashboard carries conclusions only.

   - Identity `Tr(f)(c,d) = -sum_gamma Res_gamma(f dQ/(Q-d))` proved twice (packet 00, master, Groebner-oracle checker; packet 01, lane B, finite trace detector). Both AUTHOR-PROOF; cross-review later.
   - Packet 02: weight-only pole bound, first visible power `k>=ceil((v-u)/u)`; cannot close JC2 by itself.
   - Packet 04 (negative control): the local Keller identity plus `Res(x dy)=0` leaves the simple-pole trace coefficient free, and the rational Kummer control realizes the `(mr,ms)` orbit. The load-bearing input is simultaneous original-source polynomiality of `P` and `Q`.
   - Packet 05 (negative): the two-sided `P`-fibre versus `Q`-fibre comparison of packet 00 is automatic at a smooth component point; only the coupled native rows can violate it.
   - Packet 07: the simple coefficient of one face-root cluster is `-kappa B Res_(X=alpha) H_(j_ell) dX` with `H_j` from the raw reciprocal recurrence; the all-cluster sum vanishes by the residue theorem, so any producer that collapses all finite punctures to one scalar is retired.
   - Packet 06 checker repaired: the previous replay failure came from an unreduced SymPy resultant sign pathology in Kummer controls. Reducing `Q` modulo the monic cluster polynomial `W` before taking the resultant is mathematically equivalent and gives the stable norm oracle. The packet is available again, subject to the normal repository-level replay rather than the earlier failing oracle.
   - Packet 08 (AUTHOR-PROOF): in the R24 terminal chart with `Delta=2v-u`, the branchwise target-pole-resolved coefficient is
     `c_(ell,i)=-kappa [t^(2ell-Delta+1)](z^(-ell-1) P_W^(-1))|_(P=p)`.
     At the first visible branchwise layer, odd `Delta` gives the canonical weight `-kappa alpha^(-ell-1)/A'(w_i)`, exactly Kummer-compatible. In the strongest even-`u` sector it gives
     `c_(ell,i)=kappa alpha^(-ell-1) ((h_1/g)'(w_i))/A'(w_i)`, where `A'=g a` and `A_1=a h_1` are the R24 first transverse row. If `g|h_1`, degree support makes `h_1/g` affine, so the orbit is again only a scalar canonical push-forward. The only noncanonical first-layer datum is exactly the existing R24 ramification leakage `g not| h_1`.
   - Packet 09 (negative control): target-side pole counting cannot detect leakage; the cusp control `A=W^2,B=W^3` absorbs the `g`-pole of `(h_1/g)'` into the target equation `D^2=p^3`.
   - R24 packet 03 (master, AUTHOR-PROOF, exact checker; **scope corrected after audit**): in the finite terminal system the row operator `L(X,Y)=XB'-YA'` has `ker L/gauge = coker L = C[W]/(g)`, so leakage is a class in `C[W]/(g)`. The first nonlinear self-interaction of a first leakage row `m` is `m h_m^2 Wr(a,b)` at row `2m-1`. Necessarily `2m-1<=Delta-2`. If `2m-1<Delta-2`, the row is homogeneous and `g | h_m^2 Wr(a,b)`; at a simple common critical point this forces `(A'',B'')` parallel to `(A''',B''')`, a higher-degeneracy common critical point. If `2m-1=Delta-2` (only odd `Delta`), the correct condition is instead the endpoint congruence `[m h_m^2 Wr(a,b)]=[kappa/alpha]` in `C[W]/(g)`. The current strongest even-`u` R24 sector has even `Delta`, so the homogeneous divisibility case is the relevant one there. The `Delta=4` controls are unchanged: `(W^2,W^3)` and `(W^2,W^5+W^3)` have no terminal solution, while `(W^2,W^4+W^5)` leaks with endpoint class `15c^3=kappa/alpha`. The second foreign-field sweep is a bounded diagnostic recorded in `docs/unorthodox-ideas.md`; its only promoted conceptual language is resonance/obstruction (L3), not a new proof route.
   - R24 packets 04-05 (new control + AUTHOR-PROOF propagation lemma): the degenerate-cusp leakage class has a **literal native lift** in the `(u,v;r,s)=(2,3;2,5)` rectangles. With `H=y^2(x^2y-1)`, `15c^3=1`, one explicit native pair has `A=W^2`, `B=W^5+W^4`, `g=W`, `h_1=c` and exact `J=z(3z-2)`. The allowed correction `Q -> Q+(2/7)x^7` raises `J-1` to `-(z-1)^2(12z^3+4z^2+4z+1)` and makes the terminal Keller defect first appear only at row `k=10` as `-21W^2`. Thus literal support and all rows through `2Delta-2` do not exclude leakage. Packet 05 then gives the uniform difference invariant: at a simple degenerate common critical point, if a first change at row `n` repairs a defect `R` with `rho=((R/g)')(omega)!=0`, the immediately following cokernel class changes by `h_1(omega) rho/n`, which no later top row can cancel. For the native control, cancelling `-21W^2` at row 10 forces the next class `-21c/11`.
   - Latest native-chain packet (AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED): for the fixed control `P=H^2+2cx` in the `(u,v;r,s)=(2,3;2,5)` cell, the literal toric recurrence splits into a nine-step congruence chain `q_-29,q_-20,q_-11,q_-2,q_7,q_16,...`. Matching all earlier Keller rows forces a nonzero `z^8` coefficient in `q_7`, while the native rectangle has `q_16=0`. Hence every allowed `Q` matching through `k=10` fails at `k=11`, with forced residual `R_9=-(315/11)c^4 z^9`. An explicit `Q_*` achieves all rows through `k=10`, so the wall is sharp for that fixed `P`.
   - R24/R27 packet 06 (AUTHOR-PROOF + sharp exact controls): at a **simple** root of the terminal derivative gcd supporting the first leakage row `m`, the local Keller fibre and `C(A,B)=C(W)` force
     `m | (Delta-1)`, `q=(Delta-1)/m`, and a normalization collision of order `2q-1`. The divided-difference curves `S_A=(A(X)-A(Y))/(X-Y)` and `S_B=(B(X)-B(Y))/(X-Y)` are coprime and meet there with multiplicity `2(q-1)`, hence
     `2(q-1) <= (r-1)(s-1)`. In the strongest even-`Delta` sector, `q` is odd and `3<=q<=floor((r-1)(s-1)/2)+1`. Therefore `(2,3)` has **no simple-root leakage at any row**; `(2,5)`, `(2,7)` and `(3,4)` allow only `q=3`; `(2,9)` and `(3,5)` allow only `q=3,5`. The terminal family `P=W^2+t^m`, `Q=(1/m) int_0^W(P-X^2)^(q-1)dX` has `J=t^(mq-1)` and saturates the Bezout bound, so native support is still essential. The literal packet-04 control is exactly the extremal `q=3` case.

   Exact next calculation: use the collision-resonance filter before any full lattice enumeration. First derive the literal native **q=3** chain for arbitrary `m=(Delta-1)/3` in the strongest even-`Delta` RNS sector, and prove that its forced outgoing coefficient appears after the corresponding incoming mode has left the `Q` rectangle, or construct an indefinitely compatible q=3 native family. Then treat `q=5` if it survives. Keep multiple roots of the terminal derivative gcd as a separate higher-ramification branch. The `(2,3)` sector needs no simple-root chain calculation anymore. Odd-`Delta` endpoint resonance remains separate. The deliverable is a formula in `(u,v;r,s,m)` or another uniform monotone/termination argument, not fixed-support enumeration.

   Owner: master (this session). Lane B works this item as a worker: packets and checkers only, its own Status line only, no rewriting of this item and no retargeting.
   Status (master, 18 Sep): fixed `(2,3;2,5)` chain solved sharply through its first impossible row; new collision/Bézout theorem reduces arbitrary simple-root leakage to a finite quotient list and completely removes simple-root leakage for `(r,s)=(2,3)`. Next is the uniform q=3 native chain, with multiple terminal ramification roots tracked separately.

2. **R27-B Residue method beyond slope one** (`R20_RESIDUE_AB_RELATION`, secondary). Feed the coupled `A<B` relation `Delta=p_1 C''-p_1' C'=0`, survivor `p_1=lambda C'`, into the all-row recurrence with the inhomogeneous endpoint. First repair and independently replay the R21 coupled checker; then either incompatibility with `kappa!=0` or the classified surviving family.

   Owner: controller, worker computation allowed with exact checker.

3. **R27-C Approximate-root low digits** (`R19_APPROXIMATE_ROOT_FRAME`, `R21`, tertiary). From the independently passed scalar-Faber classification, compute the first low digit among `C_0..C_(r-1)` on which the literal RNS rectangle imposes a nontrivial restriction; quotient resonant strata by the legal target shear. Success is a support contradiction or a strictly decreasing polynomial invariant; new high-channel identities do not count.

   Owner: controller.

4. **R27-D F2 construction and oracle** (`R26_F2_CONSTRUCTION_ORACLE`, bounded). Work the R26 F2 system as a construction attempt: fix a passport, solve the row system exactly (msolve, modular replay), lift any row survivor to literal `P,Q`. A Keller pair is terminal. An empty system is `EXACT-COMPUTATION-SCOPED`. Use the same system as the oracle for any identity proposed in items 1-3.

   Owner: worker under a frozen packet; controller reviews.

5. **R27-E `A_f` minimal model** (`R27_AF_MINIMAL_MODEL`, scoping, idea K2). Decide whether Chau's constraints on `A_f` components are equivariant under target automorphisms or yield one condition per automorphism. One packet; then rank or retire.

   Owner: controller.

6. **Tidy chunk** (Opus, 18 Sep). Consolidate the graph to `docs/proof-graph.yaml` with R18-R27 nodes, move sibling graphs to `docs/history/`, add the `review:` drift check, archive the stale continuation prompt, rebuild the proof map, freeze the gate.

   Done 18 Sep 09:45: merged into `main` (225-node canonical graph, review field enforced, gate exit 0).

## Standing controls

Every argument must survive: the terminal cusp controls `(W^2,W^3)` (no terminal solution) and `(W^2,W^4+W^5)` (terminal leakage survivor; R24 packet 03), the **literal native degenerate-cusp leakage control** of R24 packet 04 (after `+(2/7)x^7`, it shadows the Keller terminal rows through `k<10` but has the exact nonconstant Jacobian defect recorded there), the completion control `f+alpha w`, the finite-row family, the `(32,48)` near-Keller control, the extreme-row control, the Jacobian-zero compositions, `P=x+y^n, Q=y+P^k`, the Abhyankar weight-`(1,0)` control, the rational Kummer control `P=C^r, Q=C^s+Z/(rC^(r-1))`, the common-power control `P=H^3,Q=H^5`, the node-meeting and affine-disjoint nodal target pairs, the local cyclic finite-flat model and the `S_(2e)` abstract monodromy family. `docs/route-ledger.md` section 3 is the complete list.

## Stop list

Retired routes in `docs/route-ledger.md` section 2; the blocked inferences of `docs/proof-graph.yaml`; new edge or row identities as closers; further fixed-support CAS enumeration; another minimal-counterexample reduction; any fixed-degree computation promoted to an all-degree conclusion. The R26 Hermite chain is not resumed as an exclusion route. Also retired: any R27 producer that first sums the simple finite-escape coefficients over all face-root clusters while discarding their distinct target pole locations. That scalar vanishes coefficientwise by the global residue theorem for `dX/Phi`.

## Fallback

If R27-A and R27-B both reach a proved dead end, the pool in `docs/unorthodox-ideas.md` (K2-K6) is re-ranked before anything else is started. The `(2,3)` fallback cell after F2 is `g=42`, packet `(u,v,e)=(10,32,53)`, `106<=mu<=116`; it is a construction cell, not an exclusion target.

Stop only for a full polynomial inverse or a genuine polynomial Keller counterexample with rigorous noninvertibility.