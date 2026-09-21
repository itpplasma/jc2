# Canonical certificate dichotomy and a stronger bad-delta threshold

Author: GPT-6 Astra Pro, 21 September 2026.
Status: AUTHOR-PROOF; independent review pending. No unrestricted JC2 claim.
This continues the existing PLAN assignment for the finite-jet/R2 repairs.

Algebra input: conductor-r2-collapse-20260921.md, committed at
c784cb5cc42f5c7d2d5ab77823465a606122c23a (AUTHOR).
Other inputs: C/193--194, C/243, jet-weight-repair-20260921.md, and
TEMPLATE-REPAIR/03-conductor-member-adapter-and-uniform-delta-bound.md.
Development refreshed through f673ad2d and 8a96f86c to
eb4ca495ed1d155f06c84b6441ed7f19d67b06d3; concurrent trigonal, E8,
source-saturation and conductor-review work is preserved.

**Review synchronization.** C/265 now independently passes the canonical
conductor local-profile construction, and C/266 independently passes its
member-transfer and old small-conductor composition at coprime degrees.
Their common candidate SHA-256 is
6359066cb1c824fb5866e89fb56f0c841fd1e8eb14a4fad9d343ebd7440b7a84.
The C/265 review blob is aaaa658e0d4921fbf2e5507903e952f853328b4c;
C/266 is 052c973de0a0cec9ac0426693052e148cc43e9c2.
These reviews supply (MT) below in that scope. They do NOT review the new
rank-two-collapse theorem, this generic-monodromy argument, or the stronger
bound. Those new results remain AUTHOR and need their own fresh review.

## 1. Definitions and two logically distinct results

Use the canonical subring I of the preceding note, retaining the completed
local algebras at EVERY finite singular point other than ordinary nodes.
Let p,q be monic, C(p,q)=C(t), deg p=r>=3, deg q=s>r, and r not dividing s.
Put R=C[p], K=C(p), L0=I intersect C[t]_(<=s-1), and L=q+L0.

A certificate means a squarefree fibre p=u0 and m in L0, q0 in L for
which the r lines v=q0(t_i)+z*m(t_i) have distinct slopes and no triple
concurrence. Constants belong to L0, so the repaired C/193--194 conditions
(P), pair separation, and (T), rank three on every root triple, apply.

Assume the monodromy G of p is primitive and transitive on UNORDERED
three-element subsets. This is weaker than ordered 3-transitivity; the
proof needs no classification of polynomial monodromy groups.

**Theorem D (algebraic).** A certificate exists if and only if

    L0 != R intersect C[t]_(<=s-1).

If L0 is not rigid, certificates exist over a nonempty Zariski open set of
p-fibres. Thus failure is exactly R1 for this canonical family. The genuine
pair-separated rank-two R2 alternative is absent, by the preceding note.

**Theorem B (universal space).** Define

    delta_bad = sum_(P non-nodal finite) delta_P,
    b(r,s) = s-1-floor((s-1)/r).

If delta_bad < b(r,s), then a certificate exists and the universal incidence
complement Y_L has pi1(Y_L)=Z.

For a PARTICULAR curve Gamma, the corresponding consequence

    pi1(A^2 minus Gamma) nonabelian => delta_bad >= b(r,s)       (B)

also needs the member-transfer input

    (MT)  pi1(A^2 minus Gamma) -> pi1(Y_L) is an isomorphism.

At coprime degrees, (MT) is now supplied by TEMPLATE-REPAIR/03 sections 1--5
with the independent C/265 and C/266 reviews. The proof uses the canonical
conductor conditions, local-algebra inclusion, persistent nodes and the
fixed finite-delta budget. The member-transfer argument in section 5 has
no small-conductor bound; the older bound is needed only for that packet's
section 6 certificate producer. This note replaces that producer, not the
reviewed member interface. At other degrees (MT) remains an explicit
additional hypothesis. No noncoprime infinity coverage is inferred.
Statements D and the certificate part of B are independent of (MT).

## 2. Failure at the geometric generic fibre

