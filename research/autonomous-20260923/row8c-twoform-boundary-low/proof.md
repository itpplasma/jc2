# Exact formal Keller data on the intrinsic non-stub boundary

23 September 2026. AUTHOR-PROOF; independent review owed.
Owner: row8c_keller_twoform_boundary_astra_low.

## Frontier and exact scope

The intended global implication is from the actual row-8c finite Keller
normalizer and its marked cover to a short stub, an appropriate global
A1-fibration, or a smaller residual boundary class. That implication is
still OPEN. This note supplies a precise obstruction to a LOCAL substitute:
canonical volume data, even an exact formal Keller pair along the entire
retained affine line with nodal degrees (2,3) and transverse index three,
do not force the marked short stub. Nor do arbitrarily many polynomial
Keller jets along that line force it.

The original carrier is exactly the reviewed non-stub completion in
`../row8c-stub-producer-low/proof.md` and its `review-luna/review.md`.
It is a completion of X=Spec C[x,y] by boundary blowups, with full tree

    L(0)--A(-2)--B(-3)--D0(-2)--E(-2)--C(-3)
                                      |
                                     M(-1).

Here M is the marked leaf, M°=A1, its volume order is two, and every
polynomial coordinate having a pole at M has pole order divisible by
three. In particular no boundary modification preserving X and v_M
can produce the short stub: the reviewed short-stub pencil would give
a coordinate of M-pole order one. We reuse this independently reviewed
geometric obstruction without reopening its proof.

The information added beyond that control is a pair with EXACT nonzero
formal Jacobian, algebraic independence, an immersed nodal image of M°,
and local normal degree three. The old pair G²,G³ had zero Jacobian.
The consumer is the proposed canonical-divisor/source-marking producer
for C_20260923_ROW8C_SHORT_STUB_COORDINATE_E1_BOUND. Only its local or
finite-jet replacement is refuted here. The actual finite normalization,
global cable covering and their marked peripheral compatibility are NOT
provided. No row-8c cell or global Keller source is excluded or realized.

## 1. Same-source coordinates

On the reviewed chart, put b=1+ac. Then

    x=a^-3 b^-1,       y=a^5 b²,
    dx wedge dy=-a² da wedge dc,
    G=x²y(x^5y³-1)=c,
    H=x³y²=a(1+ac).

The last two expressions are polynomials on the ORIGINAL plane. The
completion along M° has ring C[c][[a]]. Since H=a+ca², formal inversion
has a unique solution a in H C[c][[H]], with coefficients polynomial in
c. This follows recursively by comparing H-powers in a+ca²=H: the
coefficient to be solved has coefficient one. Thus

    C[c][[a]]=C[G][[H]]

as topological rings with their displayed coordinate identifications.
This is a formal-coordinate statement, not a polynomial automorphism of
X. In fact C[G,H] is a proper subring of C[x,y]; nothing below identifies
it with the full source ring.

## 2. An exact formal pair

Fix eta in C*, and let t be the unique element of a³ C[[a]] satisfying

    t-t²/(4 eta²)=a³.

Equivalently t=2 eta²(1-sqrt(1-a³/eta²)), using the square root with
constant term one. Define in C[c][[a]]

    P=c²-t/(3 eta),
    Q=c³+eta c-tc/(2 eta).

Treating t,c first as independent coordinates gives

    det d(P,Q)/d(t,c)=-1/3+t/(6 eta²)
                         =-(1/3)(1-t/(2 eta²)).

Differentiating the defining equation of t gives

    (1-t/(2 eta²)) dt=3a² da.

Combining these identities proves EXACTLY

    dP wedge dQ=-a² da wedge dc=dx wedge dy.

The nonzero two-form also proves algebraic independence of P,Q over C:
in characteristic zero an algebraic relation between two functions would
make their differentials dependent in the fraction field.

Their restrictions to M° are

    (P,Q)|M°=(c²,c³+eta c).

