# SA9: sole-active trigonal degree nine is excluded by infinity plus the reviewed link lattice

Status: AUTHOR-PROOF, not independently reviewed. No authoritative node promotion is made here.
Date: 23 September 2026. New lemma frozen in commit `a0d4b370926efe5e652fc66da93cada64ff6cd0f`. Pre-assembly refresh: `aa7075096adf5dc8c985a58297827f37131e2a8e`; its bn2 changes do not alter the dependencies below.
Claim: a noninvertible polynomial Keller map of the plane cannot have generic field degree mu=9 and exactly one active branch component W with normalization projection degree three in some polynomial target coordinate. Arbitrary inactive nonproper components are allowed at the already reviewed purity/saturation scope.
Mechanism: source budget -> two U=6 cusps -> type 6a violates same-curve infinity -> both cusps would be type 6b -> reviewed componentwise link-lattice obstruction.
No Row-8c boundary chart, no uniform chart-admission theorem, no canonical tube-generation theorem, and no unproved all-n type-6a homology formula are used.
First remaining obligation: fresh independent review of the new infinity argument and this composition. Unrestricted JC2, higher degrees, several active components, and larger projection degrees remain OPEN.

## 1. Frozen inputs and their actual scope

Use the immutable Keller source X=A^2, finite normalizer pi:Y->A^2, and its monodromy on mu sheets. The complete active branch support is the single irreducible W. Its normalization is A^1. Inactive components have identity meridians, so the original connected monodromy action factors through pi_1(A^2-W) and remains transitive. This is not an unrelated quotient source.

The dependencies read at `7a64bc9b6f2e787069f13407053c52b011b05fa5` are:

- SA7: `research/coord-20260922/bm2-r7v-sole-active-r3-mu7/proof.md`, section 2, especially (Z), (D), (B), (CB); blob `c82b563b9997b804ee4969ead32ecca9abebce62`.
- SA8: `research/coord-20260922/bm3-r7v-sole-active-r3-mu8-4cycle/proof.md`, sections 2 and 6.
- SA8's fresh independent scope: `research/coord-20260922/bm3-bm3-r7v-sole-active-r3-mu8-4cycle/review-opus/review.md`; blob `fd50d2b0af79f3b8c74f457c8dae357c648b62dd`. Its verdict explicitly includes the mu=9 reduction, the all-n (6b,6b) exclusion, the arbitrary-u SA8 theorem, and the mu in {8,9} restriction for 4-cycle trigonal data.

We rely on those unchanged scoped results, not a new review of MG, saturation, the local classification, or LAT/MLAT. The new `infinity-obstruction.md` is an author proof and has no independent pass.

## 2. Actual-source reduction at mu=9

Let s be the support size and c the number of nontrivial cycles of a generic W-meridian. Reviewed MG gives

    s <= mu/2,       3(s-c) >= mu-1.

At mu=9 these inequalities force s=4 and c=1. Thus every positive W-meridian is a single 4-cycle. The reviewed cusp budget CB gives

    mu <= 3s-2c-1-u = 9-u,

so u=0, where u counts index-one missing companions. The unique ramified missing prime has normal index four and residue degree one.

By SA7 section 2, the cubic normalization projection has two critical places on distinct fibres. Each is a unibranch transverse (2,n) cusp, n odd. A smooth tangency, a multibranch critical point, or one totally collapsed cubic fibre is already excluded by the reviewed arguments (a)-(d).

At either cusp, the two meridians generate one active orbit of size U and fix the other sheets. SA7 (D) gives U>=mu-s+c=6. The full original-source budget (B) gives total defect

    sum Delta_y = mu-1-u-s = 4,

and each of the two cusps contributes Delta=U-4>=2. Hence both have U=6, their defects exhaust the budget, and there are no further positive defects. The reviewed local classification leaves precisely:

    6a: ord(ab)=3, n=3 mod 6, local image S_4 on six sheets;
    6b: ord(ab)=5, n=5 mod 10, local image S_5 on six sheets.

All of these deductions use the actual full plane-source hypotheses at their reviewed scope.

## 3. Excluding every pair with a type-6a cusp

Apply `infinity-obstruction.md`, sections 2-4, to this same W and this same degree-nine representation. Its hypotheses are supplied by section 2 above: polynomial normalization of x-degree three, three positive generic meridians that are 4-cycles, transitivity, and a transverse two-strand cusp.

After a triangular target shear, the other normalization coordinate has degree d with 3 not dividing d. At a type-6a cusp the two local meridians can be completed to an actual geometric three-meridian basis. Their product with the third meridian has cycle type (6,3). The coprime-support infinity theorem, with gcd(mu,s)=gcd(9,4)=1, forces that product raised to d to equal one. Thus 6 divides d, a contradiction.

Consequently (6a,6a) and (6a,6b), in either order, are excluded at every allowed cusp order, not just at a finite cutoff. This is the new source-global step.

## 4. The remaining pair is already excluded

Both cusps would have to be type 6b. SA8's independent review, sections 2 and 5, already proves the all-n obstruction: each associated six-sheeted T(2,n) link either is not a rational homology sphere or has finite H_1 whose order is divisible by three. The former contradicts the normalizer input. In the latter case the two distinct cusp points lie on the one missing prime (u=0). The componentwise discriminant-group injection into Q/Z cannot contain the direct sum of two finite groups whose orders are both divisible by three: its 3-torsion would not be cyclic. This is exactly the reviewed (6b,6b) exclusion; no extrapolation of an observed H_1 formula is made here.

This exhausts the two cusp types and proves SA9 at author level.

## 5. Consequence and what this does not close

The reviewed SA8 window says that a sole-active trigonal 4-cycle datum has mu in {8,9}. SA8 excludes mu=8; SA9 excludes mu=9. Thus the entire 4-cycle sector is excluded by this composition, subject to independent review of the new proof. The next recorded sole-active trigonal cases are mu=10 (5-cycle or 3+2) and higher. General R7, R6, and Row 8c are unchanged.

This is a scoped covering bypass, not a proof that universal T1/T2/T3 is easier than Row 8c. In particular, the older 19-type R1 crosswalk is not a replacement for the current residual map, and successful finite exclusions do not produce universal global generation.

## 6. Exact checks and review handoff

The mathematical proof of the new infinity and cycle-splicing lemmas is not computational. The supplemental Python checker and separately written C++ oracle were actually run:

- Python: all 51,840 transitive triples with first 4-cycle fixed; 108 simultaneous-conjugacy classes; four Hurwitz orbits of sizes 36,28,16,28. Only the (6,3) orbit contains a type-6a adjacent pair; it has no rotation-fixed conjugacy class. All 108 centralizers and full-twist identities checked.
- C++: direct alternating-length-three cusp relation, with no Hurwitz quotient or canonicalization; 40 type-6a pairs and 1,440 transitive completions. Every boundary product has type (6,3). Among powers 1 through 18, only the 18th rotation power fixes these triples.
- Dropped-hypothesis controls retain nontrivial examples when transitivity or coprime support is removed. A genuine abstract 6a triple remains compatible with a degree divisible by three.

These are exact integer/permutation calculations by two implementations, not two independent proof reviews. Logs and code accompany this file. The reviewer should check, in order: the monic affine van Kampen adapter; beta_infinity^3=z^d after the actual target shear; completion of the two cusp meridians to one geometric basis; cycle splicing; and the unchanged SA8 all-n (6b,6b) consumer. No authoritative PLAN or proof-graph status was changed by the author.
