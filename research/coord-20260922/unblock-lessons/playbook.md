# Unblocking playbook: Stafford programmes and JC2

22 September 2026. Opus strategy synthesis. This is **strategy, not evidence**. JC2 remains OPEN.
Inputs are the six miner files in this directory and the sources for the current state:
`PLAN.md`, `../big-picture/round-5.md`, `../genus-drop-attack/proof.md` and
`../no-slack-genus-drop/proof.md`. Repos: S = `stafford`, S38 = `stafford38`,
GS = `global-stafford` and SS = `symplectic-stafford` (all itpplasma), plus `jc2`. Every hash below was
re-checked with `git log -1`.

**Corrections to the miner reports** (verified here):
- S `ff192404` (k=2 class theorem, 08-23 00:58) *precedes* `e8af2797` (16-agent restart, 08-23 19:22).
  The claim that scaling resources broke the 08-22 stall is therefore not supported by the commit order.
- JC2 `6b655be7`, `9f3e6238`, `81b7c06a` and `8e826db0` form one linear chain. They add four different
  files of one packet (`compact-middle-extension/`). This was not four workers duplicating each other.
  The real anti-pattern is that the packet landed 8 minutes before its retirement, `40603d4d`.
- S `f7661825` and S38 `857c02e5` are the same 08-20 event (same subject and timestamp). It is counted once.
- Friedland's invariant-cycle prior art entered `docs/state-of-art-and-novelty.md` at `3e1293c2`
  (09-20 13:02). That is 2 h *before* the connection construction burst began (`960c4d09`, 09-20 14:56).

## 1. Pattern table

Evidence column: **R** = independently reviewed (model or human); **A** = author/self-audit only;
**X** = exact computation or explicit counterexample with an oracle; **L** = literature.

| # | Repo | Blocker type | What broke it | Precursor signal | Time | Ev. |
|---|---|---|---|---|---|---|
| 1 | S38 | open-ended class ladder (`461e662d`) | coordinate change: symplectic monicization to a dimension-free monic-Ore target (`c57e0a0e`) | 4573-line plan condensation `695401fd` the same morning | ~6 d | A |
| 2 | S/S38 | two "universal routes" live | explicit x1^k counterexample (k=3,4) and circularity diagnosis (`857c02e5`, `fec4b1d4`) | three independent sweeps; both refutations point to multiplicity counting | same day; repair used 10 d later | X,R |
| 3 | S | overclaimed retirements | review of the retirement itself: `a326de5f` (Route 2 repairable), `0139ffcf` (80 min after `ab40e383`) | retirement note conceding doubt about its own key step | hours | R,X |
| 4 | S | extremal-quotient freezing | explicit A_2 pencil with a moving obstruction, plus an oracle script (`dbd5e3f4`) | numerical invariants never forced rigidity | 1 commit | X |
| 5 | S38 | universal 3.8 | import of Gabber coisotropy onto the #1 reduction (`810c59fc`) | CAS online (`f53ff583`); three small repairs converge | ~2 d after #1 | R (PASS AFTER REPAIR), then candidate only (S `f7d54f72`) |
| 6 | GS | gauge/global-coordinate lane | none from inside; redirected at `9c546b8` | ~13 same-day propose/falsify commits from `2cce12a` | ~1 d | A |
| 7 | GS | scalar clearing | complete classification: J_h=R iff h is constant (`dd7951c`) | covered the infinite family, not samples | hours | A |
| 8 | GS | formal lifting to descent | no-go `d8e506d`, which schedules its own successor; then a quantifier swap: fix order M, then precision N (`47f4dcb`) | in the no-go, cofactor order grew with N | **34 min** | R (two adversarial passes `9a096dc`), Lean |
| 9 | SS | no protected descent invariant | two lower-index recursive calls and a common colon-ideal bound (`502b65a`) | six checked no-gos in 8 h (`3e63be6`..`b31bba1`); restricted closure `f4afd62` | ~12 h | **A only** (self_audit true, review false) |
| 10 | SS | import from a sibling repo | conditional import pinned by commit (`645db3d`), corrected 1 min later (`687bebe`) | none | minutes | A |
| 11 | JC2 | MW-rank shortcuts | one computed family y^2=x^3+r^m with rank 0 vs 68 (`7b10daa0`) | one-line genericity inferences | 1 d | X |
| 12 | JC2 | gradient producer | full read of Oka 1983 and Briancon 1985 (`879244f5`) | no internal progress over the whole life of the route | route life | L |
| 13 | JC2 | surface rigidity | Kulikov counterexample (`855bf6e0`) | sibling sub-lemmas failing the same day | 1 d | L |
| 14 | JC2 | connection finiteness | Deligne/H^1=0: the producer is equivalent to V=0 (`40603d4d`) | killing prior art already indexed (`3e1293c2`) | framings from 09-15 (`5a338c43`, `f67184a5`); construction ~52 h | A + Sonnet pass |
| 15 | JC2 | Seifert/T123 exclusion | scope-mismatch theorem (`7cbe7697`) | heavy computation passed every control and excluded nothing | ~23 h (`91322f19`..`7cbe7697`) | A |
| 16 | JC2 | "new" obstruction AM | one-line exactness check (in `40603d4d`) | none | 42 min after `51df2393` | A |

