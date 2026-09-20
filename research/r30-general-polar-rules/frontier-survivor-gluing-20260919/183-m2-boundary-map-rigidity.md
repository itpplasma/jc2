# M2 boundary-map rigidity: smooth missing lines have degree-one target normalization map

20 September 2026. **AUTHOR-PROOF; fresh independent review required.**
This note consumes the reviewed root-normalizer conclusions at their recorded
scope:

- each actual missing component \(E\) is a smooth affine line;
- distinct missing components are disjoint;
- the ambient finite normalizer \(Y\) is smooth along \(E\) except possibly
  at the single cyclic quotient point \(\eta=0\);
- \(E\to D^\nu\simeq\mathbf A^1\) is a polynomial map.

No new claim about the existence of an arbitrary root chart is made here.

## 1. Smooth ambient points cannot ramify along the boundary curve

Let
\[
\pi:Y\to T=\mathbf A^2
\]
be the finite normalizer map, and let \(E\subset Y\) be one missing component
mapping dominantly to an irreducible target curve \(D\).

Let \(q\in E\) be a point where \(Y\) is smooth. Because missing components
are disjoint, \(E\) is the only missing prime through \(q\). Since
\(\pi|_X\) is étale, the ramification divisor near \(q\) is supported only on
\(E\). Write its generic coefficient as \(e-1\).

**Lemma.** The induced map of smooth curve normalizations
\[
\psi:E\longrightarrow D^\nu
\]
is unramified at \(q\).

### Proof

At a smooth point of the normalization branch of \(D\), choose a local
parameter \(v\) on \(D^\nu\). After pulling \(v\) back to the target surface
along a local branch parametrization, choose a transverse target function
\(u\) vanishing on that branch. At \(q\), choose a regular parameter
\(s=0\) for \(E\) and a second local parameter \(t\).

The transverse pullback has the form
\[
u\circ\pi=s^e A(s,t),
\]
with \(A\) a unit at the generic point of \(E\). The Jacobian determinant
of the finite surface map has the form
\[
J_\pi=s^{e-1}R(s,t),                                     \tag{1.1}
\]
where \(R\) is a unit in the regular local ring
\(\mathcal O_{Y,q}\): if \(R(q)=0\), its zero locus would contain a
codimension-one germ through \(q\) different from \(E\), hence an additional
ramification divisor. Such a divisor cannot meet \(X\), and disjointness says
there is no second missing divisor through \(q\).

After absorbing the unit in the transverse coordinate, the restriction of
(1.1) to \(E\) says that the derivative of the tangential parameter
\[
v\circ\pi|_E
\]
is a unit. Thus the normalization map \(\psi\) has local degree one at \(q\).
QED.

The same argument shows that a singular target branch whose normalization
map has zero tangent at the corresponding point cannot be the image branch
of a smooth point \(q\): that zero would again force \(R(q)=0\). Thus all
nonimmersed target-branch behaviour must lie under a singular ambient
normalizer point.

## 2. All finite ramification is concentrated at the cyclic quotient

The root-normalizer theorem says every point of \(E\) except possibly
\(\eta=0\) is smooth in \(Y\). Therefore every finite ramification point of
\[
\psi:\mathbf A^1_\eta\to\mathbf A^1
\]
must be \(\eta=0\).

Write \(f=\deg\psi\).

If \(f=1\), \(\psi\) is affine linear.

If \(f>1\), a polynomial of degree \(f\) has total finite ramification
\(f-1\). Since the only critical point is \(0\),
\[
\psi'(\eta)=c\,\eta^{f-1}
\]
for some \(c\ne0\), hence
\[
\boxed{
\psi(\eta)=A\eta^f+B,\qquad A\ne0.
}                                                            \tag{2.1}
\]

Thus the target-normalization map of every missing component is a
one-critical-point polynomial at this scope.

## 3. Main g=1 consequence

When \(g=1\), the root-normalizer theorem says the ambient surface is smooth
at \(\eta=0\) as well. Section 1 then excludes ramification there too.
Consequently
\[
\boxed{
g=1\quad\Longrightarrow\quad f=1.
}                                                            \tag{3.1}
\]

Therefore in the principal smooth positive survivor the missing affine line
is not merely finite over the normalization of its target component:
\[
E\xrightarrow{\sim}D^\nu
\]
is an isomorphism after affine reparametrization.

For the fixed \(m=2,e=4,\phi=z^{-3}+z\) survivor, \(g=1\), so every actual
Keller realization at the reviewed root-normalizer scope must have
\[
f=1.                                                        \tag{3.2}
\]

This removes a previously free residue-degree parameter.

## 4. Consequences for endpoint and sheet budgets

For a smooth ordinary self-node of an irreducible \(D\), note 181 gave
\[
N\ge e(f+1).
\]
In the \(g=1\) sector, (3.1) sharpens this to
\[
\boxed{N\ge2e.}                                            \tag{4.1}
\]
For the fixed \(e=4\) survivor,
\[
N\ge8
\]
whenever its finite identification cycle contains such a self-node.

More importantly, every finite normalization point of \(D\) has exactly one
point on \(E\) above it. At a multibranch target value the retained-sheet
endpoint is therefore attached to a canonically labelled point of the
missing normalization, rather than to an unknown \(f\)-sheet packet.

This is useful for the source-labelled monodromy/filling lanes as well as M2.

## 5. g>1 consequence and quotient-point concentration

If \(g>1\), the only possible finite ramification point of \(\psi\) is the
cyclic quotient point \(\eta=0\). Equation (2.1) therefore gives an exact
power map after affine target normalization.

The quotient singularity has type
\[
{1\over g}(1,-e)
\]
at the recorded root-chart scope. Any proposed \(g>1\) source record must
therefore combine this single quotient point with the entire curve-map
ramification \(f-1\). There is no independent collection of smooth
ramification points along \(E\).

This gives a finite arithmetic adapter for future Euler/quotient calculations;
it does not by itself exclude \(g>1\).

## 6. Compatibility control

The full finite non-Keller family on current main has
\[
E=\mathbf A^1_t,\qquad
(p,q)=(t^2,t^3-t).
\]
This is the normalization map of its nodal cubic, so \(f=1\), exactly as
(3.1) predicts for its smooth \(g=1\) normalizer.

Its failure of the Keller hypothesis occurs elsewhere: its source Jacobian
has retained critical divisors. Thus the theorem does not reject the control;
it removes a degree of freedom shared by both the control and a hypothetical
Keller realization.

## 7. Scope and review

The proof relies on purity at a smooth source point in its elementary local
form: a nonunit residual Jacobian factor cuts a codimension-one ramification
germ. It does not apply directly at the cyclic quotient point.

Fresh review should check:

1. the passage from absence of a second ramification divisor to tangential
   unramifiedness;
2. singular target-branch normalization at a smooth source point;
3. concentration of polynomial ramification at \(\eta=0\);
4. the use of the reviewed root-normalizer smoothness/disjointness statement.

**Status: NEW AUTHOR THEOREM; REVIEW REQUIRED.**
