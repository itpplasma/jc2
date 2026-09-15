# R8 eight/nine-generator publication: pinned inputs and replay

AUTHOR PROOF only, not an independent review or status promotion.
Corrected canonical GGV rows, every d>=4, BOTH leading roots and every
coefficient-zero stratum, including c=0. Full MR_d and B16 remain OPEN.

Branch: worker/r8-maximal-rank-gpt-6-astra-pro-20260916.
Main reconciled through 4a7add6104d021c2f2f3b0e903f66d15096b56c9.

## New mathematical checkpoints

3b112caa20e8b83ac97e63718ff7ceb2f5846101:
`r8-even-central-socle-gpt-6-astra-pro-20260916.md` and
`check_r8_even_socle.py`: for EVERY even d>=4, the canonical row R_(3d)
cuts the central length-ten CI to the exact length-nine section. In the
ACTUAL full algebra this gives a scalar Schur pivot and nine minimal
generators over B_d=K[q_i:i!=floor(d/2)], with c excluded from B_d.

389071f49e6e4d729e7307bcec89443847150449:
`r8-odd-eight-generator-gpt-6-astra-pro-20260916.md` and
`check_r8_odd_section.py`: for EVERY odd d>=7, the complete half-index
section is (c^2,u^5,cu^3), length eight, with b=zeta*cu^2 a nonzero
socle element. The ACTUAL full algebra has eight minimal B_d-generators,
including the literal b. The d=5 collision gives nine generators.
Thus the exact minimal B_d-generator count is 9 for even d and d=5,
and 8 for odd d>=7. This is NOT finite dimension over K.

## Dependency pin, preserving the other lane's attribution

The even theorem consumes the following CI-lane inputs, not previously
present on this worker branch. This commit imports their EXACT existing
UTF-8 blobs, unchanged, from source commit

 a33137352f604cce3f73a4f3ad555ae915cdef89
 worker/r8-ci-regular-sequence-gpt-6-astra-pro-20260916.

Files are under research/general-pq-carry-20260911/:

 r8-ci-halfdegree-section-gpt-6-astra-pro-20260916.md
   blob 83e91e166b523b5c8ba11e58f4e4b5ca90473ff3
 check_r8_ci_halfdegree.py
   blob 57f8f4a9794a0676901d50d464d8a741806bdbda
 r8-ci-central-free-cover-gpt-6-astra-pro-20260916.md
   blob 6ff1025448bf5b3f6efbac54689091ee4b0b6c98
 check_r8_ci_central_cover.py
   blob c02e3692039365ed1ee198fdbd0b2d134393eb6c

This is a SELECTIVE CONTENT import with a recorded source, not a claim
that the whole CI worker history or its unrelated results were merged.
The source owns the all-even two-row CI and rank-ten free algebra;
these are not reclaimed by the MR lane. Their AUTHOR PROOF status
remains. Both source checkers have no repository-module imports.
The odd theorem's new rank-ten cover is proved in its own Section 4.

## Publication replay and exact integrity checks

New checker commands, from the notes directory:

 python3 check_r8_even_socle.py
 python3 check_r8_odd_section.py

Publication replay completed: 43 PASS in 1.263 seconds, and 70 PASS in
6.939 seconds; zero failures. Each has its own 58-second hard cap.
The preceding completed runs were 1.246 and 7.128 seconds, respectively.
These are AUTHOR checker runs, not independent referee reviews.
The source CI checkers' reported runs were not repeated in this final
publication replay and are not misrepresented as new MR-lane runs.

Remote blobs were fetched at 389071f49e6e4d729e7307bcec89443847150449
and matched the local byte-for-byte Git blob hashes:

 r8-even-central-socle-gpt-6-astra-pro-20260916.md
   47930ac030d0223d9024aa4e18aff505bd89c0c6
 check_r8_even_socle.py
   1128eb948b4632cb49d79ef38d78c7c6f81eff6a
 r8-odd-eight-generator-gpt-6-astra-pro-20260916.md
   ab4344521808526928ffe3a3f1fd0b8afebf6710
 check_r8_odd_section.py
   f2392677e2877d407abb34600843d7d6a73397eb

## The precise remaining obligation

The eight/nine-row B_d-presentations still require exclusion of every
non-origin base-support point (or a direct proof that b vanishes on
all their fibers). A bounded number of B_d-generators does not supply
that exclusion, and section maximal rank does not prove full MR_d.
There is no new all-d Froberg equality, no closed B16 claim, and no
independent review or repository-wide gate result in this checkpoint.
No changes were made by this worker to main, max, PLAN or the proof graph.
