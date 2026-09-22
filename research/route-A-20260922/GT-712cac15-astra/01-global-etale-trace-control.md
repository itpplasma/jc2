# An everywhere-etale one-prime trace-pole control

22 September 2026. Astra author packet. **AUTHOR-PROOF; independent review pending.**
Initial main: `712cac157cef9397eb4439c141eb3b1bd7db293c`.
Prepublication dependency refresh: `4defacbe4c22d21801b8b3bc743d58736ee9a6fe`.
Owner/write scope: this new `GT-712cac15-astra/` directory only.
Consumer: `A_20260921_SINGLE_MISSING_TRACE_REGULARITY`.

## 1. Exact result and boundary

There is an explicit smooth affine rational factorial surface X, with only
constant units, and an everywhere-etale morphism X -> A2 of field degree
three such that its actual finite normalization Y has exactly one missing
prime M, with normal index two and residue degree one. A global regular
function h on X satisfies

    Tr(h)=0,
    Tr(h^2)=V(U+2V-1)/(6 D(U,V)),                         (1)

where D is the irreducible discriminant quartic displayed below. The second
trace has a genuine simple pole along D. All traces are total field traces,
including the retained third sheet.

Unlike the reviewed RE whole-plane control, this example has **no interior
critical divisor**: dU,dV form a global regular coframe on its entire affine
source, and dU wedge dV=d(U dV) is globally exact. Unlike the localized WM
Kummer control, its only units are constants and H1_dR(X)=0. Nevertheless it
is NOT the source A2: H2_dR(X) has dimension three, and M is P1 minus four
points rather than A1. In particular h is not asserted to be a polynomial
coordinate of a plane source. The theorem does not refute the literal
Route-A target, supply a Keller counterexample, or close a source class.

The underlying surface and etale construction are classical **Kulikov**
geometry, not a new construction. The contribution here is the explicit
full-normalizer, globally regular function, total-trace, and source-defect
adapter for Route A. Novelty of that adapter is unresolved. See the adjacent
literature intake; no general theorem about all etale surfaces is imported.

## 2. The projective model and its finite map

On P2 with coordinates [X1:X2:X3], set

    Qi=3 Xi^2-X1 X2-X1 X3-X2 X3, i=1,2,3,
    p=[1:1:1],  Ybar=Bl_p(P2).

The three Qi vanish simultaneously only at p. Indeed their differences
force X1^2=X2^2=X3^2, and the possible sign triples leave only p. Their
linear terms span the cotangent space at p, so one blowup resolves the net.
Write H for the pullback of a line and E for the exceptional curve. The
resulting morphism

    pi:Ybar -> P2,      pi=[Q1:Q2:Q3]

has pullback line class 2H-E, which is ample on the first Hirzebruch
surface. Consequently no curve is contracted, and the projective morphism
is finite. Its degree is (2H-E)^2=3.

Its ramification curve Mbar is the strict transform of

    R_h=sum_(i!=j) Xi^2 Xj-6 X1 X2 X3=0.

One can check this with the determinant of the net, or with the local
incidence model below. The divisor class is

    K_Ybar-pi^*K_P2=(-3H+E)+3(2H-E)=3H-2E.

There is no additional ramification divisor. In the chart
X1=1+t z, X2=1+z, X3=1, the strict cubic equation is

    t(t+1)z+2(t^2-t+1)=0.

The coefficients in z are coprime. Thus the strict cubic is irreducible;
its intersection with a fibre of the ruling through p is one. It is a
section, hence a smooth P1, in class 3H-2E. Ramification is generically
simple, so its normal index is two. The degree-three bound then forces its
residue degree to be one.

Choose the target line L={Z1+2Z2+4Z3=0} and let Cbar=pi^{-1}(L).
The conic Q1+2Q2+4Q3 has symmetric matrix determinant -127, so Cbar is a
smooth P1 in class 2H-E. Put

    Y=Ybar minus Cbar,
    X=Ybar minus (Cbar union Mbar),
    M=Mbar minus Cbar.

The target P2 minus L is A2, with coordinates

    U=Q1/(Q1+2Q2+4Q3),  V=Q2/(Q1+2Q2+4Q3).

Y -> A2 is finite, smooth and normal, with the same function field as X.
Therefore Y is the actual integral normalization of C[U,V] in C(X), not a
selected local model. Its complement of X is exactly M. Restricting pi to
X removes all ramification; this morphism is etale everywhere. In
particular there are no hidden retained critical divisors.

The divisor Cbar+Mbar has class 5H-3E, which is ample, so X is affine.
Rationality and smoothness are immediate from its construction. The classes
(3,-2) and (2,-1) form an integral basis of Pic(Ybar)=Z H+Z E. The divisor
class localization sequence therefore gives Cl(X)=0. If a unit on X is
viewed as a rational function on Ybar, its divisor is supported on Mbar and
Cbar. Their independent classes force both coefficients to be zero; the
function is a constant on the projective surface. This proves factoriality
and the unit assertion without replacing X by an affine plane.

## 3. A global cubic incidence equation

Use t=(X1-X3)/(X2-X3). In the above blowup chart the resolved net is

    v0+z v1,
    v0=(4t-2, 4-2t, -2t-2),
    v1=(3t^2-t, 3-t, -t),
    v0 cross v1=(6,-6t^3,6(t-1)^3).

