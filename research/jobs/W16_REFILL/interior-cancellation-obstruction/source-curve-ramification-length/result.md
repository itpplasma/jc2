# Source-line secants and conductor separation: scoped no-go

26 September 2026. Let the unchanged polynomial Keller pair be
\(F=(P,Q):\mathbf A^2_{\mathbf C}\to\mathbf A^2_{\mathbf C}\) with
\(J(P,Q)=\kappa\ne0\). Write
\(E=\{(a,b):F(a)=F(b),\ a\ne b\}\), and map each ordered pair to its
joining affine source line.

If (E\ne\varnothing), etaleness makes it smooth of pure dimension two.
For a fixed affine line, the restricted map is an immersion, finite onto its
image curve, and lifts to a finite unramified map \(\mathbf A^1\to\widetilde
\Gamma\). Compactly supported Euler characteristic gives
\(1=d\,\chi_c(\widetilde\Gamma)\), hence degree (d=1). Thus that line
normalizes its image and collisions lie over finitely many singular image
points. Every fiber of the secant map is finite, so its image is dominant and
contains a nonempty open set of affine lines. This rules out proving an
outside line by bounding the unrestricted secant image by dimension one. It
does not prove surjectivity or that an exceptional omitted line exists. The
alternative (E=\varnothing) is not established.

There is a valid endpoint-separation narrowing. Let (D_b) be the actual
common-denominator polynomial, (C=V_X(D_b)_{\rm red}), and include every
actual missing prime (M_i). Pairs with one endpoint in (C) form a locus of
dimension at most one because (F) is quasi-finite, so their joining lines
lie in a subset of dimension at most one. A general line in the open secant
image, also chosen where (D_b|_\ell) has full degree, has collisions but
every collision endpoint avoids (C). Every source line is closed in the
affine source open (Y): its restriction algebra contains a nonconstant
polynomial, making \(\mathbf C[t]\) finite over that algebra, hence the
locally closed immersion is finite. Therefore the chosen line also avoids
every actual (M_i). Its image has multiple branches at collision images;
the extended conductor remains disjoint from (D_b|_\ell), so
\(\gcd(D_b|_\ell,H(0,t))=1\) in the factorization
\(\phi(P,Q)=sH(s,t)\). This does not eliminate residual conductor or make the
line injective.

Coincident images count as singular image points rather than extra
ramification. Reversal and multiple colliding pairs change fiber
cardinalities, not the finite-fiber argument. A determinant-one matrix with
\(C_{21}\ne0\) defeats determinant-only inference of the differential
criterion; the immersed line family \(p=t^2, q=t^{2m+1}-t\) is a line-level
conductor control, not a Keller pair.

**Precise block and next falsifier:** the full-pair equations do not yet
control whether the dominant constructible secant image omits any affine
lines, nor connect the disjoint divisors (D_b|_\ell) and (H(0,t)). Derive
an additional same-source restriction on exceptional lines or an actual
source relation between those divisors. No genus bound, target-infinity
bound, chart transfer, source-to-cover transfer, conductor charge at the
denominator zeros, W16 contradiction, or JC2 conclusion follows.
