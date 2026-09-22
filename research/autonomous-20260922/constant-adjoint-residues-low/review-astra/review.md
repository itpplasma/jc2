# Independent audit of constant adjoint residues

22 September 2026. Fresh independent Astra Low review using proof-audit.

VERDICT: PASS.

REVIEWED SCOPE: For an actual plane polynomial Keller pair, every member
of U0=W intersect C[x,y]_(degree<=deg(u)-2) has a constant complex residue
at each actual mate-pole section, in every genus. The canonical rational
three-polar coefficients retain their reviewed residue normalization and
belong to that degree carrier. The latter bounds are already consequences
of the old triad identity and give no new excluded class.

FIRST BAD BRIDGE: none.

## Frozen inputs

Base and observed HEAD: 6e2009f43879cb7ca42826fbc6b2611b4dae53b5.
Candidate proof SHA-256:
6ed9713791b02bd9021719580f3cd1a80de267cd3245af1befa4b5af06863c76.
Candidate patch SHA-256:
fb51dbe2e6b548e958fa9f4877d05117d0ad26595f12240be0603f12cd945fd7.
I independently recomputed these and all six dependency hashes in
freeze.json; all match. These are provenance checks, not mathematical tests.
Read the live plan/frontier, carrier contract, exact marked-constancy proof
and review, all-genus module proof and review, the triad adapter's source
and coefficient construction and review, and the dimension-three control.
Unchanged scoped source theorems are reused, not re-reviewed. No CAS run,
formal verification, new external theorem, or novelty audit is claimed.

## Decisive reconstruction

The degree argument proves that any complex basis of V_d remains independent
over C(u). After clearing denominators, remove the common power of u-c
from the coefficients of a proposed relation. Its specialization produces
a nonzero element of V_d divisible by u-c, impossible by total degree.
Consequently W=K A_R and A_R contained in V_d imply W intersect V_d=A_R.
This is the necessary stronger assertion: every chosen fixed adjoint has
the global two-form bound, not merely a rational combination of bounded
numerators. The d=1 case is zero.

The reviewed all-genus module really uses all actual mate-polar sections:
its review explicitly reconstructs the exterior-cover extension without
a genus or section-count restriction. Its coefficient map is
 du wedge eta=a dx wedge dy.
It is therefore the same alpha frame as the candidate. Generic base change
and saturation give E=W intersect S: clear one base denominator for any
member of this intersection and cancel it by saturation. Near each section
the family is smooth and the marking is Cartier, so the relative residue
is a global function on that section A1_u. Thus r_i belongs to C[u].
This conclusion is not asserted for arbitrary generic logarithmic sections.
For rank zero, g=0 and k=1 and the entire generic space vanishes.

Here is a precise compactification comparison. On Y over finite u, the
map to A1_u times P1_v factors through its finite normalization Z: an
integral element in the common function field is integral over each normal
local ring of Y lying over its target chart and hence belongs to that ring.
This factorization is proper and birational. Properness follows also from
the closed graph inside the base change of the proper map Y to the target.
At a codimension-one point of normal Z it has the same divisorial valuation;
the strict transform of each D_i exists and has residue field C(u).
Its closure H_i is a component of the SNC source boundary. Thus H_i is
smooth and proper, and its degree-one map to P1_u is an isomorphism.
An additional boundary resolution is harmless: the reviewed numerator
argument applies there too and again gives A_R=U0. There is no need to
identify the two logarithmic sheaves at exceptional finite-fibre points.
Residues agree at the identical generic valuation, so polynomial finite
regularity obtained on Z remains valid as a statement in C(u).

For theta=a dx wedge dy, its simple allowed pole along H_i has residue
beta_i in omega_(H_i)(F_infinity|H_i+(R-H_i)|H_i). Adjunction cancels
the self-intersection term. Since u|H_i is an isomorphism, the Cartier
restriction F_infinity|H_i is its unique infinity point with multiplicity
one. SNC permits at most one other boundary component there, transversely;
R is reduced. Hence beta_i has pole order at most two at infinity.
This also shows why multiplicities in the total infinity fibre cause no
extra factor: their entire intersection divisor with H_i has degree one.

At the generic point of H_i, choose a transverse parameter z. In relative
differentials a alpha=r_i(u) dz/z plus a regular term. Wedging with du
and using the stated residue convention gives beta_i=-r_i(u)du.
There is no kappa here. Since du has pole order two at infinity, a nonzero
polynomial r_i of degree n gives pole order n+2. The bound forces n=0.
The zero residue is included. This proves the all-genus assertion separately
at every actual mate-pole section.

For g=0,k=3 the already reviewed residue map is an isomorphism onto the
sum-zero triples over C[u]. A complex basis of U0 therefore has two
constant, independent residue columns. Their inverse matrix is constant,
so the preimages of (1,0,-1) and (0,1,-1) are precisely the original
canonical A,B and belong to U0. No GL2(K) renormalization is made.
The frame identities dh=Jac(u,h)alpha and dv=kappa alpha distinguish
the coefficient frame from dv. They preserve the reviewed positive sign
in B delta(A)-A delta(B)=AB(B-A). Applying total degree separately to
this identity and its two displayed versions bounds each of A,B,B-A by
d-2. Therefore these degree bounds were already available independently
of the new residue theorem.

REPLACEMENT ARGUMENT: none required; the expanded proper comparison above
justifies the candidate's stated birational comparison.

CONDITIONAL SUFFIX THAT SURVIVES: The residue constancy and its canonical
triad specialization hold in the stated actual-source scope. Any unit
section or inverse conclusion requires a separate producer.

UNNECESSARY DEPENDENCIES: The residue-constancy argument needs neither
source-unit-ideal generation nor generic injectivity of the residue map.
The latter is used only in the genus-zero triad specialization. No conic
classification or Gorensteinness away from the marked sections is needed.

NON-CLAIMS: No new triad degree restriction, excluded source class,
constant member of U0, unit-section producer, unrestricted JC2 proof,
or counterexample. Holomorphic residue kernels in positive genus remain.
The decisive step is adjunction of a surface two-form to a curve section;
the dimension-three control has surface fibres and is not excluded by it.

REOPENING CONDITION: A changed marking, coefficient frame, compactification
hypothesis, or scoped source dependency; or a concrete defect in the above
comparison. A proposed unit/inverse consumer needs its own proof and review.

Only this review file was written. Candidate, authority, index, commits,
and pushes were left unchanged.
