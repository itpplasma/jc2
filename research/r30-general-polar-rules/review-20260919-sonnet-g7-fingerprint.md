# Cross-model review — R30_Q3_TWO_TWO_ONE_ONE_G7_FINGERPRINT (note 36)

Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field
(`research/r30-general-polar-rules/37-q3-two-two-one-one-g7-fingerprint-luna-review.md`).

19 September 2026. Independent second-opinion review of note 36.

## Frozen inputs

Base commit `6d6e57ecf555ae4a63da779d8fb05b05937ad8ab`.

```text
9226d91d001d1b6bbe0edffd010329c08dcf2ea8e80e77386a783727ace168bd  36-q3-two-two-one-one-g7-fingerprint.md
4e8b7e5aaf9f22985ec6272a8215115909423f33b8ef0d91ed5db1e926bb6fcf  37-q3-two-two-one-one-g7-fingerprint-luna-review.md
2181938c2dccb6ffdd2f876a71d3511c595bd712f220ba830c6a35e67b85dfd0  check_q3_two-two-one-one_g7_fingerprint.py
9865b305e7831ea34f245ffd969860795b632e80982fe456e3e281f17d160021  check_q3_two-two-one-one_g5_interpolation.py
```
The `.md` digests match the Luna review's frozen list; the checker digests
differ only due to today's SageMath-10.9 invocation repair (subprocess
mechanism only; I confirmed via `git show 6d6e57ec` that the `SAGE_WORKER`/
`EXTRA` payload text is unchanged).

## Replay

```text
$ python3 check_q3_two-two-one-one_g7_fingerprint.py
root 0 cubic-jet stationarity: PASS
root 0 g7 fingerprint: (23, 993, (6, 14, 16, 3))
root 1 cubic-jet stationarity: PASS
root 1 g7 fingerprint: (23, 1289, (6, 14, 16, 3))
PASS R30 q3 [2,2,1,1] cubic-jet g7 fingerprints
```
Exit 0, matches note 36 and the Luna review exactly.

## Independent derivation: the order-of-exactness argument

Note 36's key non-obvious claim is not the raw fingerprint arithmetic (a
routine, if large, symbolic computation) but the *order-of-exactness*
argument: since the cubic jet makes the critical graph stationary only
through order 3, the graph itself is only accurate to `O(s^4)`, yet the
note claims this already makes the order-7 Euler coefficient `g7` exact,
with the first error appearing at order 8. This is the specific claim the
task asked me to verify by "computing the true graph one order further."

I wrote fresh code (an own iterative stationarity solver `solve_jet` and an
own series-composition routine `compose_trunc`, structurally similar in
spirit to but independent of the project's `eval_poly`/`g5_at`/`g7_at`) and:

1. Solved the critical graph through the **quartic** jet, i.e. computed
   `t4` from the order-4 stationarity condition `[s^4] Psi_u(s,u(s))=0`,
   which the cubic-jet computation never needs or uses.
2. Recomputed `g7 = -3*[s^7]Psi(s,root+t(s))` using the quartic jet
   (branch `[0,t1,t2,t3,t4]`) and compared it, as an exact rational
   function identity, to `g7` computed from the cubic jet alone
   (`[0,t1,t2,t3]`).
3. Also compared the order-8 coefficient `[s^8]Psi` between the two jets,
   to confirm the two graphs first genuinely disagree exactly where the
   argument says they should (order 8), not earlier and not later.

```text
$ sage review_20260919_sonnet_g7_fingerprint.py
root a : t4 nonzero = True
root a : g7(cubic jet) == g7(quartic jet) ? True
root a : [s^8] Psi differs between cubic/quartic jet ? True
root a+1 : t4 nonzero = True
root a+1 : g7(cubic jet) == g7(quartic jet) ? True
root a+1 : [s^8] Psi differs between cubic/quartic jet ? True
PASS: cubic-jet and quartic-jet g7 are identically equal for both roots
PASS: order-of-exactness argument (error starts exactly at s^8) independently confirmed
```
Script: `review_20260919_sonnet_g7_fingerprint.py` (sha256
`0885ea0173074d2381426be212b46736fd03cdd9f4ca0b328416355dec23c986`).

`t4` is a genuinely nonzero rational function at both roots (so the quartic
jet is a strictly more accurate graph than the cubic one, not a vacuous
extension), yet `g7` is *identically* equal — an exact zero difference as a
rational function of `(a,S,P,b)`, not an approximate or numerical match —
between the two jets. The order-8 coefficient does differ between the two
jets, exactly confirming that order 8 is where the two approximations part
ways, matching the Luna review's stated mechanism ("the linear and
quadratic Taylor contributions are both `O(s^8)`... the coefficient through
order seven is therefore exact") with an actual computed witness rather
than only the abstract stationary-point Taylor argument.

## Hunt for omitted strata / illegal divisions / quantifier drift

- The Euler multiplier `4-7=-3` is used consistently in both my code and
  the checker; I did not find a sign or index-off-by-one error.
- Denominator support: I did not independently re-derive the exact
  denominator supports `(S-1)^3*P^11*R^6` / `(S-1)^3*P^6*R^11` (this is
  routine bookkeeping already checked by the Luna review and the checker's
  own `assert denominator/expected_denominator in QQ`), but my own fresh
  computation of the numerators agrees with the claimed total-degree/term
  fingerprints for `g7`, which would fail immediately if a legal factor had
  silently been divided out with the wrong multiplicity.
- No new stratum is introduced by this node; it supplies one equation for
  the asymmetric system built in note 38, which I re-audit separately.

## Verdict

**PASS.** I agree with the Luna Max review's PASS verdict (the only Luna
repair was a wording fix about which factors are divided out, not a
mathematical change). My independent quartic-jet computation is new
evidence beyond what the Luna review performed: it computationally verifies
the order-of-exactness mechanism itself, rather than only auditing the
Taylor-expansion argument in prose.

## Comparison with the Luna Max review

Agreement on substance. Luna's review is a prose/structural audit of the
stationary-point Taylor argument ("since `Psi_u=0` at the true critical
point, the value error is quadratic in the graph error") and a replay of
the checker. I went one step further and actually extended the jet by one
order and recomputed `g7`, which is the concrete falsifiable test of that
argument that neither the note nor the Luna review performed. Both land on
the same PASS conclusion.

## Exact scope

Fixed packet-13 q=3, `ell=0`, `r=2`, `[2,2,1,1]` two-double-zero profile,
generic `S != 1` chart. This supplies a raw `g7` fingerprint row only; it
does not impose the joint `g5/g6/g7` system, does not saturate it, and does
not address rank-drop/degree-drop strata, other partitions/passports, or
unrestricted JC2.
