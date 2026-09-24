# All odd-degree quartic A4+2A2 marked complements

24 September 2026. AUTHOR-PROOF; independent review required.
Base 0b862621ee7170f9d0aeea7563ea7fd64f404f31. Mode REPAIR.
This removes the fixed degree and fixed coefficient hypotheses of the
reviewed quartic (4,17) anchor. It does not admit arbitrary Keller sources.

## Theorem and exact carrier

Let s>=17 be odd, p,q in C[t], deg(p)=4, deg(q)=s. Suppose p' has three
simple roots, and their images are three distinct isolated unibranch
singularities of types A4,A2,A2. Suppose every other finite singularity of
C=(p,q)(A1) is an ordinary node. Then in one based full-complement frame,
G=pi1(C² minus C) has four positive meridians g1,...,g4 with

    K_A2,1=<g1,g2>, K_A4=<g2,g3>, K_A2,2=<g3,g4>,
    G=<g1,g2,g3,g4>.                                    (1)

The cusp labels may be exchanged between the two A2 points. The assertion
concerns the actual inclusions of the three local groups, with compatible
whiskers; it is stronger than an abstract group isomorphism. Consequently,
every transitive finite G-action on mu>1 letters satisfies

    sum_i (|supp K_i|-w) >= mu-w,                       (2)

where w is the support size of a positive meridian.
Distinct critical VALUES of p are not required: the plane cusp points must
be distinct. This distinction is essential for the real anchor used below.

## 1. One irreducible coefficient space, not arbitrary equisingular moduli

Label the critical parameters c1,c2,c3, with c2 carrying A4. Write

    p'=a(t-c1)(t-c2)(t-c3), a!=0,
    p(0)=b, q'=p'H, q(0)=d, n=deg H=s-4.

Divisibility of q' by p' follows at every stated cusp: both derivatives
vanish there and the roots of p' are simple. Conversely these formulas
produce all candidate parametrizations with cusp parameters ci.

To identify the exact cusp equations, put u=t-ci and expand

    p-p(ci)=k u²+l u³+m u4, k!=0,
    H=h0+h1 u+h2 u²+h3 u³+... .

Subtract h0(p-p(ci)) from q-q(ci). Its cubic coefficient is 2k h1/3,
so the germ is A2 precisely when H'(ci)!=0. If h1=0, the result starts
(k h2/2)u4+(2k h3+3l h2)u5/5. Subtract also
[h2/(2k)](p-p(ci))². The remaining first possible term is

    (2/5)(k h3-l h2)u5.                                (3)

Changing to the Morse coordinate for p preserves this nonzero leading
order. Thus the germ is exactly A4 when

    H'(ci)=0,
    p''(ci)H'''(ci)-p'''(ci)H''(ci)!=0.                 (4)

There are no hidden even-jet constraints; the subtracted functions are
analytic functions of the first coordinate, legitimate local cusp tests.

Our ambient parameter space V_s is therefore given explicitly by distinct
c1,c2,c3, nonzero a, arbitrary b,d, and

    H=h0 + sum_{j=2}^n h_j(t-c2)^j, h_n!=0.

It is a product of open subsets of affine spaces and affine spaces, hence
smooth and irreducible. Requiring H'(c1),H'(c3)!=0 and the second condition
in (4) is Zariski open. This construction includes every curve in the
claim, after choosing labels; it does not require affine normalization of
three arbitrary critical points to -1,0,1.

Inside V_s further require distinct plane cusp images, no extra
normalization preimage at a cusp, and precisely transverse double collisions
elsewhere. Call this locus U_s. It is Zariski open. The incidence equations
are equal-image equations, triple-image equations, and zero determinant
of the two tangent vectors. They are algebraic; the excluded diagonals and
critical parameters are treated by the fixed cusp expansions (3)-(4).
A residual collision cannot approach a critical diagonal while its fixed
first odd coefficient stays nonzero: in the two local p-sheets, their
q-difference is the fixed odd power times a unit, uniformly near that germ.
Thus removing the prescribed cusp diagonal factors introduces no hidden
boundary within the exact-cusp locus.

