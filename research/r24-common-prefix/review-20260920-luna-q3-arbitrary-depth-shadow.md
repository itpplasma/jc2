# Luna Max review: q=3 arbitrary-depth native shadow

20 September 2026. **PASS WITH SCOPE.** Frozen against
`main@4d39acce4bafff2a300976c9634d30ccd4ffeabd`.

## Frozen inputs

```text
note    bc39da6af2a4e38e98f763db6e3a24d9269fc173c624f25f3533b345cb19c2dc
checker 97f6216ab2a882e8f8eeaa38628a6a34ce79ae9619cd78a2bd8d29daaedc4fd5
audit   dddc7db0bba20c56e2a04cbc4672ed3afd9d62e6c7c158adedd8d4b47c455b97
```

The original checker replay is:

```text
PYTHONDONTWRITEBYTECODE=1 python3 \
  research/r24-common-prefix/check_q3_arbitrary_depth_shadow.py
```

It returns `status: PASS` with 39 assertions. The fresh independent audit is:

```text
PYTHONDONTWRITEBYTECODE=1 python3 \
  research/r24-common-prefix/review_20260920_luna_q3_arbitrary_depth_shadow.py
```

It returns `PASS_LUNA_INDEPENDENT_Q3_SHADOW 16 exact checks`.

## Passed scope

For `H=y^2(x^2 y-1)`, `P=H^r+lambda*x`, the raw `T_j` construction gives
the claimed `Q_N`. Direct bivariate differentiation agrees with

`J(P,Q_N) = F'(z) * sum_{j=0}^N c_j F(z)^j`,

where `F(z)=z^2(z-1)`. The binomial sum collapses because

`sum_ell (-1)^ell binom(M_j,ell) P^(M_j-ell) H^(r ell)
 = (P-H^r)^(M_j) = (lambda*x)^(M_j)`.

The inverse-series coefficient `c_(N+1)` is nonzero, giving exact order
`N+1` at `z=1`. The literal rectangle bounds, nonzero northeast corner,
`s_N=(4r+1)N+2r+1`, and
`gcd(r,s_N)=gcd(r,N+1)` agree with the note. On the curve
`y=2/(3X^2)`, symbolic substitution gives `P_y=0` identically and
`P_x=lambda-4r*(-4/27)^r/X^(4r+1)`, so a nonzero complex root supplies the
stated affine critical point. The loci `y=0` and `H=0` are not omitted:
there `P_x=lambda`.

## First unsupported bridge and non-claims

The control is fixed-family and non-Keller. It proves neither a critical-free
q=3 source nor a mate-degree-dependent last-row theorem. The first open
implication is extending the obstruction to every `q=3`, `ell` in `{0,1}`
RNS source, or finding a genuinely uniform degree-dependent endgame. No
polynomial Keller counterexample, q=3 closure, or unrestricted JC2 conclusion
follows.
