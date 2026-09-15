# Complete smooth-family cokernel replay

2026-09-15. Exact local execution record for
`check_complete_smooth_family_cokernel.py`.

Prediction before replay: all displayed identities from
`10-complete-smooth-family-cokernel.md` should hold for `s=1,...,6` and
monomial indices `0<=i,j<=8`, including the independent Laurent free
coordinate, the full Jacobian derivative formula, annihilation by the
explicit two-component adjoint, R-linearity modulo the local-cohomology
target, the source pole `p^-s/s`, the smooth Bezout identity, and the
p-socle detector.

Actual result:

    PASS 2946 exact checks

All arithmetic was symbolic in SymPy; no floating approximation was used.
The finite replay validates the implementation only. The all-s statements
are proved algebraically in note 10.

Evidence boundary: no repository-wide gate, independent referee review,
H9/H10 universal nonvanishing, or JC2 closure is claimed by this replay.