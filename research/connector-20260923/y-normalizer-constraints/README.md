# Y-normalizer constraints and a proposed multi-cell reduction

23 September 2026. Additive ChatGPT connector contribution.
**AUTHOR-PROOFS; independent review required. JC2 remains open.**
No existing worker file, plan, proof graph or registry has been edited.

## Main mathematical outcome

1. `central_fibre_residue.md`: for the complete irreducible coprime
   nonproper curve, source Euler kills the central Seifert fibre. Its
   action on meridian cycles at each actual missing end is the polynomial
   residue monodromy at infinity, so EVERY missing residue degree is one.
   This is a proposed closure of R4 even when Y is singular.
2. `many_prime_cap.md`: one simultaneous finite-h corner/cap construction
   extends the reviewed two-prime trace. Its actual matrix is

       Q_ij=delta_ij/a_i-Pi/(a_i*a_j).

   For h>=3, two regular caps give an embedded primitive sphere of square
   +2. The only remaining h=3 pattern has two exceptional caps and fails
   integral framing. This excludes every h>=3 smooth residue-one source
   in the same coprime irreducible contract. Together with the reviewed
   h=1 and h=2 predecessors, and theorem 1 above, all coprime irreducible
   survivors are forced into the singular-Y / singular-missing-pair sector.

These are full candidate proofs at the stated scope, not finite-degree
extrapolations. Their new topology and source applications still require
independent reconstruction. They do not cover special/nonprimitive
infinity or reducible nonproper support.

## Precise effect on the old cell list

| Cell | Claim or remaining obligation |
|---|---|
| R1, one smooth residue-one prime | Concurrent `w7r2-r1-yside-fibration-cap/review-opus/review.md` already gives the I-independent CAP pass; credited to that agent, not this packet. |
| R2, two smooth residue-one primes | Existing two-prime source proof and review are reconstructed as the finite-h predecessor; the same-source cap construction is explicit, not inferred from separate one-prime caps. |
| R3, >=3 primes | Smooth Y and smooth missing components excluded by the new all-h proof after residue one; singular-pair survivors are not excluded and remain R5-type. |
| R4, f_i>=2 | Proposed exclusion by the central-fibre / residue-cycle theorem; no smoothness assumption. |
| R5 | Still open. No arbitrary singular-normalizer cap is constructed. |
| R6 / R7 | Still open. The once-around central Seifert fibre is not asserted for general iterated ends or multicomponent links. |

Do not interpret this table as an authoritative status promotion. In
particular it is NOT a complete JC2 proof.

## Supporting results and controls

`corank_one_residue.md` proves the all-index local theorem: a finite map
with one smooth ramification component and differential rank one induces
an unramified map on the normalization of its image branch. A singular
image has pair `(k,k(e-1)+1)`. It gives same-image index/branch compatibility
across primes. Its exact finite counterfamily has arbitrary residue f=r,
normal index e=r+1, and rank zero at the origin. The r=2 control and e=2
positive theorem were already in the 9 September SR note and are credited.

`y_fibration_scope.md` disproves the original surface-only shortcut, not
any actual Keller theorem. It constructs smooth affine extensions of A^2
with any number of missing A^1 components, compatible affine rulings,
positive canonical coefficients and an exact regular source volume. Such
geometry alone does not give the finite pair P,Q. The later cap argument
uses precisely the actual finite map, marked end and signed transfer
that those controls do not supply. These distinct controls are never
combined into a synthetic source.

## Executed checks

Run from this directory:

    python3 check_constraints.py
    python3 check_multicap.py

The first uses SymPy and an independent hand-written Fraction polynomial
engine: 226 exact assertions over QQ, including a hypothesis mutation and
Groebner fibre lengths. The second uses Python's standard library only:
3,251 cap patterns (h=3..8, orders 2..6), exact linear-system reconstruction,
882 peripheral cycle patterns, and sign/longitude mutations; 9,282 exact
assertions. Outputs are `check.log` and `multicap_checks.log`.

Total: 9,508 exact assertions. This is computational checking, NOT an
independent mathematical review or a formal kernel proof. The uniform
arguments and the actual source-to-topology constructions are in the prose.

## Synchronization and dependencies

Initial read base: `e0a0211c7253999c5506388e1dae6072dd1a9013`.
Incoming `827092b880452a8117444864cf4b86f4e44c39db` included the independently
reviewed R1 CAP extension; it is incorporated and credited. Incoming
`ec86ae62e6164044823bd934ef905a4466f1480e` changed the parallel F-surface
lane; none of its files was altered. The first two manuscript commits are
`2a4fd070` and `00ce8519`; their remote Git blob hashes match the local files.

Read the exact source files, not only graph labels:
- C/201--202, C/31, C/126, C/284--285 and their actual-source interfaces.
- `research/coord-20260922/genus-drop-attack/proof.md`, Theorem A/G0.
- `research/frontier-prompts-20260921/R1-TUBE/multi-prime-stein-e7d79aad-astra/`
  `proof.md` and `review-luna-multi-20260921/review.md`.
- `research/coord-20260922/w7r2-r1-yside-fibration-cap/review-opus/review.md`.
- `docs/simple-ramification-and-replicated-budget.md` (author-level prior
  local result; not promoted here).
- Forstneric 2003, Appendix Theorem II, printed p.91 (published primary
  theorem and page image inspected); source details in the all-h proof.

## Highest-priority independent review

Reconstruct the unit longitude coefficient and residue-cycle identification
in theorem R, without assuming f=1 anywhere in its Euler step. Then review
the finite-h source construction, the signed transfer giving Q, and the
actual embedded annulus/cocore sphere. Keep the normalization and the same
source throughout. A finite passport, an outgoing Seifert manifold, or
matrix arithmetic alone does not establish those adapters.

## Concurrent all-cap derivation and smaller review dependency

The final ancestry comparison found a concurrent packet already preserved
in our parent: `research/connector-20260923/seifert-cap-amplification/`,
commit `2645736038776a31557114ed4e50c7cba2ee5998` (read after our two
manuscripts were published). Its `proof.md` and `source-adapter.md` give
the same smooth h>=3 source exclusion at AUTHOR level. This is overlapping
work, not another cell closure and not an independent review of this packet.

Its topological consumer is more economical than our full matrix derivation.
From the shared literal signed slope h=a_i*m_i-lambda_i, two regular fibres
with linking ell have framings n_i=n_j=ell+1. Their capped annulus has square
2 regardless of ell's sign. The exceptional h=3 case is treated in BOTH
Hopf orientations. Thus a reviewer may bypass our global determinant/sign
calculation when proving the all-cap exclusion, while still checking our
full matrix as a separate structural result.

The shared load-bearing obligation is the simultaneous ACTUAL source-to-cap
adapter, not the arithmetic. The separate residue-degree theorem in
`central_fibre_residue.md` is not supplied by that concurrent packet; it is
what removes the higher-residue alternative in the combined reduction.
No concurrent file was changed.
