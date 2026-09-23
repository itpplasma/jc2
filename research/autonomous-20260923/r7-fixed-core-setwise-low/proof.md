# R7: local tube data do not preserve the common fixed core

23 September 2026. AUTHOR-PROOF, awaiting independent review.

## Exact question and scope

For an actual plane Keller map retain its full finite normalizer Y, the
saturated etale open U, the original marked plane, one generic sheet set
Omega, and all based stems. The reviewed multi-active fixed-core theorem
constructs H from componentwise tube-based branch factors, with

    S = Fix(H),     |S| >= 1+u,
    sum_i w_i + sum_(q,beta) delta_(q,beta) = mu-1-u.       (1)

Since active monodromy is nontrivial, S is proper. The proposed weaker
producer is that an unacquired cross-branch connector preserves S
SETWISE, although it need not belong to H. If EVERY generator still
needed for global monodromy preserves this same S, transitivity is
impossible. Preservation by just the first connector does not suffice
unless it is the last missing generator. Nor may S silently be replaced
by Fix(<H,connector>): setwise action can remove pointwise fixed sheets.

The cheapest falsifier asks whether the local normalizer, disjoint
branch factors, lawful normal-tube longitudes, coherent frame changes,
and the exact scalar values in (1) force setwise preservation.

**Result.** They do not. Sections 1--3 realize failure on a genuine
neighborhood of two explicit polynomial curves, with a connected smooth
finite analytic normalizer over that neighborhood. Section 4 supplies
the compatible scalar Euler ledger but explicitly does NOT identify
this local normalizer with a global saturated Keller normalizer. Its
cover does not extend to the full target plane. Thus the result retires
only a local-data-plus-scalar-budget proof of the proposed producer;
the implication with the full original-plane hypothesis remains OPEN.

This is information beyond C/285 and the reviewed degree-five control:
the previous longitude (34) preserved the selected meridian's retained
set. Here the longitude demonstrably fails to preserve the COMMON core
of all componentwise factors, in a coherent polynomial-curve tube system.

The already reviewed bb4 S= theorem is not reopened. Its distinct-kappa,
one-coprime-component, (N)-position scope supplies global product
information. Equal-kappa, both non-coprime, and other residual R7 cases
do not acquire that information merely by sharing these local pictures.

## 1. The actual curve neighborhood and its based presentation

In T=C^2 with coordinates (x,y), let

    B1 = {y=0},       B2 = {y=x^2-1}.

Both normalize to A1 and they meet at q=(-1,0), r=(1,0), transversely.
Choose small disjoint node bidisks and thin variable-radius normal disk
tubes of each remaining smooth component. Their union is an open
regular neighborhood N of B=B1 union B2. Radii may shrink along the
noncompact ends; only the stated deformation retracts are used.

Each component piece of N minus B retracts to an oriented circle
bundle over A1 minus {q,r}. Trivialize it, giving groups

    P1 = <a,lq,lr | [a,lq]=[a,lr]=1>,
    P2 = <b,kq,kr | [b,kq]=[b,kr]=1>.

Here a,b are positive normal meridians, and lq,lr (respectively kq,kr)
are lifted positive puncture lassos on the component. At a transverse
node, the local complement is (Delta*)^2. Its two generators are the
positive branch meridians, and a longitude on one branch is the other
meridian. The component-piece intersections with the node complement
retract onto that same torus. Choose section framings so that these
local longitudes have no added own-meridian winding; this can be done
independently at the two finite punctures because the base is a wedge
of two circles.

Use q as the spanning edge of this graph of spaces. Its gluing gives

    lq=b,      kq=a.

Let t be the remaining based comparison path at the r edge, with
orientation specified by

    lr=t b t^-1,      kr=t^-1 a t.

Van Kampen now gives the complete neighborhood presentation

    pi_1(N minus B) = <a,b,t | [a,b]=1, [a,t b t^-1]=1>.   (2)

Indeed the four tube commutators become the first displayed relation
twice and the second relation and its conjugate. There are no further
relations in this graph of spaces: each component base has free group
on its two finite punctures, and the second edge adds the stable
generator t. A loop around infinity is the product of the finite
puncture lassos, not an additional relation. This is a neighborhood
presentation, not a presentation of T minus B.

## 2. One finite action, all tube frames retained

Use rightmost-first composition on Omega={1,2,3,4,5}, and define

    rho(a)=(12),       rho(b)=(34),       rho(t)=(145).

Then

    rho(lq)=(34),      rho(lr)=(35),
    rho(kq)=(12),      rho(kr)=(25).                      (3)

Both relators in (2) hold: (12) commutes with (34) and (35).
Equivalently the two B2 longitude images (12),(25) commute with its
generic meridian (34). Thus each WHOLE tube representation preserves
its own generic retained set. The local groups in the B1 frame are

    Kq = <(12),(34)>,       Kr = <(12),(35)>.

At q their supports are disjoint pairs {1,2},{3,4}, with singleton 5;
at r they are {1,2},{3,5}, with singleton 4. At r, transport the B2
factor back along the prescribed B2 stem, namely conjugation by t^-1;
it is exactly (34). Likewise all B1 factors in its own tube frame are
(12). Hence the subgroup acquired by the componentwise prescription is

    H=<(12),(34)>,           S=Fix(H)={5}.                (4)

The first unacquired B1 puncture longitude after lq is lr. Equation (3)
gives

    rho(lr)(S)={3} != S.                                 (5)

