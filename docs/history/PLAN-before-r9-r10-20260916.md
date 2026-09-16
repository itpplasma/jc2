# JC2: the corner machine

Sole dashboard of `itpplasma/jc2`. Updated 15 September 2026, 23:30 (chris; git times are authoritative).
The unrestricted plane Jacobian conjecture (`docs/target.md`) is **OPEN**.
Evidence classes and the working-packet method are in `AGENTS.md`; the
dependency graph is `docs/proof-graph.yaml` (rendered in
`docs/proof-map/proof-map.pdf`, generated locally, not tracked); every result named below has a note and a
checker in `research/general-pq-carry-20260911/`. The narrative dashboard of
the earlier direct route is archived at
`docs/history/PLAN-before-corner-machine-20260913.md`; its results remain
inputs and keep their graph nodes.

Branches (since 14 September evening): `main` is the merged truth and
the controller's working branch (the former `chris` branch, always
identical to `main`, is deleted; Maximilian's own history is merged into
`main`); `max` (Maximilian) stays open for the Lean track of section 5
and for paper fixes found during formalization; external workers deliver
on `worker/*` branches that the controller reviews and merges into
`main`. Every live H, T and F item names its default owner and its
priority in that lane (`AGENTS.md`, Roles and branches): the controller
(tagged `chris` in the Status lines) owns the compute-heavy computer-algebra runs
(msolve, Singular, Macaulay2, Sage) and the blocker steps that need no
run data or only such data; `max` owns the Python-only packages first,
the Lean track of section 5 continuously alongside T10 (every lemma
that is frozen, PROVED HERE and on the milestone path is formalized as
soon as it stops moving; open lemmas enter as explicit hypotheses),
then the blocker steps fed by its own runs, and the heavy runs last. Parallel agents on independent
items are desired in both lanes; the order is a priority, not a queue.
A lane reads the Status lines of this file on `main` and the work in
flight on `max` and the worker branches before it starts anything,
starts every chunk with a status push (the item's Status line alone,
committed on `main`), and integrates each finished chunk on `main`
after the gates. Promotion to PROVED HERE requires a reviewer who is
not the author. Model policy: no autonomous frontier-model research lanes
on the blockers; bounded worker runs on either branch only with exact
checkers, never promoting a status.

## 1. Goal and route

Goal: a complete proof of unrestricted JC2, delivered three times: as a
paper, as the single missing producer `jc2_of_mu_one_producer` of
`itpplasma/jc2-formal`, and as a Palomar package (section 5).

Route (the corner machine). Every step is a theorem about one chart.

    R1  Front end: a counterexample is normalized to a literal chart
        (alpha,beta,p,q) with monomial top forms (x^alpha y^beta)^p,
        (x^alpha y^beta)^q, rectangle, unique signed-strip endpoint, and a
        polynomial effective root R=(P^(g/p))_+ with P,Q integral over
        C[x,R].                                          PROVED HERE (audited)
    R2  GGV corner: for the resulting standard pair the starting corner
        forces the leading face, a power of one form R with known root
        multiplicities (GGV 1401.1784v3, Theorem 7.11 and Propositions
        5.16, 5.20, 6.1, 6.4).          QUOTED-CHECKED; d=4 corner PROVED HERE
    R3  Adapted birational chart with polynomial descent: the pair becomes
        F,G in C[r,w] with a monomial Jacobian, total degree equal to the
        corner weight, leading forms H^m, H^n, finite w-depth.
                                              d=4 PROVED HERE (alpha=1 only)
    R4  Root-projection normal form: the rows above w^(3m-2) force
        G=sum_k c_k [F^(k/m)]_+; only 3m-1 residual rows remain, with
        resonances at tail indices 3,6,..,3m-3.        PROVED HERE (author)
    R5  Residual emptiness: the 3m-1 rows with kappa!=0 have no solution.
                    m=2, all odd n, PROVED HERE (audited); (3,4), (3,5)
                    PROVED HERE (audited, conditional on the inherited
                    inputs); r-collapse PROVED HERE for every coprime
                    (m,n), m>=2, at d=4 (14 Sep, reviewed); the m>=4
                    endgame PROVED HERE (reviewed) at leading order off an
                    exact residual set whose main component is the family
                    (2j+1,3j+1); on the family: empty for j<=3 (proved),
                    j=4,5 char-0 unit ideals (cofactors pending on the
                    cluster), (Res_j) for all j OPEN (= B2, i.e. mu2 = 0
                    at d = j+1)
    R6  Coverage: every counterexample of the corner lands in the chart
        (the bridge lemma).      d=4 PROVED HERE (audited), conditional on R5
                                 for every coprime (m,n): B>20 waits for H2

    JC2 = R2..R6 for every GGV corner, including the charts with alpha>1
    where R3 has no root-coordinate chart (section 3, H5).

Full JC2 route (chris, 14 Sep 15:40; B16 is a checkpoint, not the goal):
every route in this repository ends at the same load-bearing theorem, the
pole lemma (r-collapse), followed by the residue/valuation/equality-order
endgame. The universal formulation now visible from the H5 and H6
frontier notes (in review) is one object for every corner: the marked
finite Laurent system L(c; m, n) on H6's corner-normal atlas (x = z w^{rho-1},
y = w^{-h}, exact marked image, bracket -h kappa w^{rho-h-2}, homogeneous
Laurent leading form), with the polynomial d=4 chart as the case h = 1,
rho = 4 and the H5 (3,5), d=6 system as the first Laurent calibration.
Items, each a repository packet for a frontier worker (packets/u1..u5):
    H8  U1 universal marked-Laurent normal form (R4 on the atlas).
        PROVED HERE at scope 21:00 (direct-u1-marked-laurent-normal-form):
        the finite rank-stratified normal form with every mark retained,
        high modes complete, negative block eliminated, complete moment
        pairing, both dictionaries; the corner-only two-projection form
        with a closed endpoint-constant count is CONDITIONAL on an
        opposite-endpoint type per corner that the atlas data do not fix
        (controls K1, K2); that datum is the H9/H10 input to supply; 16 Sep: SUPPLIED on the translated chart by the round-7 JC2
        bridge (r7-jc2-universal-bridge-author-proofs promoted at scope,
        Opus CONDITIONAL-PASS, 87-check oracle): after x -> x + 1 the
        bottom of every F_r is the constant tau_r, so E_- = (ell = -hmV,
        A_- = tau_m, trivial divisor) with the marks (4)-(5), for every
        corner with gcd(rho,h) = 1; the translated two-projection form is
        unconditional and supersedes the corner-only form (which stays
        conditional); H9's AS(c;E_-) is still a hypothesis
    H9  U2 universal pole lemma (collapse on the atlas). d=4 instance
        PROVED HERE twice (20:05); the Laurent extension OPEN with four
        named obstructions (U2 note): packet
        `packets/r3-h9-universal-pole-lemma.md`, claimed 21:15
    H5  U3 solve the delivered (2,3), d=6 residual system (18 rows).
        PROVED HERE at the fixed scope 22:40 (direct-h5-laurent-23-d6-
        emptiness, three Opus reviews): the first Laurent corner is EMPTY
    H2(iii) U4 Route B backup: dense-support termination at both ends.
              delivered and reviewed 19:40 (direct-ggv-ode-dense-middle-block):
              the gap is one statement, the middle residual R nonzero
              whenever b c != 0 uniformly in d; OPEN. Round 3 (Astra,
              Route B, live branch, Opus CONDITIONAL-PASS, integrated
              evening as direct-resj-route-b-separated-sector-exclusion):
              target restated as b = mu2 = 0; for c = 0 the separated
              sector gcd(g,K) = 1 is EMPTY for every d >= 3 (Theorem 4 +
              C1); what remains is bc != 0 (untouched) and the c = 0
              contact sector gcd(g,K) != 1
    H10 U5 universal endgame on the atlas; U1 on main since 21:00:
        packet `packets/r3-h10-universal-endgame.md`, claimed 21:15. OPEN
    H3, H4, H6 (polynomial submachine, CD/ADAPT) stay as the cheap
    subcase and as controls; they are no longer the critical path.
    Full JC2 = U1 + U2 + U5 (+ R1, R2 as audited/quoted-checked and the
    H6 coverage implication), with B16 = the d=4 instance.

Bookkeeping, 15 September 2026 (max lane). The branch ingest merged 27 worker
branches into `main` (303 commits, 313 files); all 44 fully merged remote
branches were then DELETED, including `tmp-noop-do-not-use` and
`tmp-noop-do-not-use-2`, which the ingest had made fully mergeable (0 unmerged
commits each, their content having arrived through other lanes). The remote now
carries `main` and `max` only. Nothing was lost: every deleted branch was an
ancestor of `main` at deletion time, checked branch by branch. New worker lanes
branch from the current `main`. Four notes conflicted between lanes and were resolved: three were
delivery-metadata or comment-level and the later publication record was taken
(both checkers replay at their frozen counts, 54 and 167 PASS); the fourth,
`check_r8_ci_k6_axis.py`, had had its "Predictions frozen before computation"
block (P1-P3) replaced by a sha256 digest of the computed terms. A digest taken
afterwards records what was computed and is not a prediction registered in
advance, so the block was restored alongside the new digest machinery; the
checker replays 81 PASS, 0 FAIL. `python3 scripts/gate.py` passes on the merged
tree, with `r7-jc2-universal-bridge-author-proofs` and
`r7-resj-structure-lanes-author-proofs` re-running and passing.

A NOTE ON `main` IS NOT AN ACCEPTED RESULT. Worker branches never touch
`docs/proof-graph.yaml` or `scripts/frozen-checks.yaml`, so this ingest made 152
notes present without registering, freezing or reviewing any of them. They have
no node, no digest and no status, and none may be cited as PROVED HERE, quoted
as an input to another note, or formalized in `jc2-formal` under Gate F until
its node exists and its files are frozen. The queue is
`docs/registration-queue-20260915.md`, 152 notes in 31 lanes, one checkbox each.
Working it is a review task per note, not a bulk operation, and it is now the
largest piece of outstanding controller work in this repository.

Replan, 15 September 2026 (max lane, after ingesting the cluster round and
merging 26 worker branches into main). Three facts move the plan.

(a) The direct CAS attack on H10's exceptional corners is DEAD as a route.
    All four finished `msolve-int64` corner/edge jobs were OOM-killed
    (exit 137) after six to nine hours, including the 900 G `37_corner` job;
    the 300 G edge jobs died the same way (ledger addendum, 15 Sep 18:20).
    The blow-up is super-linear in the exponent array, so another doubling of
    memory does not reach these corners. Groebner/msolve stays useful for the
    SMALL calibration corners (25_edge, 27_*, still running) and for the
    fixed-d B16 ideals, and nowhere else. H10 has to be closed structurally,
    not computed.

(b) The fixed-d B16 ladder advanced, modularly. d=7: the `b^3 not in I_7`
    certificate is now EXACT (job 21750701, rank 2379, support 4759). d=8:
    `dim 0`, colength 43133, socle weight 49 (matching the predicted `s(8)`),
    HF 468, and b-nilpotency index exactly 4 (`b^4 in I_8`, `b^3 not in I_8`)
    (job 21750702, mod 30071). `dim 0` is `V(I_8) = {0}` at that root and that
    prime: MODULAR EVIDENCE, not proof, and no node is promoted on it. The
    ladder is now exact at d = 4, 5 and modular at d = 6, 7, 8. This does not
    close `(Res_j)`, which is uniform in j; it strengthens the case that the
    (CI_d) reduction is the right shape.

(c) The strategy is now explicitly FULL JC2 FIRST, with B16 as a checkpoint
    that falls out, not as a separate campaign. The reasons are structural:
    `Full JC2 = U1 + U2 + U5` with B16 the d=4 instance; A5-uniform is
    literally B2 at d = j+1 by the reviewed dictionary, so Routes A and B
    share their last obligation and B16 reduces to ONE open statement; and
    H8/U1 is now unconditional on the translated chart (round-7 bridge), so
    the universal layer has no cheaper competitor. Every theorem proved
    universally subsumes its own d=4 instance, while every theorem proved only
    at d=4 has to be redone. Effort therefore goes, in order, to:
      1. H9/U2 universal, the pole lemma on the atlas, against its four named
         obstructions (negative endpoint modes, nonpositive digit valuations,
         noncoprime effective-root indices, atlas degree vs adapted collapse).
         This is the load-bearing theorem of every route in this repository.
      2. H10/U5 universal, structurally, now that the CAS route is closed:
         the residue step uniform in the corner, the leading-order valuation
         argument in the Laurent setting, and the equality-order step, as the
         u5 packet sets them out.
      3. (Res_j) uniform = B2, which is simultaneously B16's last step and
         H10's d=4 family instance. The (CI_d)-alone-suffices reduction
         (Proposition 1, all d >= 4) is the most promising shape; its node is
         AUTHOR-PROOF-review-pending and wants review before anything is built
         on it.
    Deprioritized, kept only as controls: fixed-d ideal batches beyond what is
    already running, the exceptional-corner CAS lane, and any B16-only
    packaging work.

First milestone: gcd(deg P,deg Q)!=16 for every counterexample, i.e. GGV's
B>20 (R5 for all coprime (m,n) at d=4 plus R6). Then B beyond the next
corners, then the uniform theorem, then alpha>1.
Narrowing (14 September, both reviewed PASS with explicit hypotheses):
GGV's family theorem replayed on the literal chart with tracked
coordinates only (`ggv-family-literal-chart-opus-20260914.md`, PROVED
HERE at the literal-chart scope) gives (m,n)=(2j+1,3j+1), i.e. 3m-2n=1,
for every pair of the literal-chart corner theorem; independently the
general-m leading-order endgame under r-collapse
(`h2ii-general-m-endgame-opus-20260914.md`, PROVED HERE at its scope)
stops exactly on that family. So R5 at d=4 is needed only on the family:
(3,4) done (audited, conditional on the inherited chart inputs), (5,7)
excluded in the literature (GGHV 2022, max degree 112 < 125) and in this
machine PROVED HERE under r-collapse (14:10, with (7,10)); (9,13),
(11,16) char-0 unit ideals with cofactors pending; the uniform (Res_j)
is the open step. "m=3 for all n" is no longer on the milestone
path; the (3,5) exclusion stands as a control. B16 on paper = r-collapse
on the family (H2(i), chris) + the equality-order endgame on the family
under r-collapse (H2(ii), chris); both in worker ladders now.

