# Generic secant residue defect of the sheared surface control

2026-09-22, Astra Low. **AUTHOR-PROOF**, not independently reviewed.
Base read: `dd6f65e5a781ef523952dc18635db448064e4171`.
Inputs: `sheared-coboundary-secants/proof.md` and its scoped Astra review;
`collision-boundary-max/checkpoint.md` (author-level boundary discussion).
The proof below needs only the reviewed explicit source map, local
injectivity and generic finite collision fibres.

## Exact claim and carrier

Work over K=C(m,b), with z,w the ordered endpoint X-coordinates on
Y=mX+b. Put t(z)=-z²+mz+b, s(z)=z-t(z)², k(z)=1+s(z)²t(z),
P=s k(3k-2), v=k²(k-1), W=t(3k+1)/27. For each output A put
D_A=(A(z)-A(w))/(z-w), and set h=z-w. In K[z,w,h^-1], let

    I=(D_P,D_v),     J=(D_P,D_v,D_W).

Then

    J = I:P(z)^infinity,
    length(K[z,w,h^-1]/I) - length(K[z,w,h^-1]/J) = 544.

The removed support consists of 272 geometric ordered points, each of
length two. Consequently the sum of local Grothendieck residues of the
Jacobian weight det(d(D_P,D_v)/d(z,w)) loses exactly 544 upon restricting
to the full-output collision support. Equivalently, ordinary algebra
trace of the identity loses 544. This is a nonzero exact correction term,
not a symmetric-weight involution cancellation. It is only a dimension
trace identity, not a new degree bound for a Keller secant correspondence.

## Structural factorization and local saturation

P has degree 24 and, generically, 24 distinct roots. They split as follows:

* s=0: four roots; k=1 and v=0.
* k=0: ten roots; v=0.
* k=2/3: ten roots; v=-4/27.

The three source divisors are reduced and pairwise disjoint; generic
lines meet them transversally. Their degrees follow immediately from
s~-z^4 and k~-z^10. Distinct ordered pairs with P=0 and equal v therefore
number 14*13+10*9=272. No other support is removed by P-localization.

Generically none of these pairs has equal W. One geometric justification
avoids a large resultant: on P=0, the explicit reviewed full fibres are
finite, so the full distinct-collision relation over P=0 has dimension
at most one. Sending an ordered pair to its unique secant line gives a
constructible subset of dimension at most one in the two-dimensional
line parameter space. The generic line avoids it. This argument concerns
the full relation, including cross-k and same-k exceptional sheets.

At such a pair (a,c), h is a unit and P'(a),P'(c) are nonzero. Use local
coordinates u=P(z), q=P(w). The surface identity is

    v(v+4/27)=P²W.

If the shared value is v0 in {0,-4/27}, set d=2v0+4/27, a nonzero number.
On each endpoint branch this identity gives

    v(z)=v0+u² W(a)/d+O(u³),
    v(w)=v0+q² W(c)/d+O(q³).

Modulo D_P, u=q. Hence D_v has order exactly two, because W(a)!=W(c).
The completed local I-algebra is C[[u]]/(u²), of length two, whereas
D_W is a unit. Thus J deletes the entire length-two local algebra.
Away from P=0 the surface identity implies D_W belongs to I after
localization: modulo D_P and D_v, P²(W(z)-W(w))=0. This proves the
asserted saturation and support statements once finiteness is known.

For finiteness, the polynomial line map (P,v) is generically injective:
any positive-dimensional distinct-collision locus would, away from its
finite P=0 set, also be a positive-dimensional full-output collision
locus. The latter is finite by the reviewed immersion argument for the
line map. Thus I and J are zero-dimensional over K. Their local lengths
add, giving 544 without any large elimination.

At every isolated complete-intersection zero, the local residue of its
Jacobian is its intersection multiplicity. Apply this to the same two
functions D_P,D_v at all support points; the removed contribution is
272*2. At retained support, P is invertible and the ideals agree, so
there is no extra change of local equations or normalization of residue
in this comparison. J need not be assigned a new global pair of generators.
No Euler-Jacobi vanishing claim or low-degree numerator bound is asserted.

## Independent direct-fibre oracle

Take source points (s,t)=(0,0) and (1,-1). They have sheared coordinates
(X,Y)=(0,0),(2,3), hence lie on Y=3X/2. Direct substitution gives
(P,v,W)=(0,0,0),(0,0,-1/27), so they are a spurious two-output pair.
Along that line the derivatives at z=0 and z=2 are respectively

    (P',v',v'')=(1,0,0), (-11,0,-121/2).

Thus, imposing P(z)=P(w)=u, the v difference has quadratic coefficient
+1/4, exactly (0-(-1/27))/(4/27). This verifies the nonzero length-two
local defect directly from original polynomials, independently of the
factor-count argument. Exact SymPy differentiation/substitution produced
these six rational values; no numerical approximation or elimination was
used. The full-sheet oracle is the exceptional fibre formula, rather than
an invalid generic residual-sheet formula with P in its denominator.

## Exceptional lines and nonclaims

The count is over C(m,b), not every specialization. Tangencies can merge
roots. Moreover genuine P=0 full collisions occur on special lines:
(s,t)=(1,-1/3),(-1,-1/3) both have
(P,v,W)=(0,-4/27,-1/27), and both lie on

    Y=(2/9)X+53/81.

Consequently J=I:P^infinity must NOT be asserted fibrewise on that line:
saturating by P there also deletes these genuine collisions. Global
closure and specialization of saturation need not commute. Slope zero
and vertical lines also require their own counts; none is supplied here.
The direct defective pair above is a local oracle, not certification that
its entire parameter fibre lies in the generic open set.

