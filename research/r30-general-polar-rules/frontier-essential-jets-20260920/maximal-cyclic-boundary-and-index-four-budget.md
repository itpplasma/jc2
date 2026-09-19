# Maximal cyclic boundary points and the index-four sheet bound

20 September 2026. **AUTHOR-PROOF; fresh independent review required.**
Read current main through 9b3ed338 and preserve the algebraic-root adapter
in the preceding commit. The local theorem below has explicit local
hypotheses. Its application to a hypothetical polynomial Keller source
uses the boundary classification, the same-source Euler budget, and SG04
at their recorded scopes. No unrestricted essential-jet exclusion is
claimed.

## 1. The source-global quantity being used

Use X=A2 subset Y --pi--> A2 for the ACTUAL finite normalization of a
polynomial Keller pair, of field degree N. For a missing component E_j,
write e_j for transverse ramification and f_j for the degree of
E_j -> D_j^nu. For q in E_j let

    d_q = local length of the finite pi-fiber at q,
    k_q = local degree of E_j -> D_j^nu at q,
    epsilon_q=d_q-e_j k_q >= 0.

The concurrent global Euler identity is

    N-1=sum_j e_j f_j+sum_(j,q) epsilon_q.               (1)

All sums refer to ONE source. In particular an exceptional local fiber
must be paid for in (1); it is not a freely chosen local fixture.
The same identity and the e=3 special case already occur in the historical
notes docs/normalization-boundary-budget.md and
 docs/cubic-ramification-and-residue-cover-bound.md. They are not claimed
as new discoveries here. The new derivation is the all-g maximal-quotient
local calculation and its coupling to (1), followed by the index-four
consequence.

For the current route use these files in this directory:

- `02-polynomialization-kummer-and-boundary-points.md`;
- `algebraic-root-realization-of-the-generic-chart.md`;
- `06-global-euler-missing-sheet-identity.md`.

Existing reviews are not promoted by these references. Formula (1) is
independently restated as an explicit hypothesis for every global
corollary below. The two distinct files numbered 06 are not interchangeable:
the Euler identity is not the g1 retained-curve countercontrol.

## 2. Local theorem at the largest allowed quotient order

Let g>=2 and e=g+1. Assume a normal surface germ (Y,q) is the cyclic
quotient 1/g(1,-1), with uniformizing cover (u,v) -> (Y,q), deck action

    (u,v) -> (zeta u,zeta^(-1)v),  zeta^g=1.

The reduced inverse image of a missing curve E is the smooth axis u=0.
Assume pi:(Y,q)->(A2,p) is finite, has no local ramification divisor
other than E, and its generic transverse index is e. Thus on the cover

    J(U,V)=u^g times an analytic unit,                   (2)

where U,V are the pulled-back target coordinates. They are invariant
analytic functions. Denote by d_q the local degree of pi, and by k_q the
curve degree from E to the normalization of its selected image branch.

**Theorem 1.** There is an integer r>=2 for which

    selected image branch has Puiseux pair (r,g r-1),
    k_q=1,
    d_q=g r,
    epsilon_q=g(r-1)-1.                                 (3)

In particular d_q>=2e-2 and epsilon_q>=e-2. This does not assert smoothness
of Y: q is precisely its cyclic quotient point.

### 2.1 An invariant target coordinate with a nodal quadratic part

For g>=3, every invariant monomial u^i v^j has i-j divisible by g.
All invariant terms of degree below g are powers of uv. If neither target
coordinate had a nonzero linear uv term, Jacobians between these powers
would vanish, while a pair involving a non-(uv) term would have order
strictly greater than g: its first possible degree is g, and the other
relevant term would have degree at least four. Two non-(uv) terms have
Jacobian order at least 2g-2>g. This contradicts (2). Thus a generic
linear target coordinate has quadratic part c uv, c!=0.

For g=2, (2) forces the quadratic parts U2,V2 to have Jacobian c u^2.
Write U2=A u^2+B uv+C v^2 and V2=D u^2+E0 uv+F0 v^2. The zero uv and
v^2 coefficients give AF0=CD and BF0=CE0; the nonzero u^2 coefficient
gives AE0-BD!=0. These equations imply C=F0=0. A generic linear
combination is u(alpha u+beta v), beta!=0, again a nondegenerate node.

Choose that generic target coordinate also nonconstant on the image of E.
These are compatible nonempty open conditions. Its two smooth factors can
be chosen as eigenfunctions of the cyclic action. After absorbing an
invariant unit into one factor, obtain exact analytic coordinates (a,b)
with

    U=a b,  (a,b)->(zeta a,zeta^(-1)b).

