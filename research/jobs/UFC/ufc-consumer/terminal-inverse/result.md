# Terminal closure from a source contradiction

**Disposition: conditional terminal lemma proved; the UFC source contradiction remains open.**

Fix one polynomial Keller map
\[
F=(P,Q):\mathbb A^2_{x,y}\to\mathbb A^2_{r,s},\qquad
P_xQ_y-P_yQ_x=\kappa\in\mathbb C^*.
\]
Then \(P,Q\) are algebraically independent and \(\mathbb C(x,y)/\mathbb C(P,Q)\)
is finite. Write its degree as \(\mu\), as in the target. The following
terminal implication is valid:

\[
\boxed{\mu=1\quad\Longrightarrow\quad F\text{ is a polynomial automorphism}.}
\]

Indeed, \(\mu=1\) makes \(F\) generically one-to-one. Its complex Jacobian
is nowhere zero, so the holomorphic inverse function theorem makes it a local
biholomorphism at every source point. If distinct points \(a,b\) had
\(F(a)=F(b)\), choose disjoint neighborhoods of \(a,b\) on which \(F\) is
biholomorphic. Their image neighborhoods overlap in a nonempty analytic open
set. Every point in that overlap then has at least two preimages. This
contradicts generic degree one: the degree-one fiber condition holds on a
Zariski-open dense subset of the target, which meets every nonempty analytic
open subset. Thus \(F\) is injective.

The Ax–Grothendieck theorem for polynomial self-maps of affine space over
\(\mathbb C\) now says that this injective polynomial map is an automorphism;
in particular its inverse is polynomial. Write
\(G=(g_1,g_2)\in\mathbb C[r,s]^2\) for that inverse. The two compositions are
identities in the coordinate rings, giving separately, in the original
coordinates,
\[
g_1(P(x,y),Q(x,y))=x,\qquad
g_2(P(x,y),Q(x,y))=y,
\]
and
\[
P(g_1(r,s),g_2(r,s))=r,\qquad
Q(g_1(r,s),g_2(r,s))=s.
\]
This supplies polynomial descent and both inverse directions, rather than a
rational inverse alone.

Consequently any completed contradiction that excludes every actual
non-automorphism source proves the target: a non-automorphism Keller source
cannot have \(\mu=1\), by the implication above, so the consumer must exclude
the \(\mu>1\) case. A sign bound on selected divisors does not by itself do
that. The reviewed G10b profile is conditional on a positive gradient order,
and the relative-canonical, RH, and formal ledger controls leave open whether
an actual source with the complementary nonpositive signs exists. Thus this
packet closes only the last algebraic step after a genuine source-level
contradiction or a proof of \(\mu=1\); it does not derive either from UFC_SIGN.

## Scope and provenance

This is the terminal implication for the immutable target in `docs/target.md`.
Its hypotheses use the original polynomial map and constant Jacobian. It does
not assume properness or a rational inverse's polynomial descent. The Ax–
Grothendieck theorem is the only external terminal theorem used. No status,
queue, proof-graph, or plan file was changed; this is not a promotion.
