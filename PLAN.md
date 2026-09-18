# JC2 — R27 uniform lanes

18 September 2026. **OPEN.** Work on `main`. No polynomial inverse and no genuine characteristic-zero plane Keller counterexample has been obtained. The controller (this session) owns mathematics, strategy and tactics; `docs/critical-review-20260918.md` is the ruling behind this dashboard.

## Evidence contract

Terminal success means a polynomial inverse with all four identities of `docs/target.md`, or an explicit polynomial Keller nonautomorphism with an independently checkable noninvertibility certificate. Keep `PROVED HERE`, `INDEPENDENT-PASS`, `AUTHOR-PROOF`, `EXACT-COMPUTATION-SCOPED`, `QUOTED-CHECKED`, `CONDITIONAL` and `OPEN` distinct. Fixed-degree exclusions are not JC2. A node created after R22 carries no status above `OPEN` without a `review:` field naming a reviewer other than its author.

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

1. **R27-A Trace-residue bridge** (`R27_TRACE_RESIDUE_BRIDGE`, primary). For `f in C[x,y]` and generic `c`, on the compactified normalized fibre `P=c`,

   ```text
   Tr(f)(c,d) = -sum_{gamma: Q->inf} Res_gamma(f dQ/(Q-d))
                -sum_{gamma: Q->b_gamma(c)} Res_gamma(f dQ/(Q-d)).
   ```

   Step 1: prove the identity and write `check_trace_residue_bridge.py` with an independent oracle (direct fibre solve versus branch residues) on the three controls of idea K1: `P=x+y^n,Q=y`; the non-Keller `P=xy,Q=x`; the common-power `P=H^3,Q=H^5`. Step 2: for the RNS survivor compute the principal-part sum from the R17/R20 escaping-branch data at a multiple face root and compare the algebraic dependence of the escape values `b_gamma(c)` on `c` with Chau's `(m r, m s)` parametrization of `A_f` components. Success shape: an inequality between principal-part coefficients and free branch coefficients, or a mismatch of degrees in `c`. Kill condition: the principal parts are determined by the same face data as the R17 residues (`R17_RESIDUE_METHOD_BOUNDARY`).

   Owner: controller.
   Status (controller, 18 Sep 08:00): proving the global trace-residue identity and a finite trace detector for nonproperness; running the K1 controls; in flight.

2. **R27-B Residue method beyond slope one** (`R20_RESIDUE_AB_RELATION`, secondary). Feed the coupled `A<B` relation `Delta=p_1 C''-p_1' C'=0`, survivor `p_1=lambda C'`, into the all-row recurrence with the inhomogeneous endpoint. First repair and independently replay the R21 coupled checker; then either incompatibility with `kappa!=0` or the classified surviving family.

   Owner: controller, worker computation allowed with exact checker.

3. **R27-C Approximate-root low digits** (`R19_APPROXIMATE_ROOT_FRAME`, `R21`, tertiary). From the independently passed scalar-Faber classification, compute the first low digit among `C_0..C_(r-1)` on which the literal RNS rectangle imposes a nontrivial restriction; quotient resonant strata by the legal target shear. Success is a support contradiction or a strictly decreasing polynomial invariant; new high-channel identities do not count.

   Owner: controller.

4. **R27-D F2 construction and oracle** (`R26_F2_CONSTRUCTION_ORACLE`, bounded). Work the R26 F2 system as a construction attempt: fix a passport, solve the row system exactly (msolve, modular replay), lift any row survivor to literal `P,Q`. A Keller pair is terminal. An empty system is `EXACT-COMPUTATION-SCOPED`. Use the same system as the oracle for any identity proposed in items 1-3.

   Owner: worker under a frozen packet; controller reviews.

5. **R27-E `A_f` minimal model** (`R27_AF_MINIMAL_MODEL`, scoping, idea K2). Decide whether Chau's constraints on `A_f` components are equivariant under target automorphisms or yield one condition per automorphism. One packet; then rank or retire.

   Owner: controller.

6. **Tidy chunk** (Opus, 18 Sep). Consolidate the graph to `docs/proof-graph.yaml` with R18-R27 nodes, move sibling graphs to `docs/history/`, add the `review:` drift check, archive the stale continuation prompt, rebuild the proof map, freeze the gate.

   Owner: tidy worker on `worker/tidy-opus-20260918`; controller merges.

## Standing controls

Every argument must survive: the completion control `f+alpha w`, the finite-row family, the `(32,48)` near-Keller control, the extreme-row control, the Jacobian-zero compositions, `P=x+y^n, Q=y+P^k`, the Abhyankar weight-`(1,0)` control, the rational Kummer control `P=C^r, Q=C^s+Z/(rC^(r-1))`, the common-power control `P=H^3,Q=H^5`, the node-meeting and affine-disjoint nodal target pairs, the local cyclic finite-flat model and the `S_(2e)` abstract monodromy family. `docs/route-ledger.md` section 3 is the complete list.

## Stop list

Retired routes in `docs/route-ledger.md` section 2; the blocked inferences of `docs/proof-graph.yaml`; new edge or row identities as closers; further fixed-support CAS enumeration; another minimal-counterexample reduction; any fixed-degree computation promoted to an all-degree conclusion. The R26 Hermite chain is not resumed as an exclusion route.

## Fallback

If R27-A and R27-B both reach a proved dead end, the pool in `docs/unorthodox-ideas.md` (K2-K6) is re-ranked before anything else is started. The `(2,3)` fallback cell after F2 is `g=42`, packet `(u,v,e)=(10,32,53)`, `106<=mu<=116`; it is a construction cell, not an exclusion target.

Stop only for a full polynomial inverse or a genuine polynomial Keller counterexample with rigorous noninvertibility.
