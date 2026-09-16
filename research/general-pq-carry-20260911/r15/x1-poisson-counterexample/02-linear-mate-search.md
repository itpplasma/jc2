# Fixed-F linear mate search

The fixed-F equation `{F,G}=1` is linear in the normal-form coefficients of G.
The checker uses exact rational sparse row reduction and returns a left-kernel
identity when inconsistent. It retains both normal-form components after
reducing `w^2` to `w+q^n r`; no q, r or leading coefficient is divided out.

The named F families include q-positive and r-positive terms, mixed w terms,
products and nonhomogeneous supports. The first local cap-4 replay for
`n=2,4,6` has 50 G variables and returns exact nonmembership for every named
F. The cap-8 rehearsal has 162 G variables and again returns exact
nonmembership for all 15 `(n,F)` cases. The cap-8 output is a bounded
diagnostic, not an unbounded theorem.

The machine-readable left-kernel certificate has the form

    sum_row l_row * (coefficient row of {F,G}) = 0,
    sum_row l_row * (target row) = nonzero rational.

This certifies that the target constant is not in the image of the fixed-F
linear map for the named finite G support. It does not exclude a different F
or a larger mate support. The exact input generator and cluster job are
`scripts/fixed_f_linear.py` and `scripts/run_linear.sbatch`.

## Predictions before cluster submission

- cap 8 returns `EXACT_NO_MATE` for every named family and every n in
  `{2,4,6}`;
- every certificate has a nonzero rational right side;
- no candidate F,G is reconstructed, so no native terminal validation is
  triggered by this search;
- higher-cap failure remains only evidence unless the left-kernel family is
  symbolically generalized.
