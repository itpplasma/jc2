# Checker specification and universal coverage boundary

21 September 2026. The paper proofs, not the finite regression grids,
establish the quantified conclusions. Neither checker audits topology.

check_collision.py works over Q with exact Fraction/SymPy arithmetic. It
reconstructs the outside-defect and capacity identities and tests the
exceptional integer case for 2<=b<=8, 0<=T_out<b, 1<=c<=7,
2c<=M<=2c+12, and 0<=n<=4 (15925 trials). It constructs 35 genuine finite
equality germs for 2<=m<=6 and 2<=e<=8 by exact integration. It checks the
singular-axis mutant, smooth double tangency, cusp/smooth intersection,
the genus arithmetic, the one specified degree-528 scalar record, and
four mutated records. It is not a curve, cap or monodromy existence test.

check_single_centre.py imports neither checker nor its formulas. It derives
the source-centre identity by solving the two raw linear ledger equations.
It computes the all-a derivative resultant symbolically and its sign after
a=k+2. It verifies the explicit family at 23 integers 2<=a<=24, using exact
derivative gcds, common-fibre gcds and local leading coefficients. It checks
negative hypotheses, the split-centre polynomial control, and cyclic local
models including an unramified missing one-cycle. Its proof of coverage
comes from the all-a identities in the paper, not the 23 sampled integers.

Both programs stop with a nonzero exception on a failed assertion. Their
full JSON reports are regenerated using the commands in execution.md;
checks-summary.json records counts, hashes and the complete scalar witness.

Not checked computationally: actual source/cap construction, CB, normal
analytic extension, topology of local or global complements, the source
Euler applicability proof, independent review, Lean, or unrestricted JC2.
