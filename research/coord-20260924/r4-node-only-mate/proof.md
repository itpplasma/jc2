# Excluding the R4 two-chain passport with the same polynomial mate

24 September 2026. AUTHOR-PROOF; fresh independent review required.
Base: `a19d156b2ac0f52adc58464000acc5d1de225e81`.
Research began at `0df867a1`; the shared checkout advanced before freezing.

## Claim and retained source

On the exact reviewed original-plane R4 `mu=11,f=2,r=4` carrier, the
node-only count passport `(a,b,s,n)=(0,2,0,4)` is impossible. The
passports `(4,0,0,4)` and `(2,1,0,4)` are not excluded here.

Retain the SAME original pair `(u,v)=(y,x) o F`, the full finite
normalizer Y, and its proper normalization

    rho: Z -> A1_u x P1_v.

The complete finite missing primes are the disjoint affine lines E,E',
with indices/residue degrees `(3,2)` and `(2,1)`. Their images are
`v^2=u^3` and the degree-four partner D'. The reviewed smoothness theorem
makes this Z smooth. Its three disjoint polar sections exhaust the
infinite-v boundary, have constant positive mate pole orders summing to
11, and are smooth points of every fibre. All fibres are reduced nodal
rational trees; every component carries a polar mark.

Assume the two-chain passport. There are exactly two reducible fibres,
each consisting of three components in a chain, one polar mark on each
component. There are four nodes in total. The proof uses the actual
mate on each component, not separately chosen rational functions.

## 1. Where the four nodes lie

The reviewed C3 theorem gives `E~=A1_w`, with its residue polynomial
a pure square. Rescale w so that

    u|E = w^4,       v|E = w^6

(up to the harmless choice of cusp sign). Its unique point w=0 is the
reviewed smooth rank-zero point. Therefore du vanishes there, and by
the nodal-fibre theorem this point is a node of `Z_0`. At any other
point of E, `d(u|E)!=0`, so it is not a fibre node.

On E' the actual normalization map to D'^nu has degree one and D' has
smooth individual branches, by the reviewed Orevkov equality adapter.
Write its polynomial parametrization as `(U(z),V(z))`, with deg U=4.
At every point its finite local summand has degree two, a smooth source,
and one smooth selected branch as discriminant. It is the cyclic fold.
If U'(z)!=0, du is nonzero. If U'(z0)=0, immersion of the selected
branch gives V'(z0)!=0. Using the actual v as one local coordinate,
the fold is analytically

    v=q,       u=h(q)+r^2.

At q0 this fibre is singular. Since every singular fibre point is a
node, h'(q0)=0 and h''(q0)!=0. Consequently U has three distinct simple
critical points, each giving one node on E'. The two local branches
at such a node have v as a uniformizer: their mate orders are both one.
Other target branches through the same image do not change this selected
local summand; E and E' are disjoint in the same normalizer.

Outside E union E' the finite map on smooth Y is etale: its
Jacobian divisor is supported precisely on those two primes, and a
nonzero Jacobian on a smooth surface cannot have an isolated zero. This
also covers any isolated omitted point in a general open-immersion
formulation. There are no nodes there, or on the polar sections by
their smooth local `(u,r)->(u,r^m)` charts. The four nodes
are therefore precisely the E node and these three E' nodes.

It follows that one chain fibre is `Z_0`, containing the E node and
one E' node. The other is `Z_c`, c!=0, containing two E' nodes.
Each of those latter points has U-ramification two. Since deg U=4,
these two points exhaust the entire E' fibre over c. In particular
there is no further E' point on any component of `Z_c`.

## 2. The mate forces polar orders 1,3,7

On each component C of either chain the mate is a polynomial map on
its normalization P1: there is precisely one pole, its marked polar
point. Its degree is the corresponding CONSTANT polar order m. This
uses the same rho and its smooth polar charts, so specialization does
not change m. Finiteness of rho makes all these maps nonconstant.

On `Z_c`, the four points of E are distinct and transverse to the
fibre. Each is a critical point of the restricted mate of index three:
locally the same finite map has the form `(u,r)->(u,v_E(u)+r^3)`.
All E' points on this fibre are the two nodes; section 1 shows that
neither branch has a mate critical point there. At all retained source
points the Keller equation makes the restricted mate unramified.
There are no other finite points at which it can ramify.

Hence for each component of `Z_c`, if k is its number of E points,
polynomial Riemann--Hurwitz (or the degree of its derivative) gives

    m-1 = 2k.

All three polar orders are odd.

At the E node of `Z_0`, choose smooth local coordinates with u=xy.
The smooth E has `ord_E(u)=4`, so its intersection orders with the
axes are 1 and 3: at least one axis coordinate has order one on E,
because E is smoothly embedded. More explicitly, after swapping
axes it has equation `x=H(y)` with ord H=3. Since the finite-map
Jacobian divisor near this point is exactly 2E,

    y v_y - x v_x = (x-H(y))^2 A(x,y),  A(0,0)!=0.

