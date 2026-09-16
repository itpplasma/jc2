# Actual-source constraints: tangent exits, finite clusters, and divisor classes

2026-09-16. AUTHOR-PROOF, independent review pending. These results retain the
actual polynomial source when stated for a Keller pair. None proves JC2.
No novelty claim is made for the standard class-group localization argument.

## 1. Positive finite exits can be forced by the stipulated marking itself

This is a CONDITIONAL CONSTRUCTION on an ACTUAL polynomial Keller map,
not an assertion that a nonproper Keller map exists.

**Tangent-exit lemma.** Suppose an actual polynomial Keller pair has a boundary
component E mapping onto a nonlinear finite curve C. Choose a general point
b of C where C is smooth and a point of E above b where E->C is unramified.
Assume the chosen point avoids the other boundary components and the other
components of the reduced finite-image divisor d. After an invertible affine
change of target coordinates taking Q=0 to the tangent line of C at b, every
point-blowup resolution retaining E and making the coordinate-zero support
SNC has a positive finite-contracted attachment over that point of E.

**Proof.** Choose the other target coordinate P to be a local parameter t
on C (adding a nonzero constant is harmless). In analytic source coordinates
u,t at the selected point, absorb a unit in the transverse parameter and write

    E={u=0}, Q=gamma(t)+u^e,
    gamma(t)=c*t^ell+..., c!=0, ell>=2,
    G=d(P,Q)=u^e*unit, a_E=m_E=e.                    (1)

Here e>=1 is the actual transverse ramification. The local form follows
from smoothness of C, generic separability along E, and the finite-image
Jacobian order; it does not assume a global algebraic root. A nonlinear
irreducible plane curve has finite tangent contact at a general smooth point.

The support of E together with Q=0 is not SNC: for e=1 the strict Q-zero curve
is tangent to E, and for e>=2 its equation has no linear term and its branches
cannot form an SNC union with E. Therefore the first smooth-point blowup is
forced. There is no strict G-zero branch through this point other than E,
so its exceptional B has

    a_B=e+1, m_B=e, b_B:=a_B-m_B=1.                  (2)

All further blowups above this point map to the same finite target point b.
As long as further resolution is needed at the intersection with E, it blows
up the node between E (b_E=0) and its current neighbor (b=1). No strict
G-zero branch is present there. P2's exact pullback formula gives

    b_new=b_E+b_neighbor=1.

Blowups elsewhere do not change the labels of the neighbor of E. Thus after
resolution the attachment adjacent to E over this point still has b=1 and
is contracted to the finite point b. All target coordinate changes are
polynomial automorphisms; they preserve the everywhere-etale polynomial
hypothesis. QED.

This does NOT disprove the desired exclusion for actual Keller maps: the
existence of the initial E remains unproved. It shows that the requested
exclusion is already a genuinely global exclusion of finite-image components,
not a local assertion that positive finite attachments are inconsistent with
an etale frame. In particular, requiring simultaneous P/Q-zero SNC can CREATE
the attachment one proposes to rule out. Note 01 realizes e=ell=2 explicitly.

## 2. A finite-cluster maximum principle with its sharp missing hypothesis

Return to a fixed P2-adapted model X of an actual polynomial Keller pair.
Let T be a maximal connected collection of boundary curves contracted to a
single FINITE target point b lying on d=0. Suppose T has a boundary neighbor
outside T. Every such neighbor is noncontracted: another contracted neighbor
would have the same image and belong to T. It cannot map to an infinity curve,
since it meets the finite fibre. Therefore it maps onto a finite image curve,
and completeness/reducedness of d gives a=m on every external neighbor.

Let M be the intersection matrix on T. It is negative definite. Indeed the
complete source lattice has signature (1,N), while L=phi^*O(1,1) satisfies
L^2=2*deg(phi)>0 and L.B=0 for every B in T. The boundary classes are linearly
independent. Elementary linear algebra in this signature makes their restricted
matrix negative definite. This does not assign negative definiteness to the
complete boundary.

For i in T write b_i=a_i-m_i, c_i for the total affine strict G-zero
intersection count, and o_i for the number of boundary neighbors outside T.
Subtracting the FULL fibre equation from adjunction gives

    M b = (val_D(B_i)-2+c_i)_i.

Consequently, with 1 denoting the all-one vector,

    M(b-1)=(-2-B_i^2+o_i+c_i)_i.                   (3)

**Finite-cluster lemma.** If every B_i in T has B_i^2<=-2, then b_i<=0
for every i. In particular, a positive finite-contracted exit requires some
(-1)-curve in its connected finite contracted cluster.

**Proof.** Under the self-intersection hypothesis the right side of (3) is
nonnegative and at least one entry is positive, since some o_i>0. A connected
negative-definite matrix with nonnegative off-diagonal entries has inverse
strictly negative entrywise. For example write -M=sI-A with A nonnegative and
s sufficiently large; positive definiteness makes its convergent inverse
Neumann series nonnegative, and graph connectivity makes it strictly positive.
Thus b_i-1<0 for all i. The labels b_i are INTEGERS, so b_i<=0. QED.

