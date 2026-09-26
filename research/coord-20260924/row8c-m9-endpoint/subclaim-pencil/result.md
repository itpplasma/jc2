# The m=9 cubic pencil: exact fiber classification and obstruction test

Disposition: **NO-GO for an m=9 exclusion from the currently available target,
full-complement, and full-Jacobian data.** The calculation gives a source-side
necessary condition, but no contradiction. It does not assert that a Keller
source realizing the data exists.

## Exact m=9 pencil

Use the frozen multichart packet's notation, with
\(d=\beta _1-\beta _0\ne0\) and
\(\alpha+\tfrac34(\beta _0+\beta _1)=0\). Set
\[
 x=X-\beta _0,\qquad y=Y-\theta X-\zeta,\qquad a=3d/4,
 \qquad \kappa=\lambda^2d^3/16=4\lambda^2a^3/27.
\]
Then direct substitution in its equations gives
\[
 H:=g_0=y^2-\lambda^2x(x-a)^2,\qquad g_1=H+\kappa.
\]
Thus the two marked images are the distinct fibers \(H=0\) and
\(H=-\kappa\). In particular, they are the two finite critical fibers of
this cubic polynomial, not just two arbitrary members of its pencil.

Indeed,
\[
 H_y=2y,\qquad H_x=-\lambda^2(x-a)(3x-a).
\]
The only critical points are \((a,0)\) and \((a/3,0)\), with values
\(0\) and \(-\kappa\), respectively. Their Hessians are nondegenerate
because \(a\ne0\). Each critical fiber is an irreducible nodal cubic. Every
other finite fiber is a smooth irreducible cubic: the homogenized equation
\(Y^2Z-\lambda^2X(X-aZ)^2-tZ^3=0\) has its unique point at infinity
\([0:1:0]\), where its \(Z\)-derivative is nonzero, and the affine fiber has
no critical point. Hence its smooth projective completion has genus one.
Irreducibility in every case follows since the cubic polynomial in \(x\)
under the square \(y^2\) is never a square in \(\mathbb C[x]\).

## Consequence for the actual third component

The same-source Chau component \(\Gamma_3\) has a birational polynomial
normalization from \(\mathbb A^1\), hence is rational. It cannot be contained
in a smooth fiber of \(H\), whose projective completion has genus one. It is
also distinct from the two marked nodal fibers. Since every fiber of \(H\) is
irreducible, the restriction \(H|_{\Gamma_3}\) must therefore be
nonconstant. This is the only new necessary conclusion obtained here; it does
not constrain the source marking of the points where \(\Gamma_3\) meets the
critical fibers.

Let \(S\) be the complete nonproper-value set and
\(U=\mathbb A^2\setminus S\). The marked fibers lie in \(S\), and the
calculation above shows \(\operatorname{Crit}(H)\subset S\). Therefore
\(H|_U\) is a submersion. On the finite étale cover over \(U\),
\(J(P,Q)=1\) and the chain rule likewise make \(H\circ(P,Q)\) a
submersion. These statements are compatible with the actual-source
interface; they yield no contradiction. The Jacobian controls the map on the
source plane, while the present packet has not identified the finite
\(\Gamma_3\)-intersection data with marked source divisors or their based
complement action.

## First missing invariant and control boundary

A useful next input would have to identify, with multiplicities and local
monodromy, the source-normalizer places lying over
\(\Gamma_3\cap\Gamma_0\) and \(\Gamma_3\cap\Gamma_1\) with the divisors on
\(\Gamma_3\) cut out by the two critical fibers of \(H\). Without that
source-to-\(\Gamma_3\) divisor correspondence, the varying value of
\(H|_{\Gamma_3}\) is unconstrained by the full-complement cover. This is the
same first gap recorded by the reviewed intersection-budget audit; no affine
intersection count, G17 input, or scalar Euler argument is supplied here.

As a target-curve control only, take \(\lambda=a=1\),
\(H=y^2-x(x-1)^2\), and the primitive (2,3) curve
\((x,y)=(s^2,s^3)\). Its restriction is \(2s^4-s^2\), so rational
same-ray curve data can vary under \(H\) while the two marked fibers remain
the two critical fibers. This is not an actual Keller source or a full
complement/Jacobian control; it only shows that the cubic-fiber geometry by
itself does not exclude a third rational component.