Consumer: a proposed global complete-intersection residue mechanism must
retain this 544 contribution, or justify an actual Keller-specific rule
that removes its analogue. The control does NOT make all two-equation
finite-part residue identities survive saturation. Conversely the basic
residue-Jacobian identity is tautologically a length formula on each
remaining support; its change alone supplies no contradiction and no
universal inverse identity. Any stronger global numerator/degree identity
requires a new theorem. No authority files, commits or pushes changed.

## Continuation: the canonical Keller weight 1/h has nonzero correction

This bounded continuation is also **AUTHOR-PROOF / EXACT-COMPUTATION-SCOPED**.
It establishes nonvanishing, not a universal secant-degree theorem.

First check the geometric sign independently. For an actual pair (P,Q)
with constant bracket kappa, put f=D_P, g=D_Q and
J0=det(d(f,g)/d(z,w)). On their off-diagonal common zero locus, implicit
differentiation with respect to m,b gives

    pr_z^*(dx wedge dy) = -kappa/(h J0) dm wedge db.

Indeed f_z=P_line'(z)/h, f_w=-P_line'(w)/h, and similarly for g;
f_m-z f_b=P_y(w), g_m-z g_b=Q_y(w). Cramer's rule shows that the
coefficient of dz wedge (z dm+db) is
[P_y(w)Q_line'(w)-P_line'(w)Q_y(w)]/(h J0)=-kappa/(h J0).
This calculation is on the unramified locus of the secant projection.
Thus the corresponding trace is -kappa times Res[1/h;f,g].

For the sheared control retain f=D_P, g=D_v. At a removed pair (a_i,a_j)
over the same v0, write inverse branches

    z_i(u)=a_i+alpha_i u+(beta_i/2)u²+...,
    v_i(u)=v0+c_i u²+e_i u³+...,
    alpha_i=1/P'(a_i), beta_i=-P''(a_i)/P'(a_i)^3,
    c_i=v''(a_i)/(2P'(a_i)^2),
    e_i=v'''(a_i)/(6P'(a_i)^3)
          -v''(a_i)P''(a_i)/(2P'(a_i)^4).

Use u=P(z), q=P(w), then a=u-q,q as ordered coordinates. Both changes
preserve the displayed order and give determinant alpha_i alpha_j.
Multiplication of the two denominator functions by h changes the
residue numerator 1/h into h. Elimination of a therefore gives the
one-variable residue

    Res_(u=0) [(z_i(u)-z_j(u)) z_i'(u)z_j'(u)
                    /(v_i(u)-v_j(u)) du].

Define

    A0=(a_i-a_j)alpha_i alpha_j,
    A1=(alpha_i-alpha_j)alpha_i alpha_j
         +(a_i-a_j)(beta_i alpha_j+alpha_i beta_j).

The exact local correction is

    R_ij=A1/(c_i-c_j)-A0(e_i-e_j)/(c_i-c_j)^2.       (13)

In particular R_ji=R_ij: involution does not cancel this weight.
All denominators are nonzero on the generic open already specified.

### Exact nonzero certificate with direct polynomial-jet oracle

`weighted_check.py`, run with `sage -python`, computes (13) for every
ordered pair over the rational line m=b=1, reduced modulo 101. Both root
polynomials split in GF(101^12). The program verifies that all 24 roots
are distinct, P' is nonzero, and W-values are distinct within each group.
It computes the contributions

    v0=0:       68 in GF(101),
    v0=-4/27:   51 in GF(101),
    total:      18 in GF(101), nonzero.

This is a rigorous characteristic-zero NONVANISHING certificate for the
rational correction at m=b=1, not an extrapolation from numerical samples.
The sum is symmetric in all roots, hence belongs to Q. Its denominators
are units at 101 by the verified root and W separations; reduction
therefore commutes with this finite sum. A zero rational value would
reduce to zero. The nonzero reduction proves nonzero rational value.
It also proves that the generic rational correction is not identically
zero. The exact large rational numerator/denominator is not needed.

Independent oracle: the program substitutes the explicit inverse cubic
jet z_i(u) into the ORIGINAL univariate P and v and verifies
P(z_i(u))=u+O(u^4), v(z_i(u))=v0+c_i u²+e_i u³+O(u^4).
It also independently derives c_i=W(a_i)/(2v0+4/27) and
e_i=W'(a_i)/[(2v0+4/27)P'(a_i)] from the full-output surface equation
and checks equality at every root. Thus the correction is checked using
both original polynomial local jets and the independent W-fibre identity,
without eliminating a large two-variable ideal. Additional ordinary
rational lines (m,b)=(2,1),(2,3),(3,2) give totals 32,23,70 modulo 101;
these checks are corroboration, not needed for nonvanishing.

Executable SHA256:
`225a3f63afefec2d6a0e089eeb9d741be6010c88068ecb80b9cbf85f7cf2b6af`.
Run output is `weighted-results.log`; final process exited 0. A first
implementation used an unavailable Sage series O-method and exited 1;
replacing it with O(u^4) fixed the API error before this successful run.
No failed mathematical test was suppressed.

### The control's own source-area weight has ZERO correction

This distinction is essential. The control has {P,v}=P², not constant
Jacobian. Applying the same Cramer calculation to it gives its actual
source-area weight -P(w)²/h. In the local expression above multiplication
by u² cancels the order-two denominator, leaving a regular one-form.
Consequently each removed pair contributes zero for this true control
source-area weight, not merely zero after summation. This is the exact
zero/negative control for the proposed symplectic interpretation.

Therefore the requested Keller-transplanted weight 1/h DOES detect the
saturation defect (nonzero correction), whereas preservation of the
control's own symplectic source volume does not. A useful next theorem
must connect constant Jacobian to a global constraint on this weighted
residue. Nonvanishing of this control correction by itself supplies no
such global constraint, degree inequality, or unrestricted inversion.
