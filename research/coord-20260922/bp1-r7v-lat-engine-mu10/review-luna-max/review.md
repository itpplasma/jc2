# Independent review: seven-sheet cusp link and R7 census adapter

## Frozen inputs

- Base commit: `14136ca10d7b99c485ac3762d5bc8f1f25d84964`.
- Staged candidate patch SHA256: `3eb819aa79d55baad40f32906330c271b381065f60e7aa21e0c5ef5aba045cce`.
- Candidate: `../proof.md` and its eight staged source files. The digest was recomputed before writing this review.
- Related source scopes: the reviewed componentwise LAT theorem in
  `research/autonomous-20260923/lat-multiple-missing-low/`, Theorem A in
  `research/coord-20260922/genus-drop-attack/`, and the reviewed sole-active
  `r=3` cusp adapter in `research/coord-20260922/bm2-r7v-sole-active-r3-mu7/`.

## Verdict

**PASS / INDEPENDENT-PASS-WITH-SCOPE** for the all-exponent seven-sheet link
claim and its application to the three recorded `mu=10,11` PRE-LAT orbits.

REVIEWED SCOPE: If two 5-cycles have support union of size seven and satisfy
the `T(2,n)` meridian relation, then for every admissible exponent their
connected seven-sheet branched cover has finite, noncyclic `H_1`, with
`H_1 tensor F_2` of dimension two. Such a link cannot be the local link of a
point in an actual plane Keller normalizer. Conditional on the recorded
HPC item-2 census, this excludes the PRE-LAT orbits 7978 and 8073 at `mu=10`
and 1805 at `mu=11`, whose only budget-admissible pair type is
`7.7.7 + 7.7.7`.

FIRST BAD BRIDGE: none in that scope.

## All-exponent homology argument

Fix `a=(01234)` on seven letters and enumerate all 5-cycles `b` with
`|supp(a) union supp(b)|=7`. This is exhaustive up to simultaneous relabeling:
each five-cycle can be conjugated to the fixed `a`, and every relative
five-cycle then occurs among the enumerated `b`. The certificate finds 20
pairs satisfying any `T(2,n)` relation. For each, `c=ab` has order seven and
the relation is exactly `c^k a = b c^k` with `k=3 mod 7`. Hence the possible
odd exponents are precisely `n=2k+1=7+14m`, `m>=0`. The two 5-cycles act
transitively on the seven-point union because their supports intersect.

The lifted presentation complex has seven vertices, fourteen edges, and a
connected 1-skeleton, so `rank(d1)=6` and `ker(d1)` has rank eight. The
columns of `D_n` are the seven lifted relator chains and the three meridian
filling discs, one for each cycle of `a` (including its two fixed points).
They lie in `ker(d1)`, and

    dim_Fp H1(M_n; Fp) = 8 - rank_Fp(D_n).

Writing `n=7+14m` gives `k=3+7m`. Each increase of `m` appends one seven-block
of the `ab` (or `ba`) walk before the final meridian. The block returns to
the same sheet since `ab` and `ba` have order seven, so each lifted edge
count increases by the same fixed vector. The relator columns are therefore
exactly affine: `D_(7+14m) = D_7 + m E`; the disc columns are constant. This
proves the periodic-rank reduction for every `m`, rather than extrapolating
from sampled exponents.

The exact ranks are `rank_F2(D_7)=rank_F2(D_21)=6` and
`rank_F3(D_7)=rank_F3(D_21)=rank_F3(D_35)=8` for all 20 pairs. Affinity makes
the first checks exhaustive modulo two and the second exhaustive modulo
three. Thus `rank_Q(D_n)>=8`; containment in the rank-eight cycle space gives
equality, so `H_1(M_n)` is finite. Also `dim_F2(H_1 tensor F_2)=2` for every
`m`, which rules out cyclicity. The equality of torsion in `coker(D_n)` and
`H_1(M_n)` follows from the exact sequence with free quotient `im(d1)`.

I found no error in the covering-complex construction or the all-`n`
periodicity argument. The finite rank checks support the proof; they are not
being used in place of the affine-chain argument.

