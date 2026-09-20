# Luna review: integral plane-boundary homology theorem

Status: `INDEPENDENT-PASS-WITH-SCOPE`.

## Reviewed result

Let \(\Sigma\subset\mathbf C^2\) be a reduced pure one-dimensional affine
curve with \(c\) irreducible components, \(U=\mathbf C^2\setminus\Sigma\), and
\(N\subset U\) an actual compact regular-neighborhood exterior homotopy
equivalent to \(U\). Alexander duality for the connected one-point
compactification of \(\Sigma\), together with integral Poincare--Lefschetz
duality, gives

\[
H_1(N;\mathbf Z)\cong\mathbf Z^c,\qquad
H_2(N;\mathbf Z)\cong\mathbf Z^{c-\chi_c(\Sigma)},\qquad H_{\ge3}(N)=0.
\]

The intersection map \(I_N:H_2(N)\to H^2(N)\) is zero because the absolute
2-cycles embed in \(\mathbf C^2\), whose \(H_2\) vanishes. Consequently

\[
H_1(\partial N;\mathbf Z)
\cong \mathbf Z^c\oplus\operatorname{coker}(I_N)
\cong \mathbf Z^{2c-\chi_c(\Sigma)}.
\]

The statement remains valid for singular and reducible \(\Sigma\), provided
the compact core is the genuine regular-neighborhood exterior, not an abstract
4-manifold with matching Betti numbers. Smooth-line, reducible and trefoil
controls agree with the formula.

## Keller-cover application and boundary

For a polynomial Keller map, take a compact exterior \(W\) of the complete
nonproper set and \(N=F^{-1}(W)\). Properness over \(W\) and etaleness make
\(N\) an actual compact source core in \(\mathbf C^2\), and the covering lift
identifies it up to homotopy with \(\mathbf C^2\setminus\Sigma\). Thus PB
supplies a source-side boundary rank/torsion constraint.

It does **not** compute the left side from target plumbing/passport data: the
peripheral representation and gluing remain necessary. If an independent C3
argument already forces maximal boundary rank, torsion-freeness is redundant:
the rank equality forces \(I_N=0\) over \(\mathbf Q\), hence integrally, and
the boundary homology is free.

## First unsupported downstream implication

The first open bridge is:

> every admissible nontrivial peripheral cover satisfying C1--C5 is impossible,
> or incomplete target plumbing determines the actual source boundary cover.

PB is source-side necessary homology only. It is not a universal nonabelian
complement contradiction and gives no JC2 conclusion by itself.

