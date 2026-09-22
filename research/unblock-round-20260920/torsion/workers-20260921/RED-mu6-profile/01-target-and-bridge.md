# RED-mu6-profile: exact target and first unsupported bridge

22 September 2026. Fable/Claude worker (Opus 5), reducible-cycle lane
(H_C), shared checkout, live `main@d61389352c380d24675088dfed67eca81696e42f`.
Scratch evidence; nothing here is promoted. Inputs and blob ids: `README.md`.

## EXACT TARGET

Decide the smallest undecided H_C profile at passport level. Hypotheses (all
on the ORIGINAL target plane, complete reduced nonproper divisor, finite
normalization `pi: Y -> A2`, `X = Y \ M`, C/201--202):

* `F = (P,Q)` Keller, `mu = [L:K] = 6`;
* `D = C_1 u C_2`, both `A1`-normalized (polynomial curves), immersed
  (every finite branch smooth), all intrinsic finite singularities ordinary
  nodes (`N_i >= 1` of them on `C_i`, CHAU07-LINECOMP + Lemma 4 of
  RED-overlap-credit), `C_1 n C_2 = {y_1, y_2}` two transverse points at
  smooth points of both;
* missing-prime Kummer index profile `(a^(1), a^(2)) = ((2,1),(1,1))`: over
  `C_1` two primes with indices `2, 1`, over `C_2` two primes with indices
  `1, 1`, all residue degrees `f = 1` (C/287 section 5), so `e_1 = 3`,
  `e_2 = 2`, ledger `e_1 + e_2 + r = 5` gives `r = 0`, `n_{y_j} = 1`,
  `n_z = 0` at intrinsic nodes of `C_1`, `n_z = 2` at intrinsic nodes of
  `C_2` (C/31, C/126 (L), C/287 (B), C/299).

Statement to decide: EITHER exhibit a finite passport (permutations of the
node meridians `a_1, b_1, a_2, b_2` on six sheets in one common frame, the
prescribed missing-orbit structure, retained sets, escape cycles on generic
lines) satisfying every reviewed necessary condition listed in the
assignment (ledger; C/31 counts; C/126 (L) orbitwise separation; node
commutations; joint transitivity; signed incidence; overlap identity with
leak; two-writings line condition with some pole partition of 6; Prop. 5's
generic-line count; per-prime (G'),(P')); OR prove that no passport exists;
THEN, for survivors, run the geometric test (common Chau type `(d,e)`,
degrees `(m_i d, m_i e)`, delta/genus counts, finite intersection number
`2 = weighted Bezout - intersection at the common place at infinity`).

Consumer: the RED-overlap-credit residual (section 7 of its `02-result.md`),
the H_C frontier node, PLAN P1-CJ (through the marked-example/geometry
coverage owned by this lane). The statement that would become unnecessary
if the profile is excluded: the `mu = 6` line of the residual formula in
RED-overlap-credit section 6 and its "first open implication" in section 7.

## FIRST UNSUPPORTED BRIDGE

The passport-level conjunction is finite and decidable; the only condition
in the list that is not a reviewed necessary condition on Keller sources is
"joint transitivity" of the four mutual-node meridians: it is the finite
shadow of P3 (joint generation of the transitive sheet action by the
selected local groups in the accounting frame), which C/273--274 and C/300
CONSUME and do not produce. Everything else in the list is reviewed (or, for
Prop. 5 and the overlap identity, AUTHOR-PROOF from reviewed inputs).

So the first unsupported bridge, if the passport enumeration leaves the
profile open, is geometric: is the target-plane configuration realizable,
and does the realization survive the reviewed line-data constraints
(two-writings constancy, Theorem E) that a finite node passport does not
see? That bridge is attacked in `02-result.md` sections 3--5.

## Falsification plan (executed; see `receipt.txt`)

1. `passport_search.py`: exhaustive enumeration in the C_1-tube frame, the
   C/300 forest frame (C_2 tube as tree edge) and the loose CC frame; every
   condition toggleable; drop-one analysis; positive controls: the two
   `mu = 5` residual profiles of RED-cycle-linking/RED-overlap-credit must
   die, and the CC `mu = 7` counterpassport of `hc-cycle-joint` must be
   reproduced in the loose frame with CC's conditions.
2. `line_passport.py`: exhaustive `S_6` line passports (products of
   transpositions), the generic-line count `2g + b = N - 4`, and the
   tangent-line deficit.
3. `geometric_test.py`: exact sympy; double-point counts for `m = 1` types;
   an explicit exact pair of common Chau type `(2,3)` with degrees `(6,9)`
   and `(2,3)` realizing the target divisor geometry; bitangent vertical
   lines of that pair.

Stopping rule reached: the target is decided at passport level (no passport
with the P3 shadow, passports with either leak value without it), the
geometric bridge is reduced to an explicit residual class (section 6 of
`02-result.md`), and an exact marked example plus its exclusion mechanism
are frozen for review.
