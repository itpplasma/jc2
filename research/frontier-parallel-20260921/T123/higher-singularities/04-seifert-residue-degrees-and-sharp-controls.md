# Missing residue degrees and sharp higher-singularity controls

21 September 2026. DISCOVER / AUTHOR-PROOF plus exact bounded controls.
Fresh independent review is required. Source checkpoint: main@a67b1bd9.
No other controller changed the source-boundary inputs in this interval.
This packet is independent of the ordinary B_n representation theorem.

## 1. From the central fibre to missing residue degrees

Use packets 01--02's actual finite normalization pi:Y->C^2 and smooth
etale source X=Y\M. Assume T1 and chi(X)=1. In addition suppose the WHOLE
actual link exterior E at target infinity has an orientable Seifert
fibration, its actual inclusion surjects onto G=pi_1(C^2\D), and its
oriented regular fibre h maps into every component peripheral group.
The word WHOLE is essential: a fibre of one piece of a graph manifold
need not be central in G.

The retained-deck theorem in T123/04 gives rho(h)=1. Its short proof is
recalled to expose the precise hypotheses. Centrality in pi_1(E) and
surjectivity to G make rho(h) commute with the transitive sheet action.
Its membership in every peripheral group preserves every retained set.
Every retained-label-preserving deck transformation acts freely on the
sheets, on their invariant subsets, and on each actual retained local
fixed-sheet fibre count. Its group order divides the exact stratified
Euler characteristic chi(X). Since that integer is 1, the group is trivial.
No source filling slope or boundary-group triviality is used.

Fix the actual torus T_i around the end of a target component D_i. Choose
an oriented meridian m and a longitudinal section ell projecting once to
the normalization end. Write the Seifert fibre on this torus as

    h=m^a ell^k.                                           (1)

This is a statement in the ACTUAL torus group; k is a winding number,
not an assumed target zero-framing. A change of longitudinal section
ell -> ell*m^s changes a but not k.

On a connected orbit of the lifted torus cover, let e be the length of a
meridian cycle and f the number of such cycles. All lengths agree because
the two torus generators commute. The induced ell-action on the set of
meridian cycles is a transitive f-cycle. Equation rho(h)=1 implies

    f divides k.                                          (2)

This also follows by projecting the covering sublattice of Z^2 to the
longitudinal factor. If k=0 the divisibility has no content.

For a missing prime M_j over D_i, packet 01 gives one infinity place and
normalization A^1. If D_i also has normalization A^1, its normalized map
is a finite polynomial map of degree f_j. Its unique infinity place has
ramification index f_j. The torus cover attached to that place has exactly
f_j meridian cycles: these are the sheets of the normalized curve above a
nearby point of its end; the normal ramification contributes the cycle
length e_j separately. Thus (2) gives the global conclusion

    f_j divides |k_i| for every missing prime over D_i.     (3)

In particular, if |k_i|=1, every f_j=1. The two affine normalizations are
then isomorphic, and each finite local tangential degree in packet 01 is
one. At such a missing point

    |O_y|=e_j+r_y,
    Delta_p=sum_(missing y over p)(|O_y|-e_j).              (4)

This is a statement about the residue degree of a missing prime over its
target component, NOT about the coordinate-degree multiplier m' in Chau's
parametrization. It does not establish m'=1. It also does not make a
singular missing prime smooth.

## 2. Where unit winding is available

For an actual torus-knot exterior at infinity, the usual Seifert fibre on
its boundary has slope pq*meridian+preferred_longitude. Thus its winding
around the knot is one. Replacing the preferred longitude by a section of
the actual normal circle bundle changes only the meridional coefficient.
The same unit-winding conclusion holds for boundary components obtained by
removing regular fibres of the S3 Seifert fibration, provided that is the
actual link identification.

This topological statement uses the standard orbit description
 (z1,z2) -> (exp(ip*t)z1,exp(iq*t)z2) on S3; a nearby regular orbit travels
once along the core knot while rotating in its normal disc. Its exact
meridional coefficient is not needed for (3). The Seifert and peripheral
conventions are the ones already isolated in T123/01--04 and C/65.

For an iterated cable or a multi-piece graph-manifold exterior, neither
centrality in G nor unit winding follows from knowing one constituent
piece. Such applications remain open unless the whole-exterior hypotheses
are independently supplied. Also, verifying an abstract relation u^p=v^q
alone does not identify the actual exterior inclusion or its boundary tori.

## 3. A singular-branch defect can be arbitrarily large

For every n>=3 consider the FINITE polynomial map

    F_n(x,y)=(x, y^n+x*y).

