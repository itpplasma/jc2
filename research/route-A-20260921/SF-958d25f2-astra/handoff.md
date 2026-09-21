# SF Route-A handoff: exact results, remaining producer and execution

21 September 2026. GPT-6 Astra Pro. New results: AUTHOR-PROOF / review pending.
Unrestricted JC2 remains OPEN. This packet did not prove the universal first-trace regularity statement or close the one-prime/simple-pole sector.

Initial main: 958d25f2a53f0c6ab55e01cba46c9690a8b662f7.
Latest dependency/strategy reconciliation: 8037da93d26272159931f4acec7217f89bbd418d.
The comparison from the last owned proof edit changes only PLAN and an unrelated UNION-CORE packet; the direct SF proof inputs are unchanged. The currently read AP/AG independent review has blob f3218247e792a1f76645367e7dcf9fc395f246df. A0's algebraic trace/kernel review has blob 74f90275ec601cf48120aa5a4110f1619dfef533.

## 1. What actually changed mathematically

### SF-CK: AP's surviving coefficient is an explicit A0 class

For the original single-missing/simple-pole source, write t=1/x and normalize the polynomial companion as in reviewed AP/02:

    y=sum_(j>=2)c_j(s)t^j,
    c_2,...,c_a in C,     2<=m=v_M(y)<=a.

For every 0<=r<=a-1 the codifferent gives T_r=Tr(x^r) in R. In the trace-zero de Rham quotient,

    [x^r-T_r/mu]=kappa*f*c_(r+1)*eta_D,

where eta_D is the nonzero connecting image of dlog d and f is the residue degree of M over D. The multiplier is f, not a*f: normal ramification cancels in tracing dt/t.

The first nonzero collar coefficient therefore gives the explicit nonzero class

    [x^(m-1)-Tr(x^(m-1))/mu]=kappa*f*c_m*eta_D.

This identifies the surviving obstruction rather than annihilating it. A polynomial trace-zero primitive for this centered power cannot be obtained merely by repeating whole-plane integration. The exponent m-1 is NOT a bound on the total source-polynomial degree after the trace subtraction; that wording was corrected in commit 1aecdeeb without changing the formula.

### SF-ST: exactly when source translation extends

The actual source polynomial

    Z=x^(a+1)y-sum_(j=2)^a c_j x^(a+1-j)

lies in S and gives L=C(t,Z). For delta=partial_x at fixed y,

    delta Z=sum_(j=2)^a j*c_j*t^(j-a)+(a+1)tZ,
    v_M(delta Z)=m-a.

Consequently delta(S) subset S iff m=a. When m=a this is a locally nilpotent derivation of S, but there is no slice in S; every polynomial solution of delta g=1 is x+h(y) and still has a pole. Partial_y does not preserve S.

Target preservation delta(R) subset R would imply inversion by the classical Rentschler triangularization consumer, whose original-source application is written out. It is NOT supplied by delta(S) subset S. One exact finite non-Keller control preserves S but not R, and another shows that normalized trace averaging of a source LND need not be locally nilpotent. Neither control has the full Keller hypotheses.

### SF-CG: the new cyclic chart needs a retained-source correction

The newly arrived R1-embedding-E-in-Y/02-result.md Part A.2 calls the normalization of x=w^q a globally etale/free mu_q-cover. On the retained chart this map is (w,y)->(w^q,y), with Jacobian q*w^(q-1), and the group fixes w=0. For q>1 it is NOT globally etale or free. Normalization does not change that already normal retained chart.

The punctured restriction and a local chart at infinity may still be usable. This is not a blanket rejection of the normal-form programme. It is essential not to deduce q=1 from the false global-etale premise or to carry the original source Euler number through a branched/restricted replacement without its missing terms.

### SF-PC: a valid all-index restriction for the same chart worker

For

    theta(u,c)=(u^(-q),u^(q+a)(c-beta(1/u))),
    beta(w)=sum b_k w^k,

if BOTH the original pair F=(P,Q) is polynomial Keller and Pi=F composed with theta is polynomial across u=0, then

    b_a=0.