Reading. Almost every *breakthrough* was self-audited when the pivot happened (#1, #9 and #10 were never
upgraded inside their repos). The route to #5 was later demoted to a candidate. Retirements with an
explicit counterexample or oracle (#2, #4, #7, #11, #13) were the most durable events. The fastest breaks
(#8: 34 min; #9: 12 h) came when a no-go theorem named the quantity that kept failing: in GS the order
grew with precision, and in SS a single invariant could not carry the descent. The slowest breaks
(#1, #14: days) were open-ended casework or construction with no prior check of slack.

## 2. Anti-patterns and an early-detection test

**A1. Slack-free producer**, meaning the producer is equivalent to the conclusion. S Route 2 survived about 6 d
(built 08-14..08-20; flagged in `fec4b1d4`: "proving it would be proving the conjecture").
The JC2 connection lane lasted about 52 h of construction (`960c4d09`..`40603d4d`) and about 7 d as a framing.
The theorem that killed it was in the repo's own literature index 2 h before construction began.
In GS the gauge lane lasted about 1 d. Cost scales with how long nobody asks the equivalence question.

**A2. Case volume without compression.** S38 spent ~6 d and a 21,840-line ledger before `c57e0a0e`.
SS proved ~55 commits of disjoint special cases before `502b65a`.

**A3. Coarse invariant that passes every control.** JC2 T123 ran coset enumeration and a degree-342 cover
(`91322f19`) and excluded nothing. In S, numerical invariants never forced rigidity (`dbd5e3f4`).

**A4. Overclaimed closure or retirement.** Examples: `ab40e383`→`0139ffcf`; `a326de5f`; `8fc7d260`→`f7d54f72`.
In JC2, the literature audit's claim that no irreducible-fibre submersion of genus ≥1 exists was false
against our own reviewed Briancon control (round-5 §1).

**A5. Genericity shortcuts** ("general position forces X"): `7b10daa0` (four of them) and `0e8ced4d`.

**A6. Convention drift.** The R11 sign and orientation fixes (`d7d5a746`, `0cc2d39b`, `d6e815d9`) and a
withdrawal (`fb5373ef`) followed from no convention sheet being written first.

**A7. Plan bloat.** JC2 PLAN reached 1349 lines before `1fad2bf0`. S38 needed the condensation `695401fd`.

**Slack test.** Run it before a producer gets a second packet. It costs at most one Opus hour.
- **T1 Equivalence.** Write the producer P and the target C. Grep `docs/state-of-art-and-novelty.md`,
  `docs/literature.md` and the route ledger for a known theorem that makes P ⇔ C, or makes P ⇒ C with a
  cheap converse. (#14 would have died at T1 on 09-20.)
- **T2 Hypothesis audit.** List the hypotheses the argument actually uses. Name a control that satisfies
  all of them (Briancon, the punctured-plane controls, the C3 counterexample, Orevkov's data at infinity).
  If such a control violates the conclusion, the argument must use an input that the control lacks.
  Name the line where that input enters, or stop.
- **T3 Failure-object existence.** Does the object that P must exclude occur in some control? If it does,
  P needs to exclude it through the missing input, not through its local shape.
- **T4 Growth.** Does the size of a certificate grow with the precision or the parameter? (GS Thm 5.2 in
  `d8e506d`.) If it does, try swapping the quantifier order before adding more packets.
- **T5 Exactness.** Is the "new" identity or obstruction exact after a known substitution? (AM.)

## 3. Playbook: ordered moves when a lane stalls

1. **State the blocker as one implication, with its quantifier order written out.** Name the original carrier. Stalls in S (`461e662d`) and S38 began as "decide/close X" with no falsifiable target (`19e5933e` fixed that).
2. **Run the slack test (T1-T5).** If T1 finds an equivalence with the target, relabel the producer as a terminal formulation: stop funding it as a soft intermediate lemma, and fund it only for a named Keller-specific new ingredient. Equivalence alone does not refute it as a proof strategy. Record the rejected repair and the reason, as `fec4b1d4` did.
3. **Try the cheapest decisive falsifier.** Use a named classical object (Kulikov, Briancon, Oka) or one computed member of the family (`7b10daa0`, `dbd5e3f4`). Ship it with an executable oracle.
4. **Read the literature in full on the exact sub-question**, not the abstracts (`879244f5`, `40603d4d`). Check every audit claim against our own controls (A4).
5. **After three or more no-gos on one producer, read them as a specification.** Ask which quantity grew and which single invariant failed. Then change the structure: swap the quantifier order (GS `47f4dcb`), or add a second recursive call with a common bound (SS `502b65a`). Do not add another single-invariant patch.
6. **Change the carrier or coordinates so that parameters collapse** (S38 `c57e0a0e`: dimension n becomes an opaque coefficient ring).
7. **Import a rigid external theorem whose conclusion is not the target** (S38 `810c59fc`, Gabber). Pin it and quote-check it (SS `645db3d`), then re-derive its first local consequence at once (`687bebe`).
8. **Retire or park, and write down why.** A park carries an explicit reopening trigger (round-5 §2). A retirement carries its counterexample or equivalence. Keep valid partial results as dictionaries (`5461ee44`).
9. **Freeze the result, then get two independent adversarial passes before any formal spend** (GS `9a096dc`). Track review status and formalization status separately (S `f7d54f72`; the SS YAML flags).

## 4. Application to JC2 now

**The slack test applied to round 6 first.** Task 1, "exclude each drop site type with the mate", fails T2/T3
in its *local* form. Theorem E's A_{m-1} germ satisfies (A)-(D), and so do the punctured-plane controls
(S'=C*×C, u=z^m+w^2+w^3, m=2..6, `check_genus_drop_budget.sage`, ALL OK). These controls carry a mate
v, have constant Jacobian against a nowhere-zero form, and still drop genus exactly as (D2) predicts. So
a per-site exclusion from local Keller data plus the mate is refuted in advance. An admissible
exclusion must consume at least one of: chi(C^2)=1 (the -1 shift in (B) and (D5)); H_2(C^2)=0
(vanishing cycles at infinity form a basis); no line component of S_F (`CHAU07-LINECOMP`); or the
freedom to change the target coordinate.

**Rule for round 6:** every drop-site argument names the line where one of these four enters.
Task 2 (Hodge index/Noether) passes T1, because an inequality is not the target restated. It must still
pass T2: the same inequality, with chi shifted by one, has to hold on the compactified punctured-plane
controls.

**Best-fitting historical move.** JC2 already has its own cluster of no-gos, which fits step 5:
mate-free arguments (Briancon), pure counting under shears (round-5 §3), l=2 tightness, local data
(Theorem E) and connection finiteness (Deligne) all fail.
Read as a specification, they say that the only discriminating inputs are the four global ones above.
The pattern that fits is therefore S38 #5 / GS #8: an external rigid theorem, or a quantifier swap,
aimed at the *global boundary configuration*. The SS induction pattern (#9) mostly does not transfer
(see C4).

**C1. The S_F component shape forced by Lin-Zaidenberg (the "failure object is impossible" move of S38).**
- *Implication.* Split the components of S_F = pi(Z) by whether pi|Z_i is injective.
  - Injective: Z_i is unibranch with normalization A^1 (Theorem A), so pi(Z_i) is a contractible curve.
    Lin-Zaidenberg/Palka then puts it in the form x^a=y^b, gcd(a,b)=1, in some target coordinates.
    Chau excludes a=1 or b=1.
  - Non-injective: the multibranch points are singular-point sites of S_F.
  Then prove that the drop formula (D) at tangencies of the Kaliman pencil with a quasihomogeneous
  cusp curve, together with (B) and chi=1, contradicts (D5).
- *Asset.* The route ledger (~l.5922) already has a PASS-WITH-SCOPE node-free branch that uses exactly
  this Lin-Zaidenberg/Palka reduction, and in which the target automorphism preserves the Keller subring.
- *Checkpoint.* An exact statement of the dichotomy on the actual carrier, plus the (D) data for the
  pencil against y^a=x^b, with Singular genus/delta as oracle.
- *Control.* The punctured-plane control has pi(Z) = {u=v^2+v^3} ≅ C, the excluded a=1 case. The
  argument must fail there exactly at the Chau step.
- *Owner and critique.* Opus author; Sonnet quote-checks Palka Theorem A. The coordinates that normalize
  S_F are generally not a Kaliman direction, so (C)-(D) must be re-derived for the Kaliman u with S_F
  in normal form. That re-derivation is the real work. Also T3: can a non-injective pi|Z_i carry all
  the drop? If so, C1 only moves the problem to multibranch sites.

**C2. Fixed complexity against growing precision (GS `47f4dcb`), realized as Task 5 with k made explicit.**
- *The asymmetry.* Under target shears w_k = u+v^k, or u+tv, the singular-point data of S_F are fixed,
  while the fibre genus and the number of tangency sites grow linearly in k. Round-5 already shows the
  O(k) terms balance, so the content sits in the k-independent term of (D5) and of the tightness
  identity. That term involves only Sing(S_F) and the data at infinity, and it must hold for every
  large k.
- *Implication.* The constant-term identity, together with Hodge index on the normalized
  compactification, forces Sing(S_F) to be empty. Chau then gives S_F empty.
- *Checkpoint.* First decide which of (A)-(D) survive when fibres of w_k are reducible. The Kaliman
  hypothesis is not known for w_k, and Theorems C and D use it. Then compute the constant term on the
  punctured-plane control (`../coordinate-squeeze/check_tightness_controls.sage` is the base).
- *Owner and critique.* Opus plus a Sonnet CAS pass. The transfer is only partial: GS used the
  asymmetry *constructively*, and here it would only give an overdetermined identity. If the control
  satisfies the constant term automatically, the identity has no slack unless chi enters.

**C3. Global Hodge index/Noether with the budget (the S38 import pattern, queued as Task 2).**
- *Implication.* On the normalization Xbar of P1×P1 in C(x,y), apply Noether 12chi(O)=K^2+e on a
  resolution. Here chi(O)=1, K=-2F-2G+R, F.G=mu, and b_2 counts boundary plus exceptional curves.
  Combining this with Hodge index Zbar_i^2 <= 2 zeta_i eta_i/mu and with (B) and (D5) should give an
  inequality that contradicts D >= g+1.
- *Checkpoint.* The exact K^2 identity in terms of (mu, R.F, R.G, R^2), checked on the punctured-plane
  compactifications and on Orevkov's data at infinity. By round-5 those data satisfy the local
  conditions; the inequality must fail on Orevkov only through a *global* term.
- *Owner and critique.* Opus. Risk: every term may be an identity, as happened in genus-drop §7. The
  import is not as strong as Gabber, and log BMY does not apply naively because kappa-bar(C^2) is -infinity.

**C4. Strengthened statement or induction (SS pattern): mostly non-transferable.** SS had lower-index
instances inside its algebra (d→dL0); no known operation turns a Keller pair with a drop into one with
smaller mu, g or total drop. What transfers is the *strengthened statement* test: (B) and (D5) use only
chi(S)=1 and Theorem A, so ask (Sonnet, literature/control, not a proof route) whether a chi=1 or
Z-acyclic affine S ≠ C^2 has an étale map to C^2 with irreducible fibres and a drop. If yes, it is the
sharpest control yet and the global input must be C^2-specific; if no, that class might carry induction.

**C5. Extremal Kaliman direction (S38 selection): low.** Minimizing g or total drop over directions
then varying fails T4: S `dbd5e3f4` showed extremal selections move in families, and these invariants
are constant on a Zariski-open set of directions. Not queued without a T4 argument.

**Ranking.** Local-slack rule (free), then C1 and C3 (Opus), C4 control (Sonnet); C2 after its
reducible-fibre checkpoint; C5 not queued. None is evidence; each is an unproved idea.

## 5. Process changes for the coordinator

- **Slack gate.** No producer gets a second packet until its PLAN row records answers to T1-T5.
  The Friedland entry (`3e1293c2`) would have stopped about 52 h of connection construction.
- **Control-first per site.** A drop-site proof that does not fail on the punctured-plane controls or
  on Briancon at a named line is returned before review.
- **No-go cluster trigger.** Three or more no-gos on one producer within 24 h: stop, and have Opus
  write the "what grew / what single invariant failed" note before any new attempt (GS, SS).
- **Retirements get a second pass.** A retirement of a live route, or a literature-audit negative
  claim, gets an independent check against our own controls (`a326de5f`, `0139ffcf`, round-5 §1).
- **Allocation.** Fan out only for independent checks (controls, quote-checks, reviews); one serial
  author on the frontier theorem (S38 08-30 was serial). Agent scaling did not break S's stall.
- **Convention sheet** (signs, orientation, (D) normalizations) before multi-worker derivation (A6).
- **Status fields.** Keep review, formal and applicability status per theorem. Treat a passing checker
  as not advancing the review gate (SS `e75e04c` retractions).
- **Plan hygiene.** Archive PLAN verbatim before a pivot (`1fad2bf0`; GS `notes/history/`).

## Erratum (coordinator, 22 September 2026)

The noninjective branch of the proposed Lin-Zaidenberg split is incomplete:
t->(t^4,t^6) is generically two-to-one onto the unibranch cusp V^2=U^3.
Enter Lin-Zaidenberg/Palka through the topology of the IMAGE curve, and
track the factorization Z_i~A1 -h_i-> normalization of Gamma_j ~A1 -nu_j->
Gamma_j in S_F: covering degree and ramification of h_i, identifications
under nu_j, and intersections between components, separately.
