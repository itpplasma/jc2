# Frozen review inputs

Base: `50a346aed8722b648a039132a11b873bd5a0cb40`.
The proof is uncommitted new-file evidence, not an unavailable revision.

SHA-256:

| File | Digest |
| --- | --- |
| `proof.md` | `620435a190d7919c887bd82c1a526c910ae8a90faf5ba1615447955893b2a776` |
| `check_controls.py` | `c4db1f2006359ed12cbacaf8236f55b32e3ec00cf9fceee01b1e9ee184c73768` |
| `README.md` | `16b31a18135cbcea4313cf556821e8591b21a12ee11633b22d2e215726d53aad` |

Mathematical proof's worktree-patch SHA-256:
`c6e07f9997f3115da69b8ff44c7cb02cc4a002bbe25f1639b559319d75d282a2`.
Generated from the repository root by:

    git diff --no-index -- /dev/null research/frontier-prompts-20260921/UNION-CORE/cycle-closing-source-73699721-astra/proof.md | shasum -a 256

The checker is diagnostic evidence, not a premise. Its final rerun printed:

    PASS: 54 exact finite-group, polynomial, and mutation controls
    Python 3.14.6; SymPy 1.14.0
    Not checked: Nori applicability proof, actual-source realization, universal cycle leakage, JC2.

Fresh independent review remains required, in particular for the
normalized-neighbourhood same-frame adapter.
