# Nine-sheet end-action control freeze and receipt

22 September 2026. **AUTHOR-PROOF; independent review pending.**
Frozen against current base `7eaa23fb92a3698f3f251ae50090d587387d5072`.
The construction started at `f0379938587ead71088bbc026b334365e7dacc1c`;
the intervening zero-edge integration changed none of its consumed inputs.
This worker wrote only this new control, checker, and receipt in the owned
`b-nonzero-continuation/` directory. No commit, push, staging, or
authoritative status change was made by this worker.

## Frozen files

| File | SHA-256 |
|---|---|
| `nine-sheet-control.md` | `3e1ada7da3d826cfde8442cfc06902e82fbcd08badffb8ce139d6fe26935cd2a` |
| `check_nine_sheet.py` | `96889a148a32bf30c1e119b04a9a0784906743023fe8897f711e997ffccf2fd6` |

Combined new-file binary patch SHA-256:
`912e8ec24cc9d05c843d7d39c7b2cd6a3cd37fc971ac70497a9d00b59ba77d73`.
This concatenates `git diff --no-index --binary -- /dev/null PATH` in the
table's order, run from the repository root with the relative prefix
`research/unblock-round-20260920/torsion/workers-20260921/SI-stein-trace/bridge-b-astra/b-nonzero-continuation/`.
This receipt is excluded from its own digest.

The consumed signed peripheral and companion-transfer inputs were checked
unchanged at freeze:

| Input relative to `bridge-b-astra/` | SHA-256 |
|---|---|
| `proof.md` | `41a1668098eb7b2bde38d7d0f14bcdf80aa0b0726c830da3f53f3de9a78a3aab` |
| `review-luna-20260922/review.md` | `ea40ba017e1c305795edde231d1a00acf855791b4c04cc9ca464402be49ebbbf` |
| `companion-b0-continuation/proof.md` | `12363321ffe189dc7dd169d12d5020bcbfbf7f9e0cabe06768c128ca670aade1` |
| `companion-b0-continuation/review-luna-20260922/review.md` | `cf50865a77d32c3253cfbd7bf2472a8b8027c3b44ccb508067db17aecfc03210` |

## Exact outcome and falsified implication

The author construction realizes one transitive degree-nine action of
the entire end-knot group of an explicit finite birational polynomial
curve with end `C_(4,23)(T(3,4))`. Its actual companion and cable covering
pieces have the same sheet labels on every glued edge. There is one
index-two residue-one missing peripheral orbit and seven retained sheets.
The prescribed signed cap slope closes and fills to a source sphere.
The resulting cap knot is the unknot with `n=-3`, while `B=2`, `X=15`,
and `S_edge=3`. Therefore

    n+e=-1=2 tau(unknot)-1.

It follows, at author level, that these complete end/action/peripheral/
cap-filling data do not by themselves force a strict transverse
contradiction. This is not a control satisfying the full Keller-source
contract. Its target polynomial realization is proved, but extension of
the action across the finite target singularities, complete finite
normalization with polynomial-plane open source, global source
Euler/defect records, and a globally regular Keller coframe are not.
The target has only smooth finite analytic branches and intrinsic excess
zero; it is not asserted to be a surviving complete nonproper divisor.

The first remaining original-source implication is precisely the
compatibility of this labelled end action with the full finite complement
and the source identities there. No finite-singularity extension or
universal special-infinity exclusion is attempted in this packet.

Fresh review should reconstruct:

1. the explicit polynomial end and its cable sign/zero framing;
2. the cable presentation and both literal peripheral inclusions;
3. the common amalgam action and complete peripheral lattices;
4. the companion transfer after all four retained leaf fillings;
5. the central regular filling, solid-torus conclusion, and primitive
   signed source-sphere slope;
6. the preferred longitude, surgery sign, and scope of the transverse
   equality control.

## Execution receipt

Command from `/Users/ert/proj/jc2`:

```sh
python3 research/unblock-round-20260920/torsion/workers-20260921/SI-stein-trace/bridge-b-astra/b-nonzero-continuation/check_nine_sheet.py
```

Exit status `0`. Captured output:

```text
Python 3.14.6; exact permutations, integers, and Fraction arithmetic
PASS: one transitive nine-sheet action of the full cable/companion amalgam
Companion meridian cycles: [(0, 1, 5, 6, 3), (2,), (4,), (7,), (8,)]
Cable component orbits: [(0, 1, 3, 5, 6), (2,), (4,), (7,), (8,)]
Inner peripheral orbits: [(0, 1), (2,), (3,), (4,), (5,), (6,), (7,), (8,)]
Full-lattice equivalence rows: 961
PASS: all four boundary inclusions, two orbifold Euler computations, and integral filling equations
PASS: polynomial target degrees (12,16,23), characteristic exponents (16,-9), c_inf=90, B=2
SOURCE FILLING: solid-torus N, primitive lambda; K_cap=unknot, n=-3, e=2
NONZERO EDGE: X=15, S_edge=3; transverse equality n+e=-1
PASS: six wrong-frame/cap/retained-sheet mutations rejected
NON-CLAIM: no extension across finite target singularities, global source ledger, or Keller map
```

The coefficient field is `Q`; peripheral coordinates use the ordered
meridian/longitude bases stated in the proof. The executable works with
explicit permutations, integer lattices, rational orbifold Euler
characteristics, and polynomial coefficient dictionaries. There is no
floating-point arithmetic, saturation, localization, external package,
or proposed universal degree cutoff. It includes direct permutation
oracles for the group and peripheral equations and exact polynomial
multiplication for the target certificate, plus six deliberately mutated
controls. It does not independently certify the topological
source-to-equations derivation.

The writing-skill heading check returned `PASS`. New-file whitespace
checks for both frozen files had empty output; exit `1` records the
new-file differences. The mathematical-frontier discipline separated
this finite end-action control from the open global source adapter.
No independent mathematical review, full repository gate, Lean run,
commit, push, or JC2 conclusion is claimed.