Its target incidence equation is therefore

    F(t;U,V)=4U-4Vt^3+(1-U-2V)(t-1)^3=0.               (2)

The homogeneous equation in the slope [t:1] gives the whole finite cover,
not just a monic localization: the ruling fibre is mapped isomorphically
to its incidence line, since (2H-E).(H-E)=1. No target point makes all four
coefficients vanish. Thus the projective-slope description is isomorphic
to Y and retains the infinity chart and all three sheets.

Write F=a t^3+b t^2+c t+d. Then

    a=1-U-6V,  b=3U+6V-3,  c=-b,  d=5U+2V-1.

The complete discriminant is

    disc_t(F)=-432 D,
    D=U^4+10U^3 V-2U^3+37U^2 V^2-8U^2 V+U^2
      +12U V^3-2U V^2-2U V+4V^4-4V^3+V^2.             (3)

There is only one ramification curve, so its branch support is irreducible.
At U=2/11,V=1/22, the polynomial is

    F=(6/11)t(t-2)^2.

The discriminant has a simple zero there and the numerator in (1) is
nonzero. This also displays the retained simple sheet t=0. It follows
that (3) is a reduced irreducible branch equation, not a leading-coefficient
artefact. No assertion disc=0 requires a!=0 globally.

## 4. A regular source function whose prescribed trace has a pole

In the function field set

    h=1/F_t.

At every finite-slope point of X the denominator is a unit, because the
projection is etale. At infinite slope put w=1/t and G=w^3 F(1/w). On Y,

    F_t= -G_w/w,       h=-w/G_w.                         (4)

The latter expression is regular at every infinite-slope point of X,
since G_w is a unit there. This proves global regularity of h on the
entire X, including the exceptional curve and all retained points. At a
generic point of M, F_t vanishes simply, so v_M(h)=-1.

For the three generic roots r1,r2,r3 of F, Lagrange interpolation gives
sum 1/F'(ri)=0. Also

    disc(F)/F'(ri)^2=a^2(rj-rk)^2.

Summing the three equations and using Viete's formulas yields

    sum 1/F'(ri)^2=2(b^2-3ac)/disc(F).                   (5)

Here 2(b^2-3ac)=-72V(U+2V-1). Substitution into (5) proves (1). This is a
rational identity in the complete degree-three field extension. Since D
is irreducible and is not a factor of the numerator, ord_D Tr(h^2)=-1.
The first trace vanishes but the prescribed exponent a=2 detects the pole,
exactly as the reviewed CA detector predicts. We do not reprove its
finite-etale inverse endpoint or claim it applies to this non-plane X.

## 5. The precise lost plane information

Solving F=F_t=0 parametrizes the missing prime's projective completion:

    U=t^2(t-1)^2/H(t),  V=(t-1)^2/H(t),
    H(t)=t^4-2t^3+7t^2-4t+2.

The quartic has discriminant 16256, so Mbar meets Cbar in four distinct
transverse points. Consequently M=P1 minus four points and chi(X)=4.
More precisely, the boundary Cbar union Mbar consists of two spheres joined
at four points. It has H1=C^3 and H2=C^2. The restriction
H2(Ybar)->H2(Cbar union Mbar) is the intersection matrix of the two divisor
classes above and is an isomorphism. The long exact compact-support
sequence, followed by Poincare duality on the smooth surface X, gives

    H1_dR(X)=0,     H2_dR(X)=C^3.

Thus even first de Rham exactness, factoriality, constant units, a globally
exact nowhere-zero volume form, and a global etale coframe do not imply
trace regularity. The simultaneous whole-plane polynomial-coordinate and
second-de-Rham conditions have NOT been tested away by this control.
In particular it does not justify weakening S=C[x,y] to a rational
factorial affine surface. The classical simply-connectedness statement
about Kulikov surfaces is not needed or imported into this proof.

## 6. Checks, interpretation and first remaining implication

`check_kulikov.py` works over QQ and QQ(U,V); every displayed identity then
extends to C. Its trace computation inverts F'(T) in the full 3-by-3
companion multiplication matrix, rather than using proof (5). It also
checks projective-chart gluing, the nonempty retained sheet, conic
smoothness, transversality, and mutations of the trace exponent, scale and
sheet count. These are symbolic certificates for this one explicit model,
not a finite search or a universal exclusion. During checker development
an incorrect guessed factorization of the sample cubic failed; the saved
checker uses the directly derived factorization (6/11)t(t-2)^2.

Independent interpretation still required: finite normalization/source
identification, ramification support, global regularity at infinite slope,
residue degree, the cohomology calculation, and the exact scope/novelty.
The computation is not an independent mathematical review. Full repository
gate and Lean were not run in this connector-only author publication.

The first unsupported implication remains the literal plane theorem:

    S=C[x,y], J(P,Q) in C*, actual normalizer with one missing f=1 prime
       ==> Tr(x^a),Tr(y^a) regular along its image.

The new control invalidates a proposed replacement of its first hypothesis
by the weaker global affine/coframe conditions listed here. It does NOT
invalidate an argument keeping the literal plane. No auxiliary chart case,
source-to-chart entrance, or terminal source class is promoted by this note.