The hypothesis cannot be dropped: note 01's finite leaf B0 has M=[-1],
(a,m)=(3,2), o=1,c=0 and b=1. It is forced by the coordinate-zero marking.
It may not be contracted away while preserving that marking. This lemma is
therefore NOT a renewed claim that minimality eliminates every positive exit.
It is also not an infinity-cluster theorem; external values a=m were essential.

## 3. The original finite normalization has a rigid missing-divisor basis

Let now U=Spec C[x,y] be the full actual source and let Y be the normalization
of C[P,Q] in the ORIGINAL L=C(x,y). The polynomial map is quasi-finite and
separated. Zariski's Main Theorem identifies U with an open subscheme of Y;
normalization is finite here because the base is a finitely generated complex
algebra. This is the original-field finite normalization, not an auxiliary
cover or a substitute Poisson surface.

Let D_1,...,D_s be the codimension-one components of Y\U. Then

    Cl(Y) = direct-sum_(i=1)^s Z [D_i].             (4)

**Proof of generation.** Restrict any Weil divisor W to U. Since C[x,y] is a
UFD, W|U is the divisor of a rational function f in L*. The divisor
W-div_Y(f) is supported on the D_i. Missing codimension-two points do not
contribute Weil divisors.

**Proof of independence.** If sum n_i D_i=div_Y(f), restriction to U has
zero divisor. The rational functions f and f^-1 have no pole along any
height-one prime of the normal affine plane. They are both in C[x,y], so
f is a nonzero constant. Its divisor on Y is zero, and every n_i is zero.
This proves (4). QED.

In particular no nonzero integer combination of the missing prime divisors
can be principal, and no individual missing class can be torsion. This is a
necessary realization condition that uses BOTH the factoriality and the
constant unit group of the ACTUAL polynomial plane. It is invisible to the
local differential equation and to an abstract decorated boundary tree.

For a broader diagnostic, the exact unit/divisor portion of localization is

    O(Y)^* -> O(U)^* -> direct-sum Z D_i -> Cl(Y) -> Cl(U) -> 0.

For U=A2 its middle unit obstruction vanishes and Cl(U)=0, giving (4).
For the cylinder in note 01 the nonconstant unit u is precisely what destroys
independence.

## 4. Why the exact model cannot be relabelled into the original plane

In note 01, Y=Spec C[u,w] is already the finite normalization of the target
in the model's field, and the missing divisor is E={u=0}. It is PRINCIPAL:

    E=div_Y(u), Cl(Y)=0.

The actual open source used there is V=D(u), where u is a nonconstant unit.
It cannot be isomorphic to A2, whose units are constants. Thus even abandoning
the particular rational x,y formulas does not repair the model by a new
coordinate naming. Its finite poles of orders 6 and 8 are an explicit
manifestation of this global source mismatch.

This is an exact failure of the original-source realization condition, not
an assertion that the local attachment is numerically impossible. A future
countermodel intended to survive the ACTUAL source contract must satisfy (4),
as well as polynomiality of its coordinates. No such model is produced here.

## 5. Canonical-class diagnostic and the unsupplied implication

If e_i is the transverse ramification index along a missing divisor D_i,
the pullback of the target form dP wedge dQ defines the canonical Weil divisor

    K_Y=sum_i (e_i-1) D_i.                          (5)

There are no other components: the map is etale on U. The equality is checked
at the smooth codimension-one points of the normal Y, in characteristic zero.
Together with (4), this means that a torsion canonical CLASS would force every
e_i=1. Purity for a finite map from normal Y to the regular plane would then
make Y->A2 etale; its connected finite analytic covering of C^2 has degree one.
The banked original-degree-one consumer would supply all four polynomial
inverse identities.

Neither torsion of K_Y nor a nonzero principal relation among the D_i is
proved by the contracted-attachment equations. Equation (5) is a diagnostic,
NOT a claim that the rational form makes its canonical divisor principal.
A rational top form defines a canonical divisor; it need not trivialize the
canonical sheaf everywhere. Confusing those statements would falsely close
this argument.

The exact unresolved step is to extract a forbidden global divisor relation,
a finite affine pole of P or Q, or another original-source contradiction from
EVERY surviving attachment configuration. The finite-cluster lemma and the
local model do not supply that step.

## Primary background checked for this note

- Stacks Project, Zariski's Main Theorem, tag 02LQ, especially Lemma 37.43.2:
  https://stacks.math.columbia.edu/tag/02LQ
- Stacks Project, Weil divisors and class group, tag 0BE0:
  https://stacks.math.columbia.edu/tag/0BE0
- Stacks Project, purity of branch locus, tag 0BMB:
  https://stacks.math.columbia.edu/tag/0BMB

The linear algebra, class-group localization proof, and tangent-exit construction
are written out above. The checker supplies exact local and lattice regressions,
not a proof of the unsupplied global implication or a formalization of these
geometric arguments.
