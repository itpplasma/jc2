# SC-3 target-complement tube periods

19 September 2026. This note applies the standard local tube-residue identity
to the exact normalized residues from note 145. It upgrades the
normalization-level non-exactness to nonzero periods for the three displayed
trace two-forms on the affine target complement, still only for the supplied
quadratic-net/Kulikov instance.

## Input and local ends

Use packet 07 and the independently reviewed residue audit 145. Its
normalization is

\[
U(t)=\frac{(t-1)^2}{E(t)},\qquad
V(t)=\frac{t^2(t-1)^2}{E(t)},qquad
E(t)=2t^4-4t^3+6t^2-2t+1.
\]

The audit proves that \(E\) is squarefree, that no root of \(E\) is \(0\) or
\(1\), and that the only affine singular parameters are \(0,1,\infty\).
Consequently, for every root \(\alpha\) of \(E\), a sufficiently small loop

\[
\gamma_{\alpha,\varepsilon}:quad t=\alpha+\varepsilon e^{i\theta}
\]

maps into the smooth affine part of \(\Delta=0\). Although the image is an
end of the affine discriminant, it lies at finite target coordinates for every
nonzero \(\varepsilon\). The function-field inverse from note 145 prevents a
generic local self-identification, so the loop can be chosen embedded.

## Tube period

Let

\[
\omega_i=\frac{N_i(U,V)}{\Delta(U,V)}\,dU\wedge dV,
\qquad i=1,2,3,
\]

be the three traced two-forms from note 143. On a smooth branch of the pole
divisor, the local Poincare-residue identity gives

\[
\int_{T_{\alpha,\varepsilon}}\omega_i
=2\pi i\int_{\gamma_{\alpha,\varepsilon}}\rho_i,
\]

where \(T_{\alpha,\varepsilon}\) is the small normal-circle tube around
\(\gamma_{\alpha,\varepsilon}\) in
\(\mathbb A^2_{U,V}\setminus\{\Delta=0\}\), and \(\rho_i\) is the residue
one-form on the normalization. Note 145 gives

\[
\rho_i=-\frac{9t^{i-1}\,dt}{E(t)}.
\]

Therefore

\[
\int_{T_{\alpha,\varepsilon}}\omega_i
=(2\pi i)^2\left(-\frac{9\alpha^{i-1}}{E'(\alpha)}\right).
\]

The checker verifies \(E'(\alpha)\ne0\) and \(\alpha^{i-1}\ne0\) for every
root \(\alpha\) and \(i=1,2,3\). Each displayed tube period is consequently
nonzero. By analytic de Rham comparison, each \([\omega_i]\) is nonzero in
\(H^2_{\mathrm{dR}}(\mathbb A^2\setminus\{\Delta=0\})\) at this instance
scope.

This argument uses only a tube around the smooth affine part of the divisor;
the three finite singular points do not lie on the chosen loop. It therefore
does not require a global residue-map theorem for an arbitrary singular
divisor.

## Boundary

The result is a genuine target-complement nonvanishing statement for the
displayed quadratic-net/Kulikov control. It does **not** prove that these
classes arise from an actual \(\mathbb A^2\) Keller source, that trace survives
for every source, or that a source-labelled cycle transfers through a general
Keller normalization. The omitted source slope chart over
\(4U+2V-1=0\) still needs its own fiberwise adapter. No polynomial Keller
counterexample and no unrestricted JC2 conclusion follows.

Run:

```text
python3 research/r30-general-polar-rules/frontier-survivor-gluing-20260919/10-sc3-target-tube-period/check_sc3_target_tube_period.py
```

The JSON receipt records the frozen inputs and the exact period coefficients.