Proof: (P/kappa)dQ+y dx is a polynomial exact one-form on the original plane. Pulling it back, the target primitive is regular and the pulled-back polynomial exact differential has zero transverse residue, whereas res(-y dx)=-q*b_a. Thus b_a=0 for all q,a>=1. No globally etale cyclic-cover assertion is used. For q=1 this is AP's c_1=0, explicitly credited.

This removes a forbidden coefficient before any bounded chart search. It does not eliminate the remaining beta coefficients, prove a universal chart exists, or establish a converse from b_a=0.

## 2. Additional coverage guard on the chart handoff

Part A of the incoming normal-form proof explicitly assumes Y smooth, and its degree 2*e*q specializes the R1 equality mu=2e. Neither hypothesis is automatic for every other Route-A one-prime source merely because its missing residue degree is one.

For any dominant original pair with field degree mu, the displayed substitution has field degree q: adjoining u with u^q=1/x is degree q by the x-infinity valuation, and c is then recovered from y. The tower degree of Pi is therefore q*mu. It becomes 2*e*q only after supplying mu=2e from the exact equality sector. Keep this distinction when applying the chart search to BP22 or to unrestricted Route A.

These are applicability guards and elementary calculations, not a full review of the BGV/cylinder imports, affineness after deleting infinity components, or the polynomial-descent formula. Those remain with the current chart owner and independent reviewers.

## 3. Current Route-A proof obligations

Reviewed AP/AG now gives a legal source-dependent coordinate W whose TOTAL FIRST trace has a pole at every actual nonproper component whenever the map is nonproper. It handles all missing primes, residue degrees and tied dominant factors. Its universal regularity counterpart remains unproved; a detection theorem is not its proof.

The exact paths are alternatives:

    universal original-source Tr(W) regularity                 OPEN
       -> reviewed detector / finite / four-identity consumer

    reviewed BP22 equality + irreducible support
       -> one missing residue-one prime
       -> trace regularity / another source contradiction      OPEN
       -> inverse; plus coverage outside that sector           OPEN

    single missing prime + supplied simple-pole coordinate
       -> reviewed AP companion integrality and 2<=m<=a
       -> SF explicit kernel class and translation threshold   AUTHOR
       -> annihilation, target descent, or trace regularity    OPEN

    valid polynomial Puiseux chart
       -> SF b_a=0                                             AUTHOR
       -> remaining coefficient/source impossibility           OPEN
       -> original-source coverage and inverse                 OPEN

The old finite multibranch all-k trace test stays saturated after C/126. No extra calculation of the same test is assigned. The SF kernel identity and the target-descent implication are not excuses to rename their still-open hypotheses as source data.

## 4. Coordinator / PLAN integration proposal

Preserve all current AP, AG, C, R1, H_B, UNION, ACQ, BP22 and T123 owners. This file is a handoff, not a second task queue. PLAN remains authoritative.

The immediate input to the already running ONE-PRIME-monomial-jacobian worker is packet 03's retained-line ramification guard plus packet 04's b_a=0 constraint. Audit the smooth-normalizer and q*mu degree scopes before treating its chart as an arbitrary-source replacement.

For the A0/simple-pole worker, packet 01 identifies exactly which centered power realizes the nonzero class. A candidate annihilation proof must act on that actual class; ordinary polynomial exactness is insufficient. Packet 02 separates normalizer preservation from target-ring descent and supplies tests against replacing the latter by trace averaging.

Proposed evidence nodes (all AUTHOR, review pending; no parent promotion): SF_COLLAR_KERNEL_CLASS, SF_SOURCE_TRANSLATION_THRESHOLD, SF_CYCLIC_RETAINED_GUARD, SF_PUISEUX_RESONANCE. Map their dependencies from the exact files above rather than guessing canonical node IDs. The authoritative PLAN/graph files were not overwritten by this connector packet.

## 5. Independent review requested, not claimed

Review the following separately:

