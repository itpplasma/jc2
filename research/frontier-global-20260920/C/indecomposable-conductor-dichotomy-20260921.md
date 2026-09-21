# Every indecomposable coprime projection: certificate or canonical rigidity

Author: GPT-6 Astra Pro, 21 September 2026.
Status: AUTHOR-PROOF; independent review pending for the new extension.
Consumer: C/269, the higher-nonordinary frontier in PLAN, and torsion/44.
This continues the existing conductor/certificate assignment; Fable's active
R1 geometry and decomposable-p work are not duplicated or overwritten.

Standalone input: primitive-projection-certificate-20260921.md, committed at
ac9d43f524470bdd3d810d772115f6222805b54f (AUTHOR).
Pre-write main was refreshed to that same commit. Reviewed inputs:

- C/268, 268-luna-review-conductor-r2-collapse.md, blob
  3f53fc88cbcd9b15fa002e7a625cb6f5652c35e8;
- C/269, 269-luna-review-conductor-certificate-dichotomy.md, blob
  6d5f364cd6b85a268bbc2e66f788d0da49766de4;
- C/265, conductor local profile, blob
  aaaa658e0d4921fbf2e5507903e952f853328b4c;
- C/266, conductor member composition, blob
  052c973de0a0cec9ac0426693052e148cc43e9c2.

The new proof does not copy those PASS labels. In particular C/269 explicitly
requires a new audit when triple homogeneity is weakened, as done here.

## 1. Exact objects and statement

Let Gamma be parametrized by monic polynomials (p,q) in C[t], with

    r=deg p>=3,   s=deg q>r,   gcd(r,s)=1.

Let I be the canonical subring of C[t] preserving the ORIGINAL completed
local algebra at every finite singular point other than ordinary nodes.
Thus I is exactly the full homogeneous conductor-jet space constructed in
TEMPLATE-REPAIR/03, not an arbitrary smaller or weaker jet presentation.
Put

    R=C[p], K=C(p),
    L0=I intersect C[t]_(<=s-1),   L=q+L0.

All R-shears of t-degree below s lie in L0. The variable r is the degree
on the curve normalization, NOT the generic sheet degree of a Keller map.

Assume p is indecomposable over C. There is NO further monodromy hypothesis.

**Theorem I.** The following are equivalent:

    (a) L0 is strictly larger than R intersect C[t]_(<=s-1);
    (b) the fixed-p affine family L has a general-position line certificate.

More strongly, in case (a), one can take the intercept member to be the
ORIGINAL q and one direction m in L0, and use some integer fibre p=u with
u in the finite range of equation (F) of the preceding note.

**Member consequence.** In case (a), the universal incidence complement
Y_L and the actual member complement A2 minus Gamma both have pi1=Z,
using the unchanged canonical C/265--266 interface. Consequently

    pi1(A2 minus Gamma) nonabelian
        => L0=R intersect C[t]_(<=s-1)
        => delta_bad >= s-1-floor((s-1)/r),                  (I)

where delta_bad includes ordinary cusps and every other non-nodal finite
singularity, but excludes ordinary nodes.

Thus the small/non-triple-homogeneous monodromy alternative disappears for
ALL indecomposable coprime p, including prime-degree Chebyshev and every
primitive exceptional polynomial group. No Mueller/Jones list is needed.
The rigid R1 case itself is NOT excluded by this theorem.

## 2. A nonrigid canonical space has a third degree residue

We prove the additional producer that the preceding note needs:

    L0 nonrigid => some m in L0 has deg(m) mod r not in {0,s mod r}.   (R)

Suppose otherwise. Since L0 is nonrigid, choose a non-shear m in L0 of
least degree d, normalized to be monic. Its leading degree is not divisible
by r: otherwise subtracting the matching power of monic p lowers the
degree without making it a shear, contradicting minimality. Hence, under
the contrary assumption, d=s mod r, and d<s.

Every f in I of degree at most s can now be reduced to an R-linear
combination of 1 and m by descending its degree. At a degree divisible
by r subtract its leading coefficient times a power of p. At a degree
congruent to s mod r subtract its leading coefficient times p^k*m,
where k=(deg f-d)/r is nonnegative by minimality of d. The degree strictly
decreases, and the residual polynomial stays in I because I is an
R-submodule. A third nonzero degree residue cannot occur below s by the
contrary assumption. This applies also to q, whose leading degree is s.
Therefore

    I intersect C[t]_(<=s) subset R+R*m,
    dim_K span_K(L)<=2.

The reviewed C/268 rank-two theorem then gives L0=R_(<s), contradicting
nonrigidity. This proves (R). Equivalently, one may apply C/268 directly
to m in K+Kq after the same reduction. No monodromy is used in (R).

