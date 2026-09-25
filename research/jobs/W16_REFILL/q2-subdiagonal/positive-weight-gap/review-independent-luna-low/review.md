# Independent Luna Low audit: q=2 positive-weight gap

Audit date: 2026-09-26. Frozen base: `5bdfe9ac7c8e3f99640d00bf01c27d1aab1b2e58`.

## Verdict

**PASS WITH SCOPE.** The claimed positive-weight factorization, coefficient freedom count, bound `N>=1` on `d/2<R<d`, and the lowest-Jacobian-row repair are correct under the stated q=2 chart membership criterion and terminal profile. This establishes neither higher Jacobian rows nor a full Keller pair, chart admission, or a W16/JC2 conclusion.

## Independent algebra check

For weight `nu>0`, write `C_nu(z)=sum_j c_(a,j) z^j`, where `2a-j=nu`. The q=2 row criterion gives `(z+1)^M | C_nu(z)`, `M=ceil(nu/2)`. All exponents `j` have parity `nu`, hence `C_nu(-z)=(-1)^nu C_nu(z)`. Consequently `z=+1` is also a root of multiplicity at least `M`. The factorization is therefore

`C_nu(z) = z^epsilon (z^2-1)^M H_nu(z^2)`,

where `epsilon=nu mod 2`; parity gives the displayed form and degree gives `deg H_nu <= N`, with `N=(D-epsilon)/2-M`.

The top coefficient is the coefficient of `z^D`, equal to the leading coefficient of `H_nu`. After fixing it, exactly `N` coefficients of `H_nu` remain free. In descending parity-compatible rows `D,D-2,...,D-2N`, the coefficient map is triangular with diagonal 1 when the columns are ordered by `H` degree `N,N-1,...,0`. Thus the top coefficient is fixed, the next `N` rows can be assigned in sequence, and lower rows follow from the same block; row deficits must not be summed independently.

For `D=dh`, `a=hR`, `nu=h(2R-d)`. Since `nu mod 2=D mod 2`, direct substitution yields `N=h(d-R)` for even `D` and `N=h(d-R)-1` for odd `D`. In the strict range, `d-R>=1`; in the odd case `h(d-R)-1>=1` because odd `dh` forces `h` odd and hence `h>=3`. Thus `N>=1`. The least exponent in the canonical choice `H=z^N` is `D-2M`, equal to `2h(d-R)` (even case) or `2h(d-R)-1` (odd case); it is at least 2 in both cases, so the canonical bottom rows `Y^0,Y^1` vanish.

The constant coefficient of `H` independently controls the lowest available row `Y^epsilon` while preserving the top coefficient. In particular there is no membership-only forced vanishing of the low-row freedom.

## Repair check

For `B=X^2Y^2-X`, both monomials have weight 2 and its block polynomial is `z^2-1`, divisible by `(z+1)^1`; hence it is a q=2 member. `Y` has weight -1 and is an allowed nonpositive-weight monomial. Since `D=dh, s=dk >=6`, neither perturbation changes either prescribed top Y-row/profile. Starting from `P0,Q0` with zero rows 0 and 1, the new low rows are `p0=kappa X`, `p1=0`, `q0=0`, `q1=1`. Therefore the coefficient of `Y^0` in `P_XQ_Y-P_YQ_X` is `p0' q1-p1 q0'=kappa`. The verifier also confirms Laurent-chart membership in its stated sample. No assertion follows for positive powers of `Y` in the bracket.

## Reproducibility and hashes

At audit time `HEAD` matched the frozen base. All SHA-256 values in `freeze.json` matched: candidate patch, result, verifier, and all four referenced input files. Command

`python3 research/jobs/W16_REFILL/q2-subdiagonal/positive-weight-gap/verify_positive_gap.py`

returned `PASS (18, 27)`, consistent with its declared single-sample scope. Independent symbolic row check confirmed triangular diagonal 1 after reversing H-coefficient order. No packet files were edited.
