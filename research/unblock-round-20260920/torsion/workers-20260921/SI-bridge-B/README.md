# SI-bridge-B: Bridge B at the smallest special-infinity types (m' = 2)

Fable/Claude frontier worker (Opus 5), 22 September 2026, two instances (the
first was killed by a server error after drafting `01`, `02` sections 1--3 and
the scripts; the second completed the enumeration, the reconciliation with the
reviewed Astra packets, sections 4--7, this README and the receipt).
**AUTHOR/EVIDENCE level. Not independently reviewed. No authoritative status
changed. No git write commands were run.**

## Provenance

Live `refs/heads/main`: `85e080d0` (first instance), `ad706168` (start of the
second), `4defacbe` (end of writing; includes the four Astra Bridge-B packets
and PLAN entry P1-SI after `0ce464e8`). Dependencies consumed (blob ids):

    cee5d0feaa65  SI-stein-trace/bridge-b-astra/proof.md                         (review PASS, scoped)
    802b27b5a509  SI-stein-trace/bridge-b-astra/review-luna-20260922/review.md
    1bf9841cc57e  SI-stein-trace/bridge-b-astra/companion-b0-continuation/proof.md (review PASS, scoped)
    209e4d491553  .../companion-b0-continuation/review-luna-20260922/review.md
    (read at HEAD 4defacbe) .../b-nonzero-continuation/zero-edge.md, nine-sheet-control.md and reviews
    e8f4a777b667  SI-stein-trace/02-result.md (Theorem T, repaired 22 Sept; blob changed since 540d2b58)
    1a38a070ea91  C/03-normalization-filled-end.md (source end is S^3), 554d8e265224 C/04 review
    c7e69ef506ff  SI-crossed-corridor/02-result.md (lam=3 member, pi_1 = Z, author level)
    further pins of the first instance: scratch deps_blobs.txt (rank-one/rank-zero, T123/02,05,07,
    slack-one/03, torsion/42, R1-no-fixed-sheet, C/293, docs/target.md, literature-statements.yaml)

Files of this packet (blob ids at the end of writing):

    5a6fb0baaf89 01-target-and-bridge.md   EXACT TARGET, FIRST UNSUPPORTED BRIDGE, falsification plan
    79d50b9aed69 02-result.md              sections 1-7 (results, reconciliation, proposition, scope)
    2264eaa96d8a receipt.txt               exact commands, timings, decisive outputs
    05e8416b8c98 cable_invariants.py       Puiseux data, coprime reproduction (sympy)
    cf0938c18133 wirtinger_cable.py        Wirtinger groups + peripheral systems of the cable knots
    11489c7bd677 end_covers.g              GAP LowIndex route (mu <= 6) and T(3,4) control
    bb18617a27b0 enum_reps.py              exhaustive permutation-representation enumeration
    cc062c136f18 fill_reps.g               fillings, H_1, n, presentations of pi_1(E(K_cap))
    3cd08645b85f alexander_fox.py          Fox calculus for Delta(K_cap)
    85d562ce63d6 survivor_analysis.g       structure, lattice, linking, |pi_1| of the survivors
    3038f6a35e43 probe_pi1_C23_7.g         finite quotients / Tietze for the (4,6) survivor
    d977d2d00e43 world_check_T34.g         mirror-sensitive orientation control on T(3,4)

Scratch (not committed): `/mnt/storage/claude-scratch/jc2/SI-bridge-B/`
(knots.g, reps_*.g, enum_*.log, job*/fill*/sa_*/probe*/world_check outputs).

