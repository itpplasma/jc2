# Internal review of the two-cut coefficient characterization

The signs in `(C_m)` follow from `g_m=0`, so the power residual is
`-ell_m`; the Jacobian residual is `-j_m` for `m>w+1`. Eliminating the same
`a_m,b_m` uses the endpoint identity for `r'`. The second cut explicitly
recomputes its lower-row expressions after the first cut.

For membership, expansion of `f_n(1/u)` shows that the coefficient of
`u^(-e)` in `H_j` is exactly the displayed sum over
`f_(n,2*n+j+r)`. The degree projection bounds `r` by `N-j`, making the
family finite and equivalent to all nonpolynomial terms vanishing. Substituting
a forced quotient is valid only when its cut index is within that array's
support; the result records the zero-index case separately.

This does not solve the resulting coefficient ideal. In particular, no claim
is made that later coefficients can always cancel an H equation, nor that a
failed old control constrains other coefficient choices. The conclusion is
limited to an exact combined-system formulation and a precise remaining
elimination block.
