# Independent Luna Low review: all-layer Laurent lift test

25 September 2026. **PASS at the stated scoped no-go level; no decisive unsupported bridge found.** I independently checked the frozen algebra, chart coefficient formulas, and the scope of the N-dependent construction. The exact convolution is valid for one fixed finite source-polynomial pair. The finite-order construction gives different source-polynomial pairs as the requested order varies, and does not imply an exact pair or a common support bound.

## Freeze and provenance

The recorded base commit is `6f8ca69e26999ebcb016c442c5de96afbaf3fb96`, matching `HEAD` at review. SHA-256 checks passed for `result.md` (`bf2755…71417e`), `candidate.patch` (`17d247…acf4e`), the independent coefficient note (`692c54…72d5`), and all eight listed frozen inputs. `candidate.patch` adds only the result and coefficient note. The repository has unrelated dirty/untracked state; this review did not alter it. I made no graph, queue, plan, or status changes.

## Algebra reconstruction

From `t=xy`, `D=x^3y^2`, one obtains `x=D/t^2`, `y=t^3/D`. Thus

`x^i y^j = t^(3j-2i) D^(i-j)`.

Writing `m=3j-2i`, `a=i-j`, the inverse is `i=m+3a`, `j=m+2a`; the exponent matrix has determinant `-1`. Consequently a finite Laurent sum in `t,D` represents a source polynomial exactly when every supported `(m,a)` satisfies `m+3a >= 0` and `m+2a >= 0`. This is a termwise criterion because the exponent map is a lattice bijection, not a many-to-one expansion.

The coordinate Jacobian is `det(d(t,D)/d(x,y))=-D`, so `dx∧dy=-D^-1 dt∧dD`. Hence the Keller identity is `P_t Q_D-P_D Q_t=-D^-1`. For coefficients `p_(m,a),q_(n,b)`, differentiating monomials yields multiplier `mb-na` and exponents `(m+n-1,a+b-1)`. Equating the coefficient at `(ell,r)` gives exactly the displayed equations (3), including the `m+n=ell+1`, `a+b=r+1` shifts and the negative unit coefficient at `(ell,r)=(0,-1)`. Finite support makes every coefficient convolution finite; Laurent monomials are independent. This proves necessity and sufficiency for that specified pair.

## Chart congruences

For `D_0=1+t^2w_0`, a residual monomial `e_(ell,r)t^ell D^r` contributes `e_(ell,r) binom(r,j)t^(ell+2j)w_0^j`. Its `t^k w_0^j` coefficient is therefore `sum_r binom(r,j)e_(k-2j,r)`, as in (8).

For `D_1=1+t+t^2w_1`, factor

`D_1^r=(1+t)^r(1+t^2w_1/(1+t))^r`.

The coefficient of `w_1^j` is `binom(r,j)t^(2j)(1+t)^(r-j)`. Expanding the last factor, the `t^k w_1^j` coefficient is `sum_(ell,r) e_(ell,r) binom(r,j) binom(r-j,k-ell-2j)`, exactly (9). Generalized binomial coefficients apply also to negative integer exponents. At fixed `k,j` these are finite sums because the residual has finite support. Since `dt∧dD=t^2dt∧dw_i`, a two-form error in `t^N A_i dt∧dw_i` implies that the substituted residual belongs to `t^(N-2)A_i`; the index range `k<N-2` is correct.

## Finite family and scope

The cited corrected construction states arbitrary finite jet surjectivity in the embedded ring `B=(A_0∩A_1)∩C[x,y]`, followed by a recursive cancellation of the Jacobian error. Its corrections are lifted separately at each finite stage, and the degree recurrence depends on the order. This supports one source-polynomial pair per finite `N`, preserving the specified m=9 boundary maps and adapters. It supplies no fixed pair for all `N`, no convergence in `C[x,y]`, and no common source-support ceiling. Thus the implication from these truncations to vanishing of every coefficient of one residual would be invalid; the candidate explicitly declines that implication.

The result uses only `t=xy`, `D=x^3y^2` and the reviewed `D_0,D_1` charts and their seven m=9 adapters. It expressly makes no m=7 transfer, no complete normalizer claim, no actual global source realization, and no JC2 closure. These qualifications are mathematically necessary and are preserved.

## Finding

No unsupported bridge was found in the claimed scoped result. The finite chart equations constrain the residual of each N-dependent pair only to the indicated finite chart order; they do not turn the exact all-layer convolution into a contradiction or an exact solution. The conclusion is appropriately a scoped no-go for the proposed finite-jet obstruction on this actual m=9 carrier.
