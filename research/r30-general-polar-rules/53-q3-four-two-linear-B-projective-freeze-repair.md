# Freeze repair — linear-`B` projective degree-drop candidate

19 September 2026. This is a metadata repair only; it changes no mathematics,
PLAN entry, proof-graph node, or evidence status.

The first manifest recorded the note hash before the final manifest-digest
wording was settled. The candidate note and manifest were repaired without
changing the checker or its replay equations. The final hashes are:

```text
base commit:
79b835006a41c0613f0ae6d34963074d51b62ae2

candidate note:
14df50b1dfa295f57b23f089be7410a9b92f38701e3bd6219fff76646d87a112

checker:
9fd5c60392210846561ef975a5315bde4fe9c53ab537c07c596e6e03c2a9f41d

manifest:
d8fa21c5969131ead2623ba9f683d0f6dc0e4423bab338c162f3626ab43e8f84
```

The `sha256_at_manifest_creation` field in
`linear-B-projective-degree-drop-manifest.json` now equals the candidate-note
hash above. The manifest digest is recorded here rather than inside the
hashed candidate note, avoiding a self-referential pair of hashes. The
checker was replayed after this repair:

```text
python3 research/r30-general-polar-rules/check_q3_four_two_linear_B_projective.py
PASS R30 candidate [4,2] linear-B projective degree-drop chart
direct legal system g5=...=g9=0: [-1]:
bound: I_c<=9, I_a=3, total opposite-face contact<=12<24
```

The unrelated lowercase-`b` worker files in this directory were not included
in, or modified by, this repair.
