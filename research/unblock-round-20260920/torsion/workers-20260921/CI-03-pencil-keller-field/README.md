# CI-03 pencil / Keller-field worker packet

Fable/Claude worker (Opus 5), 21 September 2026, queue item Q5 / contract
CI-03. **AUTHOR-PROOF / EVIDENCE; not independently reviewed; no
promotion; no commit by this worker.** Files are confined to this
directory. Scratch: `/mnt/storage/claude-scratch/jc2/ci03/`.

## Files

    01-target-and-bridge.md     EXACT TARGET, FIRST UNSUPPORTED BRIDGE (B0), pins
    02-result.md                Theorem 1 (fibrewise identity, flow never complete),
                                Theorem 2 (pencil integration = C/31 (2)),
                                Proposition 3 (exact obstruction + dictionary),
                                Corollary 4 (re-derived C/31 consequences, not new),
                                SCOPE / CONSUMER / MUTATION CONTROLS / RESIDUAL / NON-CLAIMS
    fibre_identity_check.sage   exact function-field check of Theorem 1 on 9 maps
    pencil_bookkeeping.py       exact Groebner fibre counts; identity (*) on X != A2
    receipt.txt                 exact commands, versions, hashes, full outputs

## Provenance

Start SHA `f722792290bc7e65c05bffe755ed9c5e4664a112`; refreshed HEAD
`5e1c0e50ea10772e41d52c1fd497a93292d93a7b` (intervening commits: PLAN
records this worker; R1-no-fixed-sheet GAP control; route-A freeze; no
mathematical dependency of this packet changed). Dependency blob ids are
listed in `01-target-and-bridge.md`.

SHA-256 of the frozen packet:

    01-target-and-bridge.md   82a94604de8c30b13445fcf724aa6aa236fca25a2f40e1ef9a85513924ce71a5
    02-result.md              704955c204c6cc36cc48bdc5b100452108f9f8c3a9ae2b9758b5728203da52a2
    fibre_identity_check.sage db2577119f1b56a880f381eaab2403adeab68975c7fbf58e94f802be7ee63240
    pencil_bookkeeping.py     b1f014d6f5fab8ec5c7edb862bacac63bd98a38b26d6fc78e61f4bb0fa615930
    receipt.txt               305fdef7ad2b92878d6a9395127b4df4ab4479ae0be969d906282b9f4962e213

Executed: SageMath 10.9 (function fields over `Q` and `Q(w)`), Python
3.14.7 / SymPy 1.14.0. Both scripts end `..._PASS`, exit 0, each under
the stated `timeout`. No GAP run was needed. No second independent checker,
no Lean, no full gate.

## Handoff

    LIVE SHA: 5e1c0e50ea10772e41d52c1fd497a93292d93a7b
    TARGET: CI-03 -- does the Keller field V (V(Q)=0, V(P)=kappa) on the
      fibres of the pencil Q+lambda P constrain the monodromy on finite /
      infinity vanishing cycles so as to force mu=1; else the exact first
      obstruction with a control.
    STATUS: REFUTED AS A MECHANISM (clean falsification); exact obstruction
      isolated; no new exclusion; AUTHOR level, review requested for the
      obstruction statement only.
    NEW RESULT: (1) Theorem 1: on every fibre component, V extends
      meromorphically with divisor sum(a+1)[proper] - sum(b-1)[nonproper];
      chi(Gamma) = sum a - sum b; chi(G_c) = mu - sum_{(v,c) in D} delta(v,c)
      for EVERY c; the flow of V is complete on G_c iff L_c misses D, hence
      never for mu>1 -- bridge (B0) is empty. (2) Theorem 2: Euler
      additivity over the pencil turns Theorem 1 into
      chi(X) = mu - sum_i l_i chi(C_i~) - sum_{Sing D}(delta(p) - sum_beta l_beta),
      which for X=A2 is exactly the reviewed C/31 (2). (3) Proposition 3:
      all fibrewise/pencil invariants are functions of (rho, escape sets,
      braid monodromy of D); the mechanism's whole content is chi(X)=1.
      (4) Exact dictionary: pole order of V at a puncture = local escaping
      cycle length - 1; V holomorphic at a puncture iff missing unramified
      singleton; V vanishes exactly at proper punctures.
    FIRST OPEN IMPLICATION: unchanged -- actual source realization /
      universal incompatibility of (rho, escapes, D) with chi=1, pi_1=1 and
      affineness (C_20260921_SPECIAL_INFINITY_NONPRIMITIVE_FRONTIER residual).
    DOWNSTREAM CONSUMER: Q5/CI-03 closes negatively; dictionary feeds CI-04
      (pole orders of V = cycle lengths, an exact splice/link input); the
      relation B = I J - (c-k) - sum_{Sing}(delta(p)-b(p) l) is an exact
      cross-check for the pending H_B (G) review; Corollary 4 (r>=1; nodal
      D => r=1 and disjoint node escapes; single unibranch singularity =>
      exactly one source point) is a C/31 consequence to be compared with
      C/127--128 before any recording.
    EXACT CONTROLS: automorphism (flow complete, E=0); W_a=(y,x^{a+1}y+x)
      a=2,3 and F_2 (Jacobian vanishing on fibres: identity off by exactly
      R_fin=1); non-reduced fibre of F_2 (V vanishes: degree count 3 != 9);
      L_a=(x^a,xy) on C*xC (all fibre identities hold, (*) holds with
      chi(X)=0, Keller form fails a-1 != a); W_a on A2 minus fold ((*) holds
      with chi=1, fold invisible); genus-one, two-nonproper and b=2 fibres.
    RESIDUAL CLASS: the full Lane-C universal residual; nothing removed.
    FILES: research/unblock-round-20260920/torsion/workers-20260921/CI-03-pencil-keller-field/
      {README.md, 01-target-and-bridge.md, 02-result.md,
       fibre_identity_check.sage, pencil_bookkeeping.py, receipt.txt}
    COMMITS: none (handed to coordinator)
    REVIEW REQUEST: fresh Luna to (i) reconstruct Theorem 1(a)-(d) and the
      equivalence Theorem 2 (*) <=> C/31 (2) including the asymptotic-value
      cancellation; (ii) confirm Proposition 3 as the exact reason CI-03
      cannot produce a plane-specific constraint, so Q5/CI-03 can be retired
      from the queue; (iii) decide whether Corollary 4(b) adds anything to
      C/127--128 or H_B; no promotion requested.
