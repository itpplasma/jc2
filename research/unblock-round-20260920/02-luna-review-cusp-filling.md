# Luna Max review: cusp monodromy filling calibration

Reviewer: Luna Max, 20 September 2026. Frozen base:
`d17e989e36b11c261b9d137216fd63ac08f5d9e6`.

Reviewed packet:
`research/unblock-round-20260920/packets/P-S03-monodromy-cusp.md`
(SHA-256 `f6994f0c39359f2bae209109ea26a348de362bbc25da1d2173284e3e4ccb6a35`).
The eight exact scripts and their hashes are listed in the packet manifest and
were all replayed:

    01 presentation b4e1057def324eba2241d11d022a53cbcc1e214b73b6c08ae924130467277689
    02 enumeration b779cbf3422c7072863772610230e57cacca541b25069f25fd6f6b47770ab0c3
    03 normal-generation 8875e7dbaad7ce24bde15c3f658eaf84ac0eea7d251200b0372e825b2764b115
    04 run 98d1afccff608049c558fb02aa52f7a3e8cf7572fb85437c7299f3a876cc1454
    05 table 26133c54a34b8c54db1a9f5473b5f15bb57d942f793f6d2a5fbdbd5f171afbcf
    06 extended 8a07c12753a289783e60778007b34915646d2339f3274a3c6b4972b0afd8bfeb
    07 mu=9 18e128124afd3e3b66aa9744dfba9d7d136cb2e792883d1fcbc56d64d4035874
    08 low-index fb6bc9142feabd57695f74f5eb2911c4902d7383604a7e8bede068f9fb2a15b5

## Verdict

**PASS WITH SCOPE / EXACT-COMPUTATION-SCOPED.** For the single cuspidal
nonproper-set passport with complement group `B_3`, the exhaustive monodromy
and filling computation finds no nontrivial degree `2 <= mu <= 9`. The
Reidemeister--Schreier/SNF implementation and the independent low-index
replication agree. This is a finite calibration only; the all-degree
statement remains open and the cusp is already excluded in broader classical
settings at the imported theorem level.

## Independent reconstruction

The presentation change between `aba=bab` and `u^2=v^3` is verified
algebraically and by finite symmetric-group enumeration. For a transitive
degree-`mu` representation, the stabilizer subgroup is the fundamental group
of the pullback cover. The fixed points of the meridian are precisely the
possible retained sheets. Reidemeister--Schreier rewriting produces the
subgroup presentation and the filling relators; an integer Smith normal form
of the filled abelianization is a valid obstruction whenever it is nonzero.
The listed range has no `UNDECIDED` coset-enumeration verdicts: every
nontrivial-degree row is already rejected by the exact abelianized filling
certificate or by the rank/torsion filters.

The controls cover presentation bijections, the normal-generation reduction,
mutated relators, free-group hand cases, the extended `mu<=8` table, `mu=9`,
and an independent low-index enumeration. The packet's stale trailing claim
that `b1==b` in every row is corrected in the packet itself; the actual
asserted inequality `b1>=b` is the one used and passes. The deliberately
corrupted-relator table is a negative control showing that the machinery can
produce false survivors when the group presentation is changed; it is not
used for the cusp verdict.

## Boundaries

The theorem-level inputs identifying the cusp complement with the trefoil
group and the classical all-degree cusp exclusion remain imported at the
repository's recorded scope. The computation does not cover arbitrary
nonproper curves, two-component sets, or `mu>=10`; its first unresolved
mathematical step is the all-degree statement about the meridian fixed-point
classes and their filling in covers of the trefoil exterior. Corollary S03'
has the same finite-degree scope and must not be read as a universal
simply-connected-surface theorem.

Promotion: **EXACT-COMPUTATION-SCOPED with independent replay** for
`UNBLOCK_20260920_CUSP_FILLING_TEST_EMPTY`.
