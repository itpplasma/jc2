# Integral boundary and proximity test

**SCOPED NO-GO / NARROWING; worker evidence, independent review pending.**
Consumer: `B0_NEW_GLOBAL_INPUT`. Initial base:
`ae342cd1c6d02eea13f75dfa98ca61000ad1a6f3`.

The actual archived49 polynomial RNS control, with `n=1`, survives an explicit
integral-boundary test and a repair retaining every complementary branch over
its two positive-defect points. Each point has exactly seven complementary
branches; ten ordinary blowups separate all seven from the selected factor.
The resulting boundary lattice is unimodular, has its actual characteristic
canonical divisor, and contracts to the original coordinate compactification.
The positive defect stays `1`. This refutes a **local** integral/proximity
obstruction at these points, including one using their complete local
cross-factor incidences. It does not enumerate the complete global RNS ledger
or refute a restriction using that ledger and the global Keller identity.

## Same polynomial source and original marks

Use exactly archived49's `n=1` polynomials over `Q`:

    f=x^12 y^2/4-(1-x^2)^3, A=x^10 y^2/4+3-3x^2+x^4,
    B=A(1-f)-1, h=16xy^2 f^2, a=B+h, b=-x^3y/2+h,
    P=h^2+a, Q=h^3+3ha/2+b, T=Q^2-P^3=fH.

They have literal `(r,s,beta)=(2,3,1)` RNS, the allowed central corner,
`J(P,Q)=1 mod f`, and `H|f=x^-6`. The selected irreducible factor is thus
affinely disjoint from the entire complementary product. Globally
`J(P,Q)(0,0)=0`; this is not a Keller source. No replacement polynomial,
complementary factor, differential, or coordinate frame is introduced.
The normalization of `f` is `x^2+w^2=1`, `y=2w^3/x^6`.
Its two points `x=infinity` are source-missing and map to finite `z=+-i`;
its two points `x=0` are source-missing with `z=infinity`; the two affine
cusp points `w=0` are retained. These marks follow from the original `x,y`.
No complete finite-normalization prime marking is claimed for the non-Keller
control's complement.

## First test: integral saturation has no discriminant obstruction

Start with `P1_x x P1_y` and original boundary `Xinf+Yinf`. Its boundary
classes form a unimodular integral basis of `Pic`, with matrix
`[[0,1],[1,0]]`. Every blowup at a boundary point adds the total exceptional
class of square `-1`; replacing incident strict boundary classes by their
proper transforms is a unimodular basis change. Thus the complete boundary
remains an integral Picard basis. For its matrix `B_D`, any integral
intersection vector `b` specifies the integral class `B_D^-1 b`.
There is no residual discriminant congruence in this equation. This does not
assert that every such class is represented by an effective polynomial curve.
The canonical class is characteristic; adjunction parity therefore supplies
no further congruence on integral divisor classes. Actual effectivity,
proximity, the global source functions and prime marks must be retained.

## Repair: actual blowups and every local complementary branch

At either selected positive point use

    t=1/x, q=-x^3 y/2, p=t^2-1, g=q^2-p^3, q(0)=+-i.

Then `f=t^-6 g`, `B=p-g^2/t^10`, `h=64q^2 g^2/t^7` and
`dx wedge dy=(t/q) dt wedge dg`. Because `q` is a unit, `(t,g)` are
regular local coordinates. Retain the entire `H`, without factoring or
selecting part of it. Its local closure equation is

    F=t^28 H=t^34 T/g.

Reducing `q^2=p^3+g` gives a polynomial in `t,g,q`, with
`F(0,g,q)=-3072 g^7(g-1)^2`. The exact complete lower hull, in `(g,t)`
exponents, is

    (0,34),(1,24),(5,4),(7,0),(9,0),(11,6).

The negative-slope edges, which are exactly the edges for branches through
`g=t=0`, give:

| order of `g` in `t` | edge after `g=v t^k` | nonzero simple roots |
| --- | --- | ---: |
| 10 | `1+3v` | 1 |
| 5 | `v(v^4+3v^2+3)` | 4 |
| 2 | `v^5(1-3072v^2)` | 2 |

