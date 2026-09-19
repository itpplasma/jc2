# Luna Max review — q=3 base exclusions

19 September 2026. Independent review of the three requested R27 nodes at
the frozen base below. This note does not review notes 22 or 48 and does not
edit `PLAN.md` or `docs/proof-graph.yaml`.

## Frozen packet

* base: `487014800e3b27c5afc04bff05a3b4a8efaeba83`;
* worktree patch under review: SHA-256
  `383d5209912831f62dc0e888c153da03aa58958b7e242f99ab0ab15a1d130a76`,
  produced by `git diff --binary -- research/r24-common-prefix/check_q3_sixfold_all_positions.py`;
* the patch is exactly the advertised sixfold checker change: the sign of
  the `gamma[2]`/`P2` identity and reduction of the `r18` expression modulo
  `4*C2**3+27*d0**2`. All other reviewed tracked files are at the base.

The SHA-256 prefixes below identify the reviewed worktree files (the complete
unchanged manifests are also in `scripts/frozen-checks.yaml` for the first-band
and full-[5,1] bundles):

```text
11/12 notes+checkers: d1fe9f5c9be126f7, 3ec860b20cc8e858,
  d8635fd37da26ec4, 015ae1c4aa38ff5b
sixfold note/checkers: 404be980c7bb3def, 79d77d564b588451,
  8066db2c7ce5b55a, 004da89812cb5640
[5,1] notes+checkers: e7c305fe6bca1e37, 674798841525fbeb,
  cb2c2daf170caebe, 1a1c08f6e978389e,
  d33866485520a9ab, 47a0ea540d716309,
  bbe6ee7ff84cd330, 8c060c79e2834f84
merged Sonnet audits (first-band/polar-budget):
  f9e2dced4fbe9bd6, 611eefc32df07c71,
  0761ab092ed80ad1, b2d8295b86c3a727
```

## Replay

The frozen command bundles were replayed from the repository root, with all
return codes equal to zero:

```text
check_q3_separable_first_band.py                         0
check_q3_r2_general_first_band.py                        0
check_q3_sixfold_opposite_face.py                        0
check_q3_sixfold_all_positions.py (worktree repair)      0
check_fivefold_translated_newton_reduction.py            0
check_fivefold_translated_high_contact_exclusion.py      0
check_q3_five_one_Bzero.py                                0
check_q3_full_five_one_hensel.py                          0
```

For control, the exact base version of
`check_q3_sixfold_all_positions.py` was run with
`git show BASE:path | python3`; it returned 1 at the old
`gamma[2]+P2/4` assertion. The patched identity is
`gamma[2]-P2/4==0`, and the patched checker passes. The second repair is also
needed: direct substitution does not reduce the `C2**6` term in `r18`; the
polynomial remainder modulo `4*C2**3+27*d0**2` gives exactly
`7776*C2*d0**4`. Since the Groebner ideal only uses `P2=0`, the sign change
does not alter the mathematical contradiction. I accept this as a correct
scoped checker repair.

## Audit

The source reconstruction is exact in each packet. The first-band proofs use
the birational chart `(x,z)`, `z=x^2 y`, on `x!=0`; the recovered `H` and
`z` values have `F(z)!=0`, so the divisions and return to affine `(x,y)` are
legal. The general linear-band resultant has fixed `z`-degrees and nonzero
leading coefficients on its stated `C!=0` branch; its remaining `C=0` cases
are exactly the separable cases. The merged Sonnet first-band audit reaches
the same conclusion by exact substitutions into the original bivariate
gradients, including the `deg(a)=0` edge case.

For sixfold and [5,1], the local coordinates are at the actual repeated root
(`w=u-alpha` or `v=u-alpha`), with no source translation. The packet-13
coefficient relations, residual scalar, and legal loci are reconstructed by
the checkers. The Newton branches force the displayed vanishing conditions;
the remaining Hensel/resultant equations are over characteristic zero and
use only nonzero legal divisors (`b`, `B`, root separation, and `d0` where
stated). A Keller submersion has no affine common component of the two
gradient polars, so the local resultant/contact budget can be used; if a
projective common component occurred, it would already contradict
submersion. The full-[5,1] checker independently reconstructs `E2,...,E6`
and verifies the exact certificate
`(B*D*(A-1))**3 in (E2,...,E6)`.

## Verdicts

### `R27_Q3_FIRST_BAND_SUBMERSION_EXCLUSION`

**VERDICT: PASS (within its stated scope).** The separable argument via the
residual root of `(F f**4)'` and the nonconstant compatibility polynomial is
valid, and the `r=2` complete `A+B H+C z` resultant case split is exhaustive
under `A+C!=0`. No illegal division, degree-drop, or common-component bridge
was found. The first unresolved implication is exactly the stated boundary:
higher native bands, `r>2` nonseparable bands, `ell=1`, and the immersed
`g=1` branch remain untreated.

### `R27_Q3_SIXFOLD_OPPOSITE_FACE_EXCLUSION`

**VERDICT: REPAIR, then PASS (within the normalized cell).** Note 14's
centered calculation and note 16's actual-root-position calculation replay
correctly. The old all-position checker was false as written at one sign and
used an invalid direct power substitution; the two-line scoped repair above
is exact and passes. The local branch split and the unit Groebner certificate
exclude `b!=0`; the `b=0` resultant coefficients force `alpha=0` and then
contradict the reduced `r18` coefficient. The first unresolved implication is
upstream: the passport-to-normalized-complete-family bridge in
`R27_Q3_SMALLEST_POLAR_BUDGET`/the diagonal normalization bridge is
conditional, not closed here. Other multiplicity partitions and passports
remain open.

### `R27_Q3_FULL_FIVE_ONE_EXCLUSION`

**VERDICT: PASS (within the normalized cell).** The local packet-13 rewrite
retains arbitrary repeated-root position; the `B0=0` branch has resultant
order 12, and the only possible high-contact branch has legal locus
`B*D*(A-1)!=0`, while its first five exact contact equations force the unit
locus. Thus the full translated `[5,1]` partition is excluded. The first
unresolved implication is the same conditional normalization bridge, followed
by the eight remaining degree-six partitions (and `r>2`, `ell=1`, immersed
`g=1`).

## Non-claims

These verdicts certify only the displayed normalized `q=3, ell=0, r=2`
source-cell statements and their exact characteristic-zero algebra. They do
not promote the graph, close `R27_Q3_SUBMERSION_COUPLED`, or imply unrestricted
JC2.