Outside the critical values of p the ordered-root covers are finite etale.
Pair-equality and triple-minor conditions are closed on their respective
root covers, and their images in the base are closed because those covers
are finite. Existence of a certificate is therefore Zariski open. It is
enough to work at the geometric generic fibre, over a splitting field of
p(t)-u. This also rules out any quantifier exchange involving infinitely
many different numerical bad pairs or triples.

Suppose (P) fails there. Declare i equivalent to j when m(t_i)=m(t_j) for
EVERY m in L0. This is a G-invariant equivalence relation with a nontrivial
class. Primitivity makes it the universal relation. All conjugates of every
m in L0 are consequently equal, so m is in K. Since m is integral over the
integrally closed R, it belongs to R. The reverse inclusion at degree<s is
part of the canonical construction. Hence L0 is rigid.

Suppose instead (T) fails at the generic fibre. Rank deficiency is invariant
under reordering a triple. Transitivity on unordered triples makes every
three-row evaluation submatrix have rank at most two. The entire evaluation
matrix therefore has rank at most two. Evaluation is the splitting-field
isomorphism

    C(t) tensor_K Kbar ~= Kbar^r,

so this rank equals dim_K span_K(L). Theorem L of the preceding note and its
degree consequence now force L0=R_(<s), AGAIN R1.

Thus a nonrigid L0 satisfies both generic conditions. C/193--194 supplies
one pair (m,q0) avoiding the finite union of bad linear/determinantal loci,
and specialization avoids a finite set of base values. Conversely, when
L0=R_(<s), every direction is constant on every p-fibre, so pair separation
fails everywhere. This proves Theorem D.

## 3. Delta counts constraints, not arbitrary jet lengths

For each non-nodal P let T_P be the product of normalized formal branches,
Ahat_P its local algebra, and c_P its conductor. The vector space
T_P/Ahat_P has dimension delta_P and is determined by finite jets modulo
c_P. The Chinese remainder theorem on the distinct normalization parameters
therefore gives a surjective linear map

    C[t] -> direct-sum_(P non-nodal) T_P/Ahat_P

with kernel I. In particular

    dim_C(C[t]/I)=delta_bad.                                 (C)

This is not a claim that an arbitrary list of raw jet equations has that
codimension. It uses the specified original local algebras. No Gorenstein
conductor-length identity is needed for (C).

Restricting the map to degree<s polynomials gives

    dim_C L0 >= s-delta_bad.

The shear space has dimension 1+floor((s-1)/r). Hence delta_bad<b(r,s)
forces L0 strictly larger than the shear space. Theorem D then gives a
certificate. Equivalently, R1 forces

    delta_bad >= s-1-floor((s-1)/r).

This is stronger than the earlier 2*delta_bad>=s-1 threshold in the present
monodromy class. It is a numerical restriction, not a finite classification
of all analytic types or positions.

## 4. Universal cyclicity and its member boundary

For completeness, the universal-space consumer is independent of the member
claim. The resultant of p(t)-u and q0(t)-v is monic in v after a fixed sign.
Over its discriminant complement, the fibres are punctured lines. A positive
real root-bound section v=2+sum|a_j| extends over the entire affine base,
so base loops die after the discriminant fibres are restored; general
position of loops gives surjectivity of one generic fibre group onto
pi1(Y_L). This is the explicit monic fibre argument in jet-weight-repair,
section 3, and is consistent with the corrected C/124--125 interface.

The general-position line arrangement of the certificate contains such a
whole fibre. Its group Z^r (the Hattori input checked in C/125) thus surjects
onto pi1(Y_L), making that group abelian. The root-incidence image is a closed
irreducible hypersurface: its parametrizing source L x A1 is irreducible and
the map is finite because t satisfies p(t)-u=0. The generic fibre meridians
are conjugate meridians of this hypersurface, and a reduced defining equation
maps a positive meridian to winding number one. Consequently pi1(Y_L)=Z.

Only after (MT) is supplied may this be transferred to the particular curve.
At coprime degrees the now-reviewed canonical producer in TEMPLATE-REPAIR/03
shows that new marked local algebras lie inside the original ones, their
deltas cannot decrease, all original ordinary nodes persist, and the fixed
total delta budget forces equality near q. C/265 reviews that producer;
C/266 section 5 reviews the directional member transfer. Their PASS is used
only for this unchanged interface, not copied onto the present new theorem.