The full support, rather than selected leading terms, is certified. Writing
`q=q0+O(t^2,g)` does not lower any positive-weight term; rational coefficients
of `1,q` cannot cancel when `q0=+-i`. Thus these are the actual local Newton
edges. Every nonzero root is simple, so the implicit function theorem after
each substitution supplies one convergent smooth branch. Weierstrass degree
seven at the origin, independently visible in `F(0,g,q)`, proves completeness.
The horizontal and positive-slope edges supply no additional branch through
this origin. Hence the complete contact multiset with `f` is
`10,5,5,5,5,2,2`, whose sum is `34` at each of the two points.

First make three ordinary blowups at the successive intersections of the
`x=infinity` boundary with the strict `y=0` curve. They expose the chart
`x=t^-1,y=-2qt^3` on the last divisor `E3`. Then, at each `q=+-i`, blow up
successively along `g=0`, ten times, with charts `g=t^k v`. These are free
boundary point blowups. Two complementary branches leave the chain at `k=2`,
four at `k=5`, and one at `k=10`; their nonzero distinct edge roots separate
them from each other and from `f` at those stages. The two arms use distinct
points on the same actual `E3`; they are not combined from different sources.

## Integral certificate and invariant defect

The resulting partial global compactification has 25 boundary curves.
`certificate.json` records its full integral matrix, original retained axes,
blowup parents, canonical orders, and actual `f,H` boundary intersection
vectors. Its determinant is `1`. Every boundary curve satisfies
`K.D+D^2=-2`, and `K` is characteristic on the integral Picard basis.
The explicit reverse sequence is a common ordinary blowdown to the original
`P1_x x P1_y`. This is stronger than an abstract determinant computation.

The canonical volume orders on `E1,E2,E3` are `-1,0,1`; on the `k`th
new divisor of either arm the order is `k+1`. At `k=10`,

    ord_E(dx wedge dy)=11, ord_E(f)=4, ord_E(H)=6,
    F(t,t^10 v)/t^34 = 1+3v+O(t).

Thus the actual residue `res((dx wedge dy)/T)=eta_f/H` has order
`11-4-6=1` along the normalized selected factor. This is invariant under
the blowups. In particular, separating **all** local complementary branches
does not reverse the positive defect.

The original bidegrees are `deg(f)=(12,2)`, `deg(H)=(88,22)`.
At the first three centers the multiplicities are respectively `(2,2,2)`
for `f` and `(22,20,18)` for `H`. On each new arm the latter multiplicities
are `7,7,5,5,5,1,1,1,1,1`. These derive from the actual polynomial and
complete local branches. They satisfy all proximity inequalities.
The remaining global `f.H` intersection on this partial surface is `252`;
it has not been discarded or asserted resolved. Further boundary blowups
resolve all other boundary incidences and both polynomial pencils, and still
contract to the same original source. Their detailed complete ledger is not
computed here; this existence statement does not supply a Keller admission
criterion or enumerate the remaining global factors and branches.

## Scope, first gap and next distinct test

Both tested variants survive one unchanged literal RNS polynomial source:
(1) integral saturation/characteristic adjunction, and (2) actual common
coordinate blowdown plus all local branch proximities at its positive points.
This is a scoped no-go, not a claim that arbitrary numerical ledgers lift.
The first unresolved implication is that the **complete**, globally marked
ledger of a polynomial Keller pair obeys an additional integral restriction
which this non-Keller source violates. In particular, imposing the global
constant-Jacobian equation and all-factor affine disjointness is not justified
by this local test; the control already fails the former and its complete
complement has not been checked for the latter.

Surviving conditional suffix: if a new source theorem forces a incompatible
proximity or incidence vector on the actual fully marked boundary, then the
ordinary blowdown and integral lattice can certify nonrealizability. The
missing part is the theorem forcing that vector, not integer matrix inversion.

Next distinct test: derive a global relation from both polynomial outputs and
`div(J)=0` that constrains cross-factor incidences outside these two clusters;
then test it on the complete same-source resolution. The separate full-cusp
period detector is a candidate source discriminator, but no transfer from it
to an integral boundary obstruction is supplied here. Do not repeat local
blowup integrality or selected-factor finite jets as a new mechanism.

`check.py` uses exact SymPy arithmetic, the independent original-polynomial
Newton support and bidegree oracle, direct coordinate volume/residue orders,
and the actual ordinary blowup intersection form. It rejects four mutations:
wrong edge-root sign, one omitted branch, reversed defect, and an index-two
pseudo-boundary basis. Runtime was under one second. No degree cutoff,
modular evidence, anonymous cover, or universal JC2 conclusion is used.
