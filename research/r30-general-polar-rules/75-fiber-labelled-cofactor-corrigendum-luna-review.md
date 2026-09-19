# Luna review — note 73 fiber-labelled cofactor corrigendum

19 September 2026. **PASS WITH SCOPE.** This is an independent replay of
73-fiber-labelled-cofactor-corrigendum.md and its checker. No PLAN or
proof-graph edit was made, and note 44 was not modified or promoted.

## Frozen review inputs

Base commit:

    c6fe97d9bfccad4f99d0d52d00af15e44bb7f253

Uncommitted candidate hashes:

    09b9c8fba7b51c17bd07ade0020a1e81e0e9d702b9390fa6a05873731ba1ff11  73-fiber-labelled-cofactor-corrigendum.md
    7448090d7f5ab0bb06f1eb7e8aaf3350f4252e8d07b37643c6936f876dee5d34  check_fiber_labelled_cofactor_corrigendum.py

The two-file hash manifest digest is
a0c5ff44b6b57ed7c6a6b46fba1d230d48f530ab25e893bce057ec18b100288a.

Reference bytes:

    28706c38f83038a17eecf545ad8aaa1fb5f2f330855d83db08d80726e03cfd2c  44-fiber-labelled-valuation-lemma.md
    9865b305e7831ea34f245ffd969860795b632e80982fe456e3e281f17d160021  check_q3_two-two-one-one_g5_interpolation.py

## Replay

Both exact commands exited successfully:

    python3 research/r30-general-polar-rules/check_fiber_labelled_cofactor_corrigendum.py
    PASS R30 position-honest cofactor corrigendum

    python3 research/r30-general-polar-rules/check_q3_two-two-one-one_g5_interpolation.py
    PASS R30 q3 [2,2,1,1] generic J2/J3 and g5 fingerprints

The Sage replay uses the position-honest factor

    A0=(u-a)^2*(u-a-1)^2*(u^2-S*(u-a)+P),

which is the corrected cofactor, not the printed unshifted u^2 factor.
The displayed determinant and the generic g5 denominator fingerprints agree
with the corrigendum.

## Audit and verdict

The discrepancy is real:

    q_print-q_corr = 2*a*u-a^2.

At the two repeated roots, the corrected values are Pi and
R=1-S+Pi; the printed values acquire the stated a-dependent errors.
The nonzero-a exact witness in the checker separates the polynomials, so this
is not a harmless variable rename.

The corrected native factor is consistent with the displayed interpolation
matrix. Its determinant is exactly

    b*(1-S)/(2*Pi*R),

on the stated divisor. The checker also keeps the rank-drop component S=1
and does not introduce an illicit division by a or a+1.

**VERDICT: PASS WITH SCOPE.** Note 73 correctly repairs the source spelling
and preserves the downstream generic matrix checkpoint. It does not repair
the rank-drop/contact system, prove a uniform capacity bound, close the
source-to-chart bridge, or support a JC2 conclusion. Fresh review is still
needed before the corrected chart becomes load-bearing.
