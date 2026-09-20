# The characteristic-two affine residual: exact global boundary profiles

20 September 2026. **AUTHOR-PROOF; independent review required.**
Continuation of note 02, written against main including
`026940669c59404eada11aaf00cdc66e621a85ff`.
The finite field F2 below labels a monodromy action. ALL polynomial sources
and finite maps remain over C, in characteristic zero.

## 1. Exact hypotheses

Use the SAME hypothetical polynomial Keller source and all four explicit
boundary/Euler/branch-cycle inputs of note 02. Assume its actual N-sheet
monodromy action is affine on F2^d, N=2^d>1. In addition use the reviewed
root-chart conclusion: for a missing prime of index e, the ambient
normalizer is smooth along it except possibly a cyclic quotient point of
order g, and g>1 implies g<e.

Note 02 has already proved that B, the entire BRANCH curve of the finite
normalizer, is irreducible; its generic inertia is an affine transvection;
all ramified missing primes have e=2; and there is no unramified missing
prime over B. Also

    sum_(e_j=2) f_j=N/4.                                (1)

The full NONPROPER curve D need not equal B. Missing primes whose images
are outside B have e=1 and must be counted.

The local corank-one theorem used below is already proved in
../frontier-essential-jets-20260920/smooth-boundary-morse-cost-and-heavy-components.md,
Section 2. It is credited, not claimed as a new local classification.
The new result is its global, all-component application to (1).

## 2. Rank-one normalization lemma, with the valid scope

If a finite holomorphic germ between smooth surfaces has critical divisor
(e-1)E, E smooth, and differential of rank ONE at q, then the induced
map E -> normalization of its selected image branch has local degree one.

If the image restriction is immersive, the local fiber length is e.
If its derivative vanishes, let m>=2 be the multiplicity of the image
branch. The exact local data are

    Puiseux pair (m,(e-1)m+1),
    local fiber length (e-1)m+1,
    normalization-map degree one,
    epsilon=(e-1)(m-1).                                (2)

For reference, choose a target coordinate a with da(q)!=0, write
E=(a-H(t)=0), ord(H)=m, and, after an analytic target shear, write the
second coordinate as

    V(a,t)=integral_0^t (a-H(s))^(e-1) A(a,s) ds,
    A(0,0)!=0.

On a=0 its first order is (e-1)m+1. On E it has the same order with
nonzero coefficient proportional to
integral_0^1(1-z^m)^(e-1) dz. Together with ord(H)=m, these coprime orders
prove (2). Finiteness rules out H identically zero. This includes all
higher analytic terms and units; it is not a finite-jet extrapolation.

## 3. Why indices one and two remove the rank-zero exception

For e=1 or 2, the root-chart bound makes g=1. Thus Y is smooth at EVERY
point of the corresponding missing E, and disjointness leaves no other
missing divisor through it.

For e=1, the finite-map Jacobian is a unit along E. The map is etale at
every point there; its restriction to E is immersive and the curve map
to image normalization is unramified.

For e=2 the Jacobian is a local equation of E times a unit. Rank zero at
q would put all first derivatives in the maximal ideal, hence their
2 by 2 determinant in its square. This contradicts the simple zero of
the Jacobian along the smooth E. The rank is therefore one everywhere
on E. Section 2 gives local normalization degree one at EVERY finite
point, even where the image has a cusp.

Each E=A1 maps finitely to the affine-line normalization of its image.
A nonconstant polynomial whose derivative never vanishes over C has
degree one. Consequently

    f_j=1 for EVERY missing component,                  (3)

both for the e=2 components over B and for all the e=1 components outside B.
No claim about arbitrary e>=3, rank-zero points, or quotient points is
inferred from this argument.

## 4. Two and only two remaining global numerical profiles

Put r=N/4, the number of ramified missing lines, and let u be the number
of unramified missing lines. In particular N>=4. All r ramified lines
map isomorphically to the SAME normalization B^nu=A1.

For t in B^nu let m_t be the multiplicity of its selected analytic image
branch. Only finitely many m_t differ from one. Define

    C=sum_(t in B^nu)(m_t-1).                            (4)

At the point of each ramified line corresponding to t, (2) with e=2 gives
local length m_t+1 and excess m_t-1. Therefore the total excess from all
ramified lines is r C. Every unramified missing line has zero excess by
etaleness. The SAME-source Euler identity gives EXACTLY

    4r-1=2r+u+r C,
    u=(2-C)r-1.                                         (5)

Since u>=0, the only possibilities are

    C=0, u=2r-1;   or   C=1, u=r-1.                     (6)

