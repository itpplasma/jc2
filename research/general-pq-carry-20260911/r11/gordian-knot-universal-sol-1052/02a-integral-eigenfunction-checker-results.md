# Exact regression result for the integral-eigenfunction theorem

2026-09-16. The committed checker

    check_integral_eigenfunction.py

was executed under Python 3 / SymPy with exact symbolic arithmetic after its
predictions and the checker itself had been committed.

Result:

    PASS: 8 exact integral-eigenfunction controls

The controls cover bounded negative polynomial eigenspaces, a positive-weight
ramified integral extension, the minimal-polynomial weight identity, the
R12-04 nonmonic algebraic eigenbranch, and a genuine polynomial Keller
automorphism fixture.

This finite PASS is regression evidence only. The universal result is the
written proof in `02-integral-negative-eigenfunction-theorem.md`; independent
mathematical review is still pending and no repository evidence promotion is
claimed.
