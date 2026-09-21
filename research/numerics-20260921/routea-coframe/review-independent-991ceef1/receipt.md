# Independent review receipt

Review input was the shared-worktree Route-A packet at main `991ceef1`
(`HEAD` and `origin/main` agreed at review start).  The packet itself is
untracked in this checkout; therefore the input is frozen by the file hashes
below rather than by a packet commit.  No packet file was edited.

Environment:

    macOS arm64; /opt/homebrew/bin/python3 3.14.6
    SymPy 1.14.0
    uv 0.11.25 (Homebrew 2026-06-26 aarch64-apple-darwin)

Commands:

    uv run --no-project --with 'sympy==1.14.0' \
      --python /opt/homebrew/bin/python3 python \
      review-independent-991ceef1/independent_oracle.py \
      --max-a 6 --max-degree 8 --output \
      review-independent-991ceef1/independent-results.json

    uv run --no-project --with 'sympy==1.14.0' \
      --python /opt/homebrew/bin/python3 python verify_universal_identity.py \
      --max-a 16 > review-independent-991ceef1/replay-identity.json

    uv run --no-project --with 'sympy==1.14.0' \
      --python /opt/homebrew/bin/python3 python verify_universal_identity.py \
      --max-a 8 --mutate wrong_coefficient > \
      review-independent-991ceef1/replay-mutation-wrong-coefficient.json

    uv run --no-project --with 'sympy==1.14.0' \
      --python /opt/homebrew/bin/python3 python verify_universal_identity.py \
      --max-a 8 --mutate drop_cancellation > \
      review-independent-991ceef1/replay-mutation-drop-cancellation.json

    uv run --no-project --with 'sympy==1.14.0' \
      --python /opt/homebrew/bin/python3 python search_collar_bracket.py \
      --max-a 6 --max-degree 7 --output \
      review-independent-991ceef1/replay-exact-search.json

    uv run --no-project --with 'sympy==1.14.0' \
      --python /opt/homebrew/bin/python3 python search_collar_bracket.py \
      --max-a 4 --max-degree 5 --mutation drop_integrality --output \
      review-independent-991ceef1/replay-mutation-drop-integrality.json

    uv run --no-project --with 'sympy==1.14.0' \
      --python /opt/homebrew/bin/python3 python search_collar_bracket.py \
      --max-a 4 --max-degree 5 --mutation zero_constant --output \
      review-independent-991ceef1/replay-mutation-zero-constant.json

The direct packet replay reproduced every packet output byte-for-byte.  The
clean-room oracle independently reconstructed all 120 rank rows and added the
previously unrecorded pure endpoint `(a,m,D)=(6,6,8)`.

Packet input SHA-256:

    README.md                         e797ab3a1003c54f1b814868871064757a36d3544f029333bbdb2edc6a0ff120
    run-receipt.md                     aed8fc6658d3b3b32afd52c2cafeb8ceeff1729bc8a74500b12e90fa857c6aab
    search_collar_bracket.py           602416e8fa9f8260f816153d5dd620b1e9307eff697e82ac7a91734b5ea91527
    verify_universal_identity.py       2cc869891e4ba458872347591f7de1d4ac7b00aa6ba5ec6906de82fb1aed32ab
    results/exact-search.json          83227e3f4b2b5baa612faf8510ab569ea942466a8b03da08423882b23506dc41
    results/identity-oracle.json       da85b42b085de8d64c4c0bb1431ff5c8db948e22d210f74d6d80c5a65202d9b3
    results/mutation-drop-cancellation.json 720f36a9c9c9f818f0145d604d57cca388a97d8ca25ab6ad784f7e3a3be78f17
    results/mutation-drop-integrality.json  2bc00ac0a84769a9901f5d99f5c83c2b0cb83fd9e7cc560d92557c9fd42b8d84
    results/mutation-wrong-coefficient.json 50e00c64c3fa7de99e81744b9a7c269c0fefa913968f95f948d91c1a4d55c4a0
    results/mutation-zero-constant.json     23f74dcb50a213a085699182ff364cab1d375ee3233cc9899c0e8250e2d7fd2b

Review-output SHA-256 (stable replay files):

    independent_oracle.py             b1fe8c1760f154310f935401e3061419efcf9681851bc92dee54c7399dc0aae0
    independent-results.json          75d685440d5707abb804b3cc2bc82ffb6abcb7a07230e5fa0a2dd7423d6b43c9
    replay-exact-search.json          83227e3f4b2b5baa612faf8510ab569ea942466a8b03da08423882b23506dc41
    replay-identity.json              da85b42b085de8d64c4c0bb1431ff5c8db948e22d210f74d6d80c5a65202d9b3
