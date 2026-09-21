# Execution receipt

Date: 21 September 2026.  Working tree source pin before packet creation:
`293d91bc84f6cf8a10592d9e493cdcf877dadc5e`.

Environment:

    Python 3.14.6
    SymPy 1.14.0

Commands:

    python3 search_collar_bracket.py --max-a 6 --max-degree 7 \
      --output results/exact-search.json
    python3 search_collar_bracket.py --max-a 4 --max-degree 5 \
      --mutation drop_integrality \
      --output results/mutation-drop-integrality.json
    python3 search_collar_bracket.py --max-a 4 --max-degree 5 \
      --mutation zero_constant \
      --output results/mutation-zero-constant.json
    python3 verify_universal_identity.py --max-a 16 \
      > results/identity-oracle.json
    python3 verify_universal_identity.py --max-a 8 \
      --mutate wrong_coefficient \
      > results/mutation-wrong-coefficient.json
    python3 verify_universal_identity.py --max-a 8 \
      --mutate drop_cancellation \
      > results/mutation-drop-cancellation.json

Observed summary: 120 exact rank cases; payload internal SHA-256
`1ea56053da7c9be407f67e81081d5c6e66e1bc134395d08e45c8bdf4a5d637e3`.
The direct oracle passed all 120 pairs `(a,m)` through `a=16`.  Both direct
identity mutations failed the asserted identity/integrality test as intended.

File SHA-256 values after execution:

    602416e8fa9f8260f816153d5dd620b1e9307eff697e82ac7a91734b5ea91527  search_collar_bracket.py
    2cc869891e4ba458872347591f7de1d4ac7b00aa6ba5ec6906de82fb1aed32ab  verify_universal_identity.py
    83227e3f4b2b5baa612faf8510ab569ea942466a8b03da08423882b23506dc41  results/exact-search.json
    da85b42b085de8d64c4c0bb1431ff5c8db948e22d210f74d6d80c5a65202d9b3  results/identity-oracle.json
    720f36a9c9c9f818f0145d604d57cca388a97d8ca25ab6ad784f7e3a3be78f17  results/mutation-drop-cancellation.json
    2bc00ac0a84769a9901f5d99f5c83c2b0cb83fd9e7cc560d92557c9fd42b8d84  results/mutation-drop-integrality.json
    50e00c64c3fa7de99e81744b9a7c269c0fefa913968f95f948d91c1a4d55c4a0  results/mutation-wrong-coefficient.json
    23f74dcb50a213a085699182ff364cab1d375ee3233cc9899c0e8250e2d7fd2b  results/mutation-zero-constant.json

The interrupted exploratory `a<=7,D<=10` run produced no artifact and is not
claimed.  No independent mathematical review, full repository gate, theorem
promotion, commit, or push was performed by this worker.
