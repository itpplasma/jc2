# Independent audit of the finite adjoint carrier

22 September 2026. Fresh independent Astra Low review.

VERDICT: PASS.

REVIEWED SCOPE: For every nonconstant u in C[x,y] of total degree d with
nowhere-zero differential and geometrically integral generic fibre, and every
K-defined reduced boundary subdivisor D, the entire coefficient space W_D
is contained in the K-span of monomials of total degree at most d-2. Their
B-span A_d is free and saturated in the literal source S. The full intersection
M_D=W_D intersect S equals W_D intersect A_d, is a finite free saturated
B-submodule of A_d, and is the kernel of a finite B-matrix. This includes
singular projective infinity and all special fibres.

FIRST BAD BRIDGE: none.

## Frozen inputs and provenance

Base: `102953b37276795ee956ff39a21d1622d669b6cb`.
Proof SHA-256: `39cc7b962a141b70c35ce5d4cb67de776b9d51dab2d22240bcbdb0fde72f7cc2`.
Patch SHA-256: `967d375821889ca88d4110d5bb43a328cc8415bb74157b07ab61cd5c2b4a4d00`.

Both file hashes were independently recomputed. Applying candidate.patch in
an empty temporary directory exited 0 and reconstructed proof.md byte for
byte. These are provenance checks, not mathematical tests. The proof packet
was unchanged. I read PLAN, the compact frontier index, the exact candidate,
the scoped quadratic and cyclic reviews, and the dimension-three control.
No computational experiment or formal verification is claimed.

## Independent reconstruction

The affine generic curve is smooth: the source partial derivatives generate
the unit ideal and continue to do so after localization over C[u]. Its
projective closure X is an integral plane hypersurface of degree d. The
normalization is finite and agrees with this affine curve. Over the perfect
field K it is a smooth projective curve. The Cartier divisor T of Z has
positive integral valuation at every omitted point of the normalization;
therefore D<=E<=nu^*T, including every branch of a singular infinity point.
Neither rationality of individual boundary points nor transverse intersection
with the infinity line is needed.

The load-bearing duality map has the correct direction. With dualizing
complexes normalized relative to K, finite duality identifies the degree -1
cohomology of nu^!(omega_X[1]) with Hom_X(nu_*O_C,omega_X), and with
nu_*omega_C after pushforward. The counit is evaluation at 1. Both curves
are Cohen--Macaulay; X is Gorenstein because it is a hypersurface. In a
local trivialization of omega_X, an R-linear map from the normalization R'
to R becomes multiplication by q after tensoring with the common fraction
field. Its image lies in R precisely when qR' is contained in R. In
particular q belongs to R. This is the conductor inclusion, not an
inclusion of plane dualizing forms into regular normalized forms.

There is no uncontrolled rational multiplier in this argument. On the
smooth affine locus nu is the identity; the finite-duality counit there is
the identity on the canonical differential sheaf. Equality on this dense
open fixes the induced map of rational differentials everywhere. Tensoring
with the invertible sheaf O_X(T), and applying the projection formula, gives
nu_*omega_C(D) inside omega_X(T) with this same rational identification.

Plane adjunction gives omega_X(T)=O_X(d-2), even at singular points.
The twisted hypersurface sequence has left term O_P2(-2), whose H1 is zero.
Thus every section lifts over K to a homogeneous form of degree d-2. On
the affine chart the adjunction generator is the residue differential alpha:
du wedge (-dx/u_y)=dx wedge dy, and the alternative dy/u_x agrees in
Omega_(L/K). The normalization chosen in the proof consequently sends a
lift G to G(x,y,1) alpha. This proves the exact coefficient containment,
not merely an isomorphic vector-space bound. When d=1 both ambient H0
and the resulting differential space vanish; the zero carrier is consistent.