One factor is tangent to the lifted E. Label it a. The smooth lifted curve
has equation

    a=H(b),  H(b)=c b^ell+O(b^(ell+1)),
    c!=0, ell>=2, ell=-1 modulo g.                       (4)

H is not identically zero, because U was chosen nonconstant on E.
The congruence follows from H(zeta^(-1)b)=zeta H(b).

### 2.2 The first possible contact is obstructed by an Euler resonance

Equation (2) in these coordinates becomes

    (b partial_b-a partial_a)V=(a-H(b))^g A(a,b),
    A(0,0)!=0.                                          (5)

The Euler operator annihilates each diagonal monomial a^i b^i.
If ell=g-1, the lowest weighted part of the right side, with weights
wt(a)=ell and wt(b)=1, contains the nonzero diagonal term

    -g c A(0,0) a^(g-1)b^(g-1).

No analytic left side can have that coefficient. Therefore ell=g-1 is
impossible. For g=2 this candidate is ell=1 and is already forbidden by
ell>=2. In every case the congruence in (4) gives

    ell=g r-1 with an integer r>=2.                     (6)

This is a genuine local resonance calculation, not a valuation inequality
which ignores cancellation.

### 2.3 Exact finite length

Restrict (5) to the two coordinate axes, after subtracting the target
value. At b=0, V(a,0) has exact order g. At a=0, V(0,b) has exact order
g ell. Consequently

    I_0(ab,V)=g+g ell=g(ell+1).

The finite uniformizing cover has degree g. Local degrees multiply, so

    g d_q=g(ell+1),  d_q=ell+1=g r.                      (7)

No flatness of the quotient map itself is assumed. Equivalently compute
the generic local degrees of the two finite maps; the composite from the
smooth cover to the smooth target is finite flat.

### 2.4 Image-branch orders and the tangent degree

Subtract from V its convergent diagonal series in ab. This is an analytic
TARGET shear and leaves (5) unchanged. At weighted degree g ell, the
coefficient of V restricted to a=c b^ell is

    c^g A(0,0) S_g(ell),
    S_g(ell)=sum_(j=0)^g (-1)^j binom(g,j)/((ell+1)j-g).

It is nonzero. Indeed, set alpha=-g/(ell+1)=-1/r. The elementary partial
fraction identity gives

    S_g(ell)=g!/[(ell+1) alpha(alpha+1)...(alpha+g)].

None of the factors vanishes because r>=2. Thus the two target orders
on the covering curve are ell+1 and g ell. The quotient curve E has
parameter eta=b^g, so its target orders are

    r and ell=g r-1.

They are coprime. The degree k_q to the image normalization divides both
orders, hence equals one; these first orders give exactly one Puiseux pair.
Combining this with (7) proves all of (3). QED.

## 3. The local bound is sharp: an explicit compatible germ

Choose any g>=2, r>=2, ell=g r-1 and c!=0. Set

    U=a b,
    V=sum_(i=0)^g binom(g,i)(-c)^(g-i)
         *a^i*b^(ell(g-i))/(ell(g-i)-i).                  (8)

All denominators are nonzero. These are invariant polynomials for
(a,b)->(zeta a,zeta^(-1)b), and direct monomial differentiation gives

    J(U,V)=(a-c b^ell)^g.

The restrictions of V to the a- and b-axes have orders g and g ell,
so this is a finite germ and descends to the prescribed cyclic quotient.
For r=2 it attains d_q=2e-2 and epsilon_q=e-2.

This is a LOCAL QUOTIENT-SURFACE control. Deleting its critical curve does
not produce the original polynomial plane: the g-th power of its defining
function is an invertible nonconstant function on that open set. Thus it
validates the local calculation and prevents strengthening it by wishful
local exactness, but is not a Keller counterexample. The global theorem
below requires the actual source Euler budget and finite target cycle.

## 4. The same-source global consequence: N>=2e

Assume the actual Keller boundary classification and (1), and suppose some
missing E has a quotient point with order g=e-1>=2. Let its global
residue-cover degree be f. From (3), its contribution at that point gives

    N >= e f+(e-1)(r-1).                                (9)

For f>=2 or r>=3, this already implies N>=2e. The only smaller possibility
is f=1, r=2, N=2e-1. In that case equality in (1) forces E to be the ONLY
missing component, and every other exceptional correction to vanish.
The actual nonproper divisor then has one irreducible component D,
normalized by E=A1.