1. CK: codifferent order, existence of the regular target primitive, trace of differential residue f rather than a*f, the connecting-map convention, and the exact AP/A0 source hypotheses.
2. ST: the exact polynomial Z and Gauss valuation, extension across every height-one prime, local nilpotence without an integral slice, and the distinction between R and S. Rentschler is a classical imported consumer, not a new descent producer.
3. CG: verify the retained-chart calculation against the actual Part A.2 wording and propagate only the implication it invalidates. Do not turn it into an invalid q=1 conclusion.
4. PC: verify source polynomiality, polynomiality across the chart boundary, the Laurent exact-differential residue and the precise coefficient b_a. Check whether the existing descent equations already encode this restriction.

No independent reviewer was invoked by this session and no new theorem has been promoted beyond author level.

## 6. Actual execution and frozen files

Commands actually executed in /mnt/data/routeA-SF:

    python check_sf.py > run.log 2>&1
    python -m py_compile check_sf.py
    cp checks.json checks.first.json
    python check_sf.py > replay.log 2>&1
    cmp checks.json checks.first.json
    cmp run.log replay.log

All final commands exited zero. Python 3.13.5, SymPy 1.14.0. There are 2,810 exact assertions, covering original-coordinate and collar differentiation, multiplication-matrix differential traces, residue extensions, every basis-weight codifferent test in the finite controls, the translation threshold, positive automorphism coframes, non-Keller descent/averaging controls, cyclic retained-line ramification, and the Puiseux resonance coefficient.

A development-only matrix-power cache omitted exponent 5 in the a=1 control and raised KeyError. The cached range was enlarged before publication and all controls were rerun. No theorem or test expectation was altered to suppress a mathematical failure. An earlier 2,499-assertion run preceded adding the new chart tests; the final count is 2,810.

The executed checker is byte-identical to the published blob, confirmed by comparing local git hash-object with the remotely fetched blob SHA:

| file | Git blob |
| --- | --- |
| 01-collar-coefficients-and-trace-kernel.md | 4cabcd388a4a3fdbd9ed38429c130c5f030f32c7 |
| 02-source-translation-and-target-descent.md | a707dd48227da593f75f647d6f9ab9c2b7675a64 |
| 03-cyclic-chart-source-guard.md | 3b6143c938fcfa225fad71b865382964ff50ff7d |
| 04-puiseux-resonance-coefficient.md | fc8ce5d265ea45fefe23219ed845741d970a5358 |
| check_sf.py | c2057a7f2e107491137183bbe6af0a0e0559a9fd |

SHA-256 of the executed checker:
353765a2d5c02945363d9a128187e454f2d981db3bb201b48ff54b4566486311.
SHA-256 of checks.json, run.log and replay.log (the same deterministic JSON):
ea6cdf1b4555fee18899b6cb533957a7bcbe4ebe4265a9cd35ccccb571594559.

These finite checks do not certify the cohomology theorem, its source applicability, all-source coverage, novelty or independent review. The standalone tests use no actual nonproper Keller example. A raw-source download was actually attempted and failed with DNS resolution; no complete shared checkout, full scripts/gate.py or Lean build was available or run. No local-shell git push is claimed.

## 7. Remote-main checkpoints

- a8456ff6418674cc01c78c4edd927991ce2658e8: source-forcing task and ownership.
- 4e63e465aa4830bd635639cca91b4ba9e8a39111: collar/kernel class formula.
- d25b395bdbdc527f497ae6887d6f7fd87a7c7d77: source translation and target descent.
- 50a346aed8722b648a039132a11b873bd5a0cb40: cyclic retained-source guard.
- c4e852eb1b3a4ac2daa65fd0e434fe6979ea9c79: all-index Puiseux coefficient vanishing.
- 758bede59295249d9dd7bdf6dedbaf35a2f84a98: executed checker.
- 1aecdeebd2dd6433389193b5c534d43b57feb057: exponent/total-degree wording correction.

All writes were authenticated Contents-API commits to remote main in this owned directory. One write encountered a genuine concurrent-head conflict; main was refreshed and the new-file write retried without force. Incoming source/chart, PLAN and UNION-CORE commits were preserved. This is a mathematical checkpoint with an unresolved universal producer, not completion of Route A or JC2.
