# Luna Max review: finite passport enumeration

Reviewer: Luna Max, 20 September 2026. Frozen base:
`d17e989e36b11c261b9d137216fd63ac08f5d9e6`.

Reviewed packet and scripts:

- packet `research/unblock-round-20260920/packets/P-S04-passport-enumeration.md`
  (SHA-256 `2a973dc7853bb814a2496e6d4639a755d00eab4e558d07ca5bbb3281a703de66`);
- enumerator `P-S04-passport-enumeration-enum.py`
  (SHA-256 `b0c04a55f741384b745edc109721a36de24d4074bd6f66717c05467c558023e0`);
- controls `P-S04-passport-enumeration-controls.py`
  (SHA-256 `4d162f098ed64154b2bdfdd47c8e1d8c614ad531006dd04e31cadaa3439f5d42`).

## Verdict

**PASS WITH SCOPE / EXACT-COMPUTATION-SCOPED.** The `K=16`, `mu=5..12`,
`k<=2` enumeration and its binding-constraint/K-sweep conclusions reproduce
the packet's finite output. They exclude no passport cell. The result is a
calibration and a warning about unbounded `K`, not a JC2 theorem.

## Independent replay and checks

The enumerator was run at `K=16`; all listed cells have survivors and the
minimal-passport and binding tables reproduce. The controls reproduce the
automorphism and non-Keller checks, the repaired fibre identity, the threshold
mutation, the low-`K` zero counts, and the increasing counts at
`K=16,17,20,32,64`. The control script contains an absolute scratch-path
import; a temporary symlink to the frozen enumerator was used solely to make
that import resolve. No source code was changed and the imported bytes were
the hashed repository file.

The arithmetic interpretation is sound at the packet's input scope:
Jelonek's displayed cap is the only imposed upper bound on the `m'_i`, and
that cap grows with `K`. Therefore fixing `K` is essential; `mu<=12` alone
does not make the passport set finite. The output's observation that the
recorded system remains nonempty at `K=16` is exact finite bookkeeping.

The repaired identity tested by the controls is

    d_C = chi(C) + E_C + R,

where `R` is affine ramification of the restricted second coordinate. It is a
control identity and is not silently promoted as an unrestricted passport
constraint. The conditional one-special-point lemma remains conditional on
the packet's `(E1)` input.

## Boundaries

Do not infer an upper bound on `K`, a finite all-degree enumeration, an empty
passport cell, or a JC2 consequence. The enumeration carries the recorded
RET/E2/ESC/Jelonek/monodromy inputs and does not reprove their source
applicability. The `E1` special-point lemma remains conditional and is not
promoted. The first unresolved use is a source-faithful degree bound or other
constraint that controls `K`/`m'_i` uniformly.

Promotion: **EXACT-COMPUTATION-SCOPED with independent replay** for
`UNBLOCK_20260920_PASSPORT_ENUMERATION_K16`.
