# Row-8c pole-to-degree transfer: coordinator handoff

23 September 2026. **AUTHOR-PROOF; independent review required.**
Only this directory is owned by the connector contribution. No PLAN,
registry, route-ledger or proof-graph status is promoted here.

## Results to review

1. `proof.md`, frozen at `a32dbf0f4cc9a7f5121f711a84bf6ce9b108c2d2`:
   an E1 pole bound `a` gives ordinary source degree `<=a+4 deg_u S`
   in the actual bb2 plane, including every lawful beta. H16 plus a
   fixed-first-output target descent excludes `deg_u P<=7` for p1=2,
   with no mate-degree bound. The twig adapter excludes ALL `pN<=47`,
   particularly the previously live cubic-or-higher `pN=38` family.
2. `two-output-extension.md`: the same adapter and the published H108
   lower bound exclude the simultaneous box `pN<=180, qN<=176`.
   In the explicitly assumed proportional family `(pN,qN)=(2h,3h)`,
   this excludes `h<=58`. This additional input is not needed for (1).
3. `check_degree_transfer.py` and `check-summary.json`: 40 exact-rational
   kernel tests, corrected beta=f^4 control, genuine positive polynomial
   automorphisms with unboundedly selectable mate degrees, and endpoint checks.
   The checks passed; they are not an independent proof review.

## Exact review gate and residual update if passed

- Verify `C[f,u]` is the SAME whole original source polynomial ring.
  A birational/formal/Laurent chart alone does not satisfy this premise.
- Reconstruct the Laurent-weight proof including the beta correction and
  distinguish the intermediate Laurent degree calculation from applying
  a polynomial inverse theorem.
- Check H16 at its unrestricted scope and the fixed-P decreasing-mate
  argument. For the extension, separately verify H108 and both pole bounds.
- Match the E1/E2/twig inputs at the exact marked-source scope, including
  all corner defects. No marked-chart universality is supplied here.
- If accepted, remove the `pN=38` / `z=(1,6,1)` family from the
  CHART-SCOPED row-8c work queue and retain explicit outside-box/source-
  production tasks. Do not change unrestricted row 8c or JC2 to green.

A fresh reviewer is requested; there is no claim that one has already
reviewed these results. This is an elementary adapter to published degree
bounds, not a novelty claim for the bounds or a global cubic classification.

## Synchronization and related work

Startup: `c2defdd1fc577e92ab70a1f9e5265fe0cca2394b`.
First prepublication refresh: `0660817f77c50ea3dbf20cdd39398bc5d64024c3`.
The first proof was committed as `a32dbf0f` and already preserved by the
coordinator merge `11c60c5c46dfe3cf1afc107b536ec157c097f899`.
Read through `909790c3039399437512cf29fc29402292e48d5a` before extension.
The incoming nonsquare-cubic-discriminant control at `db102959` was read;
our mechanism does not use the implication it refutes. The later R6
companion-base correction changes no dependency in this degree adapter.
All publication writes add new owned paths; no existing coordinator file
or other contributor's proof is replaced. Final commit ancestry records
the additional pre-write synchronization.

## Reproduce

    python3 check_degree_transfer.py > actual-output.json

Requires SymPy. Compare its case count, bounds and positive controls with
`check-summary.json`; the summary records the exact checked script SHA-256.
Finite tests do not establish the all-degree or actual-source implications.
