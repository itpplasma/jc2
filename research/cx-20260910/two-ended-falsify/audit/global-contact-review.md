# Audit of the global two-component contact control

VERDICT: PASS, with the scope distinctions below.

REVIEWED SCOPE: The controller's frozen message proposing, for r,s>=1 and
D=r+s, the charts

    A0=C[x,U]/(U(U-x^r)),
    Ainf=C[y,V]/(V(V-y^s)),  y=x^-1,  V=y^D U.

FIRST BAD BRIDGE: none in this construction. It is not a full-tail model.

EXACT PROOF:

On the overlap, V(V-y^s)=y^(2D) U(U-x^r), since D-r=s.
The scalar factor is invertible there, so the chart rings glue. Both are
free of rank two over their base polynomial rings, with bases {1,U} and
{1,V}; hence the resulting curve is finite flat of degree two over P1.

The two components are the zero section U=V=0 and the section
U=x^r, V=y^s. Each is isomorphic to the same base P1. These sections
are distinct on the punctured base, so the ambient curve is reduced and
its full normalization is the disjoint union of these two P1 components.
No normalization component is discarded. They meet with intersection
length r at zero and s at infinity.

The selected component is itself normal, has identity base extension L=1,
and has intrinsic conductor exponent zero at both ends. Its trace-dual
order is the order itself. Differentiating the displayed equations in U
and V and evaluating on the zero section gives -x^r and -y^s. Thus the
two local quotients have lengths

    length C[[x]]/(x^r)=r,
    length C[[y]]/(y^s)=s.

These are precisely the extra terms e0 and e_infinity for the selected
orders. The coordinate f=x remains unchanged on the selected component;
at infinity its reciprocal y is the local parameter. As always on P1,
x is a rational function with a pole at infinity, not a globally regular
nonconstant function.

For clarity, the ambient conductor is different from the selected
component's intrinsic conductor. Locally the ambient curve embeds in
C[[x]] direct-sum C[[x]] as pairs (a,b) satisfying b-a in (x^r).
Its conductor in this full normalization is
(x^r) direct-sum (x^r). At infinity the corresponding ideal is
(y^s) direct-sum (y^s). Thus the ambient conductor is not zero.

The derivative transitions by Delta_infinity=y^D Delta_0. Consequently
e0+e_infinity=D exactly. Arbitrary positive pairs (r,s) are realized when
D is allowed to vary; at fixed D the construction allows the positive
splittings of D and does not remove their sum constraint.

REPLACEMENT ARGUMENT: none required.

CONDITIONAL SUFFIX THAT SURVIVES: Fixed selected normalization, its
identity cover, and its marked rational coordinate do not individually
determine the contact contribution of an ambient equation presentation.
They permit this family of distinct positive contact distributions.

UNNECESSARY DEPENDENCIES: No Keller equation, Magnus expansion, resultant,
or external theorem beyond elementary normalization of these two smooth
components is used.

NON-CLAIMS: This construction neither satisfies the full scalar-tail
equations nor refutes a restriction involving their fixed transition
degree, full original descent, or proper-power endpoint symbols. In
particular it must not be cited as establishing arbitrary contact lengths
while keeping D fixed, or as a vanishing-conductor statement for the full
ambient curve.

REOPENING CONDITION: An exclusion mechanism must use additional
information about the actual equations or their fixed transition degree;
selected rationality and marked local parameters alone are insufficient
to recover the two contact lengths separately.
