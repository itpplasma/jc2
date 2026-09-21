# Degree-five E6 integration and replay

21 September 2026. Coordinator integration; theorem review is C/114's
addendum, not this execution record. JC2 remains open.

C/104--112 preserve the frozen author/reviewer texts. C/113 adds the
explicit plane-source C4 derivation requested by the vertical review;
C/114 independently passes that repaired composition at SHA256
`3f50c145bb531663412b35240733d4ec957d703ff8a4faf0cf0f71c7247666e1`.
C/115 identifies the primary paper's printed Newton typos and the correct
operation in the actual implementation. No false printed formula is imported.

## Replays from the repository root

Sage 10.9, installed SIROCCO 2.1.1; same implementation boundary as C/112.
The coordinator ran all four commands below; each exited zero.

| Command after `sage research/frontier-global-20260920/C/` | Result |
| --- | --- |
| `check_e6_source_geometry.sage` | Exact elimination and transported equation; affine ZVK reproduces the frozen four-generator/five-relator file, hash `ed057fc941b0e532832d4820c036ae3f0fbc58dd9727afc3cf2573bb282e7498` |
| `check_e6_word_ties.sage` | Four words, 42 nondegenerate crossings, 66 PL calls; no endpoint or crossing ties |
| `check_e6_word_rationalization.sage` | 110 strand calls; maximum coordinate error about 4.615e-128, minimum separation about 1.298e-7 |
| `check_e6_peripheral_paths.sage` | 37 radial segments certified, maximum subdivision depth 16; large-epsilon negative control fails as required |

The last script emits 20 SIROCCO retry diagnostics while replaying its old
exploratory words. Those words are NOT the positive word certificate.
The two forced-424-bit word replays above run without those diagnostics.
Only the selected four certified words enter the theorem.

The three script edits from the frozen scratch copies are path relocation
only: the source checker now addresses the repository's GAP export, and
the two audit wrappers address the repository's word checker. No arithmetic,
input path, braid convention or assertion was changed. Current SHA256 values:

```
source geometry: f783208d9969d5845ca4323ac580b804e6bd99b3c4a47e0149595c7c900cb6da
word checker: 6cccb5fb0feb361f671d17929f2b2054b3c7a09285c9daacfb46115cfb7e1be6
tie audit: b478ce2eae2ec8fa389469f30a78c4480b4ba6198f3412ed5b6da3618404f8c1
rationalization: 2e00310d2a7ce199bde39c34061dd02c80aa6c5e7fc60721f93bd38a3da461bb
radial paths: 537842c97f496a850a07d3bd2dbe6ba73cac5f2f7c46da4b9584dcf0347a8bdd
```

The independent mathematical/code audits are C/105,107,110,112,114.
This replay checks relocation and reproducibility; reproducing an expected
word alone is not its independent behavioral oracle. No Lean build or
source-to-binary rebuild was performed. Higher-degree E6, reducible unions
and universal geometry remain separate open obligations.

The selected gate invocation exited one on structural drift, not a failed
E6 computation. After staging this packet, `scripts/drift_check.py` still
reports the unrelated root `A0_obstruction.md` and three existing unregistered
DOIs in `docs/c-topology-provenance.md`. Those files were left untouched.
YAML parsing, new-node dependency/file checks and `git diff --check` pass.
The gate does not itself execute these `.sage` scripts; the direct replays
above are the execution evidence. No full-gate PASS is claimed.
