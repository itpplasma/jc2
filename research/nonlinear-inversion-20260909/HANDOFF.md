# Independent nonlinear-inversion handoff

9 September 2026. ORIGINAL UNRESTRICTED JC2 remains OPEN. All mathematical
claims in this packet are author arguments, not independent certification.

## Revisions and ownership

Assignment read at ff7d4ac93a0f66d486f10416083c0a2cb6afd41e. Branch created
from newer main 70cd00cdb9e1348a14fad21e1fde99325f58e4a8 (15:31:30 CEST):
`research/nonlinear-inversion-20260909-astra`.

First mathematical commit:
`c74ef377e6839743ff0c779d8edae11b430a7f12`.
A subsequent refresh found main
`4442c5ccb9c9c9cd44b2f84a66dd3ea6abc71fcb` (15:39:42 CEST).
Further refreshes found the global collision-potential commits
`57ba20a94ab2e2914c6f1d775afb7fded22366bb` and then
`0dabc64dd19695205935d7ccb859d6fb3dc510b8` (15:51:59 CEST).
The integration commit retains the entire 0dabc64 main tree unchanged
and adds only this lane's files, with c74ef37 and 0dabc64 as its parents. No shared dashboard,
proof graph, boundary, braid, fibration, or relative-module file is edited
by this lane. The main branch is not written or merged into by this lane.

The global team independently reached the same weighted-coordinate lemma
in `docs/target-coordinate-minimum.md` at 4442c5c. Do not count our Lemma W
again as new progress or use the two arguments as independent certification.
Our sorted-pair bound is a direct consequence of that shared mechanism.
The separate writeup is retained as a derivation and source-provenance
record; the genuinely additional calculations are identified below.

## Mathematical delta

1. `target-degree-rigidity.md`, Theorem C: for every lower-weight repair
   H=r^b-s^a+L, wt(r)=a, wt(s)=b, wt(L)<ab, a,b>=2,
   the critical algebra has exact length (a-1)(b-1). Therefore no polynomial
   companion can make its Jacobian constant nonzero, not merely no known
   invertible companion. The proof gives a rectangle basis and independence
   argument for arbitrary coefficients. No search or boundary input is used.

2. `polynomial-jet-cancellation.md`, Section 1: an actual finite polynomial
   correction of every first nonlinear symplectic jet, using a Vandermonde
   decomposition of its homogeneous Hamiltonian into linear-form powers.
   Every factor has a written two-sided polynomial inverse. This repairs
   polynomiality of the local operation; it does not prove termination.

3. Same file, Sections 2-3: for every r>=2 the genuine automorphism
   F_r=(x+y^r,y+(x+y^r)^r) has lowest Hamiltonian derivation
   D=y^r partial_x+x^r partial_y, whose restriction to x=y=t proves
   nonnilpotence and nonpolynomial formal time-tau flow at every tau!=0.
   Reversing the shear-cancellation order is a legal polynomial correction
   that improves the first nontrivial order from r to 2r-1 but raises the
   degree pair from (r,r^2) to (r^3,r^4). Both assertions have all-r proofs.

The reconstructed divisible-degree reducer is standard support, not an
unrestricted theorem. It tracks strictly decreasing degree sum and checks
all four inverse identities whenever it reaches an affine pair.
No positive degree bound or finite jet truncation has been used to infer
universal inversion.

## Exact first obstructions, rather than a completion claim

- Enlarging a TARGET degree-lowering search to arbitrary automorphisms
  cannot escape the nondividing degree case. This agrees with current main.
- Adding lower-weight terms to the common cancelling binomial leaves the
  positive critical algebra of Theorem C.
- Exponentiating the whole lowest Hamiltonian jet can be nonpolynomial.
- Splitting that jet into polynomial shears fixes legality but not global
  degree control or termination. Higher cross terms and factor ordering
  cannot be dropped.

The independent positive producer still missing is a source/mixed operation
with well-founded decreasing complexity, or a globally justified way to
choose and group polynomial shear factors so the inverse cancellations
terminate. The controls do not rule out either possibility. No unrestricted
inverse or Keller counterexample was produced.

## Replay and files

Run from the repository root:

    python research/nonlinear-inversion-20260909/check_inversion_lane.py

Two fresh Python-process replays returned the same JSON byte-for-byte:
634 exact assertions passed, SymPy 1.14.0, 80 weighted automorphism cases,
6 critical-algebra cases, 2 jet-factor constructions, 4 diagonal-power
families, 5 reconstructed two-sided inverse fixtures, and 8 strictly
reducing elementary steps. The non-Keller source-control fixture is rejected.
All four composition identities are individually tested on each inverse.
`evidence.json` records the exact three source-file SHA256 values.
These finite checks are regressions, not the proofs of universal statements.
No external code was copied and no independent review was performed.

## Primary-source handoff

The target-degree note records the Jung input as checked in the primary
Friedland-Milnor paper, printed pp.68 and 73; it is applied only to known
target automorphisms. The polynomial jet and critical-length arguments are
independently derived from their printed formulas.

The jet note returns the requested Kaliman locations: printed p.45 for the
main reduction and target automorphism; p.49, Lemma 8, for the shear;
p.50, last proof paragraph, for the finite exceptional set of directions;
p.48 for the direction observation. Primary scan URL, publisher DOI,
hypotheses, checked-page scope, and the global team's ownership of the
additional adapter are recorded there. Those pages were read and visually
checked; an end-to-end independent proof audit of Kaliman is not claimed.