This parametrization is an immersion, since 2c and 3c²+eta have no
common zero. Its only distinct-point identification is the pair c,-c
with c²=-eta. At those points the derivative vectors (2c,-2eta) and
(-2c,-2eta) are linearly independent, so the identification is an ordinary
node. The coordinate degrees are precisely two and three.

At every point c=c0, the map (t,c)->(P,Q) has invertible differential
at t=0, of determinant -1/3. Thus it induces an isomorphism of completed
local rings at that source point and its image branch parametrized by
t=0. Meanwhile t=a³ times a unit depending only on a. Over C a formal
cube root of this unit exists, so the local map (a,c)->(t,c) is equivalent
to (a',c)->((a')³,c). Hence the exact local normal degree is three.
At the two preimages of the node this statement applies separately; no
identification of their full local branches or global sheet allocation
is asserted. These formal local maps do not produce a finite map on the
original affine plane or on its global normalizer.

## 3. Original polynomial approximants to every Keller jet

Transport P,Q through the formal inversion a=a(H,G). Their expansions
lie in C[G][[H]]. For N>=1 let P_N,Q_N be their H-adic truncations through
degree N-1. These are actual elements of C[G,H], hence original-plane
polynomials. Since H=a times a unit,

    P_N-P in a^N C[c][[a]],
    Q_N-Q in a^N C[c][[a]].

Their restrictions to M° remain the same immersed nodal parametrization
for every N. Differentiating an a^N error lowers its a-order by at most
one, while all four formal functions have nonnegative a-order. Therefore

    dP_N wedge dQ_N-dP wedge dQ
        in a^(N-1) C[c][[a]] da wedge dc.

Division by dx wedge dy=-a² da wedge dc gives, for N>=3,

    J_xy(P_N,Q_N)-1 in a^(N-3) C[c][[a]].

Consequently for each prescribed K>=1 there are ORIGINAL polynomials
P_N,Q_N, with N=K+3, satisfying v_M(J_xy(P_N,Q_N)-1)>=K, while the
original marked source valuation still forbids the short stub. For
K>=1 these approximants also have nonzero Jacobian as a polynomial.
For N>=4 their first transverse t term is retained, so their formal
normal degree at every point of M° is also three.

This is a universal formal construction, not a finite computational
search. It does not say the polynomial Jacobian equals one globally.
The error polynomial may have poles or zeros on other source divisors,
and may vanish nowhere to the required order away from this chart.
The global constant-Jacobian hypothesis is strictly stronger than every
individual finite-jet condition in this construction.

## 4. Consequence and surviving first bridge

There is no implication from the following conjunction to marked short
stub production: the reviewed full original-A2 boundary and its
unimodularity/S3 properties; marked M of volume order two; exact formal
Keller identity on the whole M°; immersed nodal degree-(2,3) restriction;
and local normal degree three. The example satisfies all these premises
and fails the conclusion by its intrinsic coordinate-pole obstruction.
The same holds if the exact formal identity is replaced by any fixed
finite order of ORIGINAL polynomial Keller jets at M.

This is not a counterexample to existence of an arbitrary A1-fibration
on X (every affine plane has such fibrations). The relevant target was
a fibration producing the marked coordinate pole one at M. No statement
about arbitrary global fibrations is negated.

The first surviving bridge must use global joint polynomiality with
constant Jacobian, or the actual marked global finite covering, beyond
these local data. In particular it must control how the branches here
fit to every other source boundary component, rather than deducing the
short stub from canonical adjunction and a local ramification index.
The exact canonical divisor on this source has not changed at all when
passing from the old dependent pair to this formal pair.

The argument and its obstruction use surface boundary blowups and
polynomial coordinates on A2. They assert no inversion theorem and
therefore do not incorrectly invert the three-dimensional control in
`docs/control-normalization.md`. No theorem, PLAN, registry or graph
status was changed. No new positive global row-8c producer was obtained.