There is also no boundary at infinity. In a compact coefficient
neighbourhood with a and h_n bounded away from zero, the four roots of
p(t)=x satisfy t_j=(4x/a)^(1/4)(omega_j+O(|x|^(-1/4))). Their q-values
have distinct leading terms proportional to omega_j^s because gcd(4,s)=1.
Hence no equal-image collision can escape to infinity there. Compactifying
the finite-type incidence and using these two boundary checks shows its
bad projection is closed within the exact-cusp locus. This proves the
claimed Zariski openness, not merely a numerical or real-open condition.

Every parametrization is finite because p is polynomial of positive degree,
and birational because the function-field degree divides gcd(4,s)=1.
The explicit real construction below proves U_s nonempty. A nonempty
Zariski open subset of the irreducible smooth V_s is path connected over C.
Thus any given member can be joined inside U_s to that real member. This
argument concerns the displayed coefficient space, not a claim that general
equisingular moduli spaces are connected.

## 2. Real nodal anchors at every odd s>=17

Fix

    p0=t4-2t², q0=4t7/7-4t5/5,
    R=t6(t-1)^4(t+1)^4, q_h=q0+R h, deg h<=s-14.

At t=0, q0 has leading term -4t5/5 and p0=-2t²+O(t4), giving A4.
At t=±1, q0'=p0' t³ and (t³)'=3, giving A2. R preserves the jets
through order five at zero and through order three at ±1, so all three
analytic types persist. The outer cusp values are the distinct fixed
numbers q0(-1)=8/35 and q0(1)=-8/35, although both have x=-1.

On the smooth one-dimensional ordered collision locus

    X={(t,z):p0(t)=p0(z), t!=z, p0'(t)p0'(z)!=0},

a nontransverse collision imposes

    q_h(t)-q_h(z)=0,
    q_h'(t)/p0'(t)-q_h'(z)/p0'(z)=0.                   (5)

At each pair these are two independent affine linear conditions on h:
degree-three Hermite interpolation prescribes h(t),h'(t),h(z),h'(z)
arbitrarily, and multiplication by R gives invertible first-jet maps at
these regular points. Since s-14>=3, the required polynomials are allowed.
The bad incidence has dimension at most dim(H)-1, so its projection has
proper Zariski closure in H=C[t]_(<=s-14).

An ordered triple of distinct regular points with equal p0-value also
varies in dimension one. Equal q_h-values impose two independent conditions
by degree-two value interpolation, so a generic h avoids all triple images.
The only remaining possible extra cusp preimages are the regular points
±sqrt(2) over p0(0)=0; avoiding q_h(±sqrt(2))=q0(0) removes two proper
hyperplanes. The other cusp fibre p0=-1 consists just of ±1, whose images
are already distinct and fixed. Regular-pair collisions in a critical
x-fibre are included in (5). No other singular branches exist, since p0'
is nonzero away from 0,±1.

Finally require the leading coefficient of h to be nonzero. Intersecting
these finitely many dense open conditions gives a nonempty Zariski open
set defined over R. Its real points are nonempty because R^dim(H) is
Zariski dense. Choose one. Then deg(q_h)=s and (p0,q_h) lies in U_s.
This is an existence proof by exact jet surjectivity, with no bounded scan.
Coincident outer critical x-values cause no exception: their plane cusp
images are fixed and separate, and the regular collision incidences are
unchanged. This is the needed scoped extension of the reviewed quartic
Hermite theorem, whose stated hypothesis used distinct critical values.

## 3. The real anchor supplies the full marked frame

