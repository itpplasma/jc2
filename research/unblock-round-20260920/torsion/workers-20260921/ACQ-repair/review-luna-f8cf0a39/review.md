# Independent Luna proof audit: ACQ repair

Date: 2026-09-21.  This is a review-only artifact.  I did not edit
`PLAN.md`, the proof graph, route ledgers, or the author packet.

## Verdict

```text
VERDICT: REPAIR
REVIEWED SCOPE: ACQ-repair/README.md, 01-target-and-bridge.md,
  02-result.md, all three supplied checkers, and receipt.txt; the old
  ACQ-no-stalling packet and its Luna review; the stated C/31, C/126,
  C/267, C/284--285, C/287--288, C/293--294, C/297 and C/300 inputs.
FIRST BAD BRIDGE: CC-transport claims a punctured-disk bundle from a merely
  continuous family of disks; the displayed hypotheses do not provide the
  smooth/proper ambient family needed for the invoked Lemma 6/Fadell--Neuwirth
  argument.
REPLACEMENT ARGUMENT: require a smooth proper disk embedding (or an explicit
  ambient isotopy of pairs) with D-free boundary, constant simple fibre
  intersection, and the stated endpoint path; isotopy extension then gives
  the required punctured-disk bundle and the H7 inclusion.
CONDITIONAL SUFFIX THAT SURVIVES: Lemmas 1--5', Lemma 6 under B1--B4,
  Lemma 6A, Theorem A0, and Theorem A under H1--H9 are valid at their
  literal conditional scopes.  The A4 row is valid at the frozen real-ray
  scope; C/297 is a valid A0-only row.  The C/293 row needs the same
  regularity repair and an explicit distinction between sigma_1 and the
  transported stem s_1.
UNNECESSARY DEPENDENCIES: no W=A^1 Lemma 6 claim, arbitrary endpoint
  rewhiskering, or direct H=G assertion is needed for Theorem A0/A.
NON-CLAIMS: no universal H1--H10 producer for H_A/H_B/H_C and no JC2
  conclusion follow.
REOPENING CONDITION: promote the certificate only after CC-transport is
  stated with the replacement hypotheses and the C/293 connector notation
  records a path ending in B_1; then re-review the changed packet/instances.
```

The repair is local and exact: it does not invalidate the conditional
acquisition theorem.  It does prevent promotion of the geometric
CC-transport certificate exactly as written.

## Frozen input and provenance

The requested review base is the local `main` commit
`f8cf0a391f5137bcad7eebbf503dc97f9b68bce1`.  The author packet is the exact
commit `aa6ae2adebda26ae8ea82fa776dae31d7b625280`, whose tree is not a
descendant of that base but whose packet blobs are the files present at the
requested base.  `origin/main` advanced during the review; that later state
was not used to change the frozen candidate.

Packet SHA-256 values at freeze:

```text
README.md              ec8c5d5bca56c0fd42cb37f2aa3afd457e6e1c8c177349250b600e890de80bf3
01-target-and-bridge   f0f6c74629965a77488a1db1521be84f630c6c0a3369a0efdf9beb298c7cbeaa
02-result.md           488a73d461d2167cbb3b66ab0676f269506b126115f3bc968dc9ef611fdae285
acq_repair_finite.py   ddaf86f4074a1fa9f115a1c354961d241d58e5c703ef5d34fe8c7e94bb46137f
acq_repair_free.g      303c89a38f5f2ca5490d209638b73293fcd0a33ad7f0c6cb5a5863d7db9a0ff9
acq_repair_geometry.py 50f281a1405d56de80738f3b85bb527b1ae4dcead0f2ae6348fa0bd7d2e364ad
receipt.txt             47974a4be6438b57196d9f8d556b4c66f0bf2f937af91b0dc6066f8c4a2a5260
old Luna review         1853e42eb9c1b7eaeb14c1e8d31927501e5aa6ddcd18666a69c8763c4ff79936
```

Key consumed dependency hashes agree with the packet's provenance: C/31
`426f1de9af3536a9cdb5ea81b90515ef72b4646d1503dcea19cd3b425bc6e5f0`, C/126
`6bfe38cca99e767a51f7e40a375e3cc380ac8a3215eed668cca2c63748389065`, C/267
`7a9ba962565d6cf1e995f9f1ea9766ca0326a34eca7676aaea6df7b425bd0c79`, C/284
`0b8fd3a76e5f10bb5c67e5be6bcb7afd6270934c3f7b97477d3bfcddeadef2b7`, C/285
`8b660150b97f41c134d3faba158238cc0a92088de52894d516062d6362848bc5`, C/287
`ec5748361dc1cc66558ca64043289bf564d46aa13a6c20b2f1565b91b468652f`, C/288
`f4c1140baaa8bc2fdb2399a28952ac213934b7706a53c75d4dc14321559105a7`, C/293
`3eb992a3c0e5ce0ae5b98afa2e7d93273ac36ce46ac0559a7c7e68d2b2d4bd9d`, C/294
`cd97728324b6b37aaf194bff4f94efd4a1624b96f0d26c3a042161255755d0a4`, C/297
`56e24fd8c6651c962d5697466d2de1faaf0a984111660a2601de47fc8bed380a`,
and C/300 `0ac4f9f64f38858784c3efbd00e738bfe0764b9a3cae01a5a5f552b119365187`.

