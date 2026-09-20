# Kulikov exact control: base point, node, and plane-Euler guard

20 September 2026. Bounded mechanical control for the rank/Euler ledger.

## Frozen source and scope

The local repository was read at the requested source pin
`a0d1429d37be06d1a2841bc8a28efc0485c280ab` (an ancestor of the current
checkout at review time). The primary literature source is K. Adjamagbo,
[*The complete solution to Bass generalized Jacobian conjecture*],
arXiv:1210.5281v1 (18 October 2012), PDF pp. 3--4, “Kulikov surfaces and
morphisms” and Theorem 1:
<https://arxiv.org/pdf/1210.5281>.

The paper states that, for the construction below, Kulikov proved that the
surface is rational and simply connected and that the induced morphism has
geometric degree three and is unramified; Theorem 1 states that the surface is
affine and nonsingular as well. Those are imported source claims here. The
script checks only the displayed polynomial and divisor arithmetic. This is a
control against dropping plane-Euler and one-place-at-infinity hypotheses,
not a counterexample to the Chau/Euler-restricted C theorem.

## Exact polynomial checks

Set $P=(1:1:1)$ and

\[
 Q_i=3X_i^2-X_1X_2-X_1X_3-X_2X_3,
 \qquad
 R=\sum_{i\ne j}X_i^2X_j-6X_1X_2X_3.
\]

The independent replay in `check_kulikov_control.py` verifies:

* $Q_i-Q_j=3(X_i^2-X_j^2)$. Thus a common projective zero has equal
  coordinate squares. The zero-coordinate case is not projective; after
  normalizing $X_1=1$, the four sign cases leave only
  $(1:1:1)=P$. Hence the common base locus is exactly $P$.
* In the chart $X_3=1$, with $u=X_1-1$ and $v=X_2-1$, the linear parts
  of the $Q_i$ have rank two (the first two rows have determinant $12$).
  The base point is therefore simple.
* The $3\times3$ Jacobian determinant is exactly
  $$\det\left(\frac{\partial Q_i}{\partial X_j}\right)=-36R.$$
  At $P$, the Jacobian has rank two and $R(P)=\nabla R(P)=0$.
* The degree-two local tangent cone of $R$ at $P$ is
  $2(u^2-uv+v^2)$, whose discriminant is $-12v^2\ne0$. Thus $R$ has
  an ordinary node at $P$ (distinct complex tangent lines). An additional
  affine/infinity Gröbner check finds no other projective singular point.
* Lines $v=tu$ through the node give the residual point on $R$, and the
  induced target parametrization simplifies to
  $$[Y_1:Y_2:Y_3]=[(t-1)^2:t^2(t-1)^2:t^2].$$
  Its image satisfies the exact quartic equation
  $$(Y_1Y_3+Y_2Y_3-Y_1Y_2)^2-4Y_1Y_2Y_3^2=0.$$
  The parameter $t$ is recovered generically from the image, and a generic
  target line pulls back to a degree-four polynomial; the script includes a
  square-free line witness. Hence the generic infinity line has four branch
  points, rather than one.

## Blowup lattice and Euler arithmetic

On $X=\operatorname{Bl}_P\mathbf P^2$, use $H^2=1$, $H\cdot E=0$,
and $E^2=-1$. The strict transforms have classes

\[
 L=2H-E, \qquad R'=3H-2E, \qquad C=L.
\]

Exact arithmetic gives

\[
 L^2=3,\quad R'\!\cdot L=4,\quad R'^2=5,
\quad C^2=3,
\]

and

\[
 I_{(R',C)}=
 \begin{pmatrix}5&4\\4&3\end{pmatrix},
 \qquad \det I=-1.
\]

Relative to the basis $(H,E)$, the coefficient columns $(3,-2)$ and
$(2,-1)$ have determinant $1$. Therefore $R'$ and $C$ span
$H_2(X;\mathbf Z)$ integrally, not just over $\mathbf Q$. In the rank
ledger language, the corresponding quotient/rank contribution is zero. This
does **not** say that the displayed intersection matrix is zero: it is the
unimodular matrix above, and no complement intersection claim is inferred
without the relevant exact sequence.

The node has delta invariant one, so $R'\simeq\mathbf P^1$; a generic
smooth conic also has Euler characteristic two. Under the stated genericity
that the four $R'\cap C$ points are distinct and transverse,

\[
 \chi(X)=4,
 \qquad
 \chi(S)=\chi\bigl(X\setminus(R'\cup C)\bigr)
   =4-2-2+4=4.
\]

This is the required plane-Euler guard: the imported nontrivial degree-three
Kulikov morphism lives on a source with $\chi(S)=4$, not on a plane source
with $\chi(\mathbf A^2)=1$. The four-point count is exact once the generic
transversality assumption is made; smoothness of a chosen generic conic and
transversality are not proved by the lattice computation.

The explicit parametrization supplies the birationality and quartic
branch-at-infinity control in this model: a generic target line meets the
branch quartic in four points. Thus it fails a one-place-at-infinity
condition. The project-specific Chau hypotheses are still not asserted as
consequences of this script; they are the applicability conditions that keep
this example outside the plane theorem.

## Replay and limitations

From `/home/ert/proj/jc2`:

```text
python3 -m py_compile research/frontier-global-20260920/C/check_kulikov_control.py
python3 research/frontier-global-20260920/C/check_kulikov_control.py
PASS: projective base locus is only P; P is simple; det(J) = -36 R; R has an ordinary node at P.
Blowup classes: L^2=3, R'.L=4, R'^2=5.
Gram matrix [[5, 4], [4, 3]], determinant -1, classes span H2(X) integrally; chi(S)=4 under four-point transversality.
Branch control: the ramification parametrization has quartic image and a generic target line pulls back to degree four with a square-free witness.
Imported, not proved here: smooth affine simply-connected Kulikov surface and geometric-degree-three unramified/etale morphism; no Chau/Euler-restricted plane counterexample is claimed.
```

The code does not prove the imported affine/étale theorem, generic smoothness
or transversality of the chosen conic, the full Chau one-place hypothesis, or
any unrestricted JC2 statement. In particular, a zero rank in the
divisor-class quotient and a unimodular determinant are not by themselves a
plane-source or noninvertibility conclusion.

**CONTROL VERDICT:** PASS for the exact base-locus, Jacobian/node, blowup
classes, integral spanning, and conditional Euler arithmetic. Applicability
to the plane Chau/Euler theorem remains deliberately out of scope.