For -1<x<0 the four normalization roots of p0(t)=x are real, ordered
-b,-a,a,b with a²=1-sqrt(1+x), b²=1+sqrt(1+x). Since q_h is real, all
four vertical punctures are real. Every corridor collision is a node.
Exactly two punctures meet there, and a disk containing just that pair
supports its open half-twist detour; the other two punctures and their
stems are fixed. With normalization labels, the Hurwitz move only conjugates
one branch meridian by its partner. The ACTUAL node relation in G makes
this conjugation trivial. Simultaneous nodes use disjoint pair disks,
so their detours commute. Induction fixes one labelled frame throughout
the corridor.

At x=-1 the two separate cusp disks acquire the pairs (g1,g2) and (g3,g4).
At x=0 the middle cusp acquires (g2,g3). These are actual based local-group
images, transported through the SAME corridor. Affine van Kampen supplies
surjectivity of the generic four-punctured fibre onto G: bounded x bounds
t and q_h(t), so there is no finite-base escape. Thus (1) holds. This is
exactly the geometric argument independently reviewed for the explicit
(4,17) anchor; none of its steps used those coefficients or degree 17.
Off-corridor node relations are retained in G and do not invalidate the
already established equalities or fibre generation.

## 4. Transport the whole marked plane pair, including infinity

Take a piecewise smooth path in U_s from the given member to the real anchor.
Over this compact interval label the nodes and the three cusps continuously.
Their number is locally constant by the same noncollision and no-escape
argument used above. Each finite germ has constant embedded type A4, A2,
or node. At infinity the projective parametrization has one branch with
orders (s-4,s); gcd(s-4,s)=1 gives a single fixed Puiseux pair. The line at
infinity has constant intersection multiplicity s with that branch. Both
leading coefficients stay nonzero along the path.

The same sequence of point blowups simultaneously resolves the curve AND
the infinity line locally along the path. At each finite cusp the nonzero
characteristic coefficient fixes the resolution pattern; at infinity the
fixed coprime pair and the marked line do so. Centres are moving sections,
after following labels over small parameter intervals. Nodes separate by
one blowup. Shrink intervals so different centres do not collide. This
yields smooth proper resolved surfaces with a relative normal-crossing
divisor, whose labelled components and intersection strata are submersions.
Horizontal vector fields tangent to these strata give local trivializations;
patch over the path and descend the exceptional connected fibres under
blowdown. The resulting ambient homeomorphism of (P²,C union L_infinity)
preserves L_infinity and hence restricts to one of (C²,C).

This transports the positive meridians, local cusp group inclusions and
normal peripheral markings together. In particular every occurrence of
g2 or g3 in (1) comes from ONE transported element. It does not rely on
an abstract complement-group isomorphism or on a normalization branch tree.
The resolution/transport construction is the one used in reviewed C/258--260
and in the reviewed quartic anchor, with the fixed pair (s-4,s) here.

## 5. All-action inequality and source-qualified consequence

For a transitive action, put A_i=supp(K_i). Adjacent sets share the support
of g2 or g3, each of size w because all positive meridians of the irreducible
curve are conjugate. Their union is the whole letter set by (1), so

    mu <= sum_i |A_i|-2w = w+sum_i delta_i.

This proves (2) uniformly in s and in the action degree. If an actual plane
Keller source admits this curve as its complete irreducible ACTIVE support
under the reviewed saturated-source contract, that contract instead gives
mu-w-sum(delta_i)=1+u>0. Hence that admitted carrier is excluded. Inactive
decorations are permitted only as in the imported contract. The original
source action is transported; no deformed holomorphic Keller pair is asserted.

Closest controls remain the N1/F_s neighbourhood models and the dirty-basis
examples. The first lacks full-fibre generation and the real corridor
relations. The second uses incompatible connector bases; here all markings
are acquired through one corridor and one ambient transport. No new source
admission follows. Other cusp profiles, nonsimple quartic critical points,
the odd degree range below 17, multiple active components and JC2 remain open.
