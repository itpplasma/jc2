# SC-3 omitted second-chart adapter

The SC-3 field-trace replay uses \(a=x-1\ne0\) and
\(t=(y-1)/a\).  Its leading coefficient is
\(L=4U+2V-1\), so the omitted chart is the projective slope point
\(t=\infty\) over \(L=0\).

Write \(z=1/t\).  The exact homogenized slope equation is

\[
\widehat C(z)= -Uz^3+3Uz^2-3Uz+4U-5Vz^3+6Vz^2-6Vz+2V+z^3-3z^2+3z-1.
\]

It satisfies \(\widehat C(0)=L\).  Restricting to the boundary line gives

\[
\widehat C(z)=\frac32z\bigl((6U-1)z^2-6Uz+6U\bigr),
\qquad V=\frac{1-4U}{2}.
\]

Thus \(z=0\) is exactly the omitted projective root, and the remaining
quadratic is the finite-slope residual fiber equation.

On the source chart \(a=0\), set \(B=y-1\ne0\).  Direct substitution in the
packet-07 forms gives

\[
U=-\frac1{3B},\qquad
V=\frac{3B+4}{6B}=\frac12-2U.
\]

The three regular sections have limits

\[
b_1\to0,\qquad b_2\to0,\qquad b_3\to9B^2=U^{-2}.
\]

The checker derives the homogenized equation, the factorization, the target
parametrization, and all three limits from exact polynomial expressions.  It
also rejects mutations of the boundary line and section limits.

## Scope

This closes the omitted chart for the displayed quadratic-net/Kulikov
instance only.  It does not prove that the source is \(\mathbb A^2\), does
not provide a source-uniform trace/residue transfer theorem, and does not
remove the source-labelled transfer gap in the common SC-3 record.

Run:

```text
python3 research/r30-general-polar-rules/frontier-survivor-gluing-20260919/174-sc3-second-chart-adapter/check_sc3_second_chart.py
```
