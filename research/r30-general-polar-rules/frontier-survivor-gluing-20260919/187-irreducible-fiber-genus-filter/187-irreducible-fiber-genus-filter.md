# Irreducible-fiber genus filter for the same Keller source

20 September 2026. **AUTHOR-PROOF; independent Luna review required.**
This packet records the scoped genus reduction in
docs/irreducible-fiber-genus.md and its interaction with the reviewed
generic-fiber Picard identity. It is not an unrestricted JC2 proof.

## Scoped theorem

Let \(F=(P,Q):\mathbf A^2\to\mathbf A^2\) be a polynomial Keller map. Assume
every closed fiber \(P-c\) is irreducible. On the generic fiber over
\(k=\mathbf C(P)\), the units of the localized affine curve are \(k^*\), and
\[
\Omega^1_{U_\eta/k}= \mathcal O(U_\eta)\,dQ
\]
because \(dP\wedge dQ\) is a nonzero constant multiple of \(dx\wedge dy\).
Thus \(dQ\) has no zero on the affine generic fiber.

The smooth projective completion of the generic fiber cannot have genus one.
Indeed, a genus-one completion has a nowhere-zero holomorphic differential
\(\omega\). The quotient \(dQ/\omega\) is a unit on the affine curve and is
therefore in \(k^*\), so \(dQ\) would extend holomorphically across infinity.
That is impossible because \(Q\) is nonconstant and has a pole on the
projective curve.

If the generic fiber has genus zero, the reviewed generic-fiber identity gives
\[
\operatorname{rank}\operatorname{Pic}^0(\overline X_\eta)(k)=0
 =N+n_\infty-1,
\]
so \(n_\infty\ge1\) forces \(N=0\). The finite-normalizer boundary budget then
gives \(\mu=1\), and the standard degree-one consumer supplies all four
polynomial inverse identities.

## Target-coordinate reduction

The Kaliman reduction may be followed by a linear target choice
\(P'=P_1+bQ_1\) outside finitely many exceptional \(b\), with all
\(P'\)-fibers irreducible. For each fixed nonconstant target boundary curve,
at most one \(b\) makes \(P'\) constant on it; hence the direction can also
be chosen nonvertical on every boundary image. Target automorphisms preserve
\(\mathbf C[P,Q]\), the finite normalization, \(N\), and \(\mu\).

Consequently, under the imported Kaliman hypothesis, a hypothetical
noninvertible Keller source can be placed in a nonvertical irreducible-fiber
coordinate with generic-fiber genus at least two. This is a reduction of the
remaining search space, not a contradiction.

## Exact controls and boundary

check_irreducible_fiber_genus_filter.py verifies two polynomial automorphism
controls with irreducible graph fibers, their constant Jacobian, and the
genus-zero/Picard arithmetic, together with the non-Keller \(P=xy\) control
showing why reducible fibers contribute \(\nu_P=1\).

The packet does not prove Kaliman’s imported theorem, exclude genus at least
two, or supply a universal rank bound. The first remaining implication is a
source-global obstruction for the genus-\(\ge2\) irreducible-fiber case.