For the literal saturation claim, total degree adds for nonzero polynomials
in S. Every nonzero multiple of u-c therefore has degree at least d.
Consequently the degree-at-most-d-2 monomials remain C-linearly independent
in the entire quotient S/(u-c), for every c. This statement concerns the
whole scheme-theoretic fibre, not one of its components. A B-relation reduced
modulo every u-c has all coefficient polynomials vanishing at every c and
is zero. For a rational-base coefficient expression q(u)f=sum b_m(u)m,
reduction at a root c of q forces every b_m(c)=0. Cancel u-c in the domain
S and repeat with multiplicities. This removes every denominator and proves
(K A_d) intersect S=A_d. No special-fibre irreducibility or reducedness is
used by this argument.

Finally identify A_d with B^N, N=d(d-1)/2. The finite-dimensional K-subspace
W_D has a finite matrix of linear equations. Clearing row denominators
preserves its K-kernel, and its B-kernel is exactly W_D intersect B^N.
The latter is finitely generated and free over the PID B; its quotient is
torsion-free because it embeds in the free target. Clearing vector
denominators also gives K M_D=W_D. None of these steps substitutes the
whole ambient carrier for W_D.

## Primary-source verification

Read depth: the displayed theorem statements and proofs, not search snippets.
The following primary Stacks statements were checked on 22 September 2026.

- [Section 48.11, Lemma 48.11.4 and Remark 48.11.5](https://stacks.math.columbia.edu/tag/0AWZ)
  give the finite right adjoint by derived Hom and identify the counit with
  the map induced by O_X to nu_*O_C. Taking the indicated cohomology supplies
  the Hom formula and evaluation-at-one description used above. Finiteness,
  Noetherianness, and quasi-compact/quasi-separated hypotheses hold here.
- [Lemma 48.15.5](https://stacks.math.columbia.edu/tag/0BQZ) computes the
  derived Hom for a Koszul-regular immersion. Here the one equation F is a
  nonzerodivisor, its normal bundle is O_X(d), and tensoring by the ambient
  canonical bundle O_P2(-3) gives O_X(d-3). The proof's two-term Ext
  calculation is also a direct verification of this particular application.
- [Section 53.9, proof of Lemma 53.9.3](https://stacks.math.columbia.edu/tag/0BYA)
  supplies the hypersurface restriction sequence and cohomological method.
  The exact vanishing used after twisting is explicitly furnished by
  [Lemma 30.8.1](https://stacks.math.columbia.edu/tag/01XS): H1(P2,O(-2))=0,
  and negative twists have no H0. The candidate's reference to the plane
  curve section is therefore valid through its cited projective-cohomology
  theorem, rather than a claim that Lemma 53.9.3 itself states this twist.

REPLACEMENT ARGUMENT: none required.

CONDITIONAL SUFFIX THAT SURVIVES: Any actual-source application satisfying
these geometric hypotheses may represent its full marked coefficient
lattice inside this finite saturated carrier. Determining that subspace,
its marking, or its source ideal remains a separate task.

UNNECESSARY DEPENDENCIES: The carrier proof uses no mate, rational slice,
quadratic/cyclic normal form, unit-ideal result, or vertical extension of a
chosen canonical model. Global nonsingularity is stronger than needed:
smoothness of the affine generic curve suffices for the geometric argument,
while the saturation argument uses only total degree. This is a dependency
observation, not a promotion of an unstated broader theorem.

NON-CLAIMS: No equality W_D=K A_d, no logarithmic property of all ambient
monomials, no positive-rank or source-unit-ideal producer, no inverse identity,
and no Keller counterexample. Geometric integrality is an explicit premise;
this review supplies no adapter asserting it for every Keller coordinate.
For u=x+y^d the entire boundary space is zero despite a nonzero carrier
when d>=2, so the nearest equality mutation is false. The plane-specific
step uses adjunction and cohomology for projective plane curves. The
three-dimensional control has surface fibres and is not contradicted.
No novelty assertion is made.

REOPENING CONDITION: A changed coefficient differential, geometric
hypothesis, pole marking beyond nu^*T, or claimed producer requires fresh
review. The unchanged theorem needs no new audit merely for integration.

Only this review file was written in the shared checkout. No authoritative
state, index, commit, or push was changed.