SG04's finite identification cycle forces D to have a finite self-
identification: at least two different normalization points map to the
same target p. Because f=1, these are two different points of E over p.
Each local pi-fiber length is at least e. Finite flatness therefore gives

    N >= e+e=2e,

contradicting N=2e-1. Consequently

    N >= 2e                                             (10)

for every actual missing component with maximal quotient order g=e-1.
This is a component restriction in ARBITRARY field degree and arbitrary
polynomial degrees. It does not say that every missing component has such
a singular point or such a quotient order.

The case g=2,e=3 is consistent with the historical e=3 quotient formulas
in docs/cubic-ramification-and-residue-cover-bound.md. The proof here
supplies the higher-g calculation explicitly; it does not claim historical
priority for either the local classification or its numerical consequence.

## 5. Every index-four missing component requires N>=8

**Theorem 2 (conditional global application).** Under the actual boundary
classification and Euler budget used above, a polynomial Keller map with
an index-four missing prime satisfies

    e_E=4 => N>=8.                                      (11)

Proof. Suppose N<8. Equation (1) forces the residue-cover degree of E to
be f=1. Its image D has at least missing weight four. It cannot have a
finite self-identification: two normalization preimages would consume at
least eight local sheets, exceeding N. The known nonproper-component
restriction says D is not isomorphic to A1. Since its normalization is A1
and is injective, D must have a singular individual branch. Let q in E
lie above one such branch.

By the root classification, the only possible nontrivial cyclic quotient
order on an e=4 component is g=3: gcd(g,4)=1 and g<4. Such a point is
already excluded for N<8 by (10). Therefore Y is smooth along E in the
putative remaining case.

At q, the Jacobian of pi is a local equation of the smooth E to power
three times a unit. If d(pi) has rank one, choose analytic coordinates
pi=(a,V(a,b)). Singularity of the selected image branch makes E tangent
to the kernel direction; write E={a=H(b)} with ord H=t>=2. Then

    V_b=(a-H(b))^3 times a unit,
    d_q=ord_b V(0,b)=3t+1>=7.

Here f=1 makes k_q=1. Thus (1) gives N-1>=4+(d_q-4)=d_q>=7, impossible
for N<8.

If d(pi) has rank zero, both coordinate germs have order at least two.
Since their Jacobian has order exactly three, at least one has order two.
If both have order two, their quadratic initial forms have zero Jacobian
(the actual determinant has no quadratic term). Two nonzero homogeneous
quadratics with zero Jacobian are proportional; subtract a linear target
multiple to increase one order to at least three. Thus the finite local
intersection multiplicity obeys

    d_q=I_q(U,V)>=2*3=6.

Again k_q=1. For N<=6 this already contradicts (1). For N=7 the budget
must be saturated by this single E and this single correction d_q-4=2.
There are then no other missing components. SG04 again forces a self-
identification of D, consuming at least eight sheets. Contradiction.
This proves (11). QED.

This removes index four from any still-investigated field-degree-six or
-seven configuration, once the explicitly cited upstream hypotheses are
certified. It is not a proof that N=6 or N=7 is impossible: other
ramification indices and boundary configurations remain.

## 6. Relevance to the current nonmonic positive jet

The example m=2,e=4,phi=z^(-3)+z in the monic-key packet has g=1, so its
normalizer is smooth along that missing component. Theorem 2 places any
actual Keller realization of that jet at field degree at least eight.
The preceding central-curve-collision note independently forces its
special horizontal degrees to be 1 or 3. These are different restrictions
on the SAME original source, not incompatible data taken from separate
controls. They do not eliminate the example for arbitrary N.

## 7. Evidence boundaries and review task

The local proof of Theorem 1 needs only its stated cyclic quotient,
ramification and finiteness hypotheses. The global applications need:

- the actual root-normalizer boundary classification, including disjoint
  affine-line components and g<e;
- the generic-to-algebraic chart adapter, where it is needed to apply that
  classification to every actual missing prime;
- the global Euler identity (1) and its nonnegative corrections;
- SG04's actual-nonproper finite cycle and no-A1-component input.

The finite local length argument, not a synthetic graph, pays for a
self-identification. Every assertion remains an author proof pending fresh
review. Do not turn the conditional applications into a final JC2 node.

No CAS, independent review, or full repository gate was executed for this
note. The finite compatible germ (8) is an explicit review control, not an
invented replay. Luna's mathematical review should check the invariant
quadratic argument, the ell=g-1 resonance, the partial-fraction coefficient,
and both uses of equality in the global budget. The generic g=n=1
positive-jet realization gap remains open.
