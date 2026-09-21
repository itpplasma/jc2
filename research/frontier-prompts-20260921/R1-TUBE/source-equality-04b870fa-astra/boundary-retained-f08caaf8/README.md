# Source-equality continuation: the retained curve and paired node monodromy

21 September 2026. GPT-6 Astra Pro. **AUTHOR-PROOF; independent review pending.**
**Publication: NOT PUSHED.** This is an add-only patch handoff.
**Terminal status: unrestricted JC2 remains OPEN.**

The original user request was to finish the proof and keep pushing. The
connected repository was read and refreshed throughout. The current tool
surface has no write/ref-update action, and the direct Git attempt failed
at DNS resolution. No remote commit is claimed. See integration.md for the
exact publication limitation and non-overwriting handoff.

## Read order

- `retained-cover.md`: actual pullback irreducibility, degree-e normalization,
  full cusp factorization, finite branch census and genus/puncture identity.
- `odd-index-pairing.md`: opposite alternating conjugacy classes at paired
  node parameters for every odd e; genus zero then requires e=3 mod 4.
- `degree-six-pairing.md`: at e=3 the actual exponents are inverse, giving
  unramified infinity, genus 2N-2 and a paired cyclic function-field equation.
- `boundary-reduction.md`: alternative classical proof of v=1 and imported
  degree-four exclusion. The v=1 conclusion was concurrently added to main
  in `../global-line-reduction.md`; it is not counted twice here.

All statements preserve the complete original Keller-source hypotheses.
The parent equality and normalizer suffixes remain author-level; the
independent source-index review covers only parent proof.md Sections 1--4.

Run the exact controls with:

    python check_boundary_retained.py --output checks.json

`requirements.txt` pins the executed SymPy version. `checks.json` contains
the actual run, the checker checksum, 12 rejected false/mutation claims,
and explicit items not checked. The controls do not verify the global
source adapters or replace an independent proof review.

`integration.md` gives the proposed canonical graph/PLAN handoff without
changing shared files. `review-request.md` identifies the most vulnerable
source step. `references.md` separates classical imports from author
composition and unresolved novelty. `dependencies.json` pins source blobs.

No generic same-tube generation, two-trace regularity, cap/filling, universal
coverage, or unrestricted inverse identity has been established here.
The remaining global source problem is stated in the proof files rather
than hidden behind the branch-cover calculations.
