# All-c first-detector cancellation

12 September 2026. Exact hostile control. Original unrestricted JC2 remains
OPEN.

The first retained-mode collision is not a `c=2` artifact. For every integer
`c>=2`, take a nonconstant endpoint polynomial `K=K(w)` and the local hatted
normal slice

    Ahat=K^(2c)+x^2 K^(2c-2).

The top column, the retained `m=1` column, and one delayed negative column are

    Shat=Ahat^(3/2)
      +x^(3c-1) Ahat^(1/(2c))
      +lambda_c x^(3c+1) Ahat^(-1/(2c)).

The retained column has normal coefficient `C_2=K^(2c-2)`, so it obeys the
usual degree inequality `deg C_2 < (2c-1)deg K` but is not divisible by
`K^(2c-1)`.

Expand in `x` using

    Ahat^rho=K^(2c rho)(1+x^2 K^(-2))^rho.

Before order `x^(3c+1)`, every top-column term has a nonnegative power of `K`.
At the target order, the retained column contributes

    (1/(2c)) K^(-1).

If `c` is odd, the top column also contributes
`binom(3/2,(3c+1)/2)K^(-1)`; if `c` is even it has no term at that odd order.
Set

    lambda_c=-1/(2c)
      -[c odd]*binom(3/2,(3c+1)/2).

The delayed negative column contributes `lambda_c K^(-1)` at the same order,
so the complete `K^(-1)` detector cancels exactly. All earlier negative rows
are absent. This supplies a reusable all-`c` hostile control against any
triangular isolation argument that ignores delayed negative columns or same-row
nonlinear forcing. It is a formal hatted expression, not a Keller branch.

Replay: `check_nonprimitive_all_c_first_detector_cancellation.py`.
