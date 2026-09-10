# Nonconstant polynomial-part carry: imported paper result

10 September 2026. Original unrestricted JC2 remains OPEN. AUTHOR PROOF,
independent mathematical review pending. PLAN.md is the sole live dashboard.

## Result

The saved proof.md has now been imported to main in c8ca2e1, preserving
concurrent 53e6233 and its separately derived crossing theorem. For p=6,q=9,
monic D of degree beta, and arbitrary coefficients of D,R and all effective
Magnus parameters, the first 5beta zero tails are inconsistent when

    A=D^6+R, 3beta/2 < deg R < 5beta/3.

This includes (beta,deg R)=(9,14),(11,17),(11,18). It does not divide by
a_5, so its zero stratum is retained. The polynomial part P=(3/8)[L^2/D]_+
and the correction Omega are both retained. Two quadratic cross-block
identities imply kappa!=0 and kappa=theta+A4*eta+(5a_5/6)*U=0 by distinct
degrees. The full derivation and infinite-tail cutoffs are in proof.md.

With the upstream author theorem, ODD beta>=5 has forced scalar exclusion
for deg R<5beta/3. This is a remainder-family theorem, not a complete Keller
degree sector, an all-p,q theorem, or an original-plane radical certificate.
The even-beta equality deg R=3beta/2 is not covered by the combination.

## Executed import replay

    python research/polynomial-part-carry-20260910/check_symbolic.py
    python research/polynomial-part-carry-20260910/check_series.py

Both saved checkers were executed twice again during this import. Each pair
of fresh-process outputs was byte-identical and matched the saved evidence.
The first passed 415 assertions (including 384 bounded degree checks); the
second passed 65 direct-series assertions, with a separate binomial oracle.
The evidence-series JSON is equivalently pretty-printed in this import;
its parsed content agrees exactly with the saved and fresh outputs.

The expected Git blob hashes of the exact imported executable sources are

    check_symbolic.py  2cd080732c05cd6e52044c37165ad11e1b0b4f0c
    check_series.py    8dcdca3d3cd6c96d633bf126a1104ce21409e50f
    proof.md           98458a7a9e3068eb007b16d6272d39e43b040f93

Self-replay and different algorithms are not independent mathematical review.
No previous cluster job, count or evidence was changed or replayed.

## Boundary and controls

The beta2,D=t^2+1,R=t^3 scalar survivor is retained. At 3s=2beta the next
quotient [LP/D]_+ becomes nonzero; the old fourth equation no longer applies.
The exact D=t^3,L=t^2,E=0 control gives F6/D^2=-1/16. Next uncovered
campaign degrees at this packet's scope are 15 for beta9 and 19 for beta11.
A subsequent packet must rederive the polynomial parts before using these
cross-block relations. No universal small-remainder bound is assumed.

## Provenance and concurrency

The supplied archive jc2-polynomial-part-packet.zip contained the proof,
checkers, evidence and four local commits that the preceding write session
could not publish. This import preserves the proof and executable source
bytes and replaces the old delivery-status README with this current account.
Historical local hashes are not represented as remote commits.

Concurrent polynomial-part-crossing-20260910 now has its own all-parameter
strict 8beta/5 result. Its proof, checkers and dashboard entries remain
unchanged. Overlap of results is not an independent review of either proof.
An empty probe accidentally created while retrying writes was removed in
c8ca2e1; no pre-existing repository file was removed.

Internal inputs are the same-owner nonzero-carry and tail-block-overlap
packets. Canonical-system background: Guccione--Guccione--Valqui,
arXiv:1406.0886v3, Sections 1 and 4 (primary HTML rechecked on import).
No external proof prose or code was copied; no historical novelty is claimed.