Restriction to y=0 gives order two for `v(x,0)-v(0,0)`; restriction
to x=0 gives order six for `v(0,y)-v(0,0)`. Thus the two components
meeting here have mate degrees at least 2 and 6. They are distinct
components of the chain. Combining oddness with total degree 11
forces the exact polar-order multiset

    {1,3,7}.

The cusp node joins the degree-3 and degree-7 components. Its local
intersection multiplicities with E are respectively 1 and 3. The
third, degree-1 component does not meet E in this fibre. On `Z_c`,
the equation m-1=2k gives respectively 0,1,3 E points on the degree
1,3,7 components. These intersections all have multiplicity one.
Thus E never meets a degree-1 component in either reducible fibre.

## 3. A morphism retaining the three marks

We construct the stable three-marked model on the SAME Z; this is a
contraction of existing terminal components, not a new resolved pencil.
Let f:Z->A1_u and let P1,P3,P7 denote the polar sections by pole order.
Put

    L = omega_(Z/A1)(P1+P3+P7).

This is a line bundle since Z is smooth with nodal fibres. On a smooth
fibre it has degree one. On either chain it has degree zero on each
end and degree one on the middle component: the formula on a component
is `-2 + number of nodes + number of marked points`.

On each fibre H1(L)=0, h0(L)=2, and L is globally generated. Indeed on
a chain a section of O(1) on the middle extends uniquely as a constant
section on each end with the matching node value. The same description
shows basepoint freeness, including nodes. Cohomology and base change
therefore give a rank-two vector bundle f_*L and a surjective evaluation
map, defining a morphism

    tau: Z -> P(f_*L).

Fibrewise it is an isomorphism on every smooth fibre and on the middle
of a chain, and contracts each end to its attaching point. The three
marked sections have distinct images on every fibre: they are the two
attaching points and the middle mark on a chain. Three disjoint labelled
sections trivialize this P1 bundle. Choose its coordinate t so the
images of P1,P3,P7 are infinity,0,1 respectively. Thus

    tau=(u,t): Z -> A1_u x P1_t.

It is an isomorphism on the complete generic fibre. In particular it
preserves the degree-four residue field of E. This marked coordinate
is the original three-polar coordinate up to its constant mark
permutation; the rational mate remains the same element of C(Z).

For i=1,3,7, let Ti be the target section with the corresponding t-label.
As divisors on Z,

    tau^*Ti = Pi + sum of all terminal components carrying mark i.  (*)

Here every coefficient in the sum is ONE. The support assertion follows
from the fibrewise morphism just described: a middle component maps
isomorphically, and an end maps to the label it carries. The horizontal
coefficient is one by the generic-fibre isomorphism. For a terminal C,
its intersection with the reduced fibre gives `C^2=-1`, and `Pi.C=1`.
Distinct terminal components do not meet. Since tau contracts C,
`(tau^*Ti).C=0`, which forces the coefficient of C to be one. This
also verifies (*) at both special fibres without a choice of blowups.

## 4. Polynomial fibre degrees contradict the two chains

E is disjoint from all polar sections. It also misses all terminal
components carrying mark 1, by section 2. Applying (*) to T1 shows
that `t|E` has no finite poles. Since E~=A1_w, it is a polynomial h(w).
It is nonconstant: an isomorphism on complete generic fibres cannot
send the degree-four point E_(C(u)) to a rational constant t-point.
Write d=deg h>0. Each fibre of h over a finite complex number has
total multiplicity d. In particular h=0 and h=1 both have degree d.

By (*) their zeros are exactly the intersections with terminal
components carrying marks 3 and 7. There are just two special fibres.
For mark 3, each contributes either zero (when its component is the
middle) or ONE (when terminal), in both `Z_0` and `Z_c`.
For mark 7, each contributes either zero or THREE in both fibres.
These assertions include the cusp node multiplicities in `Z_0` and
the transverse E-point counts in `Z_c`; no boundary point is discarded.
Consequently

    deg(h) = deg(h-1),
    deg(h) in {0,1,2},       deg(h-1) in {0,3,6}.

The only common value is zero, contradicting d>0. This proves the
claimed exclusion of the two-chain passport.

## Scope, falsifiers, and remaining bridge

The decisive information is the simultaneous mate on both chain fibres,
the actual entire A1 missing primes, the local (2,6) cusp-node mate
orders, and the resulting labelled intersection divisors. The generic
rational mate control has none of this two-chain extension and fails
the required polynomial residual A1 image. It does not falsify this
argument. The Veronese triple-fibre control fails the reviewed smooth
nodal carrier. No finite search or computational cutoff is used.

A falsifier must break the actual fold or cusp-node orders, produce
an extra finite critical point on `Z_c` within the complete source
contract, or invalidate (*) for this explicit three-marked nodal family.
The polynomial fibre-degree argument itself makes no source-existence
assumption beyond the preceding exact adapters.

The next open bridge is the analogous joint-mate obstruction for four
double fibres or for two double fibres and one chain. This proof needs
a chain fibre on which both E' points are nodes; it does not silently
extend its odd-pole or intersection counts to those other passports.
Its dimension-two input is the nodal Cartier curve family in the same
smooth surface, polynomial maps on its P1 components, and affine-line
missing primes. It supplies no argument on the three-dimensional control.