## Repaired obligations from the prior Luna failure

### C/31 multibranch fixed set

PASS.  The repaired Lemma 3 states exactly

```text
A_j = Fix(rho(K_j)) intersect (intersection over all local analytic
    branches b at y_j of R_(j,b)),       |A_j| = n_(y_j),
```

with every branch set transported through the same connector.  It uses only
the inclusion

```text
intersection_j A_j subset intersection_j Fix(rho(K_j))
                         = Fix(rho(<K_j>)).
```

It no longer asserts the false broad equality with one branch/tube retained
set.  The unibranch and ordinary-node equalities are explicitly restricted
to their reviewed frames.  The L3 mutation correctly demonstrates why the
old equality cannot be restored at a general multibranch point.

### Separation of A0 from the chain producer

PASS.  Theorem A0 takes an independently supplied actual transitivity
certificate for the generated image and an H10 nonempty intersection.  It
does not require a disk chain.  Theorem A separately assumes H1--H9 and
proves generation; it does not turn the existence of a chain into a
conclusion.  The C/297 row is correctly A0-only, and the controls reject
normal generation in place of actual transitivity.

### H1--H10, connectors, and same-bundle conditions

PASS for the conditional theorem, with one presentation repair in an
instance.  H1 is the recorded monic regular projection.  H2--H5 explicitly
include open disks, boundary avoidance, coverage, connected consecutive
overlaps, a common basepoint, puncture-free overlap points, and stems in the
already acquired punctured disk.  H6 records both the local connector
`tau_j` and the stem `s_j` with the same endpoint.  H7 is an explicit local
core inclusion and H8 is the exact normalizer-times-acquired-subgroup
condition.  H9 is an explicit certificate for free steps.  H10 is the
separate count certificate displayed in Theorem A0 and sourced by the
forest, one-point, weighted, or cycle frames; it is not silently inferred
from H1--H9.

AC' now requires BOTH `tau_j` and `s_j` to lie in the same acquired bundle,
with the same basepoint and endpoint.  OC' additionally requires the local
fibre-to-core inclusion supplied by CC-bundle.  The algebra is correct:
`h_j in F_j` and `F_j <= h_j^{-1}K_jh_j` imply `h_j in K_j`, hence the
normalizer condition.  M5 and M4 are appropriate hostile controls.

### Affine fibre surjection and properness

PASS WITH SCOPE.  Lemma 6 is now only a relatively compact, proper smooth
disk-bundle statement with a D-free collar.  Its exceptional-fibre step
uses codimension-two transversality in the open four-manifold; this is
appropriate after the stated closed/smooth fibre subsets are removed.

Lemma 6A is the needed global affine statement and is independent of the
invalid `W=A^1` constant-radius claim.  The monic Cauchy bound
`M(x)=1+sum |a_k(x)|` supplies a continuous section.  Over the discriminant
complement the punctured-line bundle gives fibre generators plus section
loops.  Each section loop around an exceptional base value is null in
`{|x-c|<=epsilon, |v|>=M(x)}` by the explicit rescaling homeomorphism.
Transversality moves loops off the finitely many exceptional fibres.  Thus
the fixed regular affine fibre surjects onto `pi_1(A2\D)`.

This is a direct fixed-polynomial argument, not a universal incidence-space
or deformed-member argument.  The claim remains conditional on H being the
actual reduced monic equation of the complete divisor and on the regular
fibre hypothesis.

### Disk-chain boundary, coverage, and basepoint hypotheses

PASS.  Lemma 5 uses van Kampen only after H2--H5 are stated.  The union of
successive open disks is simply connected by van Kampen, hence an open disk;
deleting finitely many punctures leaves the relevant overlaps connected.  H3
puts every puncture in the final disk, and Lemma 5' supplies the exterior
surjection to the whole affine fibre.  The common basepoint and each stem
are explicitly in the puncture-free acquired region.  The definition of
fibre-level stalling now includes every one of these conditions, not only
overlap connectivity.

### OC local-fibre-to-core inclusion

PASS.  CC-bundle requires `Delta_(x_*)=U_j`, a regular comparison fibre,
and an open disk `U'` inside `Delta_(x_1) cap B_j` containing every point of
`D cap Delta_(x_1)`.  Lemma 5' then gives the inclusion of the comparison
fibre group into the local ball group.  Lemma 6 identifies the own-bundle
fibre image with the bundle image, so the displayed H7 inclusion is genuine.
The previous weaker phrase “a fibre inside B_j” is not used.  CC-slice is
also valid when the whole chain disk lies in the local ball.

## First unsupported bridge: CC-transport regularity

