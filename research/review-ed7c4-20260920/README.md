# Exact controls for the ed7c4 audit

These are author-written and locally executed controls, not a universal JC2 verifier or an independent review. See `docs/reviews/ed7c4-audit-20260920.md` and the corrected D0/22 and D0/25 packets.

Run from a checkout with Python and SymPy:

    python research/review-ed7c4-20260920/check_review_claims.py
    python research/review-ed7c4-20260920/check_decoder_groups.py
    python scripts/test_proof_context_integrity.py

Do not use `python -O`, which disables assertions. The first checker distinguishes the non-Keller F_m frame and affine ramification from a genuine Keller source, checks symbolic Euler rearrangement, and samples the explicit decoder identities. The second exhausts the subgroups of the literal 48-element wreath group by repeatedly adjoining a generator to every discovered subgroup. Every finite subgroup is generated this way, so this enumeration is exhaustive for this fixed finite group, not for maps or degrees. It prints the full retained subgroup permutations. In particular it catches the false inference that a quadratic upper field extension makes the block kernel nonzero.

The order-24/48 statement now also has a separate all-case group proof in D0/25. Its source hypotheses, the elementary classification argument, the scripts, and the square-class test in D0/22 still need fresh independent review. A finite group survivor is not a polynomial candidate.

`receipt.json` records exactly what ran. No full-checkout gate, Lean run, automatic graph promotion, or completed physical proof-graph migration is claimed. These checks are not silently added to the frozen production gate; freeze them only when a reviewed live application requires them.
