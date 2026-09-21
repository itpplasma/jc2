# Publication replay, 21 September 2026

AUTHOR execution evidence, not independent mathematical review.

The proof and both checkers below are byte-identical to the previously delivered
but unpushed polar-tail archive. The current session reran both checkers under
Python 3.13.5 and SymPy 1.14.0. Full generated JSON and stdout reproduced the
archive byte-for-byte. Commands, run in a plain temporary output directory:

    python /mnt/data/t123-current/research/frontier-prompts-20260921/T123-GLUING/polar-tail-ea118a91-astra/check_polar_tail.py --output checks.json > checks.log 2>&1
    python /mnt/data/t123-current/research/frontier-prompts-20260921/T123-GLUING/polar-tail-ea118a91-astra/check_node_reconstruction.py > node-checks.log 2>&1

Both exited 0. Results: 476 named checks and 5370 cap arithmetic rows;
192 polynomial comparisons using the separate node-coordinate derivation.
No source-universal coverage, independent review, Lean or repository gate ran.

## Exact input freeze

| File | Git blob | SHA-256 |
|---|---|---|
| proof.md | 38beb61dcf3a60eb5dba548a561a5f58b9677514 | bcdc9f6de6270504a08658e8b121feee2a6dc521df1d8f90f2e314a14bb3c7f2 |
| check_polar_tail.py | f96f5b6b77f9b5f5d44da0c467e9ca980372c313 | 9abd55f643478d96f1f2804751a42bd7bb6e6039b3052619d0ad5c60e9d42fdd |
| check_node_reconstruction.py | d96192996c6650c58cef1ae8f200af8188e434da | cccad35b3ea13b3a16cda0ca83fcb360a0c8ceebdaccc471134c8e487afa75b3 |

## Reproducible output hashes

| Output | Bytes | SHA-256 |
|---|---:|---|
| checks.json | 44872 | e685fa1916a030cdd63ab2db39024841566dd2af4b55fcc05fee8ed1155835ef |
| checks.log | 162 | e85181556d0fe2b937ff380f7a8cf1fa4a171d41130c82af1c63bb60819cf94f |
| node-checks.json | 17689 | 3b35fae17022a8b3e0eea74744eae25dc2f21c22f23dec70c9d8b97618bec240 |
| node-checks.log | 106 | 4b85271172731810e36f0b476cd6b67611a89df2a94830d3d9b88619b5f61075 |

The large generated JSON files are reproducible outputs, not stored in this
publication checkpoint. Run the commands with relative checker paths to
regenerate them. The original delivered archive retains all historical logs.
A second derivation by the author is not a fresh independent review.