In the first profile every normalized branch of B is immersed. In the
second there is exactly one nonimmersed normalization point and its
branch is an ordinary cusp with Puiseux pair (2,3). All other branches
are immersed. These statements concern the branch normalization;
self-intersections and tangencies are still retained separately.

At any finite multibranch point of B, note 02 already saturates the full
fiber length by its two missing branch groups. Thus each of its branches
has multiplicity one, and the cusp in the second profile CANNOT be one
branch of a multibranch point. Every multibranch value of B is omitted
by the original map F. There are exactly two analytic branches there,
but transversality has not been proved and must not be assumed.

In both profiles Y is smooth everywhere: it is smooth on X=A2, and
Section 3 proves smoothness on all missing lines. All possible finite
normalizer singularities have therefore been eliminated in this affine
monodromy residual, rather than left as uncounted exceptions.

## 5. Genuine exclusions and remaining source requirement

**Theorem.** Under these explicit source-package hypotheses, for N>=8 a
hypothetical characteristic-two affine Keller map MUST have additional
unramified missing lines; indeed

    u>=N/4-1>0.

In particular, no affine monodromy action with N>=8 is possible when every
missing divisor is ramified. Combined with note 02, the all-ramified
boundary sector is excluded for all odd affine actions and all F2 affine
actions of degree at least eight.

The numerical N=4 corner is not disposed of by this argument: it leaves
(C,u)=(0,1) or (1,0). No external low-sheet theorem is silently imported
here. For any d, an independent surjectivity result would exclude these
actions by the omitted-value conclusion of note 02.

For N>=8 the next exact implication is no longer an arbitrary boundary
classification. It is exclusion or realization of one of the TWO profiles
(6), with its unramified E_j, the same rational image B, the omitted
self-identification values, and the complete polynomial source. Neither
u>=r-1 nor the e=1 lines alone are a contradiction.

## 6. Correction to the scope of the concurrent boundary-rigidity argument

The separate author note
../frontier-survivor-gluing-20260919/183-m2-boundary-map-rigidity.md
(and its review) must not be used to replace Section 2 by the assertion
that smooth ambient boundary points always have immersed image branches.
That proposed intermediate assertion has an exact polynomial falsifier:

    U=s+t^2,   V=s t+(2/3)t^3,
    J_(s,t)(U,V)=s.                                     (7)

The map is finite of degree three: t satisfies

    t^3-3Ut+3V=0,   s=U-t^2.

Its only critical divisor is the smooth line E=(s=0). The source is
smooth even at (0,0), but the boundary map

    t -> (t^2,(2/3)t^3)

has an ordinary cusp there. Deleting E gives an etale map on A1 times
G_m, NOT on A2. Thus this is a precise falsifier of the LOCAL
smoothness-to-immersivity step, not a Keller counterexample or a
refutation of a stronger theorem actually using the full polynomial
Keller source. Its normalization degree is one, so it does not refute
that separate conclusion either.

The error in the proposed local proof is extending the parameter on the
normalization of a singular target branch to a regular target surface
coordinate. Such an extension is unavailable at a cusp. No ambient
coordinate change makes a cuspidal branch a smooth coordinate divisor.

For rank-one points, Section 2 supplies the correct replacement, including
the cusp case. At arbitrary rank-zero points the claimed normalization
rigidity/power-map conclusion of note 183 still needs a separate proof;
this note neither asserts that conclusion is false nor consumes it.
Existing review files are preserved. This correction identifies an
explicit invalid intermediate assertion and the exact retained scope.

## 7. Controls and verification boundary

Equation (7) is the e=2,m=2 instance of the existing all-index rank-one
controls, not a newly claimed singularity family. It verifies the values
d=3, ell=1 and epsilon=1 while disproving the immersed-image shortcut.
Automorphisms have no boundary. The full finite nodal nonmonic control
has retained critical ramification and therefore fails the Keller Euler
identity used in (5). The formal cusp controls do not supply the complete
finite polynomial source or the global number u.

No computation of bounded monodromy groups, no unspecified singularity
stratum, and no target-infinity assumption is used in deriving (5)--(6).
The global identities are affine finite-map statements, while their
reviewed source adapters keep their original dependencies. The unresolved
polynomial realization/infinity information is not declared solved.

Independent review should check (3) at all points, the source-rank-zero
exclusion for e=2, the multiplication by r in the cusp contribution, the
unramified missing components in (5), and the N=4 exception. No new
independent review or full integration gate is claimed by this author.