It has degree n and Jacobian J_n=x+n*y^(n-1). Its critical curve
 M={J_n=0} is a smooth A1, and its discriminant has primitive normalization

    D: t -> (-n*t^(n-1), -(n-1)*t^n).

A reduced discriminant equation, up to a nonzero scalar, is

    h(u,v)=(n-1)^(n-1)*u^n+n^n*v^(n-1).

The restriction X=C2\M -> C2 is etale, but X is C* x C via coordinates
 (J_n,y). Thus pi_1(X)=Z and chi(X)=0. This is NOT a Keller counterexample.
It is an actual finite-normalization/local-retention control.

The generic normal ramification of M is two: the derivative of y^n+x*y
has one simple zero at a general point of M. The normalized map M->D has
degree one. Consequently the generic missing degree is 2, and retained
degree is n-2.

The fibre over the origin consists of the origin in M, so it supplies no
X-point. There is one local degree-n orbit and one missing analytic branch.
Hence packet 01's exact formula gives

    Delta_origin=n-2,
    Lambda=2+(n-2)=n=mu,
    chi(X)=mu-Lambda=0.                                  (5)

This proves that smoothness and unibranchness of M, even together with a
unit missing residue degree, do NOT make the higher-singularity defect zero.
Nor do they make the local singular-branch group abelian.

For an exact all-n check of the retained branches, put x=alpha*y^(n-1).
The coefficient polynomial of h(F_n) is

    g(alpha)=(n-1)^(n-1)*alpha^n+n^n*(1+alpha)^(n-1).

Its only repeated root is alpha=-n, of multiplicity exactly two. Indeed

    n*g-alpha*g'=n^n*(1+alpha)^(n-2)*(n+alpha),

and g(-1)!=0; direct differentiation at -n shows multiplicity two.
Thus h(F_n) is J_n^2 times n-2 distinct retained curve equations
 x-alpha_j*y^(n-1), with alpha_j different from 0,-1,-n. Each retained
curve maps with normalized degree one to D and loses only its origin in X.
The n-2 lost retained sheets are exactly (5). SymPy checks n=3,...,12 in
check_higher_singularities.py; the identity above is the all-degree proof.

## 4. The new numerical constraints still do not prove the root

Here is an explicit local-action/ledger control with mu=5, missing degree
m=2 and retained degree d=3. At a two-branch smooth collision take the
meridian permutations

    a=(01), b=(23) on {0,1,2,3,4}.

Their retained sets are their fixed sets; the local orbits have sizes 2,2,1.
It has n_node=1, Delta_node=0 and satisfies missing-branch separation.

At an intrinsically singular (3,4) branch take

    u=(012), v=(0123), u^3=v^4=1,
    meridian=u^-1*v=(23),

with the fifth sheet fixed. This is a representation of the local torus-knot
group, with local orbits of sizes 4 and 1. Its retained meridian set has
three sheets; the local source count is the singleton, and Delta=2.
The orientation of the meridian is immaterial to fixed sets here; its
abelianization winding is -1 since -4+3=-1.

The combined numerical ledger has

    mu-m-Delta=5-2-2=1,

and satisfies the local capacity inequalities. Additional smooth collision
points with the same local counts do not change this equation. This is
NOT an actual global G-action, not an algebraic source, and not a T1/T3
survivor. It is an exact control against claiming that the collected Euler
identity and local branch separation ALONE are contradictory.

A genuine proof must obstruct the global realization or show a failure of
T1 or the actual T3 gluing. It cannot simply discard Delta or add independent
copies of the same global defect at each target collision.

## 5. Current terminal gap and review contract

The general Euler formula now covers every finite analytic singularity.
The immersed irreducible source class is excluded at author scope by packet
03. The smooth-branch reducible class is excluded when the full Orevkov
quotient condition of packet 02 is independently verified. Formula (3)
adds an end-topological residue-degree restriction when the whole exterior
has the specified Seifert structure.

What is NOT established is a universal contradiction for intrinsically
singular branches combined with global component/collision data, especially
with multi-piece infinity. The remaining sufficient target Lambda>=mu under
T1 and the actual hypotheses remains unproved. All four packets require
fresh independent source-applicability review before promotion.

Proposed node T123_SEIFERT_MISSING_RESIDUE_DEGREE is AUTHOR-PROOF: it depends
on retained-deck divisibility, actual exterior surjectivity, torus/peripheral
identification and the missing-prime one-place statement. Its conclusion is
f_j | k_i, not a universal properness theorem. Checkers certify the finite
permutation/divisibility identities and the displayed control families only.