The argument uses closure under multiplication by p, not just a list of
selected deformation vectors. A weaker affine space need not have that
closure or preserve the non-nodal local algebras; the old rank-two module
controls in C/225--226 remain valid and are not being retracted.

## 3. Certificate and topology, on the same canonical family

Choose the m supplied by (R). The preceding primitive-projection theorem
applies to the literal polynomials p,q,m: gcd(r,s)=1, the third residue,
and indecomposability have all been checked. It gives a squarefree fibre
with all slopes m(t_i) distinct and all triple determinants nonzero.
Because deg m<s and m belongs to I, q+tau*m is an actual line in L.
Thus (a) implies (b). Conversely, if L0=R_(<s), every allowed direction
is constant on every p-fibre, so no distinct-slope certificate exists.
This proves the exact dichotomy, including the direction of the converse.

For clarity, the topological suffix has three separate inputs:

1. The line certificate is now supplied by this new primitive-projection
   proof, not by the old small-conductor bound.
2. On the full affine parameter base L x A1_u, the resultant is monic
   in the fibre coordinate. The corrected C/125 fibre-surjection argument
   and the general-position affine-line theorem make pi1(Y_L) abelian.
   The finite root-incidence image is an irreducible hypersurface, so
   its meridian/H1 calculation makes that group Z, as in C/266 section 6.
3. The canonical local-profile and actual-member argument C/265--266
   identifies pi1(A2 minus Gamma) with pi1(Y_L). C/266 section 5 does
   not require a small-conductor inequality; it uses the fixed coprime
   degrees, preserved local algebras, persisting nodes and constant finite
   delta budget. We change only the certificate producer, not that family
   or its member-transfer hypotheses.

All claims therefore concern the same L and the same original member.
No family member is asserted to be a new Keller map or a transported
nonproper divisor. No polynomial projection degree is substituted for
source-cover degree.

## 4. Quantitative source restriction

The canonical finite-jet map and CRT give

    dim_C(C[t]/I)=delta_bad,
    dim_C L0>=s-delta_bad.

The shear space has dimension 1+floor((s-1)/r). If delta_bad is strictly
less than s-1-floor((s-1)/r), L0 must be nonrigid; hence the member is
cyclic by section 3. This proves (I).

For an actual polynomial Keller map whose COMPLETE reduced nonproper
support is this irreducible Gamma, the reviewed abelian-complement
consumer excludes the cyclic alternative when the source degree is >1.
Thus such an actual source must be in R1 and satisfy (I), with no
small-monodromy exceptions among indecomposable p.

This is a necessary restriction, not a contradiction: even a rigid space
can have cyclic complement, and the lower bound allows arbitrarily large
degrees and analytic moduli. The theorem supplies neither a source-Euler
upper bound nor a finite final classification of R1.

## 5. What is removed, what is not

Removed at AUTHOR scope, pending the new review:

- the unordered-triple-homogeneity hypothesis of C/269 in the
  indecomposable coprime class;
- a separate Chebyshev/small-primitive/sporadic monodromy case list for
  producing this certificate-or-rigid reduction;
- the need to enumerate triple orbitals to obtain the stronger delta bound.

Not removed: decomposable p, heavy R1 source forcing, special/noncoprime
infinity, or reducible/intersecting complete nonproper supports. Torsion/46
is a separately owned decomposable-p proposal; no part of it is assumed.
The elementary composite control p=t^4-2t^2,q=t^5 still shows why simply
removing indecomposability from the certificate dichotomy is invalid.

The first open implication in this branch is now

    actual complete irreducible source + canonical R1
        => source contradiction,

together with reducing a decomposable projection to a legitimately covered
case. The numerical floor by itself does not discharge either implication.

## 6. Review and synchronization handoff

The local exact checker for the preceding infinity/circle argument has
12 passing tests, including all 180336 tested circle-minor cases,
220984 adjacent-pair minors, 195626 prime-degree triple minors, four full
rational-fibre certificates, a dihedral prime-degree Chebyshev certificate
and its exceptional regular fibre, and a 2-transitive/non-3-homogeneous
GL(4,2) group control with a 15-cycle. These are finite implementation
checks, not the all-degree proof or an independent review. The checker
and an exact receipt are supplied in the next checkpoint.

Fresh reviewers should split the proof at (R): first audit the standalone
circle/infinity/group theorem and finite fibre bound; then reconstruct
this degree-reduction producer and the unchanged C/265--266 composition.
Record the new nodes as AUTHOR, not as an extension of C/269's PASS.
The canonical graph and PLAN remain coordinator-owned; this scoped handoff
is not a second authoritative graph or a completion declaration.

END OF INDECOMPOSABLE-CONDUCTOR DICHOTOMY NOTE.