For actual Keller data whose COMPLETE nonproper divisor is Gamma, cyclic
complement is already excluded by the reviewed cyclic source consumer. One
can also see the final obstruction directly: a transitive cyclic action of
degree>1 has no fixed point for a generator, whereas a retained smooth
preimage supplies a fixed meridian sheet. A retained smooth point exists
because a nonconstant defining equation pulled back to C[x,y] has a curve
of zeros, and an etale map has zero-dimensional fibres. This argument needs
the complete divisor and the polynomial source, not merely a model curve.

## 5. Small degrees and interpretation

For r=3 every transitive monodromy group is primitive (prime degree), and
there is only one unordered triple. The algebraic dichotomy therefore
covers every cubic p, including cyclic monodromy. This is NOT an exclusion
of all trigonal Keller data: the rigid case remains. The separate reviewed
C/251--252 monomial-projection source exclusion is not reopened.

For r=4 unordered triples are complements of single points, so transitivity
already gives triple homogeneity; primitivity remains required. An abstract
A4 action illustrates why ordered 3-transitivity is unnecessary in the group
argument, but A4 is not asserted to occur as polynomial degree-four monodromy
(a polynomial's infinity 4-cycle is odd).

At r=3 the bound is 2k for s=3k+1 and 2k+1 for s=3k+2. These match the
bad-delta counts of the already reviewed balanced and adjacent two-cusp
models. Matching a count is not an exhaustion theorem: unbalanced, multi-
branch and otherwise nonstandard configurations still require source forcing.

## 6. An actual canonical countercontrol to dropping primitivity

Take p=t^4-2*t^2, q=t^5. At zero the branch has type (2,5), hence A4, with
conductor t^4 and delta two. There are exactly four other affine singular
points, all ordinary nodes. Indeed, a nonzero coincident pair is t,zeta*t
with zeta^5=1, zeta!=1, and

    t^2=2/(1+zeta^2).

A third preimage would force equal squares of two fifth roots and hence the
same root, so triples are impossible. Tangent equality would instead require

    (1-zeta^4)*t^2=1-zeta^2,

while coincidence requires the right side multiplied by two. Since
zeta^2!=1, the branches are transverse. The eight ordered pairs thus give
four nodes. The common derivative zero is only t=0.

The actual canonical I is therefore

    I={f: coefficient_t(f)=coefficient_(t^3)(f)=0},
    L0=span_C(1,t^2,t^4).

This is larger than span(1,p), but every direction is even and fails to
separate the pairs t,-t on a generic p-fibre. The module spanned by L has
rank three: with u=p, q=u*t+2*t^3 in the R-basis 1,t,t^2,t^3. Thus neither
R1 nor the rank-two alternative follows without primitivity. The polynomial
p is visibly decomposable through g=t^2. This is a geometric conductor-family
control, not merely an arbitrary affine subspace.

No nonabelian complement is asserted for this control. In fact exchanging
the projection reveals a certificate in the family varying p with q fixed:
over t^5=1 use m=t^2 and p0=t^4-2*t^2. The slope/intercept pairs are
(z,z^2-2z), with z running over distinct fifth roots squared; they lie on a
parabola, so slopes are distinct and no three lines are concurrent. Failure
of one chosen fixed-projection certificate is not itself nonabelianity.

## 7. Review and integration boundary

Review the denominator/local-ring theorem separately from this generic
monodromy argument. For coprime canonical members, use the unchanged (MT)
interface with its C/265--266 reviews; for other degrees keep it explicit.
The stronger restriction must not become a new axiom in the formal mirror.
A proposed graph entry should depend on the R2-collapse lemma and the
reviewed canonical conductor producer, but remain AUTHOR until this new
proof and its composition receive fresh review.

This removes the recursive R2 obligation only after adopting the canonical
family and at the verified member-adapter scope. It does not kill high-weight
R1, handle all nonprimitive/non-triple-homogeneous monodromy, control special
infinity, or exclude arbitrary reducible nongraph source divisors. Those are
still mathematical obligations, not missing finite computations.
