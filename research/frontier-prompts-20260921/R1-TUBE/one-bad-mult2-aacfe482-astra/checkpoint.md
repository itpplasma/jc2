# Checkpoint — one bad multiplicity-two R1 subcase

Date: 2026-09-21.
Author: GPT-6 Astra Pro.
Lane: `research/frontier-prompts-20260921/R1-TUBE/one-bad-mult2-aacfe482-astra/`.

## Live state

Initial authoring pin: `aacfe482930f6eed9ccd50fc5ebf7b4ecf9e7181`.
Refreshed main before this checkpoint:
`033c45867a2fe9b8474233faf7707e2e6cd7a5a0`.
The intervening T123 commit `0887ec9ae998ce1b66a00885c3ed884f0b3b1667`
changes only a separate (3,7) finite-axis continuation and does not modify
the T123/04--07 contracts used here. The latest UNION-CORE commit is unrelated.

Published commits:

    bfe8a556695fd5327232975072ac2eb71f4788bb  proof.md
    a3dc8ab21aa5e05b07cf078635d619ab8e0f3084  check_one_bad_mult2.py
    8f636a0561a061d6efc2f2827595885b87569014  execution receipt

## Exact target

Complete irreducible A1-normalized coprime polynomial nonproper divisor,
finite singularities = ordinary nodes plus exactly one nonordinary unibranch
multiplicity-two point. Exclude it for an actual degree-mu>1 Keller source.

## Result

1. **AUTHOR theorem from reviewed source inputs:** if such a source exists,
   with retained degree d and missing generic degree M=mu-d, then
   d=M, mu=2M, every target node has zero actual source points, there is one
   missing local point over the bad value, and therefore one global missing
   prime. The proof uses the two-meridian structure of a multiplicity-two
   plane branch, reviewed C/126 local orbits, and reviewed C/284--285 counts.

2. **CONDITIONAL AUTHOR theorem:** importing T123 actual-gluing/04, /05, /07
   at their current AUTHOR source/cap scope, the unique missing prime gives
   one actual cap and the exact filling arithmetic forces the normalization
   degree pair to be (3,4) or (3,5).

3. **AUTHOR target closure:** every curve in those two degree pairs at the
   exact one-bad scope is excluded. The (3,4) nonordinary normal form has a
   pure-power coordinate and is consumed by reviewed C/251--252. The (3,5)
   normal form is q_b=t^5+b t^4. Its A4 stratum is equisingularly connected
   to the real seed b=0, whose bad local group surjects by one clean fold
   corridor; b=1/2 is A6 and has a direct clean fold corridor. C/251--252
   then contradicts actual local transitivity.

## Evidence status

The final exclusion is **AUTHOR-PROOF-CONDITIONAL** until the exact
T123/04--07 source/cap chain is independently reconstructed at the source
scope used here. Presence on main is not promotion. No authoritative graph
or PLAN status was edited.

The local half-retained theorem (Part I of proof.md) does not depend on T123
cap machinery and should be reviewed separately; it may be useful elsewhere.

## Exact execution

Local commands actually run:

    python /mnt/data/check_one_bad_mult2.py > /mnt/data/check_one_bad_mult2.receipt.json
    python -m py_compile /mnt/data/check_one_bad_mult2.py

The exact checker returned PASS on 20 named algebra/arithmetic controls.
It found only (3,4),(3,5) in its bounded degree-pair regression, verified the
divided-difference formula, A4/A6 local expansions, exceptional parameters
1/2,5/6,1,5, node separation, A6 node x=3/8 and fold x=4/27, plus a regular
cap regression. The finite scan is not the universal proof.

## First open implication

For THIS subcase: independent review of the T123 actual-source cap degree-one
and signed filling interface is the first evidence gap.

For the full Frontier Prompt 1 parent: profiles with multiple bad unibranch
points or a unique bad point of multiplicity >=3 remain. The universal
same-tube generation theorem is still OPEN. Do not infer it from this
subcase.

## Next distinct mathematical action

Attack the full residual by source-frame controlled subgroup growth
(U21-03/U21-04) or prove tube invariance of the common fixed set U21-05.
Do not enlarge degree enumeration: the present subcase terminates uniformly
before low-degree classification.