## Handoff

    LIVE SHA: 4defacbe4c22d21801b8b3bc743d58736ee9a6fe (start ad706168; first instance 85e080d0)
    TARGET: Bridge B for m'=2, types (4,6) and (4,10): end arithmetic of the mu-fold branched
      cover of the target end over K_inf = C_{2,a_2}(T(r,s)), the analogue of (0.1), n+e vs
      2tau(K_cap)-1, under the smooth one-prime residue-one marked-cap contract (01-target).
    STATUS: NOT CLOSED in general. Exact bounded exclusion + reconciliation + author proposition.
    NEW RESULT: (1) exhaustive end-cover enumeration, all levels of (4,6) and (4,10), mu<=6 all e,
      mu=7,8 with e<=4: exactly 7 covers have H_1(dW_X)=0 -- (A) (4,6) a_2=7 mu=7 e=4:
      K_cap=C_{2,-1}(T(2,+-3)), n=-1, n+e=3 > 2tau-1 in {1,-5}: excluded by Theorem T;
      (C) (4,10) a_2=5 mu=5 e=2 (3 classes): K_cap=U, n=+1, n+e=3 > -1: excluded by Theorem T,
      dW_X=S^3 proved (pi_1 trivial); (B) (4,10) a_2=17 mu=5 e=2 (3 classes): |pi_1(dW_X)|=120,
      Poincare sphere, excluded by C/03-04 (would be Theorem-T-sharp otherwise). No cover in range
      satisfies the transverse bound. (2) Astra's reviewed (3.1),(6.1),(6.3) verified on all 7
      covers; my Lemma Lambda = Astra (1.3)/(3.1)-(3.3), now consumed from theirs. (3) Prop 6.1
      (author): if dW_X=S^3 and the distinguished lift is not T^2xI then |B| divides e and
      n = F + sign(B) e/|B|, F the fibre framing of the JSJ piece at K_cap; reproduces (0.1),
      (A), (C) and the reviewed nine-sheet control (F=-4, p=4). (4) Orientation-world control:
      |pi_1(dW_Y)|=5 on the four coprime T(3,4) covers (lens space, K_cap=T(2,-3), n=-5).
    FIRST OPEN IMPLICATION: all-nonzero-edge branch (B!=0, all X_j!=0, dW_X=S^3): the end/action/cap
      package admits equality (reviewed nine-sheet control, m'=4); for m'=2 the unknot-equality
      configuration needs B=-2, e=2, cable piece C(2,-1), n=-3, level a_2=2g-1, mu>=9 (none at
      mu<=8). Per PLAN P1-SI the next producer is the extension of the labelled end action across
      the finite singularities against the source Euler/defect ledger, not more end topology.
    DOWNSTREAM CONSUMER: C_20260921_SPECIAL_INFINITY_NONPRIMITIVE_FRONTIER / PLAN P1-SI via
      Astra's reviewed reduction; (6.1)-(6.2) of 02-result as the exact residual formula.
    EXACT CONTROLS: coprime (0.1) reproduced (n=-5, trefoil, lens space); (Lambda1) filter;
      B=0 level a_2=3: 51 classes, none H_1=0 (vacuously consistent with Astra B=0);
      lam=3 member (a_2=9, pi_1=Z): no H_1=0 cover, consistent; non-S^3 with H_1=0: (B);
      mutation controls in 02-result section 7.
    RESIDUAL CLASS: 02-result section 7 RESIDUAL (formula (6.2) with |B| | e, K_cap in
      {T(A,-C), C_{p,q}(K_1), K_1#K_2, U}, or the T^2xI case), plus composite m'/more pairs,
      higher residue degree, several primes, singular Y, source entrance.
    FILES: research/unblock-round-20260920/torsion/workers-20260921/SI-bridge-B/{README.md,
      01-target-and-bridge.md, 02-result.md, receipt.txt, *.py, *.g}
    COMMITS: none (handed to coordinator)
    REVIEW REQUEST: fresh Luna on (i) 02-result section 4.3 (A)-(C) with survivor_analysis.g
      (structure, n, q=-1, |pi_1|=120 and 1), (ii) Proposition 6.1 and the equality locus,
      (iii) section 3.3 (companion pieces for all B). Not for promotion: no universal claim.
