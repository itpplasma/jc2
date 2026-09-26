# G03 — source-qualified frame-free defect checkpoint

**Status: OPEN.** I found no new inequality forced by the full affine
complement action, and no exact full-complement counterexample to the
source-qualified candidate below. The useful output is the sharp target
inequality and the first missing bridge.

## Source contract and exact numerical target

Use the actual complete irreducible active support (C) of one noninvertible
plane Keller map (F:\mathbb A^2\to\mathbb A^2), with (A^1) normalization,
ordinary nodes, and all other finite singularities unibranch. Keep the same
finite normalizer, marked original plane, transitive degree-\(\mu>1\) action
\(\rho:G\to\operatorname{Sym}(\Omega)\) of the **full affine complement**
\(G=\pi_1(\mathbb A^2\setminus C)\), all inactive decorations, and every
missing-prime label, including the (u) index-one omissions. At every node
retain the actual based pair of branch meridians and its disjoint-support
rule.

For a generic based meridian (m), put (M=\rho(m)),
\(w=|\operatorname{supp}M|\), and (d=|\operatorname{Fix}M|=\mu-w\). For a
unibranch point (p), let (K_p) be its local group based by the connector
in one genuine common normal-circle tube, and set
\[
  \delta_p=|\operatorname{supp}\rho(K_p)|-w,\qquad
  D=d-\sum_p\delta_p.
\]
The based connectors and (m) belong to the same tube frame (T); write
\(H_T=\langle m,K_p^{g_p}:p\text{ unibranch}\rangle\). No independent
rewhiskering, action quotient, or replacement source is allowed.

The reviewed saturated source identity, with the node branch terms retained
and then cancelled using the node rule, is
\[
  w+\sum_p\delta_p=\mu-1-u,
  \qquad D=1+u.
\]
The common-tube fixed-core estimate is
\[
 |\operatorname{Fix}(M)\cap\bigcap_p\operatorname{Fix}(\rho(K_p^{g_p}))|
 \ \ge D=1+u.
\]
These statements keep (u) in the count; they do not silently discard
index-one omissions.

The weakest **scalar upper bound on (D)** that would contradict this source
identity is
\[
  \boxed{D\le u}\qquad\text{equivalently}\qquad
  d\le\sum_p\delta_p+u.
\]
Indeed any integer upper bound (D\le B(u)) contradicts (D=1+u) only if
\(B(u)\le u\), and (D\le u\) is the largest such bound. It is weaker
than source-free (FF(C):D\le0\) when (u>0), and equal to it when (u=0).
This is a **candidate**, not a theorem: its quantifier must be restricted to
the same actual Keller source/action, with its full (G), marked retained
labels, based paths, node pairs, and all (u) omissions.

## What the reviewed inputs prove, and the first gap

The direct finite-set argument proves only the conditional statement
\(\rho(H_T)\) transitive \(\Rightarrow D\le0\). The source identity proves
that every such genuine common-tube (H_T\) is intransitive. Transitivity of
\(\rho(G)\) does not imply transitivity of this proper subgroup and gives no
upper bound on (D\) by itself. Thus the existing common-tube argument cannot
be promoted to (D\le u\).

The exact extra input needed is a relation from the same full affine
complement presentation, in the same based marking, that constrains the
actual action strongly enough to give (d\le\sum_p\delta_p+u\). In the
presentation language of the author packet, the missing input is the effect
of the full-complement thimble relations on the based local images; the
neighbourhood presentation alone is insufficient. This candidate does not
assert that a local subgroup generates (G\), nor that an arbitrary connector
tuple can be moved into one tube while preserving generation.

The closest hostile controls delimit this gap:

- The author packet's neighbourhood-group models (N1) and (F_s) have
  transitive local/node-rule actions with (D=1) at (u=0). They show that
  node commutation, local groups, common-tube data, and bare transitivity do
  not imply (D\le u\). They are actions of the neighbourhood group, **not**
  verified actions of the full affine complement, and not Keller sources;
  the existing Astra review explicitly excludes their presentations and
  braid computations from its scope.
- Reviewed C/285 gives the exact (S_3) connector control: independent
  rewhiskering can change a generating pair into an intransitive subgroup.
  It is finite permutation data, not a curve/action or Keller realization.
  Any producer must use the actual based paths in one compatible marking.
