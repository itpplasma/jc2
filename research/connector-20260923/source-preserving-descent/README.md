# Source-preserving descent: a safe saturation and an R7 amplifier

23 September 2026. ChatGPT connector session. **AUTHOR-PROOFS; independent
review requested. Unrestricted JC2 remains open.** This directory alone is
owned by this contribution. No PLAN, graph or existing author file is edited.

## Results

`01-etale-saturation.md` proves that filling every omitted prime of normal
index one, in the SAME finite normalizer, terminates at its maximal etale
open U. The original plane X is retained as marked data. With u filled
primes,

    chi(U)=1+u,    Pic(U)=Z^u.

Thus the recursion is lawful in the decorated category (X subset U subset
Y, pi), but U is not a new plane when u>0. Coordinate changes, resolution
alone and an attempted global finite unramified uniformization do not give
the strict intrinsic descent suggested in the earlier discussion.

`02-active-core.md` supplies the missing positive consumer for that lawful
change of source. If the ACTIVE ramification support B is irreducible,
actual local monodromy splits into branch-supported factors because each
non-etale point lies on only one analytically unibranch missing prime.
If d is the generic number of etale sheets and delta_(p,beta) is the excess
support of a local branch factor over generic inertia, then

    sum delta_(p,beta)=d-1-u.

Putting those factors in one common normal tube gives at least 1+u common
fixed sheets. Therefore a source-faithful transitive generating family
excludes the configuration. The original nonproper divisor need not be
irreducible. Finite branch singularities may be arbitrary, but generation
must concern the specified branch-supported finite-image factors, not a
larger whole local group that was independently rewhiskered.

The explicit application imports ONLY the reviewed generation of C/293--294:

    C_*: (p,q)=(t^4+4t, t^6+6t^3+6t^2).

It excludes every actual Keller source whose sole ramified target
component is C_*, even with arbitrarily many inactive nonproper components,
arbitrary finite contacts with them and a singular normalizer. The old
isolated-curve result is not new; removal of its complete-support condition
is the claimed scope extension. The same amplification applies to other
proved common-tube generating curves at the stated node/unibranch scope.

## What remains open

No universal same-tube generation theorem is supplied. No reduction of
multiple active target components to one is supplied. In particular the
purely nodal reflected (10,15) R7 family is NOT closed, nor are the shared-
infinity two-active-component case, arbitrary R5 or general R6.
The new branch-factor consumer changes the generation problem; it does not
make that generation automatic. A stationary nonempty ramified core is
not ruled out just because saturation is an idempotent operation.

This contribution does not depend on the preceding central-fibre/residue
or multi-cap manuscripts. While it was being written, a fresh independent
review of the former arrived on main at `7e9f1db6`; it is credited separately
and does not constitute a review of this new packet.

## Closest existing work and novelty boundary

- C/284--285: same-tube source-Euler consumer for complete irreducible
  node/unibranch support. The new source is U, with its computed Euler
  number, and only the active support is assumed irreducible.
- FA/02 `02-multibranch-consumer.md`: whole local groups, incidence forests
  and costs of unaligned branches. Here finite-image branch factors are
  smaller; no whole-group generation is inherited for free.
- `w7r1-r7-e0-meridional-rank`: already discards inactive meridians and
  bounds meridional rank at zero excess. Our theorem reconstructs the
  actual saturated carrier and operates at arbitrary excess.
- Purity, divisor-class localization and the finite-set union bound are
  standard; historical novelty of the combined theorem is unassessed.

## Executed controls

    python3 check_descent.py

The exact run in `check.log` checks 874 filling orders; 16 finite local
branch-factor group fixtures; 108,782 finite-set families (3,644 with
positive Euler bound); 22,344 nonnegative point-count stratifications;
the fold-cusp and intersecting-ramification mutations; the C/285 connector
mutation; and the C/293 polynomial resultant and cusp data.

The permutation oracle computes closures and normal closures directly,
independently of the support formulas being tested. SymPy recomputes the
polynomial controls without importing the old checkers. These are tests,
NOT a topology oracle, proof of realizability, formal kernel check or fresh
independent review. No Sage/GAP calculation or group presentation of the
unresolved (10,15) curve was run.

## Source pins and synchronization

Initial main: `1a5f2e1be86ea01ae17d5fbd68f51a48a1358064`.
Dossier pin: `e2358d0f0acb9fccb6c72d45f653a8ae7053e010`.
Prepublication refresh: `7e9f1db64f242a8872d14a2663e8136d46a5027a`.
The latter adds F-lane results, the residue-degree review, and a coverage
composition review. It does not modify the mathematical source files below.
First manuscript commits: `5befb50e` (saturation), `32be71c9` (amplification).

Exact source blobs read at the dossier pin:
- Theorem A, `research/coord-20260922/genus-drop-attack/proof.md`:
  `5cec797ec878944b78d38f1fba2b96997436aeb7`.
- FA/02: `d2c1b44cce259f9d54143b237c0545e953c7173b`.
- C/293: `8739f91af737f8deae07b618df50fc882ccbe6ef`.
- C/294 independent review: `6b9be38913f109cee43d264d8832d44542e3106a`.
- w7r1 E=0 rank packet: `187627550fcfcf9a663e063b9eb48e55ce0d8233`.
- FA/08 coverage: `4d23a6aa19504e4e04ccf51f76adde25ab02e4fa`.
The exact prior C/284--285 source and review are also in the conversation
source dossier; the new local-count proof is reconstructed in full here.

## Review request / first decisive checks

Reconstruct purity at all index-one points, not just generic points.
Then verify that each non-etale local summand has exactly one ramification
IMAGE branch, so its meridian-normal-closure factors have disjoint support.
Check the Euler count on U, the common-tube identification of the SINGLE
sigma, and the distinction between branch factors and whole local groups.
Finally verify that C/294 supplies the literal single-cusp generation used
in the inactive-component corollary. None of these gates is certified by
permutation enumeration or by a matching numerical Euler identity alone.