## Independent bounded checks

All commands completed successfully under `timeout 120`:

- `python3 all_n.py`: PASS for all 20 seven-sheet pairs; residues `7 mod 14`,
  ranks `F2=6` at `m=0,1`, `F3=8` at `m=0,1,2`.
- `gap -q route_gap_census.g`: PASS for all 20 pairs at `n=7,21,35` (60
  Reidemeister-Schreier subgroup computations), returning `[2,2]`. GAP printed
  an unavailable-package-manager notice but exited zero and completed the
  computations.
- `python3 route_python_census.py 10` and `... 11`: respectively 200 and 300
  ambient pairs of this type; every computed link had free rank zero and
  torsion invariants `(2,2)`.
- `positive_control.py`: reproduces the known `U=5` noncyclic example.
  `negative_control.py`: the `U=6`, order-three examples at `n=3,9,15` have
  cyclic `H_1` (trivial, `Z/3`, `Z/5`). These controls delimit the claim.

## Actual-source adapter and cited results

The source adapter is valid at the stated conditional scope. The reviewed
SA7 proof/review for a sole-active `r=3` source supplies two distinct
unibranch multiplicity-two critical points, each a `(2,n)` cusp, and identifies
its local meridian pair as the two 5-cycle images. The HPC item-2 rows record
the only budget-admissible pair type as `7.7.7 + 7.7.7`: orbit 7978 and 8073
in `h_10_3_5.txt.flt`, and orbit 1805 in `h_11_3_5.txt.flt`. Thus either cusp
pair selected by an actual source has `U=7`, product order seven and residue
`k=3 mod 7`, so its local link is one of the covers just ruled out. Extra
fixed sheets split off as singleton local orbits and do not alter this
seven-sheet component.

For the contradiction, an actual normalizer is normal and irreducible with
the original plane dense open. Theorem A supplies pairwise-disjoint missing
curves and rational-homology-sphere links; the reviewed MLAT applies to this
full complement and makes every finite local discriminant group on a fixed
missing curve cyclic. Here the link group is finite and noncyclic. The local
point is necessarily on a missing curve because the two 5-cycle meridians
ramify there. This contradicts MLAT. The 3D control has no plane-curve cusp
link or four-manifold boundary lattice, so this argument makes no claim about
its invertibility.

The candidate's existing limitation is necessary: the transfer to these
three named orbits inherits the HPC census as exact-computation-scoped
input. I did not re-prove the HPC enumeration or claim that it closes all
`mu=10,11` profiles. The packet also does not establish unrestricted R7 or
JC2.

## Controls, novelty, and non-claims

The positive and negative controls pass as described above. The dimension-
three control fails the two-dimensional source and link hypotheses, rather
than supplying an inversion conclusion. The result is distinct from the
reviewed `U=5` link result used at `mu=8` and the four-sheet `A_6`/`n=3 mod 6`
link result: it handles the seven-sheet `U=7`, `n=7 mod 14` family. The
registry contains the former LAT/MLAT consumers but no prior result for this
exact family. A concise dependency improvement is to cite the reviewed SA7
local-cusp adapter explicitly in the candidate's source list; this does not
change the argument or verdict.

NON-CLAIMS: no independent re-proof of HPC census completeness; no closure of
all `mu=10,11` profiles, other R7 carriers, or JC2.

CONDITIONAL SUFFIX THAT SURVIVES: the full HPC enumeration and the broader
`mu=10,11` R7 cells remain at their recorded scope/status; no consequence is
claimed for other cusp types, other R7 carriers, or the unrestricted target.

UNNECESSARY DEPENDENCIES: the historical `route_a_python.py` representative
attempt and the positive/negative controls are corroborative only. The proof
needs only the exhaustive seven-letter pair reduction, the affine lifted
chain formula, the modular ranks, the reviewed local-cusp source interface,
and LAT/MLAT.

REOPENING CONDITION: revisit the orbit application only if the HPC rows or
the sole-active `r=3` cusp interface change; revisit the local theorem only
if an exact pair outside the 20-pair reduction or a flaw in the lifted chain
affinity is produced.