B16 proof skeleton (from the external two-route audit of 14 September,
`docs/audits/b16-two-route-audit-20260914.md`, reconciled with `main`;
B = min gcd(deg P, deg Q) over non-invertible Keller pairs, GGV's
dichotomy B = 16 or B > 20; "counterexample" is essential: x + y^16,
y + P^2 is an automorphism with gcd 16):
    Route A (the chart machine)
    A1 family coverage: B=16 gives an actual descended literal-chart pair
       in the family, with the active-gcd split (Makar-Limanov key
       construction, g=1 integral model, g=2 Type I pole exclusion) and
       the tracked shear w_old = w + r exposed.     available (assemble)
    A2 exhaustive finite normal form (projections, high rows, cutoff,
       kernel constants).                                     PROVED HERE
    A3 uniform r-collapse on the family (deg_r F = m, every stratum and
       lower mode retained).   PROVED HERE 14 Sep 19:50 for every coprime
       (m,n), m >= 2, under the audited chart inputs: the cone reduction
       (Opus, direct-h2i-rcollapse-cone-reduction) plus Lemma P (GPT
       Astra, Opus review PASS with a 128-check oracle and every hostile
       control, direct-h2i-rcollapse-uniform-d4), and a second,
       independent proof by the external U2 worker (Opus review
       CONDITIONAL-PASS 20:05, direct-h2i-rcollapse-uniform-d4-second-proof).
       U2 also isolates why the marked-Laurent extension (H9) is open:
       negative endpoint modes, nonpositive digit valuations, noncoprime
       effective-root indices, atlas degree vs adapted collapse.
    A4 collapsed moments, triple root, leading-order valuation with the
       integrality bridge, the exact surviving equality-order system.
                                              PROVED HERE (necessary only)
    A5 equality-order family exclusion for kappa != 0.
                            OPEN uniform in j, rank 2A, H2(ii): (5,7),
                            (7,10) PROVED HERE under r-collapse
                            (reviewed 14:10); (9,13), (11,16) char-0
                            unit ideal (18:20, cofactors pending);
                            (Piv_j) PROVED HERE for every j; (Res_j)
                            for all j the remaining step, and by the
                            reviewed dictionary (19:30,
                            direct-h2ii-resj-ggv-dictionary) it is the
                            SAME statement as B2 at d = j+1: A5-uniform
                            and Route B's exclusion are one problem
    A6 conclusion B != 16, then B > 20 by GGV.            conditional
    Route B (GGV's ODE, literature framework)
    B1 corrected necessary reduction: B=16 gives a solution of (3.8)
       with the five corrected conditions, mu0 != 0, monicity, d = 0, 1
       handled.                                   available (reviewed)
    B2 every polynomial solution of the corrected normalized system has
       mu2 = b = 0 (the exact statement equivalent to (Res_j) at
       d = j+1 by the reviewed dictionary and the Route B review;
       mu0 = b c/3, so the older "mu0 = 0" is weaker when c = 0), every
       d, both branches mu3 = 0 and mu3 != 0 (no division by mu3,
       no y-translation).                 OPEN, rank 1B, external packet;
       evening: the c = 0 separated sector (gcd(g,K) = 1) is empty for
       every d >= 3 (Route B worker, Opus CONDITIONAL-PASS,
       direct-resj-route-b-separated-sector-exclusion); open sectors:
       bc != 0 (all d) and c = 0 with a shared root of g and K
    B3 conclusion.                                          conditional
    A needs A3 (DONE) and A5; B needs B2 alone; A5-uniform = B2 on the
    family degrees (reviewed dictionary), so the two routes share their
    last obligation and do not back each other up: B16 on paper is now
    exactly this one statement, packet `packets/r3-resj-uniform.md`
    (claimed 21:15; two models in parallel on different routes allowed). GGHV's small-degree result
    disposes of j = 1, 2 in the paper, so A3/A5 may start at j >= 3.
    Not mandatory for the B16 paper (regression controls only): the
    uniform m=2 theorem and the (2,n) certificates, the (3,5) exclusion,
    the special (3,4) endgame, the outside-R classification beyond the
    lemmas used, the H3 generalization, H4-H6 beyond the d=4 chart,
    minimality adapters, immersion and cusp arguments, the ODE fixed-d
    batches and the dictionary. Never removed: lower modes, resonant
    constants, zero strata, descent constraints. This list is also the
    load-bearing filter for the Lean track (section 5).

Roadmap (chris, 14 Sep 15:05, after the second external assessment; the
first is `docs/audits/b16-two-route-audit-20260914.md`): effort on B16
goes mostly to A3 (uniform family r-collapse: a Claude Opus worker on
the generalized cuts and a GPT Astra worker on a valuation/Newton-polygon
invariant, in parallel, plus a Sonnet package extracting the coupled
Euler/face equations at (5,7), (7,10), (9,13) for both), then to A5
uniform ((Piv_j) is AUTHOR PROOF for every j since 14:50, Fable; (Res_j)
for all j: a GPT Astra worker on the pattern, a Sonnet worker deciding
(Res_4), (Res_5) exactly on the clusters), and Route B only as backup
(next question: why a dense-support formal solution cannot terminate
at both ends; the fixed-d batches are supplements). Post-B16, the H5
and H6 frontier notes (in review) suggest one universal object, a
marked finite Laurent system on H6's corner-normal atlas with the H5
d=6 system as calibration, instead of forcing every corner into a
polynomial chart; the polynomial alpha=1 submachine (H3, H4) stays as
the cheap subcase. G1: an obstruction record (outcome C), integrated as
a no-go after review, not reopened without a representative-sensitive
mechanism. Workers: Claude (Sonnet, Opus, Fable) and GPT (Astra at max
effort) in balance; a Claude-authored note is reviewed by GPT Luna, a
GPT-authored note by Claude Opus with its own oracle; escalation by
failure. Max's technical items T1, T2, T3, T4(b), T7, T10, T11 are
claimed by chris (15:05) with Sonnet packages; max keeps the Lean
track (section 5) as his only item.

## 2. State by evidence class

PROVED HERE, independently audited (statement, note, graph id):
- front-end chart, effective root, integrality and descent
  (`unrestricted-minimal-source-front-end.md`,
  `active-gap-two-finite-source-model.md`, older nodes);
- the cubic model at g*Delta=2, immersed reductions, Type I pole exclusion
  (`type-one-pole-exclusion-moving-chart.md`, direct-type-one-pole-exclusion);
- literal-chart corner theorem: at d=4 only the triple-root stratum survives
  (`ggv-literal-chart-corner-theorem.md`, direct-ggv-literal-chart-corner-theorem);
- the (2,3), (2,5), (2,7) chart-system certificates
  (`chart-system-two-three-certificate.md`,
  `chart-system-two-five-seven-certificates.md`);
- uniform (2,n) emptiness for every odd n, m=2, alpha=1
  (`uniform-two-n-emptiness-author-proof.md`, direct-uniform-two-n-emptiness;
  audited 14 September, repairs recorded in its header);
- the uniform chart reduction for all m and the n=5 witness
  (`uniform-chart-reduction-and-n5-witness.md`; audited 14 September);
- the bridge lemma B>20, conditional on universal d=4 emptiness
  (`bridge-lemma-b-greater-than-20.md`; audited 14 September with the
  Makar-Limanov active-gcd input made explicit);
- the GGV corner tables beyond Table 2 and the (3,5) d-range
  (`ggv-corner-tables-beyond-table-two.md`; audited 14 September);
- the s-coordinate reduction (m-1 residual equations under r-collapse,
  `s-coordinate-reduction.md`), the all-m moment integrability
  (`finite-moment-coordinates-all-m.md`, audited) and the m=3 collapse
  with the uniform conditional endgame, giving the (3,4) and (3,5)
  exclusions (`m3-weighted-collapse-and-pole-endgame.md`, audited
  14 September, conditional on the descended form, the high-row normal
  form and the P11 numerator system);
- the Delta=3 face classification and polynomial primitive root at face
  scope (`delta-three-maximal-face-classification.md`; audited 14
  September, no descent inferred);
- the two-ended dictionary, the gcd-16 corner record, the G1
  specialization obstruction, the local cusp lemma, descent-versus-cusp,
  the d=4 squarefree strata (obstruction records; inputs, not routes).

AUTHOR PROOF, review pending:
- the wall test on the Type II (3,5) chart, scope corrected to d=6
  (`alpha-greater-than-one-cover-chart-test.md`);
- the chart-polygon consequences and the square-root normal form
  (`chart-polygon-consequences.md`, controller);
- the external finite-tail and toric-chart note
  (`external-uniform-finite-tail-and-toric-chart-reduction.md`);
- G0 and G1 obstruction records of 13 September (parked, section 7).

PROVED HERE, independently reviewed 14 September (GPT Luna, max effort,
logs in `controller-uniform/reviews/`, recorded in the reviews note):
- the GGV family restriction (m,n)=(2j+1,3j+1) on the literal chart,
  tracked replay of arXiv:1401.1784 Section 8
  (`ggv-family-literal-chart-opus-20260914.md`, direct-ggv-family-literal-chart);
- the general-m leading-order endgame under r-collapse with the exact
  residual set R (`h2ii-general-m-endgame-opus-20260914.md`,
  direct-h2ii-general-m-endgame-leading-order); its Sonnet predecessor's
  Lemma 1 (exact depression identity) and Lemma 2 (tied coefficients
  nonzero for all m, n) accepted as proved in full;
- R5(i)-(iii) for every alpha=1 corner with top form r w^b, conditional
  on descent, r-collapse and b <= m+n
  (`h3-uniform-corner-residual-opus-20260914.md`, direct-h3-corner-residual-uniform);
- the (3,5) corner at d=6, (m,n)=(2,3): the complete finite Laurent
  system, the exact negative-block elimination and the 18-moment pairing
  (`h5-laurent-d6-gpt-6-astra-pro-20260914.md`, direct-h5-laurent-d6-reduction;
  the (2,3) decision OPEN);
- uniform r-collapse at d=4 for every coprime (m,n), m>=2, under the
  audited chart inputs (`h2i-rcollapse-family-opus-20260914.md` cone
  reduction, `h2i-rcollapse-family-astra-20260914.md` Lemma P;
  direct-h2i-rcollapse-cone-reduction, direct-h2i-rcollapse-uniform-d4);
- the corner-normal marked Laurent atlas for every GGV starting corner,
  with the exact reconstruction and the union theorem conditional on
  emptiness (`h6-uniform-coverage-astra-20260914.md`,
  direct-h6-marked-laurent-atlas; the narrow-chart adapter OPEN);
- (Piv_j) for every j >= 2 on the family
  (`h2ii-family-uniform-fable-20260914.md`, direct-h2ii-family-pivots-uniform;
  (Res_j) for j >= 4 OPEN);
- the uniform alpha=1 r-collapse for every b >= 3 (deg_r F = m for
  every coprime 2 <= m < n with b <= m+n, complete Jacobian; Opus PASS;
  `alpha1-r-collapse-weighted-lattice-20260914.md`,
  direct-alpha1-rcollapse-uniform-all-b; chart interface conditional on
  H4 Theorem 2);
- the G1 character-localization no-go (outcome C,
  `g1-character-derham-global-obstruction.md`,
  obstruction-g1-character-localization); the G1 common-Q-fibre
  trace-factorization record (outcome C for three more global mechanisms,
  `g1-common-q-fibre-trace-factorization-20260914.md`, external GPT
  session, Opus CONDITIONAL-PASS with the FALSE-AS-STATED labels
  downgraded to UNSUPPORTED, obstruction-g1-common-q-fibre-trace-factorization);
- GGV (3.8) on the normalized subsystem: the residue identity
  mu0 = mu2 A''(0)/6, mu3 mu0 = -mu1 mu2 (GGV's unproved claim), the
  corrected third initial condition, the all-d resonance structure, d<=4
  and the d=5 charts with q4=0 as exact fixed computations
  (`ggv-b16-ode-opus-20260914.md`, direct-ggv-b16-ode-cascade; its
  terminal claim, emptiness for all d, is OPEN).

In review (14 September; worker notes in chris worktrees, integrated to
`main` with the review log when the review passes, not citable before):
- the descent ring of the shifted chart for any monic C and any B, and
  "descent forces C(y) = y^beta" (`h4-uniform-descent-support-opus-20260914.md`,
  AUTHOR PROOF, 31 checks);
- the descent ring of the adapted chart for any monic C and any B,
  "descent forces C(y) = y^beta", and C = y^beta at Kummer degree 1
  (`h4-uniform-descent-support-opus-20260914.md`,
  direct-h4-descent-ring-adapted-chart; the H4 blocker itself stays
  CONDITIONAL on the 1 < h < p strata, see H4).

OPEN: everything in section 3.

## 3. Blockers (owner per item; closed and parked items have none)

Assessment of every blocker, with what is expected to work and what is out
of reach with the present methods: `docs/hard-blockers-20260914.md`.

H1. Uniform (2,n). CLOSED 14 September: independent review PASS, status
    PROVED-HERE-scoped (audited). Finding to carry into H2/H3: the
    mechanism is A linear in r, F quadratic in r, the completion
    F=s^2+D with s=Mr+T, the residue condition forcing a triple root of M,
    and pole orders; the shape "W constant and E_1=0" of the square-root
    normal form is only half right (E_1=rY identically, Y_0 free). The
    s-coordinate reduction (`s-coordinate-reduction.md`) states the
    general-m form: under r-collapse (deg_r F=m in the shifted chart) the
    residual system is exactly m-1 scalar equations in w.
H2. Owner: (i) chris (claimed 14 Sep 10:40 from max, who has not
    started it; T10 stays with max and feeds it); (ii) chris, now;
    msolve confirmations of collapsed systems chris.
    Status (chris, 14 Sep 10:40): B16 on paper, worker ladders on the
    two remaining rows, on the family (2j+1,3j+1) first: (i) r-collapse
    at (5,7) by the audited m=3 method (weighted cuts, principal-pole
    lemma; Sonnet, then Opus) and uniform in j (Opus); (ii) the
    equality-order endgame on the family under r-collapse (Opus after
    the leading-order review) and fixed-case cascade certificates of the
    residual systems at (5,7), (7,10), (9,13) (Sonnet); every attempt
    reviewed by GPT Luna before integration; end expected today.
    13:20: (i) Sonnet at (5,7) OPEN, review FAIL (the shifted root form
    cited without the shear; face(G) extraction unproved); its findings
    (the m=3 cuts rely on n-m=1; at n-m>=2 G's own correction enters
    through a coupled Euler relation m H K' - n H' K = 0; the
    principal-pole lemma must dominate 148 remainder coefficients at
    m=5) went to the Opus worker on the uniform family statement, still
    running. (ii) cascade supersystems at (5,7) and (7,10) STALL at v^-5
    of the row I_2 with the equality-order equation explicit (reviewed,
    integrated as t9-family-cascade-supersystem-stalls, evidence only);
    the Opus equality-order worker has them; (9,13) and the mod-p probes
    on the clusters. 14:10: the equality-order note reviewed
    CONDITIONAL-PASS and integrated (direct-h2ii-family-equality-endgame):
    under r-collapse the residual systems at (5,7) and (7,10) are empty
    (both roots of the leading quadratic, lower modes as the free
    parameters, the source kappa/3 at [v^-3] I_1 closing), and for all j
    emptiness reduces to the two fixed-j properties (Piv_j), (Res_j)
    (graded elimination pivots nonzero; surviving residue constraints
    force the [v^-3] I_1 tail to vanish); their closed form for every j
    is the open step, on the last rung (Fable). 14:50: Fable delivered
    (in review): (Piv_j) AUTHOR PROOF for every j (the next-order system
    is the deformation of the tied configuration 1 + t + x t^2 under a
    torus action; the pivot-minor norms factor into j, j+1, 2j+1, 3j+1,
    3j+2, 4j+1 and two explicit quadratics, none vanishing in range;
    the (5,7) x=1/5 anomaly explained); (Res_j) open for j >= 4, the
    j=4 decision unfinished in ten minutes; reviewed CONDITIONAL-PASS
    16:20 and integrated ((Piv_j) PROVED HERE for every j,
    direct-h2ii-family-pivots-uniform). 15:05: a Sonnet worker
    decides (Res_4), (Res_5) exactly on the clusters; a GPT Astra worker
    attacks (Res_j) for all j structurally; A3: the Opus worker continues,
    a GPT Astra worker attacks it by a valuation invariant, a Sonnet
    package extracts the coupled Euler/face data at (5,7), (7,10), (9,13).
    Status (chris, 14 Sep 10:35; replaces 08:58 and 09:40): (ii) worker
    ladder (Sonnet, then Opus, then Fable on failure; every attempt
    reviewed by GPT Luna at max effort before integration). 11:50: the
    equality-order endgame on the family under r-collapse (the residual
    set R) started with an Opus worker (packet in the controller's
    coordination directory; nobody else starts it). Sonnet:
    OPEN, review FAIL, but Lemma 1 (exact depression identity
    D_j = [s^j](s-T0)^{m-1}(s+(m-1)T0) + sum C(k,j)(F_k/M^k)(-T0)^{k-j})
    and Lemma 2 (the tied coefficients g_{n+1..n+m-1} of
    (1-u)^{(m-1)n/m}(1+(m-1)u)^{n/m} are nonzero for every m>=3, n>=1,
    ODE plus sign induction) accepted as proved in full. Opus: AUTHOR
    PROOF under r-collapse for every m>=4: pole bounds from the high-row
    normal form (A = rM+N, ord(E_j/M^j) <= 3j), a weighted valuation lemma
    for the complete moments, the Key Lemma that the m-1 leading
    coefficients cannot vanish jointly, ord I_2 = 5 with coefficient
    kappa/5 (the cascade tool's kappa/15 at v^-5), every theta != 0
    stratum excluded; residual set R = {(m,4m-3), 3 not | m} u
    {(m,4m-8), m odd} u {(2j+1,3j+1), j>=2} u {(4i,6i-3), 3 not | i};
    (4,5), (4,7), (5,6), all m=6 closed; (5,7), (7,10) residual; first
    gap = the equality-order endgame at row I_2 on R. Reviewed
    CONDITIONAL-PASS 11:00, integrated as PROVED HERE at its scope with
    the integrality bridge inserted.
    (iii) GGV, Pro Mathematica 27 (2013), arXiv:1310.8249: Theorem 2
    (B=16 iff the ODE (3.8) has a solution with mu0 != 0) and Theorem 1
    (only (m,n)=(2j+1,3j+1)). Family theorem: Sonnet translation FAIL
    (its "does not transfer" finding was wrong: the literal-chart theorem
    has a tracked route); Opus replay reviewed CONDITIONAL-PASS 11:00,
    integrated as PROVED HERE at the literal-chart scope (section 2).
    ODE: Opus note reviewed CONDITIONAL-PASS 11:15, integrated with the
    scope repair (normalized subsystem; section 2); general d claimed
    for one external frontier-model worker on `packets/ggv-ode-all-d.md`
    (11:50; nobody else starts the all-d ODE while this stands).
    Status (chris, 14 Sep 14:00; replaces 12:10): the ODE certificates
    note (Sonnet, repaired once, reviewed twice, integrated as
    t9-ggv-ode-fixed-degree-certificates, evidence class EXACT for the
    fixed charts): d=6 charts 2-5 certified over Q (cofactors verified
    by expansion, generators matched against an independent rebuild);
    d=6 chart 1 certified cluster-side (evening: liftstd job 2712054,
    5.7 GB cofactors, verified by the independent exact expansion job
    2717144, PASS; file and hash on the cluster, T9 ledger); d=5 chart
    q4 != 0, d=6 chart 0, d=7, d=8 are char-0 msolve unit ideals only
    (exact for the files, not certificates; cofactor retries 21750567,
    2717142 at 24 h and 21750516 running; res4/res5 liftstd timed out at
    6 h, resubmitted at 24 h as 21750571 and 2718876); the dictionary
    d <-> (m,n) = (2d-1, 3d-2) is proved on the homogeneous branch and
    quoted-checked through GGV's own d=3 example (112, 80), not proved
    for nonhomogeneous mu0 != 0 data. Per the external audit, nothing
    here is a milestone: Route B needs the all-d theorem (B2); the fixed
    d and the dictionary are supplements. The chart route's target stays
    the uniform-in-j theorems A3, A5. 15:20: the external all-d worker
    (Astra, `packets/ggv-ode-all-d.md`) reviewed CONDITIONAL-PASS and
    integrated (direct-ggv-ode-all-d-support-and-germs): a necessary
    support-semigroup condition, the full-Laurent resonances (extra ones
    at d = 3 t^2 outside the polynomial window), and formal germs with
    mu0 != 0 at every d, so the local theory cannot close B2; the exact
    remaining question is polynomial termination of the dense-support
    formal solutions at both ends. B2 OPEN; next attempt only on that
    question: `packets/u4-ode-dense-termination.md`, claimed 15:40 for a
    frontier worker.
    Status (chris, 14 Sep evening, round 3): the Route B worker's two
    notes (`r3-resj-uniform-astra-20260914.md`, `-c1-`) reviewed by Opus
    CONDITIONAL-PASS (57-check oracle, bracket rows and all-d leading
    coefficients re-derived) and merged from the live branch
    `worker/r3-resj-uniform-astra-b-20260914` as
    direct-resj-route-b-separated-sector-exclusion: b = mu2 = 0 is the
    exact target (mu1 = -mc/3, mu0 = bc/3); E = 0 iff A | V with
    multiplicity; bc != 0 has only a necessary finite-algebra
    representation (excludes nothing); c = 0 reduces to the bracket
    system with exact degrees, and its separated sector gcd(g,K) = 1
    forces d = 3r^2, r >= 3, a = -1/(4(2r-1)) and is then empty for every
    d (C1). OPEN: bc != 0 for all d, and the c = 0 contact sector
    (a common root alpha of g and K with ord_alpha K = 2k + ell); d = 7,
    c = 0 lies in the contact sector. C2 (6cb3e20, Opus CONDITIONAL-PASS,
    96-check oracle, merged): 4AR = C for every c = 0 solution, the
    contact trichotomy and the full contact principal part, and the
    binomial-profile theorem (no m = c = 0 solution with a two-monomial
    q at either root, every d); still open in that sector: three or more
    monomials at m = 0 and every m != 0 contact profile. R4 appends
    (8fc6900, Opus CONDITIONAL-PASS, 69-check oracle, merged): every
    all-contact c = 0 sector is empty (Theorem 4.3), the budgets are
    derived, and the mixed sector is exactly the finite presentation
    (9) + Z = 0 with the marked condition (Theorem 3.1 with converse);
    the c = 0 gap is now one statement: (9) and Z = 0 are incompatible
    for arbitrary (k, h, j, s). C3-C5 (b3d3606, Opus CONDITIONAL-PASS,
    merged; the C4 file arrived corrupt and is replaced by the
    reviewer's recovered copy): a second pure-contact proof, the
    simple-contact inequality 2n <= N + 6t, and the global pole-mass
    inequality d + 1 <= 3h = 3(2 n_c + s); necessary conditions only, no
    profile excluded beyond the fixed d. Route A (round
    4, caae262, Opus CONDITIONAL-PASS, 77-check oracle, merged as
    direct-resj-route-a-support-and-pole-obstructions): the finite
    presentation of (C_d) (deg A = 2d, nonzero recursion pivots at both
    roots, solutions = common zeros of S_4..S_(2d)), and uniform-in-d
    exclusions by support semigroup and pole budget (b != 0 forces
    2d-1 in Gamma or m != 0 with d-1 in Gamma; gcd >= 3 support forces
    m = c = 0 and r | 2d-1; the two-monomial-plus-constant profiles;
    m = c = 0 with 2 ord_0 q > deg q; the cyclic bound 4k + r - 1 <= 2d).
    Still open: support gcd 1 or 2, m != 0 with d or 2d in Gamma, all
    of bc != 0, the cyclic m = c = 0 profiles inside (16). Both routes
    now work the same GGV-side finite system. Route A continuation
    (00f84a5, a checkpoint without checker; Opus CONDITIONAL-PASS with
    the uniform claims UNSUPPORTED; merged into the same node): the
    m != 0 all-contact exclusion (same as Route B), a reduction of the
    cyclic three-term profiles; the asserted all-d identities hold at
    the referee's finite instances only. R5-2 (Artin/different,
    24e6e39, Opus CONDITIONAL-PASS, 73-check oracle, merged as
    direct-resj-bc-nonzero-different-budget): on bc != 0 the different
    of C[y]/(D) in both presentations gives a new necessary condition at
    repeated roots (q(alpha) - alpha q'(alpha) != 0) and, for m = 0, an
    annihilating operator T for the curve V = 0 with the budget
    sum max(e_i - 2, 0) <= d + 1 - k0 (one-point support impossible);
    m != 0 untouched; squarefree D untouched. R6-2 (65468c3, Opus
    CONDITIONAL-PASS, 53-check oracle, merged as
    direct-resj-bc-nonzero-multiplicity-budget): a third-order
    annihilator on the quartic gives, for m != 0 from A | V alone, the
    budget sum max(e_i - 3, 0) <= d + 3, so bounded-support strata (at
    most s distinct roots of A) are EMPTY for d >= 3s + 4 uniformly in
    d; one-point support excluded at every d >= 3 with the char-0
    certificates; the squarefree / many-point sector is what remains
    of bc != 0. R5-1 (mixed-contact
    divisor, 6419046, Opus CONDITIONAL-PASS, 492-check oracle, merged as
    direct-resj-mixed-divisor-two-locations-excluded): on c = 0, b != 0
    every mixed divisor with exactly TWO distinct nonzero root locations
    (a contact and a noncontact root, any multiplicities) is excluded in
    both m strata at both roots for every d (exact origin orders of T,
    budgets, residue identity, Jacobi eigenvalues, an inequality
    chain); three or more locations open. Second R5-1 run (3d96dbc,
    Opus CONDITIONAL-PASS, merged into the same node): the ray class
    (one contact, all other roots on the opposite real ray) excluded
    at m = 0, the m != 0 resonant budget, and the d = 48 CONTROL: the
    local data + budgets + polynomial A do NOT imply E = 0 at large d
    (E fails only at the y^6 row), so the moment approach must use the
    higher origin rows of E (addendum sent to the round-6 lane).
    R6-1 astra run (fa57824, Opus CONDITIONAL-PASS, merged as
    direct-resj-mixed-divisor-degree-bounds-and-crt-counterfamilies):
    full-system degree bounds for arbitrary mixed divisors and, for
    every d >= 11, explicit CRT counterfamilies satisfying the
    presentation (9) + polynomial A with E != 0, so the T9 "P-rigidity"
    heuristic is FALSE at large d; nothing excluded. R6-1 duality run (438ea65,
    Opus CONDITIONAL-PASS, 69-check oracle, merged as
    direct-resj-mixed-divisor-three-location-pattern-excluded): the
    three-location pattern (simple contact + simple-A root + one regular
    root) is impossible for every multiplicity pair in both m strata
    (an identity in Q(t) against a positive-real embedding / a p-adic
    valuation); the mechanism needs exactly one regular location, so
    two or more regular roots (where the d = 48 control lives) remain. Round-7 Route B lanes (16 Sep, one joint Opus review,
    CONDITIONAL-PASS, 810-check oracle, node r7-route-b-lanes-author-
    proofs promoted at scope): on bc != 0 the real-split m = 0 sector
    and the complex collinear-root sector are EMPTY for every d; trace
    identities are mechanism obstructions only; on c = 0 the cyclic
    mixed sector (two cyclic orbits, arbitrary multiplicities,
    k = (3 ell + 1)/2, m = 0) is empty and cyclic m != 0 profiles are
    empty for every ell >= 2. OPEN: bc != 0 with m != 0 and the
    non-collinear m = 0 many-point sector; mixed c = 0 noncyclic
    profiles with >= 3 locations off the real-ray geometry. T9
    (16 Sep, t9-mixed-three-location-profiles): all 97 three-location
    profiles at d <= 7 have an EMPTY local stage once m = q(0) and
    q'(0) = 0 are imposed (the 14 Sep "local data never rigid" at
    m != 0 was an artefact of omitting them); the r5 2x2 inequality does
    not extend to three locations (real admissible zeros), the mechanism
    is kernel-vector avoidance (gcd(D2, R) = 1 per profile), no
    total-positivity structure. The CRT counterfamilies (>= 4 locations)
    stand. R5-3 (symbolic miner,
    ea47fe4, Opus CONDITIONAL-PASS, 65-check oracle, merged as
    direct-resj-miner-exact-presentation-and-b-cubed): the exact
    descending presentation of (C_d) for every d with unit divisors and
    weights (b = 0 in radical(R_(2d..4d-4)) is the target), b^2 in the
    ideal at j = 2, b^3 (not b^2) at j = 3 (exact) and j = 4, 5
    (modular), the full-row-rank cubic mechanism impossible for
    j = 7..30, a rank-two module presentation with a cubic target; no
    uniform recurrence found; first undecided case j = 6 (d = 7). R6-3
    continuation (d7e7d06, Opus CONDITIONAL-PASS, merged into the same
    node): at b = c = 0 the only solution is q = y^d, A = lambda y^(2d)
    for every d (so rad(I_d + (b,c)) = (q, c)); B_d finite over
    K_d[B, C]; the homogeneous cofactor equivalence for b^N in I_d;
    corollary: a uniform V(I_d) = {0} proves (Res_j) outright. R6-3 final
    (9feb6ed, Opus CONDITIONAL-PASS, 51-check oracle, merged as
    direct-resj-origin-support-tropical-faces-and-hilbert-fingerprint):
    tropical-face exclusions for every d >= 4 (S = {c}, or c not in S
    with 2d-1 outside the monoid of S), the Hilbert-function
    FINGERPRINT (the Froeberg expected series of the row weights
    reproduces every computed Hilbert function and predicted the d = 8
    cluster result 49/43133/468 exactly; d = 9 prediction 61/215702/1228
    pending), the growth bound g(d) >= kappa d^2/(log d)^2, the d = 3
    exception. Reviewer's structural point: the tropical route cannot
    finish alone (the grading face R w is exactly the open question);
    the uniform theorem is Koszul exactness of the rows below the socle
    weight (round-7 addendum).
    T9 (15 Sep 22:00, t9-resj-variable-powers-monomial-dichotomy-froeberg):
    the MONOMIAL DICHOTOMY (no monomial of weight <= s(d) in I_d, every
    element of weight > s(d) in it; exact at d <= 7), every variable
    power enters exactly above the socle, and the Hilbert function is
    the truncated Froeberg series STEPWISE at d = 4..9: the first d-1
    rows R_(2d..3d-2) form a regular sequence and each later row has
    maximal rank. The uniform B16 theorem is therefore exactly
    (CI_d) + (MR_d) for every d >= 4 (round-7 addendum 3).
    Round-7 (Res_j) structure lanes (16 Sep, one joint Opus review,
    CONDITIONAL-PASS, node r7-resj-structure-lanes-author-proofs promoted
    at scope): the Macaulay inverse system of I_d is exactly
    parametrized for every d >= 4 (no weight bound); the exact d = 4
    invariants (Betti (1,5,8,4), type 4, not Gorenstein); the two-layer
    degeneration in_nu(I_d) = (c^2, E_d, c J_d) for every d; the raw-row
    leading monomials are NEVER zero-dimensional, so no uniform raw-row
    Groebner recipe exists (a dead end for R8-1 route (a) in its naive
    form: the regular sequence must be exhibited after a change of
    generators, or by the Koszul/degeneration route). Nothing proves
    (CI_d) or (MR_d) at any d >= 5.
    R7-1 continuation (16 Sep 02:30, live branch at 18f01d4, ingested as
    direct-resj-ci-alone-suffices-prefix-certificates, AUTHOR PROOF):
    Proposition 1 (controller-verified, elementary): (CI_d) ALONE proves
    V(I_d) = {0} - a regular sequence of length dim R gives the Artinian
    quotient with top weight 2d^2 - 3d and b^(d-1) in J_d; (MR_d) is
    needed only for the exact Hilbert function. So THE B16 theorem is
    now the single statement (CI_d): R_(2d), ..., R_(3d-2) is a regular
    sequence for every d >= 4, both roots (exact at d = 4, 5 in char 0;
    d <= 7 mod p). A comparison CI model L_d with the same weights exists
    for every d, but no graded automorphism carries it to the actual
    prefix (d = 4), so the bridge must be a height/specialization
    argument on the rows themselves.
    Round 7 ingested (15 Sep 23:30): twenty-two worker branches merged
    as AUTHOR PROOF records under seven umbrella nodes
    (r7-resj-structure-lanes-author-proofs, r7-route-b-lanes-author-proofs,
    r7-h9-lanes-author-proofs, r7-h10-lanes-author-proofs,
    r7-h9-h10-joint-dichotomy-author-proofs,
    r7-jc2-universal-bridge-author-proofs,
    r7-alpha1-completion-author-proofs); every terminal claim is OPEN in
    its own note; five Opus referees are on the substantive claims (the
    third H5 family n = 3m-1 excluded, three notes; the all-d apolarity
    transfer and Groebner row obstruction; the JC2 bridge repairing U1's
    opposite endpoint; the H9 nonprimitive termination; the Route B
    round-7 exclusions). Three delivered checkers FAIL on main
    (check_r6_mixed_moment-sol.py, check_r7_h9_h10_positive_defect.py,
    check_r6_h10_two_endpoints.py) and are not gated. Two lanes still
    working: R7-1 finite colength and the GGV global divisor/connection
    lane; the other branches are deleted after ingestion.
    T9 (evening, t9-route-b-sector-cas-fixed-d): by char-0 msolve both
    open sectors are EMPTY at every fixed d computed (c = 0: d = 5..8
    at m = 0, d = 5..7 at m != 0; bc != 0: d = 3..7 both strata, d = 8
    at m = 0; d = 8, m != 0 on acluster), both roots; the profile
    cascade shows the local contact data are never rigid and the
    polynomiality of A = C/(4R) decides every finished profile; no
    d-only contradiction from the different (the two presentations
    are the same algebra). So (Res_j) holds through j = 7 by exact
    fixed computations (j <= 5 with j = 4, 5 cofactors pending);
    the uniform statement is what is left.
    T9 (15 Sep, t9-resj-ideal-primary-socle-weights): on the miner's
    exact presentation the residual ideal I_d is (q,c)-PRIMARY of finite
    colength at d = 4..7 (socle weights 14, 21, 30, 39; the counting
    bound s(d) >= g(d) is exact for every d), so the least N with
    b^N in I_d is 3, 3, 3, 4 and grows without bound: the b^3 pattern
    breaks at d = 7 and no fixed-exponent uniform certificate exists;
    (Res_6) at d = 7 is exact (b^4 in I_7). The uniform theorem to aim
    at is therefore "the weighted-homogeneous rows have only the
    trivial common zero" (finite colength), not a module membership
    with fixed exponent (addendum to the round-6 lanes). Round-4 prompts on slopbox target exactly these two
    sectors and the H9/H10/H5 first gaps.
    Handoff to max (chris, 14 Sep 11:00, replaces 10:35): the d=4 chart
    has degrees 16m, 16n (the gcd=16 corner). Two independent routes
    (family replay, general-m endgame), both reviewed and on `main`,
    stop on (2j+1,3j+1). T10: n=4 first (the family member), n=5,7 only
    as uniformity controls. H2(i) is now on chris (worker ladders on
    (5,7) and uniform in j); if you want a share, take the Lean track of
    section 5 (the moment identities and triple root are frozen and
    PROVED HERE; the residue lemma is on algebraic-analysis main) and the
    Python replays. Every r-collapse draft must pass the Abhyankar
    weight-(1,0) control (AGENTS.md). Your two graph nodes on `max` are
    UNFROZEN in the new gate; freeze them (`python3 scripts/gate.py
    --freeze`) in the chunk that brings them to `main`.
    General m at d=4. State on 14 September, 04:40:
    (i) r-collapse (deg_r F=m in the shifted chart): PROVED HERE for
        every coprime (m,n), m>=2 (14 Sep 19:50): the cone cut lemma and
        the invariant rho(E) reduce it to Lemma P at the three squarefree
        weights (direct-h2i-rcollapse-cone-reduction), and Lemma P is
        proved by the complete-resonance subtraction in C(v)((s^-1))
        leaving the source -a kappa, i.e. the ODE (S) with no polynomial
        solution (direct-h2i-rcollapse-uniform-d4); the audited m=2,
        (3,4), (3,5) cases are re-proved. H2(i) is closed on paper.
    (ii) the endgame under r-collapse: PROVED for every n>3 coprime to 3
        at m=3 (uniform, audited) and the all-m integrability and triple
        root are PROVED (`finite-moment-coordinates-all-m.md`, audited);
        general m: leading order AUTHOR PROOF off the residual set R
        (Status above, review running); on R the equality-order endgame
        (the analogue of the m=3, n=4 section 5) is the open step.
    Exit: (i) DONE; (ii) on the family: (Res_j) for all j (= B2 at
    d = j+1 by the reviewed dictionary); with the audited bridge lemma
    this is B>20.
H3. Owner: chris, now (no run data).
    Status (chris, 14 Sep 10:35; replaces 09:40): Sonnet attempt
    CONDITIONAL, review FAIL: the claim that row 1 forces kappa/M^2 to
    have a rational primitive for every b is false for b != 3 (the s^1
    coefficient of J_{s,w} is -kappa (b-2)(Mw-T0)^{b-3}/M^{b-1}); accepted
    in full: the single-root theorem (a polynomial M of any degree with a
    rational primitive of 1/M^2 has one distinct root, W = S M^2
    argument; it subsumes the cubic triple root), the determinant-one
    chain rule lemmas, the shifted Jacobian target -kappa (r+w)^{b-2},
    and the row count max(m-1, b-1) (rows above the residual boundary
    for b > m are inhomogeneous high rows). Also found: deg M = b, not
    a+b (the packet was wrong); for a > 1 the top forms are functions of
    M(w) r^a and the naive Jacobian identity holds identically. Opus
    (12:55): reviewed CONDITIONAL-PASS, integrated as PROVED HERE for
    R5(i)-(iii) at its scope (`h3-uniform-corner-residual-opus-20260914.md`,
    direct-h3-corner-residual-uniform): the residue obstruction is m- and
    b-uniform through the top moment j = b-1 (A_{b-1}' = -kappa/M^{b-1},
    A_j' = 0 for j >= b), the single-root theorem for 1/M^q gives
    M = c (w-alpha)^b for every corner, the row system has max(m-1, b-1)
    rows with b-m coefficient ODEs above the moments when b > m; no
    bridge from the roots of M to the GGV source-face tables exists.
    OPEN: emptiness per corner (the cascade with the new sources, needs
    r-collapse per corner, which is H2(i)'s uniform problem again); the
    a > 1 shape is descriptive only.
    The residual theorem in corner terms: replace the specific form
    r(r-lambda w)^3 by the corner data (face multiplicity pattern, weights,
    descent) so that R5 holds for every alpha=1 chart at once. Inputs: T2,
    T4 of section 4; the reason found in H1 (polynomiality in r of a forced
    coefficient function against an ODE-type constraint) is the candidate
    invariant.
H4. Owner: uniform statement chris, now (no run data); the thirteen
    Delta=3 charts max via T3, after its packages.
    Status (chris, 14 Sep 10:35; replaces 09:40): Sonnet attempt OPEN,
    review FAIL: the chart coefficient C(y) = y^beta was assumed (the
    Delta=3 note allows any monic C, x = (r w^beta - Bt(w))/Ct(w)), and
    the descent ring of the shifted chart is C[x,y] cap C[r,w], at d=4 the
    ring A = C[r, rw, w(c+rw), w^2(c+rw)] of descent-versus-boundary-cusp,
    not the monomial semigroup (P = x pulls back to c w^2 + r w^3).
    Accepted: the semigroup theorem for pure monomial charts including
    C-fold covers, and the integral-closure transfer lemma under
    v(x), v(R) >= 0. Opus (10:40): AUTHOR PROOF for the ring, review
    running: C[x,y] cap C[r,w,w^-1] = C[x C_0(y), y] with C = y^mu C_0,
    C_0(0) != 0, the w-adic valuation monomial with weights (mu,1) in
    x' = r u^mu, u = 1/y; the descent ring A = C[g_0..g_mu] with
    g_k = r w^k - [w^k B(1/w)]_{>=0} (at d=4 exactly the cusp note's A;
    P = x is g_3), not a semigroup algebra; a Keller pair descends only
    if C(y) = y^beta (C_0 divides kappa), which is audited for g >= 2 and
    at d=4 but not for alpha=1, g=1 beyond d=4: that is H4's first gap
    as a blocker, now a corner-theory (R2/H6) question, with the
    dichotomy pure edge or Laurent chart (H5 type); alpha > 1 stated as
    the Laurent system in C[S cap {j >= -3p/2}], g=2, even p. Review
    (12:00) FAIL on citation scope only (Theorems 1-3 and Proposition 4
    judged proved in full): the delta-three premise was unaudited (now
    audited at face scope, 12:20), the g=1 stratum was misread (the
    reviewer derives C = y^beta at h = 1 from the horizontal-corner ODE,
    which would close the blocker-level gap), two wording errors in
    section 7. Repaired (Opus) and re-reviewed 13:05: FAIL on two
    sentences of wording only, corrected at integration; Theorems 1-3,
    Proposition 4 and the new Lemma 6 (Kummer degree h = 1 forces
    C = y^beta) judged proved in full: integrated as PROVED HERE at scope
    (direct-h4-descent-ring-adapted-chart). H4 as a blocker: CONDITIONAL
    on excluding the alpha=1, g=1 strata beyond d=4 with Kummer degree
    1 < h < p, h | gcd(p,q) (C(y) != y^beta there is not excluded; the
    h = p family of the horizontal-corner note satisfies the ODE): a
    corner-theory question, handed to H6 uniform (R2). No Fable run.
    Descent in every adapted chart, general statement (T3 is the
    mechanical part).
    Status (chris, 14 Sep evening): the POST-B16 uniform alpha=1
    r-collapse is PROVED HERE, reviewed PASS by Opus (own exact oracle,
    every arrow of the seven-step audit re-derived): for every b >= 3,
    2 <= m < n coprime, b <= m+n, ordinary tops (eps r w^b)^m,
    (eps r w^b)^n and complete Jacobian -kappa (r+w)^(b-2), deg_r F = m
    (`alpha1-r-collapse-weighted-lattice-20260914.md`, external GPT-5.6
    Sol session, delivered as an additions-only patch on
    `feature/alpha1-r-collapse-gpt56sol-20260914`, node
    direct-alpha1-rcollapse-uniform-all-b). At b = 3 it is a third proof
    of A3 (Lemma P at the three weights). The chart interface is
    conditional on H4 Theorem 2 at its reviewed scope (C(y) = y^b), so
    the H4 blocker above is unchanged; the polynomial submachine now has
    its pole lemma for every alpha=1 chart of every depth b.
    Status (chris, 14 Sep 23:00, R4-6): the all-b endgame after
    r-collapse (Astra, e529945, Opus CONDITIONAL-PASS, 45-check oracle,
    merged as direct-alpha1-all-b-leading-order-labels): the uniform
    valuation theorem in both regimes, the central orders, the exact
    affine label classification m = KQ + a, n = LQ + c with
    P | b(b-1) - 1 (finitely many label types per b, Q free; b = 3
    gives exactly (2Q+1, 3Q+1)), the leading-order profile system and
    the exact completion system (8.1)-(8.2). Residual emptiness at any
    b OPEN: at b = 3 it is (Res_j); at general b the completion system
    on each label type. The polynomial alpha=1 submachine is now an
    arithmetic/profile problem at every depth.
H5. Owner: (i) chris (claimed 14 Sep 11:35 from max, not started there;
    T4(a) is subsumed while the packet runs); the solving of any d=6
    finite system (msolve) chris.
    Status (chris, 14 Sep 11:35): one external frontier-model worker on
    the packet `research/general-pq-carry-20260911/packets/h5-laurent-d6.md`
    (R4/R5 as a finite Laurent system at the first live (3,5) corner,
    d=6, smallest case (2,3) decided); reviewed by GPT Luna before
    integration; nobody else starts H5 or T4(a) while this line stands.
    Status (chris, 14 Sep 15:05): delivered on
    `origin/worker/h5-laurent-d6-astra-20260914` (67e83e8; reviewed
    CONDITIONAL-PASS 16:20, integrated, branch deleted):
    the complete finite Laurent system at (2,3), d=6, with both endpoint
    faces and the original support, the negative G-block eliminated by
    an exact 64-pivot triangular elimination to eight endpoint constants,
    18 residual Laurent rows/moments (nonpositive indices included, the
    fractional powers are F^{k/(3m)}), the moment pairing complete and
    triangular; the first residue obstruction I_1' = kappa/sqrt(B) has a
    rational primitive on the quadratic cover; the (2,3) decision OPEN.
    Next H5 packet after review: solve the 18-row residual system, do
    not rebuild it: `packets/u3-h5-solve-23.md`, claimed 15:40 for a
    frontier worker; delivered and reviewed CONDITIONAL-PASS 21:55
    (direct-u3-h5-residual-23-necessary-conditions: coupled two-ended
    resonances, a strict first pole cut, (u-lambda)^16 | f_11, five
    source-period constraints; the decision OPEN in the nonunit-b
    strata); the decision itself: `packets/r3-h5-decide-23.md`, ready to
    start. Evening: the H9 worker's calibration (reviewed, node
    direct-h9-source-face-theorem-and-cone-bound) sharpens the cut to
    ord_delta f_11 in {26, 27, 28}; the H5 decision worker (live branch,
    640f4a1, in review) claims exactly 27; the H10 worker (live branch,
    c406812, in review) claims two surviving slope labels at (2,3).
    Ledger to reconcile at integration: U3 >= 16, H9 26..28, H5 = 27,
    H10's labels; all under the same support hypothesis.
    Status (chris, 14 Sep evening, round 3): the H5 decision worker
    (Astra, live branch `worker/r3-h5-decide-23-gpt-6-astra-pro-20260914`,
    reviewed at d94af78) Opus CONDITIONAL-PASS (65-check oracle);
    integrated as direct-h5-decide-23-low-strata-exclusion: the strata
    q = 0, 1 are empty for c lambda kappa != 0, so (u-lambda)^17 | f_11
    (f_11 = u^6 (u-lambda)^17 H_11, deg H_11 = 11), plus the
    regular-multiplier criterion and the Jacobian-zero controls that
    locate the exclusion at the sourced prefix. OPEN: q = 2..13. The
    worker's newer tip (640f4a1) passed a second Opus delta review
    (41-check oracle, CONDITIONAL-PASS) and is merged: the source-weight
    Newton polygon is unique ((12,30) -> (2,0), slope 3), hence
    ord_(u-lambda)(f_11) = 27 EXACTLY, f_11 = u^6 (u-lambda)^27 (A u + B0),
    and the decision is the single b-order-12 stratum with all rows,
    periods and endpoint constants retained. Reconciled ledger: U3 >= 16
    -> old H5 >= 17 -> H9 {26,27,28} -> H5 = 27; H10's 23 labels reduce
    to (3,1) under every cut; all under the same support hypothesis.
    Round-4 prompt: decide the order-27 stratum (the face admits an
    angular source solution, so the rows, periods and endpoints must be
    used, not the face alone).
    Status (chris, 14 Sep 22:40): H5 CLOSED at the fixed scope. The
    worker's tip 11f9888 ("complete the fixed marked (2,3), d=6
    emptiness argument") passed a third independent Opus review
    (CONDITIONAL-PASS on the inherited specification (H1)-(H2) only;
    58-check oracle, independent enumerator of the Newton-recursion
    states): the first live alpha > 1 corner has NO solution with
    kappa != 0, by the marked local Newton recursion with the source
    equation, the lattice test and the recursion exits; the argument
    needs neither the exact order 27, the endpoint constants nor the
    periods, so every stratum and multiplicity is covered. Integrated
    as direct-h5-laurent-23-d6-emptiness. Conditional on the H5
    coverage/rescaling input and U1's normal form; nothing universal.
    The T9 finite system below is now a control (a char-0 [-1] confirms).
    Status (chris, 14 Sep 22:05, T9): the stratum is now an exact finite
    system on main (t9-h5-order27-finite-system): 414 variables, 1005
    generators after exact linear elimination (rows t = -15..28, five
    periods, lambda = c = 1 by torus action, kappa != 0); local msolve
    mod p timed out at 10 min in the first degree-3 F4 round; cluster
    msolve jobs 21750572 (p = 32003), 2720052 (p = 1073741789), 21750573
    (char 0), 12 h / 300 GB, running; liftstd script prepared. A
    timeout is expected; then a smarter reduction (period pivots P_3..P_6
    raise degrees to 6) or the conceptual argument of the H5 worker.
    alpha>1. Tested on the Type II (3,5) chart
    (`alpha-greater-than-one-cover-chart-test.md`): on the cyclic cover the
    chart has J=-3 kappa w and a Z/3 symmetry but the effective root is
    polar (ord_w F=-3p/2), so F,G are Laurent and there is no polynomial
    descent; the toric chart is Laurent as well. H5 is therefore: extend
    R4/R5 to finite LAURENT systems (the pole-cleared weighted equation with
    Euler corrections of the external note), starting with the first LIVE
    (3,5) corner: d=6, A_0=(18,30), A_0'=(3,0), direction (2,-1),
    R=x^3(xy^2-lambda)^15, cover leading form U^3(U-lambda V)^15 (the d=4
    corner (12,20) and its (2,3) Laurent systems are excluded by GGV's
    weight-(2,-1) transfer, review of 14 September; rule: a (2,-1)
    direction is never terminal without that transfer). Shape of the
    computation: for fixed F the negative rows of G are a linear absorbing
    block; eliminate them and keep only the connection between the
    top-end resonances F^(-i/4) and the polar-face data, with kappa!=0 as
    the affine forcing; the dual residue form omega_F=w dr/F_w on the
    fibres is the geometric version. Exit: the residual negative rows
    eliminated to a contradiction or a solution.
H6. Owner: per family max via T2, after its packages; the uniform
    version chris, with H3.
    Status (chris, 14 Sep 11:50): one external frontier-model worker on
    the packet `packets/h6-uniform-coverage.md` (uniform bridge lemma for
    every GGV starting corner by tracked coordinates, the corner data
    beyond B=16, the reduction of the unrestricted statement to the
    union over corners); reviewed by GPT Luna before integration; nobody
    else starts H6 uniform while this line stands. T2 (chris, Sonnet)
    continues per family and feeds it.
    Status (chris, 14 Sep 15:05): delivered on
    `origin/worker/h6-uniform-coverage-astra-20260914` (9801af7; reviewed
    CONDITIONAL-PASS 16:20, integrated, branch deleted): CONDITIONAL for the bridge into the existing narrow charts
    (obligations CD(N,c): the successor/upper-face/highest-coefficient
    data beyond B=16, where Corollary 7.13's step v_(1,1)(m A0) = 16m is
    B=16-specific; ADAPT(c): the transport into the narrow R4/R5 chart
    with descent), AUTHOR PROOF for a uniform necessary corner envelope
    per B and an explicit corner-normal marked Laurent atlas covering
    every corner, with the implication "emptiness of all marked Laurent
    systems => unrestricted JC2" quantified. Candidate universal
    architecture: R4/R5 on the marked Laurent atlas (H5 d=6 as
    calibration) instead of CD/ADAPT per corner.
    Coverage per chart family (the bridge lemma redone for each family).
H7. Fallback only if H3 or H5 fail: the universal producers G0/G1
    (section 7). G1: the character-localization obstruction record
    (outcome C, reviewed CONDITIONAL-PASS 16:20, integrated as
    obstruction-g1-character-localization from
    `backup/g1-character-derham-20260914`); not reopened without a
    representative-sensitive mechanism. Second record (14 Sep, evening):
    the common-Q-fibre trace factorization from
    `feature/g1-global-common-q-fibre-20260914` (external GPT session)
    reviewed by Opus CONDITIONAL-PASS at the negative scope (trace
    factorization and vacuous polar class proved; the two FALSE-AS-STATED
    arrows are only UNSUPPORTED); integrated as
    obstruction-g1-common-q-fibre-trace-factorization. Branch kept.
    G0 (14 Sep, evening): the Keller normal-jet obstruction from
    `feature/g0-keller-normal-jet-obstruction-20260914` (external GPT
    session) reviewed by Opus CONDITIONAL-PASS with four label repairs
    (the all-r thickening certificate is true, proof supplied by the
    reviewer; section 8's last sentence OPEN; the 'Abhyankar' control is
    the automorphism x + y^3, y + P^2; the Astra sources are AUTHOR
    PROOF, quoted); integrated as obstruction-g0-keller-normal-jet, a
    blacklist entry (no existing G0 record used the refuted mechanism).
    Branch kept.
H8. Owner: chris (frontier worker, packet `packets/u1-universal-laurent-r4.md`).
    Status (chris, 14 Sep 15:40): claimed; the universal marked-Laurent
    normal form on H6's atlas; nobody else starts it while this stands.
H9. Owner: chris (frontier worker, packet `packets/u2-universal-pole-lemma.md`).
    Status (chris, 14 Sep 15:40): claimed; the universal pole lemma; the
    d=4 family instance is A3 (two workers on Lemma P now); the universal
    worker builds on their notes, does not duplicate them.
    Status (chris, 14 Sep evening, round 3): the H9 worker (Astra, live
    branch `worker/r3-h9-universal-pole-lemma-gpt-6-astra-pro-20260914`,
    reviewed at b52b54d) delivered and Opus reviewed CONDITIONAL-PASS
    (42-check oracle); integrated as
    direct-h9-source-face-theorem-and-cone-bound: the complete
    source-face theorem with polynomial angular sources (Theorem 1), the
    uniform local cone bound theta <= max(1, e/S, (p+2)e/S - 1) from
    corner data alone (Theorem 2), and at H5 the cut ord_delta f_11 in
    {26, 27, 28} with first slopes {4, 3, 8/3, 13/5}. H9 itself OPEN: the
    consumer AS(c;E_-) is a hypothesis, and the source test alone cannot
    witness it (starting weight source-soluble on every corner); the
    opposite endpoint is still a datum. Round-4 prompt: construct the
    witness weight from the endpoint data (or derive E_-), not from the
    source test.
    Status (chris, 14 Sep 21:30, reconnaissance): the controller's
    Newton-fan enumeration (t9-h9-newton-fan-detecting-weight-recon,
    exact, unreviewed) shows AS(c;E_-) in its F-only form is NOT
    witnessable even at d=4: the source test fails only on the (2,1)
    ray at K = m (the Lemma P face), while descent linear algebra
    exhibits noncollapsed candidates with K != m whose only positive
    exposed weight passes the test; the reviewed d=4 proofs exclude
    them by the cut lemma's H = Q^m step (G's top form, gcd(m,n) = 1),
    which Theorem 1 does not use. At H5 order 27 no exposed weight
    fails for every face. Steer sent to the H9 worker: the detecting
    mechanism must combine F and G (H = Q^m), i.e. reformulate AS.
    Status (chris, 14 Sep 23:10): the worker's tip 7864f4e (source-
    residue classification; at H5 the four source-soluble first-edge
    faces, order exactly 27) passed a second Opus delta review
    (CONDITIONAL-PASS, 60 checks) and is merged into the H9 node; it
    is a classification, not an exclusion, and leaves the FIRST GAP
    (AS as a hypothesis) unchanged. H9 OPEN; the F-only formulation is
    dead by the reconnaissance; the F+G mechanism is the next attempt.
    Status (chris, 15 Sep 12:00): the worker's route-(b) sections 9-12
    (recovered from a corrupted staged delivery; checker suffix not
    recoverable) passed a third Opus review (CONDITIONAL-PASS, 27
    checks) and are merged: Theorem 5, the simple-root source gap for
    every W and coprime (m,n) (a universal obstruction on the complete
    pair); the exit graphs uniform in (m,n) at the H5 shape; Theorem 6,
    a second independent proof of the H5 emptiness with fewer
    hypotheses; Theorem 7, at the H5 shape every kappa != 0 solution
    satisfies n = 4m-1, 2n = 5m-1 or n = 3m-1 (necessary conditions; the
    "exceptional families" of the external summary live HERE, not in
    H10); section 12.2 specifies the finite probes at (2,5), (2,7),
    (3,7), which the T9 lane is building. H9 itself OPEN: no Theorem-5
    germ or exit graph is constructed for a general marked corner.
    Status (chris, 16 Sep 01:00): the round-7 H9 lanes (six notes,
    astra and sol) passed one joint Opus review (CONDITIONAL-PASS,
    34-check oracle) at GENERAL-CORNER scope: strict-gap first edges of
    slope > max(1, e/W) are impossible at a primitive vertex (Theorem
    14, sharp for every r >= 2); at positive defect every nonabsorbable
    fractional first edge TERMINATES in finitely many steps at a source
    contact (two independent proofs); the contacts form a finite Belyi
    catalogue (gcd(W,E) | D <= p, D | Z) with a (coordinate, unit)
    normal form and the divisor cut (no contact for gcd(W,E) > p, p = 0,
    or p = 1 unless D = 1). H9 OPEN exactly at: (1) no catalogue contact
    is the face of an actual pair carrying the H6 marks and the endpoint
    E_-; (2) the un-entered sectors Z <= 0 and, for p >= 1, first-edge
    slope <= 1. Round-8 prompt R8-5 is on exactly this.
H10. Owner: chris (frontier worker, packet `packets/u5-universal-endgame.md`,
    to start after H8's note is on main).
    Status (chris, 14 Sep 15:40): claimed, not started.
    Status (chris, 14 Sep evening, round 3): the H10 worker (Astra, live
    branch `worker/r3-h10-universal-endgame-gpt-6-astra-pro-20260914`,
    reviewed at 78dd508) delivered and Opus reviewed CONDITIONAL-PASS
    (19-check oracle from definitions); integrated as
    direct-h10-top-primitive-leading-branches-equality-operator: the
    automatic top primitive on every H6 corner (Theorem 1), the moment
    bound with its equality case, the exact leading alternatives at a
    finite root (critical and common-power branches), the equality-order
    step as an exact finite operator with the factorization (16a), the
    local obstruction at ratio (2,3) with a simple root (Theorem 5), and
    at H5 (2,3): critical branch excluded, four exclusions, 23 labels
    left, all with E0 > 4D; section 6 identifies the d=4 specialization
    with (Res_j). H10 OPEN: E0 > 4D on every surviving label, general
    (m,n), repeated roots, the nonlinear earlier-order sum, the shared
    infinity equation (18). The worker's newer tip (c406812) passed a
    second Opus delta review (CONDITIONAL-PASS, the referee supplying
    the proof of the global primitive) and is merged, with the 78dd508
    note and checker kept as `-v1` files because the newer tip deletes
    Theorems 4-5 and Corollary 6 while citing them: the GLOBAL
    polynomial source primitive on every common-power branch with
    theta > 0, the character congruence deg C = a mod q, 28 labels ->
    four ((3,1), (4,1), (8,3), (13,5)) uniformly in coprime (m,n), and
    with v1's Corollary 6 two labels at (2,3); slope-4 primitives
    classified (order 26 exactly), slope 3 partly. Consistent with H9
    and with H5's exact 27 (stronger). Round-4 prompt: impose the rows,
    periods, negative block and the infinity equation on the two (2,3)
    branches, then the uniform corner statement; restore or re-cite the
    deleted theorems.
    Status (chris, 14 Sep 22:50): tip a03d83f passed a third Opus
    review (CONDITIONAL-PASS; provenance repaired; 17-check oracle) and
    is merged: the corrected zero/degree alternatives (Theorem 7), the
    parameter-free constant-source Newton graph uniform in coprime
    (m,n) at a = 1 (Theorem 8, necessity only), the finite graph with
    its single terminal path of slope 3 and the h5 != 0 certificate
    (Corollary 9: at (2,3) one label, (3,1)), the F-only period
    elimination (Theorem 10). H10 OPEN: nothing after Corollary 9
    imposes G, the 18 rows, the 17 constants or the infinity equation;
    at (2,3) that joint system is now closed by H5 (22:40); the
    universal statement needs a > 1 corners with the resonant
    alternative, corner coverage, and H9 itself.
    Status (chris, 15 Sep 11:30): tip 0374360 ("all-order primitive
    tower and finite reconstruction") passed a fourth Opus review
    (CONDITIONAL-PASS, 15 checks) and is merged: an F-only necessary
    tower valid on every corner (a > 1 included), a vacuous first
    post-source test, F-data passing all periods, and a reformulation of
    the complete membership problem. No exceptional-family statement
    (n = 4m-1 / 2n = 5m-1) exists in any H10 note (they are H9's
    (R4.9), Theorem 7); the H10 gap is unchanged: impose G, the
    negative block and the shared infinity equation on the atlas
    (two-endpoint compatibility, round-6 prompt R6-4).
    Status (chris, 15 Sep 15:00, R6-4): the astra two-endpoint note
    (bd86a12, Opus CONDITIONAL-PASS, 81-check oracle, merged as
    direct-h10-two-endpoint-windows-force-constant-jacobian): at the H5
    shape for every coprime (m,n), the two homogeneous endpoint windows
    plus polynomial descent force a CONSTANT Jacobian, so universal H10
    at that shape is the FINITE compatibility problem: the exact system
    (18) (both faces with the same H and c, both windows, kappa != 0)
    must be empty on each (R4.9) family. Its emptiness is OPEN (nothing
    computed); the every-corner version is unsupported. Round-7 prompt
    R7-5; the T9 probes (2,5), (2,7), (3,7) are the calibration.
    T9 (15 Sep 21:00, t9-h10-r49-family-probe-systems): the three
    (R4.10) probe systems are built and exported (after exact linear
    elimination 1894/3602, 3511/6030, 3907/7583 variables/generators);
    msolve 0.10.1 cannot parse them (int32 exponent index overflows
    above 2^31 terms x variables; found and measured by the helper),
    so only the (2,5) edge system is running (acluster 21750745/47,
    scluster 2751308, 12 h); the corners need a 64-bit msolve build or
    another engine (next T9 item).
    Status (chris, 16 Sep 01:30, T9): DONE - msolve forked
    (itpplasma/msolve, branch int64-exponent-index; 4 files, the
    int32 exponent/term indexing widened to int64), tested against
    stock on six systems and on a synthetic input above 2^31 entries,
    built with -O3 -march=native on both clusters as msolve-int64;
    every corner and edge probe is now running (acluster 21750764-66,
    21750768, 21750770; scluster 2756204/236/366/575, 2756890 pending
    for a whole node), 24 h.
    Status (chris, 16 Sep 00:30): FAMILY C CLOSED at the H5 shape. The
    three round-7 notes claiming n = 3m-1 empty passed one joint Opus
    review (CONDITIONAL-PASS, 25-check oracle; two independent agreeing
    mechanisms: the W = 1, p = 2 germ forces n = m+1, and the (3,5)->(2,3)
    edge cannot carry the source), integrated as
    direct-h10-h5-shape-family-c-excluded. The surplus-index theorem and
    the positive-defect machine are NOT proved (unsupported step; failing
    checker). H10 at the H5 shape is now families A (n = 4m-1) and B
    (2n = 5m-1) only (round-8 prompt R8-6).
    Status (chris, 15 Sep 14:00): the worker's tip 8f7ae15 ("uniform
    H5 exclusion outside two degree families", a connector checkpoint
    without checker) reviewed FAIL by Opus (18-check oracle): the only
    verifiable content restates H9's (R4.6)/(R4.9); the removal of the
    third family n = 3m-1 by an "inner recursion" has no definition,
    no equation and no checker anywhere; NOT merged (review kept as
    controller-uniform/reviews/r3-h10-universal-endgame-astra-opus-5-FAIL.md,
    branch archived as a tag). H9 Theorem 7's three families stand.

## 4. Technical work packages (owner per item)

Each package is mechanical and verifiable; none proves new mathematics;
each ends with a note, a checker, and a graph node at its evidence class.
Nothing here changes a status of section 2. Alignment with the goal: T9
and T10 feed H2, T3 feeds H4, T4 feeds H5, T2 feeds H6; T1 and T11 keep
the audited results reproducible. Default owners follow the branches
paragraph: max takes, with parallel agents, T10 and the Lean track of
section 5 in parallel (the stable prefix now), then T4, T3, T2, T11, T1
(Python replays), T7, then its blocker steps H2(i), H5(i), H4 per chart,
H6 per family, and the heavy computer-algebra runs last; chris takes
T9, the msolve parts of T1 and T4, the blocker steps H2(ii), H3, H4
uniform, H6 uniform, and F-D onward once H2 and H3 land.
Updated 14 September, 10:35.

T1. Owner: chris (Python replays claimed 15:05 from max, run on the
    clusters as the second machine; Sonnet package); msolve replay chris.
    Certificate replays on a second machine: `solve_chart_system_two_three.py
    --all`, `solve_chart_system_two_five_seven.py --all`,
    `check_uniform_two_n_emptiness.py`, the two m=3 author-proof checkers
    (`check_m3n4_weighted_certificate.py`, `check_finite_moment_coordinates.py`)
    and the collapsed m=3 systems (`controller-uniform/collapsed_endgame_m3.py n`
    then msolve, expect [-1] for n=4,5); record digests, versions and times
    in `chris-wave-independent-reviews-20260913.md`.
    msolve part DELIVERED 14 September (chris): fresh files from the T9
    converter, char 0 and 32003, solving mode and `-g 2`; all eight runs
    give the unit ideal; 6.45/6.70/5.77/6.63 s at (3,4) and
    660.66/618.34/651.55/603.13 s at (3,5), so only (3,4) is a
    seconds-long run; digests, command lines and times in
    `chris-wave-independent-reviews-20260913.md` section "Technical
    package T9 and the T1 msolve replays". Python replays DONE 14 Sep
    16:40 (chris, Sonnet package, on acluster: identical results,
    `t1-python-replays-cluster-sonnet-20260914.md`, node
    t1-python-replays-cluster). T1 closed.
T2. DONE to coordinate sum 40, 14 Sep 17:30 (chris, Sonnet package,
    reviewed: 108 necessary rows over 49 tops on the coded domain,
    t2-corner-tables-coordinate-sum-40); above 40 open, no realizability.
    GGV corner tables beyond Table 2. Delivered and reviewed (PASS; the
    (3,5) d-range is settled: d=3,4,5 excluded, d=6 first survivor).
    Remaining: extend to coordinate sum 40, one SymPy certificate per row,
    both branches kept where they occur.
T3. DONE at conditional scope 14 Sep 18:35 (chris; Sonnet, escalated
    to Opus, reviewed CONDITIONAL-PASS: t3-delta3-descent-per-chart):
    C(y) = y^4 on every alpha=1 stratum except (1,II, h=1) and (2,A,
    h=1); descent conditional on v_0(R) >= 0 at Delta=3, beta=4, g>=2
    (open everywhere) and the two g=1 strata open (H4's 1 < h_K < p).
    Follow-up for the polynomial submachine: prove or refute v_0(R) >= 0
    at Delta=3; for the universal route it is moot (H8-H10).
    Descent per chart (feeds H4). For the thirteen Delta=3 types with
    alpha=1 (`delta-three-maximal-face-classification.md`) prove
    polynomiality of the literal transforms in the chart (D,1/y) following
    `g2-delta2-higher-root-reduction.md` section 5.
T4. Owner: chris. (b) DONE 14 Sep 17:50 (Sonnet package, repaired
    once, reviewed CONDITIONAL-PASS: t4b-chart-polygon-14-15, conditional
    on descent, the single-root branch and the lower-corner support
    inequalities; the second lower-edge forcing computation open); (a)
    subsumed by the H5 packet while its Status line stands (14 Sep).
    Finite systems for the next charts (feeds H5 and H3). (a) The (3,5)
    chart at its first live corner d=6, A_0=(18,30), R=x^3(xy^2-lambda)^15:
    build the finite LAURENT system in the symplectic chart u=xy^2, v=1/y
    (J_{u,v}=-kappa, original polynomiality is exactly the support
    condition i>=0, j<=2i on u^i v^j, plus the corner polygon), smallest
    (m,n)=(2,3); record rows, parameter counts and the polar face; no
    exclusion claimed. (b) The analogue of `chart-polygon-consequences.md`
    for (1,4) and (1,5): chart total degree equals the corner weight,
    leading forms from T2, w-depths, row bounds, forced slices; smallest
    (m,n) system explicitly.
T5. Formal-ready extraction. DELIVERED (Opus, 14 September):
    `formal/identities/` holds the (2,3), (2,5), (2,7) certificates as 218
    ring identities with dependency chains and Lean sketches, verified by
    expansion; 26 side conditions listed. Gate F resolved F-B as dropped;
    nothing enters jc2-formal yet.
T6. Literature. DELIVERED (Opus, 14 September): monomial Jacobians and
    fractional-power tails, recorded in
    `literature-monomial-jacobian-20260914.md`; chart endgame prior art
    (r-collapse, triple root, residue identity, GGV's B=16 ODE) in
    `prior-art-chart-endgame-20260914.md` with checker: no published
    r-collapse or corner emptiness, gcd=16 is GGV's own open conjecture,
    the Abhyankar weight-(1,0) control is now in the hostile-control list.
    Open reads: Zoladek 2008 sections 4.10-4.12 (flawed per GGV), Moh 1983
    section 6, the August 2026 `dcposch/jc2-lean` (72,108) artifact.
    Source corrections found 14 September (Opus ODE note, in review; use
    only after integration): GGV 2013 section 3.4's "S - mu2 y/6 is a
    square" condition is tautological as printed (S = q1^2/4 + mu2 y/6);
    the section 3.1 example satisfies (3.8) with mu0 = 2, not 1; the
    printed third initial condition mu3 A''(0) = -6 mu1 - 2 mu3 q1''(0)
    is over-constrained, polynomiality of p0' gives mu3 A''(0) = -6 mu1;
    GGV's unproved "mu1 = mu2 = 0 implies mu0 = 0" follows from the
    residue identity at the y^3 resonance. GGHV 2022 Theorem 2.1 credits
    (3,4) and (5,7) at gcd 16 as excluded (max degree < 125).
T7. DONE 14 Sep 17:30 (chris, Sonnet package, reviewed:
    t7-cusp-boundary-controls). Controls. Port the x=0 boundary gcd identity and the
    blacklisted
    transfer from the cusp-only attempts as controls into the chris notes;
    keep evidence classes.
T8. Owner: the merging lane. Maintenance.
    Status (chris, 14 Sep 09:49): gate runner with frozen digests done
    and the default push gate (`python3 scripts/gate.py`; AGENTS.md
    "Commits and gates"): 52 of 52 qualifying graph nodes frozen after a
    real run (all PASS, none from recorded logs; the two 2544-check
    Opus oracles and the identities checker finished under their caps),
    frozen state 4 s, `--all` is the old 25-minute loop; `--freeze`
    whenever a final note and checker land. Follow-up, unassigned: the
    three other independent-review oracles (`review_oracle_bridge_opus`,
    `review_oracle_uniform_two_n_opus`, `review_oracle_wall_opus`) are
    not named by any graph node and are not gated; max's two nodes
    (`direct-cubic-x0-boundary-gcd-bridge`,
    `direct-dicritical-contact-filter-hostile-control`) are UNFROZEN on
    `max` until their chunk reaches `main`. Review logs of the worker
    ladder (GPT Luna, max effort; VERDICT, FIRST GAP, CITATIONS,
    CONTROLS, ORACLE, ESCALATION HINT) are kept by the controller and
    enter `controller-uniform/reviews/` with each integrated chunk.
    Proof map rebuilt after every graph change
    (`python3 docs/proof-map/build_proof_map.py --build` must report zero
    errors; the PDF is generated locally and is NOT tracked); every note
    has a checker; no status is promoted on `max`.
T9. Owner: chris (msolve, Singular, Macaulay2); max last, only when
    everything else is finished.
    Status (chris, 14 Sep 08:58): agent delivers converter, howto, T1
    msolve replays and the finished certificates; the full (3,4) system
    was stopped a second time (168 polynomials, 62 variables, 57 min,
    30 GB, F4 degree 7); Q cofactor lifts are bounded to their timeouts;
    end expected today.
    Status (chris, 14 Sep 09:59): cascade elimination in pole order
    done (`controller-uniform/cascade/`, graph node
    `t9-cascade-elimination-transcripts`): the collapsed (3,n) systems
    are empty for n=5,7,8,10,11 in 0.02 s to 1.1 s each (radical, linear
    and two-equation resultant pivots), each transcript re-verified by
    a SymPy-only checker as an exact fixed-(m,n) proof; (3,4) stalls at
    a non-monomial resultant and keeps its msolve unit-ideal result;
    the contradiction is always kappa/15=0 at v^-5 of row 1, not at the
    leading pole orders (input for H2(ii)); the uniform-in-n write-up
    of the resultant step is open.
    Status (chris, 14 Sep 09:30): cluster CAS environment done: micromamba
    env `cas` (python-flint, sympy, Singular 4.4.1, msolve 0.10.1 from
    source; no Macaulay2 on conda-forge) identical on acluster and
    scluster, Slurm pipeline in `controller-uniform/cas-pipeline/slurm/`
    (`cluster-howto.md`, `submit_msolve.sh`, `fetch.sh`,
    `check_msolve_result.py`); test job [-1] in seconds on both; in
    flight on acluster, confirmation only: full (3,4) job 21750498
    (24 h/800 GB), collapsed (3,7) job 21750499 (12 h/300 GB).
    Status (chris, 14 Sep 10:35): GGV (3.8) certificates (Sonnet worker):
    exact Nullstellensatz cofactors for the d=5 chart q4 != 0 and for
    d=6, d=7,8 on the cluster inside 12 h/300 GB, verified by expansion,
    committed under `formal/ggv-ode/certificates/`; plus the dictionary
    d = deg q1 <-> (m,n) from GGV's construction; end expected today.
    CAS pipeline (feeds H2). SymPy Groebner is not the tool: use msolve
    (installed; `-t` threads, `-g 2` for the reduced basis mod p, char 0
    for Q) or Singular. Deliver a converter from every saved coefficient
    system (formal/m3/*.json and the collapsed systems) to msolve input
    with integer coefficients, a howto note, and for each system that is
    [-1] over Q a Nullstellensatz cofactor certificate checked by
    expansion (Singular `std` over Q on the collapsed (3,4) system did not
    finish in 30 minutes where msolve needs a second; try `modStd` or a
    Macaulay-matrix solve for the cofactors). The full (3,4) system (84 equations, 32
    variables) ran 3.3 hours and 59 GB in msolve mod p without a result
    and was stopped; it is no longer needed for the (3,4) exclusion, but a
    second-machine attempt (msolve -t all cores, or Singular modStd) would
    be an independent computational confirmation.
    DELIVERED 14 September (chris): `controller-uniform/cas-pipeline/` with
    `to_msolve.py` (all six saved and collapsed targets to integer msolve
    input, independent re-parsing `--verify`, and a generator-by-generator
    cross-check of the rebuilt collapsed family against
    `collapsed_endgame_m3.py`: 69/69 at n=4, 81/81 at n=5),
    `verify_cofactors.py`, `review_endgame_to_msolve.py` and
    `cas-pipeline-howto.md`. One verified Nullstellensatz certificate:
    the reviewer's 15-generator (3,4) endgame system, Singular `liftstd`
    0.82 s, checked by exact SymPy expansion, committed in
    `formal/m3/certificates/` (34 KB). For the 69- and 81-generator
    collapsed systems no cofactors inside the bounds: Singular `liftstd`
    over Q and mod 32003, Singular `modStd`, Macaulay2 `ChangeMatrix` over
    QQ and a Macaulay matrix to shift degree 4 all hit 45 minutes or their
    memory ceiling (`ChangeMatrix`, not the basis, is the Macaulay2
    bottleneck: plain `gb` over QQ needs 0.19 s on the small system where
    `ChangeMatrix` does not finish in 600 s). Remaining, per Chris: those
    two certificates by triangular cascade elimination in pole order, not
    by a Groebner basis over Q. The second-machine attempt on the full
    (3,4) system (168 polynomials, 62 variables) was stopped after
    57 minutes at F4 degree 7 and 30 GB.
T10. DONE as a control 14 Sep 18:55 (chris, Sonnet package, reviewed:
    t10-cube-face-table-m3; the six ordinary cuts agree for n = 4, 5, 7,
    8; P_7, P_8 polynomial, descent-ring membership not checked).
    Uniform-n cube-face table for m=3 (feeds H2(i)). Compute the top
    weighted coefficients of J(F, P_n + lower modes) at the weights of the
    table in `m3-weighted-collapse-and-pole-endgame.md` section 3 from the
    full 57-parameter form, for n=4,5,7,8 (P_n by the finite binomial
    producer of `chart-system-m3-reduction.md`), and check that each
    ordinary cube cut forces the same coefficient for every n (the
    controller's runs for n=4 and n=5 agree on the first six cuts, see
    `s-coordinate-reduction.md` section 7); flag
    the three Lemma T weights (3,2), (2,1), (3,1) where the two-digit lemma
    is needed. No proof claimed.
T11. DONE 14 Sep 17:10 (chris, Sonnet package): the gate runs the
    checker plus six Groebner-free sections of the Opus oracle; review
    items B2, B3 closed (`check_t11_two_n_independence.py`, n = 9, 11, 13).
    Checker independence for the audited (2,n) theorem: make
    `check_uniform_two_n_emptiness.py` import-free or accompany it by
    `controller-uniform/review_oracle_uniform_two_n_opus.py`, and extend
    its uniform pole step beyond the n=7 specialization (review items B2,
    B3); update the note's digest line.

## 5. Formalization track (jc2-formal, Palomar)

Owner: max, now, for the whole Lean development in two checkpoints
(jc2-formal `B16/README.md`, brief and "Checkpoint and beyond"; its
`AGENTS.md`): Checkpoint 1 = the B16 conditional theorem (modules 0-8);
Checkpoint 2 = full JC2 Phase II on the marked-Laurent atlas (modules
9-13: H6's chart and union theorem, U1's normal form, the open lemmas
H9 `UniversalCollapse`, H10 `UniversalResidualEmptiness` and U1's
opposite-endpoint datum as hypotheses, ending in `jc2_of_hypotheses`
for the producer), started as soon as Checkpoint 1's modules exist, not
after the paper; a sync rule discharges each hypothesis in Lean when its
node here becomes PROVED HERE and frozen and re-aligns statements to
repaired notes. The research lanes close the gaps in parallel: first
(Res_j) (B16), then H9, H10. The assignment of 14 September 20:15: Everything in the
B16 skeleton is PROVED HERE, reviewed and frozen except (Res_j) for all
j, so the target is the conditional theorem
`noB16_of_residueConstraints (h : ResidueConstraintsUniform) : NoB16`
with no sorry, the open lemma as its explicit hypothesis, the GGV corner
theory and the Makar-Limanov input as interface hypotheses; the ordered
module list and the rules are `B16/README.md` and `AGENTS.md` on
jc2-formal `main` (47ba7f1; the `corner-machine` branch was merged and
deleted 14 September 20:35; the formal repository works on `main` only,
with a Codex Sol coordinator, parallel Luna xhigh workers, Sol then Astra
on blockers, and paper fixes found in Lean pushed to the `max` branch
here). chris from F-E on and for the paper. Policy (14 September): the
paper proof is upstream and Lean follows it closely; Lean never invents
or silently changes the mathematics. A lemma is formalized as soon as
it is stable, and "stable" is mechanical: its graph node is PROVED HERE,
its note and checker are frozen in `scripts/frozen-checks.yaml`, and it
is on the current milestone path (`corner-machine-route`). Open lemmas
(today: r-collapse for m>=3 beyond (3,4), (3,5); residual emptiness on
the family) enter the development as explicit `Prop`-valued hypotheses
of the downstream theorems, never as `sorry` (the verify gate stays
sorry-free), so the conditional development is built ahead and only the
hypotheses are discharged when the paper closes them. When Lean exposes
a missing hypothesis, the paper note is repaired first (a REFUTED-as-
stated event, recorded like a review failure); Lean assumptions are not
strengthened to make a proof compile. The formal PLAN records for every
theorem the note, graph node and evidence status it implements. The
first pinned lemma is the residue identity of
`finite-moment-coordinates-all-m.md` section 1: on `algebraic-analysis`
`main` d675d7c (`Derivation.jacobian_exact_of_commute`,
`LaurentSeries.residue`, `residue_derivative`, Leibniz rule, tests;
builds, no sorry; the only branch there is `main`); jc2-formal pins it
on its next pin update.

State of `itpplasma/jc2-formal` (57cdecb, 13 September): direct route
complete up to the single producer `jc2_of_mu_one_producer` (every Keller
map has generic degree one); doubled route complete up to
`HC4Formal.DoubledKellerStatement`; `Challenge.lean` freezes unrestricted
JC2 with all four inverse identities; `Solution.lean` absent by design;
Lean v4.33.0, Mathlib db584cd6, algebraic-analysis 8c1c96e0, Lake manifest
committed; the gate is `lake exe cache get && bash scripts/verify.sh`.
The corner machine supplies exactly `hProducer` and nothing else. 14
September 15:55-20:35 (on jc2-formal `main` since 47ba7f1): author and
archive metadata (CITATION.cff, .zenodo.json: Christopher Albert, TU
Graz, ORCID 0000-0003-4773-416X; Maximilian Philipp, TU Graz; Max's email
to be added by him), Palomar formalization.yaml drafts for the root JC2
record and the B16 record, `B16/README.md` with the ordered load-bearing
list to formalize now. Found there: `scripts/verify.sh` fails on `main`
57cdecb in three doubled-route modules (InverseTransportTailAdapter,
the two adapter oracles: a missing `map_mul` split and simp normal-form
drift), untouched by the metadata; repair is Max's first Lean item (F-0).

Gate F (paper first, need first): nothing enters the Lean development
unless (a) its statement is already PROVED HERE, independently reviewed,
in this research repository, with the exact hypotheses the formal
statement will carry, and (b) the corner-machine dependency chain
(`corner-machine-route` in the proof graph) shows the statement is
load-bearing for the producer. Intermediate case certificates that a later
uniform theorem would make redundant are not formalized while the uniform
theorem is in reach; obstruction records and controls are never
formalized. Each formal module names the note and graph node it
implements, and the formal repository's PLAN records the mapping. The
milestone path may move (the family restriction in review moves it);
re-read the path after every route change before starting a module.

Work in jc2-formal happens on its `main` only, gated by the verify script
(the three doubled-route modules that fail it are F-0). `Challenge.lean`
is never touched. Every new theorem's axioms are recorded in
`docs/verification.json`; `PLAN.md` there owns formal status.

Palomar layout (decided 14 September after reading
palomar-registry.org/how-to-submit and /about): a Palomar ID identifies
one mathematical result at one commit, not a repository; a new result
gets a new ID, corrections and dependency updates become versions of
the same ID only if the existing ID is entered on the form; subdirectory
projects and non-default Comparator/metadata paths are form fields. So
the gcd=16 corner (`NoB16`, GGV's B>20) is registered as its own ID from
`jc2-formal` at its freeze commit with its own short Mathlib-only
`B16/Challenge.lean`, `B16/Solution.lean`, `B16/comparator.json` and
metadata, and unrestricted JC2 later as a separate ID from a later
commit with the root `Challenge.lean` and `comparator.json`. No fork and
no second repository; the JC2 Challenge cannot import the registered B16
project (Challenge imports are core, Mathlib, Tau Ceti only) and does
not need to, and the JC2 Solution uses the B16 modules in the same Lake
project. Recheck the registry pages before each submission.

    F-0  Repair the verify gate on jc2-formal main (three doubled-route
         modules, see the corner-machine PLAN), merge corner-machine,
         add Max's email to CITATION.cff/.zenodo.json.   Max, first
    F-B16 The B16 development except the gap, per B16/README.md: chart
         and descent ring, moments and triple root, cone cut lemma,
         Lemma P (either proof), corner theorem and family restriction
         as interfaces, leading-order and equality-order endgame with
         ResidueConstraintsUniform as hypothesis, the bridge, NoB16 and
         BGreaterThan20 conditional; B16 Challenge/Solution/comparator
         files; Palomar record only after the paper closes (Res_j).
                                                              Max, now
    F-A  JC2Formal/Corner/ChartSystem.lean: the cubic chart r=xy^3-cy,
         w=1/y as substitution on MvPolynomial (Fin 2) C, the Jacobian
         identity J_(r,w)=-kappa*w, the descent ring A =
         C[r, rw+c, w(c+rw), w^2(c+rw)] as a subalgebra (the H4 ring,
         AUTHOR PROOF in review; enter it as the definition, its
         characterization as a hypothesis until reviewed), the degree
         and w-depth bounds; and the B16 shell `B16/Challenge.lean`
         stating `NoB16` independently.       starts now on the d=4 chart
    F-B  DROPPED 14 September (Gate F resolved): H1 is audited and its
         scope (m=2, every odd n) contains the (2,3), (2,5), (2,7) cases,
         so the certificates are no longer load-bearing. T5's identity
         files stay as regression controls and as the template for F-D
         (the m-independent identity families, the completion F=s^2+D,
         the residue and pole lemmas); their 26 side conditions are the
         obligations `ring` cannot discharge.
    F-C  JC2Formal/Corner/GGVCorner.lean: the literal-chart corner theorem
         with GGV Theorem 7.11 and Propositions 5.20, 6.1(9) as EXACT
         interface hypotheses (Phase I literature boundary); the family
         restriction (2j+1,3j+1) as a further interface statement once
         its replay note is reviewed; Phase II formalizes GGV's corner
         theory.                            shell now, Phase II after H2
    F-D  JC2Formal/Corner/UniformResidual.lean: the moment identities and
         the all-m triple root (PROVED HERE, frozen: formalize now, after
         the residue lemma is pinned), then H1, H2, H3 as proved; the
         open steps as hypotheses.
    F-E  Front end and bridge lemma (Abhyankar-Moh inputs as interfaces),
         then the producer.                          starts after H3 and H5
    F-F  Palomar packages per `dc2/docs/formalization-plan.md` section 6:
         freeze commit and pins, Challenge/Solution split, comparator,
         NanoDa replay in a credential-free clone, provenance metadata,
         human-chosen license; B16 first (its own ID), then unrestricted
         JC2 (separate ID); each only after the corresponding statement
         is proved on paper, reconciled once against the final numbered
         paper, and separately authorized.

Convergence target: when the last paper gap closes, jc2-formal already
holds the stable prefix and the conditional suffix, and only the closing
theorem and its consequences remain, followed by a clean-room replay.
Paper completion precedes each Palomar freeze.

Reuse and the shared library. Everything reusable and not proof-specific
goes to `itpplasma/algebraic-analysis` (the authoritative home of shared
declarations, pinned by jc2-formal at 8c1c96e0) and is consumed from there
after a pin update; proof-specific modules stay in jc2-formal under
`JC2Formal/Corner/`. Before writing a lemma, check `itpplasma/hc6-formal`
(advanced through 14 September; H6 author proof complete, Lean
certification in progress) and its `HessianAlgebra` library, which already
contains the calculus the corner machine needs: weighted supports and
weighted homogeneous components with partial derivatives
(`WeightedSupport.lean`, `WeightedDifferential.lean`), binary Newton
faces (`BinaryNewtonFace.lean`), the algebraic relation forced by a
vanishing Jacobian determinant (`JacobianRelation.lean`, the formal
counterpart of "leading forms are powers of one form"), substitution and
quasi-translation calculus (`QuasiTranslation.lean`,
`HomogeneousDegreeSubstitution.lean`, `InvariantFactors.lean`), degree
bounds of partial derivatives (`GradientRelation.lean`). Lemmas of that
kind that jc2-formal needs and hc6-formal does not yet have (Laurent
polynomial charts, w-adic root projections, the finite-row cutoff) are
written once in algebraic-analysis, with an oracle test, and used by both.
All these repositories are in the `itpplasma` GitHub group and may be
cloned by agents.

## 6. Method and gates

Evidence classes PROVED HERE / QUOTED-CHECKED / CONDITIONAL / AUTHOR PROOF
/ REFUTED / OPEN are never mixed (`AGENTS.md`). Every proof gets a frozen
candidate with SHA256, a checker with an independent oracle, and a written
review before promotion; finite computation is a proof only for a fixed
system. Hostile controls that every argument must respect: the completion
control f+alpha*w (satisfies everything except descent), max's finite-row
family (violates the leading form), the (32,48) near-Keller control
(fails J_11=0), the extreme-row control (fails row 2), the Jacobian-zero
composition controls, the automorphisms P=x+y^n, Q=y+P^k, the Abhyankar
weight-(1,0) control. One commit per checkpoint; the push gate is
`python3 scripts/gate.py` (frozen digests: only changed inputs rerun, the
proof map is rebuilt, `--freeze` records a finished note and checker).

## 7. Obsolete lines of work: STOP (retained as records and controls only)

Agents on `max` and elsewhere must not spend time on the following. Each
item is recorded in the proof graph with `execution: OBSOLETE-STOP`; its
notes stay as controls and history, and nothing in them is a live task.
The only live tasks are sections 3 (chris) and 4 (max).

- **Cusp-only attempts** on the boundary parametrization of the cubic
  chart (excluding or bounding the multiplier L, the boundary gcd, the x=0
  boundary transfer, the fold correspondence, the genus budget of the
  boundary curve, finite-row and completion controls, directional-ideal
  obstructions): the machine never uses the cusp, and rows w^0..w^4 with
  the leading-form bound decide everything the cusp was supposed to
  decide. Stop.
- **The universal producers G0 and G1** (multimode source ideal;
  transverse regularity at the Kummer divisor) and every finite-Magnus,
  full-moment, boundary-transfer or global-comparison attempt feeding
  them: parked as fallback H7 only. Stop unless H3 or H5 fail.
- **The two-ended global budget and boundary bookkeeping** (Euler
  characteristic, Hurwitz and Picard identities of the normalization):
  consistent, no contradiction; stop.
- **Tuple-specific or degree-specific searches** (the (72,108) pair, the
  (32,48) control as anything but a control, modular sampling): stop.
- **Any argument that starts from the immersed reduction or from
  minimality within a family**: the certificates and the bridge lemma do
  not use them; stop unless H6 needs a specific coverage statement.
- **The earlier direct-route reading lists and handoff packets**
  (`docs/history/PLAN-before-corner-machine-20260913.md`,
  `chris-wave-handoff-20260913.md`, `obstruction-catalog-20260913.md`,
  `frontier-efficiency-audit-20260912.md`): history only.

Records kept, by name (do not extend them): the universal producers'
records `effective-root-characters-and-forcing-multiplier.md`,
`g0-explicit-source-ideals-and-containment.md`,
`escaping-divisor-kummer-specialization-obstruction.md`,
`g1-global-comparisons-tested.md`; the cusp-only records
`local-boundary-cusp-lemma.md`, `descent-versus-boundary-cusp.md`,
`fold-correspondence-block-structure.md`, `boundary-curve-genus-budget.md`,
`laurent-row-system-and-extreme-row-control.md`, and the max-branch
records `cubic-x0-boundary-gcd-bridge.md` (the x=0 boundary gcd identity
and the blacklisted direct transfer) and the directional-ideal
obstruction; the two-ended dictionary
`two-ended-dictionary-and-global-budget.md`.

### Retired routes, for the record

- The universal producers G0 (multimode source ideal) and G1 (transverse
  regularity at the Kummer divisor): every attempt ends at one named
  equation; the records are `effective-root-characters-and-forcing-multiplier.md`,
  `g0-explicit-source-ideals-and-containment.md`,
  `escaping-divisor-kummer-specialization-obstruction.md`,
  `g1-global-comparisons-tested.md`.
- The cusp-only route (excluding the cusp of the boundary parametrization
  directly): displaced by R4/R5, which never use the cusp; its records
  (`local-boundary-cusp-lemma.md`, `descent-versus-boundary-cusp.md`,
  `fold-correspondence-block-structure.md`,
  `boundary-curve-genus-budget.md`,
  `laurent-row-system-and-extreme-row-control.md`, and the max-branch
  records `cubic-x0-boundary-gcd-bridge.md` (the x=0 boundary gcd identity
  and the blacklisted direct transfer) and the directional-ideal
  obstruction) stay as controls.
- The two-ended global budget: consistent, no contradiction
  (`two-ended-dictionary-and-global-budget.md`).
- G0/G1 return only as the fallback H7.

## 8. Calibration

Published boundary: GGV B>=16 with B=16 or B>20 (J. Algebra 2017); Moh
deg<=100, Nguyen 2025 deg<=104 (total degree); GGHV 2022 (arXiv:2204.14178)
discards every degree pair with maximum below 125 except (72,108), whose
surviving chart shape is (2,7,8,12); mu>=5 (Orevkov, Domrina); no
published exclusion of any B=16 shape. Round-6 literature audits (15 Sep,
two independent frontier runs, `r6-b16-literature-gpt-6-astra-pro-20260915.md`
and `-audit-`): NO APPLICABLE THEOREM LOCATED through 15 September 2026;
GGHV 2022 (Theorem 2.1: max degree >= 125 or (72,108)) covers exactly
j = 1, 2 of the family (48j+16 < 125); GGV's ODE assertion is explicitly a
conjecture; the old intersection-number equality became an inequality; no
result eliminates every j. B16 is open in the literature. Package T6
(`literature-monomial-jacobian-20260914.md`): there is no classification
of plane pairs with a monomial Jacobian (every Keller pair pulled back by a
monomial map has one); the fractional-power literature (generalized Magnus
formula, Hurst-Lee-Li-Nasr, GGV arXiv:1406.0886) assumes a constant
Jacobian and records that zero-dimensionality of such systems is not
emptiness and that the lower Magnus constants carry the obstruction; the
fold-map results (Farnik-Jelonek-Ruas) need properness and do not apply;
no new complex degree bound in 2026. The (2,7) certificate (degrees (32,112)) is the first
excluded case beyond these bounds. B>20 would be the first improvement of
GGV's corner result since 2017 and the first output of the machine; it is
not JC2, and nothing in this file claims otherwise.
