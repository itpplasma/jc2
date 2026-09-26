# Combined second-chart rows on the return band

**Disposition: precise block.** I derived the complete coefficient operator for the second-chart membership test of the single combined member `W=V+bU`. It retains all cancellations exactly. Together with the Laurent-tail identity, it reduces the requested test to a finite triangular system for each fixed `d`, but I found no uniform incompatibility on the entire band `ceil(d/2)<=r<=d-1`.

## Exact membership equations

Write the actual polynomial `W(s,t)=sum_{j=0}^{3d} w_j(s)t^j`, with `w_j` the coefficients of `V+bU` after the same-pair truncations. Under `u=1/s`, `t=u^3c-u^2`, its coefficient of `c^n` is exactly

\[
M_n(u)=u^{3n}\sum_{j=n}^{3d}{j\choose n}(-1)^{j-n}u^{2(j-n)}w_j(1/u),\qquad 0\le n\le3d.
\]

Thus `W` belongs to `C[u,c]` if and only if, for every `n`, every negative Laurent coefficient of `M_n(u)` vanishes. This is the full second-chart test on the combined polynomial: in particular, the binomial sum is formed before testing poles, so equal-valuation cancellations between `V` and `bU` and between different powers of `t` remain allowed. The first chart is already polynomial by construction. No individual column is required to belong to either chart.

The equation is finite once the actual `w_j` are known. The unknown arrays are still coupled nonlinearly to `P` by `U=[sqrt(P)]_+`, `V=[P^{3/2}]_+`, while `P` itself must pass the analogous full membership equations. Consequently this operator does not license a coefficientwise semigroup argument on leading valuations.

## Jacobian rows that remain

For `S=sqrt(P)` in `C(s)((t^{-1}))`, write `S=U+E` and `S^3=V+F`, where `E,F` have strictly negative `t`-degree. The same fixed pair gives

\[
J(P,V+bU)=-J(P,F+bE).
\]

The left side is a polynomial. Since `deg_t P=2d`, `deg_t E,F<=-1`, their derivatives give `deg_t J(P,F+bE)<=2d-2`; hence every polynomial Jacobian coefficient of degree `2d-1` and above vanishes identically. The surviving equations are the coefficients of degrees `0` through `2d-2`, with the degree-zero coefficient equal to `kappa` and all positive-degree coefficients zero. This is a real reduction in the row count, but it does not force `kappa=0`.

The same cancellation appears in the approximate-square representation `H=P-U^2`, `C=[H^2/U]_+`:

\[
V=U^3+\tfrac32 UH+\tfrac38 C,
\quad
J(P,V+bU)= (\tfrac32H+b)J(H,U)+\tfrac38J(P,C).
\]

In particular, the terms in degree `d+2r-1` cancel exactly, also at `2r=d`. The exact chart equations above add no argument that prevents the lower rows from cancelling.

## Scope and stopping point

This continuation keeps the unchanged pair `P,Q`, the full-Kummer spectrum, `kappa!=0`, all polynomial-part endpoints, and both actual chart rings. It derives no candidate arrays, so there are no missing primes to report. It makes no q=1-to-q>1 or source-to-cover transfer. It does not infer membership of `U`, `H`, or `C` from integrality: the monic-cubic argument available when `r<d/2` has an extra return term here and cannot be reused.

The next useful discriminator would have to combine the exact `M_n` equations with the full `0..2d-2` Jacobian rows for unbounded `d` and arbitrary coefficient arrays of `P` in the band. Repeating the top-row valuation calculation or applying the operator separately to `V` and `bU` would discard precisely the cancellations the capsule requires retaining. This is an author-level narrowing, not fresh independent Luna certification.
