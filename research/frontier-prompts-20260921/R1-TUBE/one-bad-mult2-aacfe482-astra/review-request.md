# Independent review request — one-bad multiplicity-two packet

Review the frozen candidate in this directory as three logically separate
claims. Do not infer PASS from presence on main or from the exact checker.

## Review A — local source capacity

Reconstruct proof.md sections 1--3 from reviewed C/126 and C/284--285.
In particular verify:

1. every multiplicity-two irreducible plane branch has local group generated
   by two conjugate positive meridians;
2. on each missing local orbit O_z the first meridian moves at most m_z
   sheets, and conjugacy gives the same support size for the second;
3. transitivity forces the two supports to cover O_z and intersect when
   |O_z|>1, including the unramified e=1 edge case;
4. d=1+sum r_z and M=sum m_z in the actual local orbit partition;
5. the actual node fibre count d-M>=0 closes d=M and forces one missing
   local point;
6. reviewed finite missing-prime separation upgrades this to one GLOBAL
   missing prime.

Return the first bad bridge if any. This review does not need T123 cap files.

## Review B — actual source/end bridge

Freeze and reconstruct the exact revisions of:

- research/frontier-parallel-20260921/T123/actual-gluing/
  04-canonical-ramification-slope-coupling.md
- 05-coprime-infinity-corner-producer.md
- 07-global-transfer-and-six-cap-patterns.md

Check their actual polynomial Keller-source applicability, not merely the
Seifert arithmetic. Then independently verify proof.md sections 4--5:
regular-cap elimination, sign of the nonregular one-cap determinant, and

    k(2(r+s)-rs)=2
       => (r,s)=(3,4) or (3,5).

A PASS of the arithmetic without the source-to-cap construction is
PASS-WITH-SCOPE only and does not close this subcase.

## Review C — target geometry

Independently reconstruct proof.md sections 6--10 and the map from the exact
normal forms to reviewed C/251--252/C267/C295--296. Check:

- lawful source/target affine normalizations;
- A4/A6 type and complete finite singularity exhaustion;
- exceptional b={1/2,5/6,1,5};
- no hidden triple collision in the A4 line;
- the ambient-isotopy transfer across
  C\{1/2,5/6,1,5};
- the exact b=0 and b=1/2 clean fold corridors in the actual based fibre;
- local-group surjectivity, not merely normal generation.

Replay check_one_bad_mult2.py and write an independent implementation for at
least the divided-difference/self-intersection classification. The bounded
degree-pair scan is a mutation/regression only; the all-degree proof is the
symbolic factorization.

## Promotion rule

Only if A, B and C all pass at actual-source scope may the coordinator mark
this structural subcase reviewed-closed. Even then the universal rigid-R1
same-tube producer stays OPEN: multiple bad points and unique bad
multiplicity>=3 remain.

Author, checker author and reviewer must remain distinct evidence roles.