The proposition states CC-transport for a “continuous family of open disks”
with constant `#(D cap Delta_t)` and invokes Lemma 6(iii) to conclude a
trivial punctured-disk bundle.  Lemma 6(iii), however, assumes a smooth
proper disk embedding with a D-free closed collar.  Continuity of the disks
alone does not specify an ambient isotopy, a proper pair, or the regularity
needed for Fadell--Neuwirth/isotopy extension.  A constant set cardinality
also needs to mean a finite simple intersection divisor; otherwise the
claimed local triviality is not established by the displayed proof.

The exact replacement is:

```text
There is a C^1 (preferably smooth) proper embedding
Phi:[0,1] x Dbar -> [0,1] x L_(x(t)), with Delta_t=Phi({t} x D^o),
D disjoint from Phi([0,1] x boundary(Dbar)), and D cap Delta_t a
finite reduced divisor of constant cardinality.  The basepoint path is
specified in the complement and joins the two endpoint fibres.
```

Alternatively, provide an explicit ambient isotopy of the pairs
`(Delta_0,D cap Delta_0)` and `(Delta_1,D cap Delta_1)` with a collar fixed
off the selected punctures.  Isotopy extension then supplies the bundle
trivialization, and the inclusion of fibre fundamental groups follows by
transport along the specified path.  This is a complete local repair, not a
new global theorem.  It leaves Theorem A valid because H7 may simply retain
the fibre-to-core inclusion as an explicit certificate until this regularity
is supplied.

## Instance table audit

* **A4 real ray:** PASS WITH SCOPE.  The frozen A4 review supplies the
  literal real-ray punctures, hub bundle, fifth-order wall separation,
  actual normal-tube paths, CC-bundle inclusion, OC/AC paths, and the forest
  count.  The repair table correctly uses it only for real `delta >=45/64`,
  the complete irreducible `A1` divisor, and the already reviewed source
  interfaces.  The supplied geometry script is only a sample replay; the
  independent A4 review is the load-bearing evidence.

* **C/293 deepest corridor:** REPAIR.  The underlying C/294 based corridor
  proof is sound, and it supplies an explicit smooth chord family that can
  satisfy the strengthened CC-transport condition.  But the row currently
  says in H5 that `sigma_1` is constant and then in H6 writes `tau_1:=s_1`
  without saying that this `s_1` is the nonconstant transported stem
  `sigma_1 . p` ending in `B_1`.  If `s_1` is read as the H5 constant path,
  its endpoint is not in the cusp ball and H6 fails.  Rename the H5 path
  (or explicitly say “H6's s_1 is the CC-transport stem”) and record the
  endpoint path into `B_1`; then `h_1=1` and the one-point H10 count are
  valid.  The 29 numerical samples are not the proof; C/294's written
  separation inequality is the relevant source.

* **C/297 root-of-unity pair:** PASS WITH SCOPE as an A0-only instance.
  The reviewed based Zariski--van Kampen words give the actual generated
  image, and C/273--274 gives the same-frame retained intersection.  No
  disk chain is claimed or needed.

* **C/300 forest:** correctly count-only.  Its frame gives H10 but not H7/H8
  or joint generation.  **Two-point cycle:** correctly count-only; the
  `epsilon` leakage is not bounded.  **C/307:** correctly unavailable and
  not called an instance.  **R1-nofold:** correctly not an instance because
  CLEAN-CHAIN/H2--H5 remain unproved.

## Controls and independent replay

The supplied finite checker passed in the current environment, including
the repaired disjoint-block step, the C/31 multibranch mutation, the NS
frame, M1/M4/M5/M7/M8/M11, and the cycle controls.  The supplied geometry
checker also passed its A4, C/293 sample, and M9 checks.  GAP was not
installed in this review environment, so the receipt's GAP run is retained
as author provenance, not counted as a new replay.

I wrote and ran the independent standard-library oracle
`check_independent.py` in this review directory.  It checks 1000 random
overlap identities, an independent disjoint-block forest datum and its
overlap mutation, explicit S3 normalizer-frame generation/loss, and the
transitive-action/no-fixed-sheet implication.  It returned:

```text
INDEPENDENT_ACQ_REPAIR_ORACLE_OK
```

These finite checks do not certify the analytic bundle or source
applicability; those are covered only at the exact written hypotheses and
the named independent source reviews.

## Exact remaining producer

The packet does not produce H1--H10 for a new universal member.  The first
open producer remains:

```text
for every residual H_A/H_B/H_C member, construct one actual regular monic
projection and a puncture-complete based disk chain whose H7/H8 certificates
use the same actual connector frame, or provide a direct actual transitivity
certificate plus an H10 count.
```

In particular, labels, abstract transposition trees, arbitrary pure-braid
continuation, shared meridians, and normal generation remain insufficient.
The repaired packet gives a precise interface for a future producer and
validates the already reviewed A4 and C/293 mechanisms after the local
notation/regularity repair; it does not close H_A, H_B, H_C, or JC2.

No commit, push, staging, or authoritative-state edit was made.
