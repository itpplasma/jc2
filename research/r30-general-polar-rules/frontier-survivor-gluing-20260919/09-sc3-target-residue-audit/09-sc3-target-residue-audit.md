# SC-3 target-discriminant residue audit

19 September 2026. This note audits the first implication left open by the
independently reviewed SC-3 field-trace replay. It normalizes the displayed
target pole divisor, pulls back the three trace residues, and records exact
non-exactness on the normalized affine discriminant. It does **not** identify
the target-complement de Rham class and does not make a source-uniform JC2
claim.

## Frozen inputs and scope

The source control is packet 07,
`07-strong-global-control-and-second-cohomology.md`, frozen at SHA-256
`7ac16acacb2a98831010cf538235114917b8ce691ceb99368d1e7ce7d8946415`.
The three trace numerators are taken from the independently reviewed field
trace note 143, frozen at SHA-256
`2215fba8c80818abe7554794ba55e066731781567dded7cedccd199def21343a`.
The checker reconstructs the divisor and does not treat the earlier numerical
receipt as a proof input.

Write

\[
\Delta(U,V)=U^4+8U^3V-2U^3+24U^2V^2-6U^2V+U^2
 +8UV^3-2UV+4V^4-4V^3+V^2.
\]

The three field-trace two-forms have the shape

\[
\omega_i=\frac{N_i(U,V)}{\Delta(U,V)}\,dU\wedge dV,
\qquad i=1,2,3,
\]

with

\[
\begin{aligned}
N_1&=18U(U+2V-1),\\
N_2&=9(U^2+6UV-U+2V^2-V),\\
N_3&=18V(U+2V-1).
\end{aligned}
\]

## Normalization of the pole divisor

The double-root equations give the rational parameter

\[
E(t)=2t^4-4t^3+6t^2-2t+1,
\qquad
U(t)=\frac{(t-1)^2}{E(t)},
\qquad
V(t)=\frac{t^2(t-1)^2}{E(t)}.
\]

The exact checker verifies \(\Delta(U(t),V(t))=0\), \(\gcd(E,E')=1\), and
\(\gcd(E,t(t-1))=1\). It also verifies the function-field inverse

\[
t=\frac{3U^2-L(U+V)}{2U(3U-L)},
\qquad L=4U+2V-1,
\]

after substitution. Thus this parameter is a normalization coordinate on the
displayed irreducible target divisor away from the explicitly displayed
denominator loci.

The finite singular parameter values are exactly the three expected points:

\[
t=0\longmapsto(1,0),
\qquad
t=1\longmapsto(0,0),
\qquad
t=\infty\longmapsto(0,\tfrac12).
\]

Indeed, pulling back \(\Delta_U\) and \(\Delta_V\) gives

\[
\Delta_U(U(t),V(t))
=-\frac{12t^3(t-1)^3(4t^3-3t^2+3t-1)}{E(t)^3},
\]

\[
\Delta_V(U(t),V(t))
=-\frac{12t^3(t-1)^3(2t^3-6t^2+6t-5)}{E(t)^3},
\]

and the two residual cubics are coprime. The four simple roots of \(E\) have
both \(U\) and \(V\) poles, so they are the four points at infinity of the
affine discriminant normalization. The parameter value \(t=\infty\) is the
normalization point lying over the omitted source slope chart; this audit does
not substitute for a source-fiber calculation on that second chart.

## Exact normalized residues

On the smooth part of \(\Delta=0\), the residue of \(\omega_i\) is

\[
\operatorname{Res}_{\Delta}(\omega_i)
=\frac{N_i}{\Delta_V}\,dU.
\]

Pulling this one-form to the normalization gives the exact identities

\[
\boxed{\rho_1=-\frac{9\,dt}{E(t)},\qquad
\rho_2=-\frac{9t\,dt}{E(t)},\qquad
\rho_3=-\frac{9t^2\,dt}{E(t)}.}
\]

The checker verifies \(\gcd(E,t^j)=1\) for \(j=0,1,2\). Since \(E\) is
squarefree, each \(\rho_{j+1}\) has a nonzero simple residue

\[
-\frac{9\alpha^j}{E'(\alpha)}
\]

at every root \(\alpha\) of \(E\). In the coordinate \(z=1/t\),

\[
-\frac{9t^j}{E(t)}\,dt
=\frac{9z^{2-j}\,dz}{2-4z+6z^2-2z^3+z^4},
\qquad j=0,1,2,
\]

so the forms are regular at the normalization point \(t=\infty\). Therefore
they are regular on the normalized affine discriminant
\(\mathbb P^1\setminus\{E=0\}\), but are not exact there: the derivative of
a rational function has zero residue at every pole, whereas each displayed
form has nonzero residues at the deleted \(E\)-points.

## Boundary of the result

This closes the residue calculation at the supplied SC-3 instance. It proves
non-exactness of the pulled-back residue one-forms on the normalized affine
discriminant. It does **not** prove that the original singular target
two-forms define nonzero classes in target-complement algebraic de Rham
\(H^2\): that requires a residue/normalization map through the singular points
and a comparison with the full target complement. It also does not prove that
the corresponding source classes survive trace for an actual \(\mathbb A^2\)
source, nor any source-uniform statement. No polynomial Keller counterexample
and no unrestricted JC2 conclusion follows.

Run:

```text
python3 research/r30-general-polar-rules/frontier-survivor-gluing-20260919/09-sc3-target-residue-audit/check_sc3_target_residue.py
```

The JSON receipt in this directory records the exact formulas, frozen input
hashes, and the checker hash.
