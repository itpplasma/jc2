# Finite-source unit and divisor constraints

25 September 2026. **NARROWING: exact affine-fibre constraints; no sign
conclusion for the polar branch.**

## Claim

Let (F=(P,Q):\mathbb A^2_{\mathbb C}\to\mathbb A^2_{\mathbb C}) be an
actual polynomial Keller pair, so
\[
 dP\wedge dQ=\kappa\,dx\wedge dy,\qquad \kappa\in\mathbb C^*.
\]
For every (p\in\mathbb C), the affine divisor (P=p) is smooth and
reduced. Its irreducible components are pairwise disjoint. If
\[
 P-p=c_p\prod_{i=1}^{r_p} f_i
\]
is its factorization into irreducibles, then (c_p\in\mathbb C^*), each
factor occurs once, and distinct factors are comaximal in
\(\mathbb C[x,y]\). On every component (C_i=V(f_i)\), the map
\(Q|_{C_i}:C_i\to\mathbb A^1\) is nonconstant and unramified. In
particular, for every (q\in\mathbb C\), its affine zero divisor
\((Q-q)|_{C_i}\) is reduced (possibly empty).

## Proof

The Jacobian identity makes (dP) nonzero at every affine point. The
Jacobian criterion therefore makes the level curve (P=p) smooth. If
\(P-p) had a repeated irreducible factor, its differential would vanish
along that factor, contradicting this fact. If two distinct components met,
writing (P-p=fg\) times the other factors near an intersection gives
\(dP=0\) there. Thus the components are disjoint. The factorization is
square-free, and disjoint affine zero sets imply comaximality by the
Nullstellensatz; hence the Chinese remainder decomposition is
\[
 \mathbb C[x,y]/(P-p)\simeq\prod_i\mathbb C[x,y]/(f_i).
\]

At a point of (C_i), its tangent line is \(\ker(dP)\). Since (dP,dQ)
are linearly independent, (dQ) is nonzero on that tangent line. Thus
\(Q|_{C_i}\) is unramified there. It cannot be constant, since that would
make its differential zero everywhere on the positive-dimensional smooth
curve. A zero of (Q-q) on (C_i) cannot have multiplicity greater than
one: such a zero would be a ramification point. This proves the claimed
reducedness, without assuming (Q|_{C_i}) is finite or surjective.

## Scope against the branch-labelled controls

These are exact restrictions on divisors and values **inside the original
\(\mathbb A^2\)**. They can reject a proposed source assignment if it
requires a repeated component of (P-p), intersecting affine components,
or finite ramification of (Q) on one such component. The rational full-J
controls and compactification ledgers do not identify every marked boundary
branch with such an affine component and value; their residue labels alone
therefore do not trigger a contradiction here. Nor does the affine-fibre
factorization constrain the order (k_{D_0}) of the relative differential
on a target-polar divisor at infinity.

The first missing bridge is a source-valid rule assigning the relevant
marked residue branches to the complete affine fibre components and their
finite (Q)-values, with a proof that the assignment exhausts the branches.
After that, the conditions above give an exact test of the proposed
assignment. No source-global bound on (k_{D_0}), sign theorem, exclusion
of an actual Keller source, or JC2 conclusion follows from this result.

## Provenance

Base commit: `833717f0135066a6b0e11a473b77b2f3be62327a`. Inputs and hashes
are recorded in the accompanying `freeze.json`. The result is scoped to this
job; it has not received fresh independent review. No authoritative status,
queue, or plan was changed.
