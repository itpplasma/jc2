# Independent audit: constant-rho line-jet control

**Verdict: PASS WITH SCOPE.** I found no defective bridge in the stated
conditional argument. The result establishes a membership-compatible line-jet
control with any nonzero prescribed line Jacobian. It does not solve the
positive-X Jacobian rows or prove actual chart admission.

## Frozen inputs

The result SHA-256 is
`b63ced2042b7c3ff5525a700201df33f89c14049a53c3aac8e6aac2076ed725d`, matching
the freeze. All four frozen input hashes match; the named base commit resolves
to `f6d2a1a5e06aa30465aa9f8e92e60f89f881f294`. See `provenance.json`.

## Reconstruction

1. **Constant-rho source degree.** The terminal adapter defines
   `G=gcd(d,R)`, explicitly with `gcd(d,0)=d`. Thus `R=0` gives `G=d`.
   Its literal source argument excludes `d=1,2`: precompose the source only
   for the Moskowicz Theorem 1.1 invocation by `(x,y)->(x,y+x^L)`, where prime
   `L` exceeds every x-degree of every y-coefficient. Since the leading
   y-coefficients are nonzero constants, the resulting total degrees are
   `Lp,Ls`; lower y-terms have strictly smaller total degree. Their gcd is
   `Ld`, a prime for `d=1` and twice a prime for `d=2`, within the reviewed
   theorem's hypotheses. This would force automorphy, which an admitted chart
   excludes. Hence `d>=3`, and `G=d>=3`. The source precomposition is not
   represented as chart-preserving.

2. **All-row membership on the line.** In the q=2 weight criterion, terms
   `X^0Y^j` have weight `-j<=0`, so `F(0,Y)` is unrestricted. For the first
   normal coefficient, only `XY^0` and `XY^1` have positive weights, 2 and 1.
   Add respectively `-cX^2Y^2` and `-cX^2Y^3`. The resulting weight
   polynomials are `c(1-z^2)` and `c(z-z^3)`; each is divisible by the
   required `(z+1)^ceil(nu/2)`. Other `XY^j` terms have nonpositive weights,
   and no other positive-weight blocks are introduced. The completions leave
   `F(0,Y)` and `F_X(0,Y)` unchanged and fit the y-degree cap when `D>=3`.

3. **Coprime derivatives and Bézout bounds.** For
   `P0=Y^p+Y`, `Q0=Y^s`, the derivatives are `pY^(p-1)+1` and `sY^(s-1)`;
   they are coprime since the second vanishes only at zero and the first is
   nonzero there. Bézout gives `A Q0' + B P0'=kappa`, with
   `deg A < p-1` and `deg B < s-1`. Taking `P1=A`, `Q1=-B` gives
   `P1Q0'-P0'Q1=kappa`. These degrees and the membership completions fit the
   output caps because `p,s>=2d>=6`. The leading y-coefficients remain the
   required nonzero constants in the `R=0` case.

4. **Scope.** The construction satisfies the weight membership predicates
   and the restricted Jacobian equation on `X=0`. It does not assert the
   higher-X Jacobian coefficients or produce a full Keller pair. It also
   does not establish an actual admitted chart. No q=1 membership consumer
   or source/cover field identification is used.

First defect: none within these claims. The next unresolved condition is the
same-array system coupling positive-X Jacobian coefficients to all q=2
membership rows, conditional on chart admission.
