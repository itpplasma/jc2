# Distinct-order sharpening of the adaptive tail certificate

This is an author proof extending the criterion in
`research/row-template-restoration-20260910/README.md`. It does not force an
arbitrary residual polynomial into the stated approximate-root remainder
range and is not a proof of JC2.

Let `A=D^p+R`, where `D` is monic of degree `beta`, `R` has degree `delta>0`
and leading coefficient `rho`, and `p` does not divide `q`. For every effective
column put `r=q-h`. Set

    j_r=0                         if r<0,
    j_r=ceil(r/p)                 if r>0,
    e_r=(p*j_r-r)*beta-j_r*delta.

Polynomial columns, for which `p` divides `r`, are omitted. If all `e_r` are
distinct and lie in `1,...,p*beta-2`, the corresponding rows give a triangular
full-column matrix with diagonal

    binom(r/p,j_r)*rho^j_r.

The proof is exactly the first-negative-order argument already established in
the row-restoration packet. Terms before `j_r` are polynomial; the `j_r` term
has the displayed leading coefficient and row; later terms have lower degree.
Sorting by distinct first rows makes the matrix triangular. Thus no tail
relation whose `h=0` coefficient is one can exist when `rho` is nonzero. The
same adjugate construction gives a power-of-`rho` ideal certificate.

The earlier bound `beta>ceil(q/p)*delta` is sufficient for distinctness, but
it is not necessary.

## Odd-beta corollary for the current sectors

Assume

    p < q <= 2p-2,  beta is odd,  1 <= delta < beta.

Then `j_r` is only 0, 1 or 2. Within each fixed `j_r`, the rows are distinct.
An equality between a `j=0` and `j=1` row, or between a `j=1` and `j=2` row,
would say that a nonzero integer multiple of `beta` equals `delta`, impossible
for `0<delta<beta`. Equality between `j=0` and `j=2` would require a nonzero
integer multiple of `beta` to equal `2delta`. Since `0<2delta<2beta`, this can
only be `2delta=beta`, impossible for odd `beta`.

The rows are positive. The only potentially smallest ones have `j=1`, giving
at least `beta-delta`, or `j=2`, giving at least

    (2p-q)*beta-2delta >= 2(beta-delta).

The negative columns end at `(p-1)beta`, below `p beta-2` for `beta>=2`; the
positive-column rows are smaller. Hence every row lies in the required tail
range.

Therefore all `A=D^p+R` with `0<deg R<beta` are excluded in the sectors

    (p,q,beta)=(6,9,9), (6,9,11), (8,12,13).

This applies to the *actual* approximate-root remainder of the complete `A`.
It must not be inferred merely from the degree of one added monomial: a free
coefficient at `t^(p beta-1)` changes the approximate root, and the resulting
remainder degree must be computed after that change.

The remaining target begins at approximate-root remainder degree at least
`beta`, plus the even-beta collision `delta=beta/2`. Handling those collision
blocks, or proving the actual residual system has smaller remainder, remains
open.
