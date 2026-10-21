# Worker handoff

Owned directory: research/experiments/source-first/orbifold-bmy-retained-sheets-20261021/
Read base: 3d36234b3e951ed398cc4c7fac2bf6577b51497f
Verdict: OPEN — BEFORE/AFTER surviving hypothetical Keller class unchanged.

VERIFIED: crepant fractional pullback still has orbifold proportionality.
Raising missing coefficients to one yields the nonproportional inequality,
with retained-sheet, singular-point and marked-intersection corrections.
VERIFIED: exact B4/L5 infinity resolutions and target Zariski certificates;
all affine-lc standard weights have positive raw source slack for every
sheet count satisfying the plane Euler relation. No profile is excluded.
VERIFIED: archived w4r2/proof.md:57 falsely asserts cubic T_(2/3) effectivity;
a nef divisor has intersection -1. Its local fold identity remains valid.
VERIFIED: full non-Keller controls lose etaleness away from S_F;
automorphisms are vacuous. Three-dimensional BMY is out of scope.
VERIFIED: 113 exact checks, 12 rejected mutations, eight Zariski/nef certificates.
Langer v1 theorem/hypothesis read depth is recorded; original KNS/Miyaoka
positive-part versions remain RECALLED and unused. Worker-only, unreviewed.

Files and SHA256 (relative to the owned directory):
check.py  08023a6f5c8a46656df7e23532c043ad4b1d7e8b404cf9547f4385a0eaf3fe0a
zariski.py  3e6a51b2aa0c673cf208aed699abc8800b4ee4327d059b7d8e956bcb17472560
freeze.py  18e6c16ef16b82575d2999f062a1fbb11974c2309ce5ca2b9c3255ca6541f26e
checks.json  9bb3ed63d09cc7683287c2cecdfe85e1c89f606016953c856f6ef408be4f477e
archive-audit.json  2db511a34c8b67d380db453ffe6edd7b3bfc5660a46a6cfef523449086edf79b
literature.md  8eb9f3bc06b045c33c022fc109f38f56593235ed4ea4a4c86034d73fde3ac3e5
result.md  e32fbc79945bb29bc10f6e701200b3543b9c509829d5c63a6ecd82db66184a53
freeze.json  c88d841308380ba4dbebb13f87e071e70658ba0b237f55ca2a069821210a43e3
handoff.md has no self-hash; freeze.json records the noncircular policy.

Re-run from /Users/ert/proj/jc2:
```sh
.venv/bin/python research/experiments/source-first/orbifold-bmy-retained-sheets-20261021/check.py
.venv/bin/python research/experiments/source-first/orbifold-bmy-retained-sheets-20261021/freeze.py
```

Archive: live and c63b7036 graphs searched; equivalent w4r1/w4r2 packets
were read and proved byte-identical to their archived versions. See audit JSON.

HYPOTHESIS — first unproved implication: the full global Keller source
forces log canonicity (including Q-Cartierness) of the raised pair (Y,B_+)
at missing points over affine singularities. Crepant lc does not imply it.
Even on its lc subclass, the source negative part remains undetermined.

Recommended next step: obtain a source-forced local discrepancy/lc statement
at an unavoidable missing point before computing a strengthened source BMY
correction. Do not repeat the resolved target checkpoint or inherit the
archived false fold effectivity premise.

Only the owned directory was written. No delegation, commits, pushes,
cluster jobs, shared-state edits or new third-party downloads. No worktree.
