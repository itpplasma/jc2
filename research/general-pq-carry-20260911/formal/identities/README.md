# T5: formal-ready extraction of the (2,3), (2,5), (2,7) chart-system certificates

**Replay.** Both reproducers were copied out of the repository and run from this
scratch directory; no repository file was written (`git status` clean; HEAD advanced
concurrently to 38ec02d). `solve_chart_system_two_three.py --all`: exit 0, 14.3 s,
61 PASS lines (CERTIFICATE23 PASS 25 checks, MATRIX23 180x57 / 2387 entries, HIGHER
PAIRS PASS 29). `solve_chart_system_two_five_seven.py --all`: exit 0, 100.6 s,
145 PASS lines. Both SHA256 match the values frozen in the notes.

**Extracted.** `identities_2_3.json` (63 KB), `identities_2_5.json` (247 KB),
`identities_2_7.json` (797 KB). Each file declares named polynomial rings over Q in
which the r-derivative of every coefficient function is an independent variable
(dA0,...,dU), so each statement is a ring identity needing no calculus; then an
ordered `definitions` list of fully expanded polynomials (A, B, Cq, Q3/Q4/Q5, Sigma,
P3/P5/P7, the Laurent-tail coefficients, the numerators N_i, every partial derivative
and every extracted row); then the identity chain in chain order with
`kind` in {poly, rat, coeff, support}; then `side_conditions`, a `dependency` block
(load-bearing vs auxiliary, plus a 10/10/12-step chain from the parametrization to the
terminal contradiction), and Lean sketches (a per-file preamble and a `lean` comment on
every identity).

Counts: 58 / 45 / 115 identities (218 total: 108 poly, 46 rat, 45 coeff, 19 support);
289 definitions, of which 103 are derivative definitions the verifier re-derives;
203 load-bearing, 15 auxiliary; 26 side conditions.

**Verifier.** `verify_identities.py` reads only the JSON, imports nothing from the
reproducers or the generators, re-derives every derivative definition from the ring's
declared derivation table, checks each identity by expansion (cancelling only when
denominators survive), and checks that the dependency lists cover exactly the
identities. All pass: 1.0 s + 51.7 s + 205.4 s.

**Made explicit where the notes used an oracle.** The (2,3) Nullstellensatz cofactors;
the Groebner step of the (2,7) W3 branch, replaced by explicit linear-combination
cofactors for u5^7 and z3^10 over the three top-row generators; the 25
coefficient-elimination steps, as coefficient identities on the parametrized N_i; the
reproducer's "direct Jacobian under rational square completion", decomposed into
F = s^2 + D and a chain-rule determinant identity.

**Not expressible by expansion** (each recorded in `side_conditions` with a reason):
the degree/support hypotheses of the fixed system, imported from the corner theorem;
exhaustiveness of the high-row parametrizations (an induction over all solutions);
"3i-2, 3i-1, 3i+1 never vanish" and the non-rationality of r^(-1/3), r^(-2/3),
r^(-4/3), which turn the Euler row identities into t_i = 0; kappa != 0 at (2,5) and
(2,7) (only (2,3) discharges it by Rabinowitsch); the degree and pole-order
comparisons (T*X of degree one; 25 vs 9, 17 vs 8, 9 vs 7); the root-multiplicity step
of the leading-face lemma; "1/M^2 has a rational primitive only for a triple root";
the exhaustive branch case splits; and the (2,3) 180x57 rank statement, which the
contradiction chain does not use.

No status is promoted; this is extraction and verification only.
