# Review and integration handoff: alpha1_r_collapse

Candidate: `alpha1-r-collapse-weighted-lattice-20260914.md`.
Evidence: AUTHOR PROOF, independent review pending. No repository status changed.
Proposed application base: `372341340eb1a9b6dbd169c1c0dd79d541c112bc`.
Initial reading base: `d8e46b5c2d0d591909fa0cf90309ff5564ac257f`.
The comparison between these commits changes none of the eight requested
mathematical notes. No special-family/ODE result in that comparison is used.

## Review target

Prove or break the following exact implication, without importing an earlier
collapse claim: F,G polynomial, their ordinary tops (epsilon r w^b)^m and
(epsilon r w^b)^n, full transverse top rows epsilon^m r^m w^(bm) and
epsilon^n r^n w^(bn), b>=3, 2<=m<n, gcd(m,n)=1, b<=m+n, and the complete
J(F,G)=-kappa(r+w)^(b-2), kappa!=0, imply deg_r F=m.

First audit the claimed derivation of the transverse bounds from the supplied
literal H4 descent and top forms. Then independently derive (not copy):

1. The complete high-w root-projection form, including every lower mode.
2. The first exposed edge's BOTH-face power equation and ord_r Q=1.
3. DQ dR=qR dQ and the integer centralizer kernel from that divisor.
4. The formal z-root correction down to the actual nonzero source layer;
   negative powers are auxiliary rational series, never coordinate changes.
5. The finite-pole budget l<=e-1, including fractional local resonances.
6. The infinity resonance: mu_a invariance forces (lambda-c k)/a integral;
   at k=b lambda/D this is lambda/D. Then perform the kernel subtraction.
7. The no-gap degree deg[(M/rad M)N]=1-s and final first-edge contradiction.

Try first to falsify points 2, 4 and 6. The 44MN'-11M'N=44 control MUST
survive the angular-only statement. The primitive-valuation-two control MUST
retain its fractional root kernel. A proof that loses either distinction is
not the theorem in the candidate.

Reimplement the algebraic oracles rather than treating the author's 4,490
checks or 254 probes as independent mathematical review. Retain all AGENTS
controls, including complete later defects and both extreme-control roots.
Classify each arrow and identify the first failed one, or write an independent
scope-faithfulness/PASS report. Do not work on H6, G0/G1, H5 or the B16 family.

## Proposed integration entries (NOT APPLIED)

If the author-proof checkpoint is accepted onto a lane branch, add a short
H3 status line to PLAN.md, with the actual integration time and owner:

> POST-B16 alpha1_r_collapse AUTHOR PROOF under the reviewed b<=m+n,
> polynomial-descent and shifted rw^b scope. Mechanism: first-edge primitive
> r valuation, finite exact root correction, lattice principal-pole no-gap
> lemma. Independent review pending; no existing H3/H4 status promoted.

Proposed proof-graph node (adapt formatting to the actual graph schema):

```yaml
- id: direct-alpha1-r-collapse-weighted-lattice
  status: AUTHOR-PROOF-review-pending
  review: not independently reviewed; do not promote from exact probes
  files:
    - research/general-pq-carry-20260911/alpha1-r-collapse-weighted-lattice-20260914.md
    - research/general-pq-carry-20260911/check_alpha1_r_collapse.py
    - research/general-pq-carry-20260911/oracle_alpha1_r_collapse.py
    - research/general-pq-carry-20260911/probe_alpha1_r_collapse_companions.py
  depends_on: [direct-h4-descent-ring-adapted-chart]
  result: >-
    Author proof of deg_r F=m for b>=3, 2<=m<n, gcd(m,n)=1, b<=m+n,
    polynomial F,G with shifted tops (epsilon r w^b)^m and ^n and complete
    source -kappa(r+w)^(b-2); transverse bounds derived from literal descent.
    All rational homogeneous resonances are absorbed using ord_r Q=1.
  boundary: >-
    Independent review pending; no coverage or general-b residual emptiness.
    H3's existing collapse premise must not be removed before acceptance.
```

No new node may depend on the existing H3 collapsed consumer to produce its
own collapse premise. That would be circular. The abstract chart theorem is
self-contained; H4 is used only for the literal-chart-to-support interface.

Add a frozen-check entry with command
`python3 -B research/general-pq-carry-20260911/check_alpha1_r_collapse.py`,
including the oracle and candidate among its digest inputs, using the actual
current frozen-check schema. Then run `python3 scripts/gate.py --freeze`,
inspect the diff, and commit the coherent AUTHOR-PROOF checkpoint on the
lane branch. Do not fabricate a PASS entry without running that gate.
Do not push to main or max. No push command is included here.

## Applying the supplied additions-only patch

These commands describe reproduction; none was executed against the actual
repository during this run. They require a complete authorized local clone.

```sh
git status --short                  # require a clean worktree
git fetch origin
git switch -c alpha1-r-collapse-20260914 372341340eb1a9b6dbd169c1c0dd79d541c112bc
git apply --check /path/to/alpha1-r-collapse-20260914.patch
git apply /path/to/alpha1-r-collapse-20260914.patch
python3 -B research/general-pq-carry-20260911/check_alpha1_r_collapse.py
python3 -B research/general-pq-carry-20260911/probe_alpha1_r_collapse_companions.py
# Complete the scoped PLAN/graph/gate integration above, then commit locally.
```

The patch deliberately adds the proof, oracle, checker, probe, packet and
handoff only. It does not overwrite a concurrent PLAN or proof graph, promote
an unreviewed theorem, or pretend that the repository-wide gate ran.

## First remaining blocker

Review/integration: independent mathematical audit of this frozen candidate,
followed by the real repository gate and a branch commit.

Mathematics after acceptance: the complete general-b H3 R5(iv) collapsed
pole-order endgame, including the b-m extra coefficient ODEs when b>m.
Neither that endgame nor any coverage claim is a result of this delivery.
