# Transport the local degree formula, not an analytic normal form

21 September 2026. AUTHOR-PROOF; independent review PENDING.
This is the source-to-monomial adapter for Theorem L of `local-degree.md`.
It is local. It neither reconstructs an affine-plane source nor replaces
actual boundary caps by fillings of our choice.

## T. Numerical extension to one Puiseux pair

The numerical formulas L and Q remain valid when D is any convergent
irreducible plane branch with its single Puiseux pair (a,b), gcd(a,b)=1,
2<=a<b. The critical axis in the smooth source, the ramification index e,
and the normalized critical-curve degree f are as in L. Formula Q retains
its explicit analytic cyclic-quotient-PAIR hypothesis. The transverse-root
factorization R is NOT asserted in the original nonmonomial coordinates.

### 1. A marked topological target equivalence

After analytic target changes and a choice of normalization parameter,
a one-pair branch has parameterization

    u=t^a, v=t^b+sum_{j>b} c_j t^j.

Terms below b divisible by a have been removed by an analytic function
of u. The series converges. Multiply the higher tail by lambda in [0,1].
On a sufficiently small fixed |t|=epsilon these parameterizations are
embeddings uniformly in lambda: equality of u requires t'=zeta t,
zeta^a=1, and for zeta!=1 the leading v-difference
(1-zeta^b)t^b is nonzero and uniformly dominates the higher terms.
The radial derivative is positive for small |t|, uniformly in lambda.

One may use a star-shaped ambient sphere agreeing with |u|=epsilon^a
in the small cone containing these knots. The parameter circles give a
smooth isotopy of embedded knots there. Extend its velocity field to the
sphere and integrate it. Radial conical trivializations, obtained by a
vector field tangent to each smooth curve and with positive radial
component, extend this to a homeomorphism of germs of pairs taking D to
D0={v^a=u^b}. The construction preserves the complex orientation along
the branch and the positive normal meridian. This is the standard
one-Puiseux-pair topological reduction with the needed markings specified;
it is not an assertion that the branches are analytically equivalent.

### 2. Transport and extend the SAME finite cover

Restrict the given F to the complement of its inverse discriminant, then
transport this finite unbranched cover by that homeomorphism. Give the
transported cover its unique complex structure making the projection
locally biholomorphic. Over a small ball B around D0 it has a unique normal
finite analytic extension. Apply SGA 1, Expose XII, Proposition 5.3 and
Theorem 5.4: B is normal, D0 is closed analytic and nowhere dense, the
cover over B\D0 is finite normal and etale; one can take S=D0 in 5.4.

The topology of the completed finite cover is preserved. Here is the
point needed in addition to analytic existence. In a normal finite
extension, the points over z are indexed by the eventual connected
components of the inverse image of sufficiently small neighborhoods of z
with the branch set deleted. Finiteness separates distinct fiber points;
normality makes the punctured-divisor complement of each local germ
connected. Such component neighborhoods form a neighborhood basis, since
a finite map is proper and closed. The transported complement
homeomorphism identifies these component systems for arbitrary shrinking
neighborhoods, and therefore extends uniquely, continuously in both
directions, to a homeomorphism of completed germs. In particular it
preserves the distinguished critical branch, its normal index, its
normalized tangential degree, and the local surface degree.

### 3. Smoothness of the transported ambient source

For use of Mumford's original algebraic theorem, algebraize this monomial
model. Positive weighted real scaling identifies the local and global
homotopy types of C^2\D0, with their marked peripheral data. Extend the
same finite topological cover to that global complement. SGA 1 XII,
Theorem 5.1 (finite Riemann existence) algebraizes it, since the complement
is a complex algebraic variety of finite type. Normalize C^2 in its
function field. The normalization is finite. Its restriction is the
given cover, and its analytic germ agrees with the normal analytic
extension by uniqueness in XII 5.3. Transitivity of the local cover gives
one point above the origin, not several unidentified germs.

The completed-germ homeomorphism in step 2 gives this normal algebraic
surface point a neighborhood homeomorphic to a 4-cell: the original
source was smooth. Mumford's 1961 corollary on printed page 20 then says
the point is nonsingular. This uses the topology of the whole normal
surface germ, not merely a homology-sphere link or an abstract filling.

The transported critical branch is also smooth. Its complement germ has
group Z, because it is homeomorphic as a pair to a smooth axis in a
smooth surface. For an irreducible complex plane branch, Milnor's
Corollary 10.2 identifies the rank of the free commutator group with its
Milnor number. The commutator group of Z is trivial, so that number is
zero. The branch is nonsingular. Equivalently its local knot is an unknot.

Thus the transported algebraic germ satisfies every hypothesis of L,
with the original N,e,f. Its numerical conclusion transfers back. For Q,
perform this construction on the SMOOTH uniformizing composite pi q,
whose tangential degree is h. There is no assertion that a lens-space
boundary alone supplies the original analytic quotient pair. QED.

## Primary imports and exact read depth

* SGA 1, Expose XII, 5.1, 5.3 and 5.4, in arXiv:math/0206203v2
  (4 January 2004), PDF pages 266--270 (zero-based), printed pp.251--255.
  The statements and the normal-extension proof were read in parsed text;
  page 270, including the whole 5.4 statement, was visually inspected.
  https://arxiv.org/pdf/math/0206203
* D. Mumford, The topology of normal singularities of an algebraic surface
  and a criterion for simplicity, Publ. Math. IHES 9 (1961), 5--22,
  DOI 10.1007/BF02698717. Part III and the corollary on printed p.20 were
  read; PDF page 16 was visually inspected. Normal algebraic surface and
  a genuine 4-cell neighborhood are supplied in step 3.
  https://www.numdam.org/item/PMIHES_1961__9__5_0.pdf
* J. Milnor, Singular Points of Complex Hypersurfaces, Annals of Mathematics
  Studies 61 (1968), Corollary 10.2, printed p.84. The primary book text
  was read through the transcription at the address below (not a separate
  visual PDF verification). It is applied to one irreducible branch in an
  already smooth surface. The numerical Milnor number is not a bound on
  arbitrary covering defects.
  https://djvu.online/file/kCFrJq27uCPRi

The topological component-completion argument, its compatibility with the
critical pair, and the algebraization step are separate fresh-review
items. No reverse Ramanujam/Fujita reconstruction is imported. If this
adapter is rejected, L and Q for literal monomial targets and the exact
quotient control remain available; the nonmonomial consumer must not be
silently retained. Novelty of this derivation is unresolved.