- The atlas's all-index examples (including the (C_{25}) and degree-ten
  trigonal frames) prove all-action bounds for those fixed curves. They do
  not yield (D\le u\) for the unrestricted source contract. The existing
  finite-index scans are not an exhaustive action census.

Accordingly the surviving precise open statement is: **for the actual
S07-contract Keller action of the full affine complement, prove the
source-qualified inequality (D\le u) by a full-group, connector-compatible
argument.** A proof would contradict the same-source identity (D=1+u).
No such relation was derived here, and no exact full-group action falsifying
it was found.

## Artal–Dimca check and scope

The local canonical paper is Artal Bartolo–Dimca, *On Fundamental Groups of
Plane Curve Complements* (arXiv:1507.08178v1). Proposition 1.1 gives the
rational cuspidal sextic
\[
 C:(y^2z-x^3)^2-x^3y^3=0
\]
with an (A_2) cusp and a two-Puiseux-pair cusp, and states
\(\pi_1(\mathbb P^2\setminus C)\cong\mathbb Z/2*\mathbb Z/3\). The paper
uses this projective complement result for its Alexander-polynomial claim.
It does not give a Keller map, the original finite-normalizer action, or a
marked affine-complement action with the local groups needed to compute
\(D\). Hence this is evidence that nonabelian projective curve complements
occur in a rational cuspidal setting; it is neither a Keller source nor an
exact falsifier of (D\le u\). No affine group presentation or defect is
inferred from the projective statement.

## Evidence, scope, and handoff

- Exact graph node: `C_20260923_FRAME_FREE_DEFECT_REDUCTION`.
- Existing review: Astra PASS WITH SCOPE for the fixed-set implication,
  saturated identity, and conditional (FF(C)\)-exclusion. It leaves
  (FF(C)\), arbitrary connector generation, and packet group computations
  open. C/285 independently reviews the common-tube source adapter and its
  (S_3) countercontrol.
- Theorem-size checkpoint achieved: the candidate threshold (D\le u) is
  derived as the maximal contradictory scalar bound and its required scope
  is specified. First gap: derive it from actual full-(G) thimble/connector
  relations while preserving every marked label and index-one omission.
- Consumer: the exact complete irreducible-support source in the frame-free
  reduction; a successful bound contradicts (D=1+u). Non-claims: no
  (FF(C)\) theorem, no Keller-source exclusion, no group presentation or
  action census, and no inference from Artal–Dimca to a Keller realization.
- Review handoff if this candidate is pursued: freeze one actual-source
  based complement presentation/action and all retained/index-one labels;
  ask a fresh Luna reviewer to check only the implication from its full
  thimble relators to (D\le u). Reject a proof that drops (u), replaces
  (G\) by the neighbourhood group, changes the action, or uses independent
  connectors without an actual based-path certificate.

## Provenance

Current checkout base: `de4c2a107186eeec260021c83740fa3a409a2290`;
`origin/main` matched this base after fetch. The frozen Astra review uses
base `e25c225c6b34c47c9b0c9150b872b2d4ffe896b2` and says its inputs are
committed and immutable. Current source-file SHA-256 values:

| Input | SHA-256 |
|---|---|
| `research/coord-20260922/existential-generation/proof.md` | `07c2a10bea912464160c9b7132cb4fe079c92cc2a7428d9ccce58234bc3e6507` |
| `research/coord-20260922/existential-generation/review-astra/review.md` | `7476ff13635cc3593813d8cb809b760db72f60f9a42334aec4cb2467fe91b693` |
| `research/coord-20260922/existential-generation/review-astra/freeze.json` | `9bd2aef5c5f83bbf642f16f7059eaa8a0a6daf9bda6246606f5b7fd74463ad05` |
| `research/frontier-global-20260920/C/284-heavy-r1-tube-frame-repair.md` | `0b8fd3a76e5f10bb5c67e5be6bcb7afd6270934c3f7b97477d3bfcddeadef2b7` |
| `research/frontier-global-20260920/C/285-luna-review-heavy-r1-tube-frame-repair.md` | `8b660150b97f41c134d3faba158238cc0a92088de52894d516062d6362848bc5` |
| `literature/artal-dimca-2015-fundamental-groups-complements.pdf` | `3812016b069418fc99f47166432bf02d3ee544976fa233c266a3c052cf471340` |

The current proof/review/control files have no worktree diff from the
checkout. The S07 task label is resolved here to the exact reviewed complete
irreducible-support contract above; unrelated graph key `S07` degree
arithmetic is not used.
