# Cross-model review — R30_Q3_TWO_TWO_ONE_ONE_G5_PROJECTION (note 32)

Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field
(`research/r30-general-polar-rules/33-q3-two-two-one-one-g5-projection-luna-review.md`).

19 September 2026. Independent second-opinion review of note 32, in addition
to the already-recorded Luna Max review (note 33, which also covers notes
30-31).

## Frozen inputs

Base commit `6d6e57ecf555ae4a63da779d8fb05b05937ad8ab` (current `main` after
today's SageMath-10.9 checker repair). SHA-256 digests at that commit:

```text
ea69675484987212f84b5b27272bce8534738a02824faaf2eb5df34e5b1bf36d  32-q3-two-two-one-one-g5-projection.md
da9f7d256c0e903f6e5d77a835da7ea6156b0a16dd09b698eeb51adbfc17f756  33-q3-two-two-one-one-g5-projection-luna-review.md
1df73e0fa3ee6e48ac6494f81a0edf46a1505b7ff68d92c7b86e9b2a2c8470fc  check_q3_two-two-one-one_g5_projection.py
9865b305e7831ea34f245ffd969860795b632e80982fe456e3e281f17d160021  check_q3_two-two-one-one_g5_interpolation.py
```

The `.md` digests are unchanged from the Luna review's frozen list; only the
two checkers' digests differ, because of today's repair commit
`6d6e57ec` ("Repair eight checkers for SageMath 10.9 and re-freeze them from
real runs"). I inspected that diff directly: the only change is the
subprocess invocation (`sage -python -` on stdin, removed in SageMath 10.9,
replaced by writing the worker to a temp file and running `sage <file>`);
the `SAGE_WORKER`/`EXTRA` mathematical payload strings are byte-for-byte
unchanged. This matches the task briefing and I confirm it directly rather
than taking it on trust.

## Replay

```text
$ python3 check_q3_two-two-one-one_g5_projection.py
PASS R30 q3 [2,2,1,1] generic J2/J3 and g5 fingerprints
...
PASS R30 q3 [2,2,1,1] generic g5 T-projection replay
resultant factor: const*a*(a+1)*P^8*R^8*(S-1)^8*H
H fingerprint (degree,terms,deg_a,deg_S,deg_P): (22, 814, (6, 17, 13))
gcd(H,P*R*(S-1)*(S^2-4P)) = 1
gcd(H,a*(a+1)) = 1
...
a0_slice: OPEN: no unit certificate
aminus1_slice: OPEN: no unit certificate
U0_projection: OPEN: no unit certificate
...
witness g6 gcds with f: 1, 1; both contacts are exactly 6
```
Exit 0. Output matches note 32 and the Luna review's recorded replay
verbatim (same fingerprints, same three OPEN probes, same witness cubic and
`g6` residues).

```text
$ python3 check_q3_two_two_one_one_g5_legal_survivor.py
PASS: both generic g5 equations vanish, all legal factors nonzero, both contacts exactly 6.
PASS: rank 2 on the legal four-parameter g5 locus; local dimension = 2.
```
Exit 0, matches note 30/33.

## Independent derivation

Note 32's central claim is a factorization of a characteristic-zero
resultant obtained by the project's own matrix-subresultant elimination.
I rebuilt the two primitive g5 numerators with fresh code (own iterative
stationarity solver `solve_jet`, own series-composition routine
`compose_trunc` — neither copied from the project's `eval_poly`/`g5_at`),
then computed the resultant with Sage's own `resultant()` and factored it
with plain polynomial division, independently of the project's linear-
subresultant method:

```text
$ sage review_20260919_sonnet_g5_projection.py
fresh g5 fingerprints match notes 24/32: [(15, 193), (15, 235)]
own resultant: total degree 48 terms 3693
H fingerprint: (22, 814, (6, 17, 13))
gcd(H, P ) is a unit: True
gcd(H, R ) is a unit: True
gcd(H, S-1 ) is a unit: True
gcd(H, S^2-4P ) is a unit: True
gcd(H, a ) is a unit: True
gcd(H, a+1 ) is a unit: True
PASS: independent resultant/factorization reproduces note-32 T-projection
```

This is a genuinely different computational path (direct resultant +
division, vs. the checker's linear-subresultant elimination via `U*T+V=0`
and the quotient identity (5) in the note) and it reproduces the exact same
factor structure and the same `H` fingerprint `(22,814,(6,17,13))`, with the
same six coprimality facts. Script:
`review_20260919_sonnet_g5_projection.py` (sha256
`7a3091bebcc4581581194f12d9df81769269879df0b37201dbe7a9d4d011e5a0`).

I did not attempt to resolve the `H=0`, `U=0`, `a=0`, or `a=-1` probes
myself; note 32 and its checker already report these honestly as OPEN
(non-unit `msolve` output), and nothing in my independent resultant
construction suggests those probes are secretly closeable — `H` is coprime
to every retained legal factor, so a zero of `H` is a full codimension-1
locus inside the legal chart, not an artifact of a division.

## Hunt for omitted strata / illegal divisions / quantifier drift

- No division by `a`, `a+1`, the discriminant `S^2-4P`, or the leakage `L`
  occurs anywhere in the resultant/factorization step; I verified this by
  reconstructing the factorization from scratch and confirming `H` is
  coprime to all of these (a division would have shown up as `H` failing
  to be well-defined, or as a spurious factor missing from my own
  computation).
- The `U*T+V=0` linear subresultant route is explicitly retained (not used
  to eliminate anything); I did not need it since I computed the resultant
  directly, which is consistent with, but independent of, that route.
- Quantifiers: the note's own prose already flags this as a checkpoint, not
  a closure ("This note makes no generic-dimension or finite-field-to-`Q`
  inference"). I agree: the three OPEN probes (`a=0`, `a=-1`, `H=0`/`U=0`)
  are genuine gaps, not resolved by anything in this node or by my
  independent replay.
- No hidden strengthening: the note's boundary text and the checker's
  printed nonclaims agree word-for-word with what the computation actually
  establishes.

## Verdict

**PASS.** I agree with the Luna Max review's verdict (PASS after the two
scoped repairs recorded there, which are prose/checker-consistency fixes I
have no objection to). My independent resultant/factorization computation,
using a different elimination method entirely, reproduces every numeric
claim in note 32 exactly. No wording repair is needed beyond what Luna
already applied.

## Comparison with the Luna Max review

Agreement on substance and scope. Luna's review focused on witness
consistency (notes 30 vs. 32 describing distinct, non-contradictory legal
points) and on confirming the checker's own subresultant/quotient identity
(5); I instead independently re-derived the resultant by a different method
(Sage's `resultant()` plus explicit polynomial division) and by an
independently-written jet solver, which Luna's review did not do. Both
reviews reach the same PASS verdict and the same open items (`H=0`, `U=0`,
`a=0`/`a=-1` slices; generic `g5` closure remains OPEN).

## Exact scope

Fixed literal packet-13 q=3, `ell=0`, `r=2`, `[2,2,1,1]` two-double-zero
profile, generic `S != 1` chart, pairwise root separation, `lambda != 0`,
affine submersion, fixed 24-unit budget. This is a T-projection/fingerprint
checkpoint only. It does not close generic `S != 1`, does not classify
`H=0` or `U=0`, and does not address `S=1`, other partitions/passports, or
unrestricted JC2.
