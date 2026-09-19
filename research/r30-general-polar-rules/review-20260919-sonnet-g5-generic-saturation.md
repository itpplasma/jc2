# Cross-model independent review — R30_Q3_TWO_TWO_ONE_ONE_G5_GENERIC_SATURATION

Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field.

19 September 2026.

## Frozen inputs

```text
research/r30-general-polar-rules/25-q3-two-two-one-one-g5-generic-saturation.md
  sha256: c463d83912f63c09fe166b83c0d827767c18db9ecaa1004386d836db7e501405
```

matches the Luna-recorded digest exactly; no drift. The checker digest
recorded by Luna is
`ea90814439925e0413d1f61b374ef5521531c0aedc6193d9aefb2e887e4a53f0`; the
current file hashes to
`2478d56c33acd47eb361810b2d195aa737cfbf722549ec0c3de9de97a027a86a`. As with
the sibling interpolation checker, `git log -p` shows the only change
(commit `6d6e57ec`) is the SageMath 10.9 `sage -python -` -> `sage <tempfile>`
invocation repair; the `SAGE_WORKER+EXTRA` payload text is unchanged.

## Replay

`timeout 300 python3 research/r30-general-polar-rules/check_q3_two-two-one-one_g5_generic_saturation.py`
→ completes in ~16s (15s internal msolve bound + Sage overhead), output
identical to the frozen transcript: the note-24 interpolation PASS block,
followed by

```text
generic saturated variables: z,T,a,S,P
...
OPEN: msolve timeout after 15 seconds; no saturation certificate
```

This node makes no positive mathematical claim beyond "the probe times out
at the stated bound"; the replay reproduces exactly that, honestly labeled
OPEN rather than as an exclusion or a survivor.

## Independent derivation

Since this node reuses note 24's two `g5` residuals verbatim and adds only
the legal divisor, I focused the independent check on (a) rebuilding the
residuals/divisor from scratch to rule out a construction error, and (b)
testing whether the OPEN result is a robust computational wall or an
artifact of the tight 15s bound.

`review_20260919_sonnet_g5_generic_saturation.py` (this folder), own Sage
worker (not imported from either checker module), re-derives `Q_a`,
`Q_(a+1)` and the leakage numerator `L` from the packet and confirms their
fingerprints `(15,193)`, `(15,235)`, `(6,17)` match notes 24/25 exactly —
independent confirmation that the reused residuals are correctly
constructed (this is the same packet already spot-checked numerically at 6
random points in the `R30_Q3_TWO_TWO_ONE_ONE_G5_INTERPOLATION` review). It
then writes the same ideal to an `.ms` file and invokes `msolve` **directly,
with a 200-second timeout — over 13x the checker's 15-second bound.**
Result: **still no certificate after 200s** (confirmed both in an ad hoc
run and in this script's own run). This is a genuine additional experiment,
not a restatement of the frozen transcript: it shows the OPEN result is not
a marginal artifact of an aggressively short bound but a real computational
wall at this variable count/degree, consistent with the note's own framing
("a computational boundary, not a unit-ideal result").

Both checks **PASS** as confirmations of an honestly-reported OPEN result;
no gap found.

## Verdict: PASS

Agreement with the Luna review: full agreement that this is a faithful,
honestly-labeled OPEN probe — not an exclusion, not a survivor
classification, and not silently including the `S=1` rank-drop chart (which
notes 27-29 treat separately). I independently confirmed the residual/divisor
construction from scratch and additionally tested computational robustness
of the timeout at 13x the original bound, which the Luna review did not do;
both add confidence without changing the verdict. No illegal division,
omitted stratum, quantifier drift, or misreported computational outcome
found. No scoped-wording repair needed.

Exact scope confirmed unchanged: generic `S!=1` two-double-zero simultaneous-
`g5` saturation only, under the packet/root-separation/submersion/
`lambda!=0`/24-unit-budget hypotheses inherited from notes 22-24 (the last
resting on the inherited CONDITIONAL `R27_Q3_SMALLEST_POLAR_BUDGET`). It does
not establish a unit ideal, does not classify survivors, does not treat
`S=1`, `g6`, other partitions, or unrestricted JC2 — and, as the note states,
a longer runtime cannot turn this timeout into a g5-only closure claim (this
is exactly what my extended 200s run empirically confirms rather than merely
asserts).

## Lean scope comparison

No Lean file formalizes this node: it asserts no theorem beyond "the probe
is OPEN," so there is nothing for `../jc2-formal` to consume yet. This is
consistent with the project's anticipatory-formalization policy (Lean
formalizes reviewed arithmetic/algebraic consequences, not open computational
attempts). No scope mismatch.