Thus even SETWISE preservation of the common core fails. This is not
independent rewhiskering after generation: the two tube systems, both
node groups, and the comparison t were fixed simultaneously in (2).
The monodromy is transitive: a connects 1 to 2, b connects 3 to 4, and
t cycles 1,4,5. No assumption that H plus lr already generates is made;
t is also needed by the neighborhood presentation.

Positive normal winding changes lr to a^n lr. Since a commutes with
lr and fixes S, a^n lr still maps 5 to 3. Inversion of lr has no effect
on its permutation. Therefore the failure is not a sign or section
framing artifact. Also t itself sends 5 to 1, so it does not preserve
S if the remaining-generator list contains t instead.

## 3. Local finite-normalizer realization, not only permutations

The finite action (2)--(3) determines a connected finite unramified
cover of N minus B, equipped with its pulled-back complex structure.
It extends across B with smooth local models as follows. At a smooth
branch point the local permutation is one transposition, giving one
simple fold plus three etale summands. At either node the two disjoint
transpositions give two separate simple-fold summands and one etale
summand. In coordinates straightening the node to uv=0 these summands
are (z,w)->(z^2,w), (z,w)->(z,w^2), and an identity chart, on disjoint
source neighborhoods. Their restrictions are exactly the prescribed
local coverings. These models glue by the covering isomorphisms on
overlaps; uniqueness of extension across a smooth divisor in each
normal finite local summand ensures compatibility. They give a finite
smooth, hence normal, analytic cover W->N of degree five.

The ramification locus has two disjoint curves R1,R2, mapping with
residue degree one to B1,B2. Over a smooth component its unique
ramification point continues to its unique fold point at each node,
so Ri->Bi is an isomorphism and Ri is analytically A1. They do not
meet: at each node the fold summands are different source points.
The etale open U_N is W minus (R1 union R2). All local retained-sheet
claims above are actual etale points of this local normalizer.

The construction is over N, not T. It supplies neither an original
polynomial Keller plane inside W nor a global algebraic extension.

## 4. The Euler data, and the missing global source

Each active component has one normal index-two, residue-one prime.
Thus w1=w2=2, all local branch defects delta are zero, generic retained
counts are d1=d2=3, and each node has n=1. With mu=5 and u=0, the
numerical saturated ledger is exactly

    w1+w2+sum delta=4=mu-1-u,    |S|=1+u.                (6)

No Euler charge has been discarded. If these data extended over the
entire plane with the indicated support, then chi_c(B)=1+1-2=0 and
chi_c(T minus B)=1. The global etale Euler stratification would read

    5*1 + 3*(-1) + 3*(-1) + 1 + 1 = 1.                 (7)

This is consistency of the scalar equation, NOT existence of that
global extension. On the actual neighborhood N, its complement is
covered by circle-bundle pieces and node tori with Euler characteristic
zero, and the same is true of their intersections. Thus

    chi_c(N minus B)=0,       chi_c(U_N)=-4.             (8)

The missing exterior would have contributed 5 in (7). One must not
assign chi_c(U_N)=1 or infer a marked plane from the formal sum (7).

In fact this particular action CANNOT extend over T minus B. Project
to x. A generic vertical fibre has two punctures, and it surjects onto
the full complement group by the monic affine van Kampen argument.
At either x=-1 or x=1, the two smooth punctures collide transversely;
the pure braid around that node is the full twist. Its van Kampen
relations are exactly the commutator of the two meridians. Hence the
full complement group is abelian (indeed Z^2; the component winding
numbers prove no further relation between those meridians). But the
neighborhood action is nonabelian: rho(t) does not commute with
rho(a). It therefore does not factor through that global group.

This explains the precise route boundary: the local normalizer and
the scalar global ledger do not encode the exterior relations. An
actual-source proof must use those relations, original-plane topology,
or some equally strong global property. Equation (5) refutes the
proposed LOCAL inference but not the implication quantified over
actual saturated Keller normalizers.

## 5. Surviving positive consumer and induction guard

The correct consumer remains: keep the ORIGINAL nonempty proper set S
of (1), and prove every generator in a justified global presentation
belongs to its setwise stabilizer. The generated monodromy then also
preserves S and cannot be transitive. Normalizing H is sufficient;
membership in H is sufficient but stronger. A single connector needs
checking only if every other generator is already known to preserve S.

One may not substitute the pointwise core after each step. For example,
on six sheets H=<(12),(34)> has S={5,6}, and c=(56) preserves S setwise,
but Fix(<H,c>) is empty. This separate elementary control is not claimed
as another source realization. It shows exactly why the common fixed
core must be retained throughout a setwise-stabilizer argument.

The three-dimensional control is untouched: no universal Keller
argument has been supplied, and the original positive consumer still
uses the reviewed plane-curve Euler inputs. No R7 exclusion, inverse
identity, or Keller counterexample is claimed here.

## Checks and freeze

`check.py` independently checks the polynomial intersections and node
transversality, then uses exhaustive finite permutation operations to
verify (2)--(6), local retained orbits, transitivity, and failure of both
pointwise-core induction and global abelian extension. It also checks
the direct Euler stratum sums (7)--(8). The neighborhood presentation
and analytic gluing are proved above, not delegated to computation.
The base revision, patch digest, and read dependency hashes are frozen
in `freeze.json`. No authority file is changed by this author.
