# Smooth multi-place plane curves with exact Liouville form in every positive genus

20 September 2026. **AUTHOR-PROOF; fresh independent Luna review required.** Authoring route: GPT-6 Astra Pro. Novelty: **NOVELTY-UNRESOLVED**. No independent review, repository gate or Lean run is claimed.

Initial live main: `4a2b9c28b473045db1c44fd8c84fbe2d22e4cfbd`. The live PLAN was rewritten at `df57466dd77818de0a1bdda184b87828ae5f8627` to request an exact smooth positive-genus multi-place counter-curve with Ob=0 in Attack B1, while parking E unless a plane-specific mechanism is supplied. Pre-write main: `e7d86783088310b8e2f827641163b6192e43af68`. The latest comparison added a separate retained-companion control and a fibre-escape review; neither is a premise here. All writes remain in the original C0 scope.

## 1. Quantified theorem and the exact target it refutes

For every ODD integer m>=3 and every c in C*, define literal polynomials in the ORIGINAL plane coordinates x,y:

    F_m = x^(m+2) (x^2-1)^(m-1) y^m,
    H_m = (1/2) x y (m+2-m x^2),
    a(x) = x(x^2-1),
    C_(m,c) = {F_m=c} subset A^2_(x,y).

**Theorem EC.** C_(m,c) is a smooth irreducible CLOSED affine plane curve. Its smooth projective completion has

    genus g=(m-1)/2,
    number of geometric places at infinity s=m+3=2g+4,
    dim H^1_dR(C_(m,c))=2m+1.

Nevertheless its entire Liouville class vanishes, with an ORIGINAL POLYNOMIAL primitive:

    x dy |_C = d(H_m|_C).                                      (EC)

Thus for EVERY g>=1, the explicit curve

    x^(2g+3) (x^2-1)^(2g) y^(2g+1)=1

has positive genus and multiple places at infinity, but Ob(C)=[x dy]=0. This annihilates every puncture residue and all 2g projective period coordinates, not just the residue part.

This is a counterexample to a genus/period-only exclusion of smooth multi-place plane curves. It is NOT a polynomial Keller counterexample. In particular this theorem does not assert the existence of a polynomial mate for F_m, or that this curve occurs in a hypothetical Keller map. A stronger actual-source requirement remains necessary.

## 2. One exact polynomial differential certificate

The following identity holds in the free polynomial differential module of the whole original plane, BEFORE restricting to a curve:

    2 F_m (dH_m - x dy) + a(x) y dF_m = 0.                    (1)

Here is a direct all-m verification. Logarithmic differentiation in the fraction field gives

    (F_m)_x/F_m = (m+2)/x + 2(m-1)x/(x^2-1)
                = (3m x^2-(m+2))/(x(x^2-1)),
    (F_m)_y/F_m = m/y,
    (H_m)_x = (y/2)(m+2-3m x^2),
    (H_m)_y-x = -(m/2)x(x^2-1).

Therefore both polynomial coefficients of (1) are zero:

    2F_m (H_m)_x + a y (F_m)_x = 0,
    2F_m ((H_m)_y-x) + a y (F_m)_y = 0.

Although fraction-field notation shortens this verification, (1) itself has polynomial coefficients with no denominator. On F_m=c, dF_m=0 and 2c is a nonzero scalar. This proves (EC) in the Kähler differential module of the actual affine coordinate ring.

For comparison with the PLAN's polynomial period criterion, put G=F_m-c and K=xy-H_m. The same certificate gives the STRONGER identities

    J(F_m,H_m)=x (F_m)_x,
    J(K,G)=y G_y                                              (2)

in C[x,y], not just modulo (G). Thus the curve passes the exact polynomial criterion in the live plan.

## 3. Smoothness and actual affine coordinate ring

At every point of C_(m,c), the elements x, y and x^2-1 are nonzero. Indeed their powers multiply to c. More strongly they are units of its coordinate ring: in a commutative ring, every factor of an invertible product is invertible.

Consequently

    (F_m)_y = m F_m/y = mc/y

is nowhere zero on this curve. C_(m,c) is smooth as an affine scheme. No affine critical point is deleted after choosing the curve; it is already a smooth CLOSED subvariety of the original A^2.

We prove irreducibility and identify its complete boundary by explicit mutually inverse ring maps, rather than by a numerical genus guess. Set on C_(m,c)

    u=1/x,   v=x(x^2-1)y.

Then

    v^m=c(1-u^2),
    u!=0, v!=0.                                              (3)

Conversely, on the curve u^2+v^m/c=1 with u and v invertible, set

    x=1/u,
    y=c u^3 v^(1-m).                                        (4)

Equations (3)--(4) are regular maps of the specified affine schemes. Using x^2-1=(1-u^2)/u^2 and v^m=c(1-u^2), direct substitution gives both inverse compositions. Thus

    O(C_(m,c))
      ~= C[u,u^(-1),v,v^(-1)]/(u^2+v^m/c-1).                (5)

The polynomial 1-v^m/c is squarefree for c!=0. It has a simple zero and hence is not a square in C(v). Therefore u^2-(1-v^m/c) is irreducible over C(v), and its polynomial coordinate ring, as well as its nonzero localization in (5), is a domain. This proves irreducibility of the original curve.

The full affine hyperelliptic curve u^2+v^m/c=1 is smooth too: simultaneous vanishing of 2u and m v^(m-1)/c would contradict its equation.

## 4. Complete genus and infinity calculation

Take the smooth projective completion of u^2=1-v^m/c. The v-map has degree two. Its m finite branch values are the distinct roots of v^m=c. Since m is odd, infinity is one further branch value, with one point above it. There are no other branch points. In characteristic zero the ramification contribution at each is one. Riemann--Hurwitz therefore gives

    2g-2 = 2*(-2)+(m+1)=m-3,
    g=(m-1)/2.                                             (6)

The original affine curve (5) omits precisely the following points of that completion:

* u=0, v^m=c: m distinct points;
* v=0, u=+1 or -1: two points;
* the unique point above v=infinity: one point.

There are exactly s=m+3 points. To verify that these are ACTUAL places at infinity of the original embedding, and not removable source deletions, calculate x,y with (4).

At each u=0 point, u is a uniformizer because v is nonzero and the equation solves v analytically as a function of u. There

    ord(x)=-1, ord(y)=3, ord(x dy)=1.

At v=0, u=+/-1, v is a uniformizer and u-(+/-1) has order m. Thus

    ord(x)=0, ord(x-(+/-1))=m,
    ord(y)=1-m,
    ord(H_m)=1-m, ord(x dy)=-m.

The values of the unit x at these two points are respectively +1 and -1. At the unique hyperelliptic infinity point,

    ord(v)=-2, ord(u)=-m,
    ord(x)=m, ord(y)=-(m+2),
    ord(H_m)=-2, ord(x dy)=-3.

At each omitted point, at least one original coordinate has a pole. Every other point has both coordinates regular by the affine isomorphism (5). This proves completeness of the boundary of the ORIGINAL embedding, even if its projective plane closure is singular at infinity. We use the smooth projective normalization throughout.

The m+3 punctures are geometric points over C. In the family over C(c), the m points v^m=c form closed residue-field orbits and must be counted with their degrees, not collapsed to one puncture.

The usual smooth affine-curve formula now gives

    dim H^1_dR(C_(m,c))=2g+s-1=2m+1.

Equation (1) annihilates one distinguished class in this nonzero cohomology; it does not assert that the cohomology vanishes.

## 5. How the family was constructed

This section is a derivation, not an additional hypothesis. Define the polynomial vector field

    X=a(x) partial_x + (2/m-a'(x)) y partial_y.

It has constant nonzero divergence 2/m and X(F_m)=0. Since its contraction with dx wedge dy vanishes on the tangent line to any smooth invariant curve, the identity

    x dy - (m/2) i_X(dx wedge dy)=d(H_m)

produces (EC). Both this construction and the expanded certificate (1) are available for independent checking. Constant divergence alone is not a Keller hypothesis.

## 6. A rational mate exists, with its exact forbidden poles

Equation (1), differentiated on the surface, gives the rational Jacobian-one pair

    Q_m = -a(x)y/(2F_m),
    J(F_m,Q_m)=1.                                         (7)

Indeed dH_m=x dy-A dF_m for A=a y/(2F_m). Exterior differentiation gives dA wedge dF_m=dx wedge dy, and hence J(F_m,-A)=1.

But the mate is explicitly

    Q_m=-1/[2 x^(m+1)(x^2-1)^(m-2)y^(m-1)].              (8)

Its poles along x=0, x=+/-1 and y=0 are genuine for m>=3. The pair is regular only on the principal open F_m!=0, not on the whole polynomial plane. F_m itself has affine critical points (for example on y=0), so it cannot have ANY polynomial constant-Jacobian mate. This confirms exactly why (EC) is a control rather than a Keller counterexample.

Generic fibre units also matter: x,y,x^2-1 are nonconstant units in O(C_(m,c)). The reduced Keller programme has a separate constant-unit theorem for its all-irreducible-fibre generic source. This example does not meet that stronger condition.

## 7. Concrete first cases and embedding scope

m=3 gives a genus-one, six-puncture curve

    x^5(x^2-1)^2 y^3=1,
    H_3=xy(5-3x^2)/2.

m=5 gives a genus-two, eight-puncture curve

    x^7(x^2-1)^4 y^5=1,
    H_5=xy(7-5x^2)/2.

The result does not refute the reviewed squarefree superelliptic exclusion in its ORIGINAL embedding. The map (x,y)<->(u,v) is a rational change on the specified opens, not a polynomial plane automorphism preserving the Liouville class. Exactness of x dy is a property of an embedded curve, not merely its abstract isomorphism class.

Nor does this settle the refined TWO-place question: s=2g+4, never two. It answers the live plan's explicitly offered multi-place counter-curve alternative and prevents a universal positive-genus exclusion based only on Ob=0.

## 8. Dependencies, literature, tests and first remaining condition

Read dependency: `research/unblock-round-20260920/packets/P-INV-B-fibres-5.md` and its scoped review `verifier-reports/INV-B-5-luna-review.md` at `df57466dd77818de0a1bdda184b87828ae5f8627`. That review accepts the necessary Keller-fibre period condition, not a universal multi-place exclusion. The present construction is elementary and does not assume any open E bridge or unreviewed one-place theorem.

Primary classical input checked in this continuation: Stacks Project, Section 53.12, tag 0C1B, Riemann--Hurwitz in characteristic zero, https://stacks.math.columbia.edu/tag/0C1B . Its hypotheses are verified by the explicit separable degree-two map between smooth projective curves. No novelty claim is made for that formula or the constant-divergence construction. The exact family has not undergone an exhaustive priority audit.

A finite exploratory SymPy 1.14.0 calculation in this session checked both coefficients of (1) and J(F_m,Q_m)=1 for m=3,5,7,9. This is AUTHOR-CONTROL only, not an independent review or an all-degree computer proof. The all-degree proofs are written above; a reproducible script/receipt is supplied separately with its actual execution boundary.

The remaining polynomial-realization condition is NOT Ob(C)=0 alone. To use periods toward JC2 one must add a condition genuinely forced by the complete Keller source (for example the full family and both polynomial coordinates, the constant-unit structure, or an applicable escape/ramification constraint) and show that these curves fail it. The companion packet places the exact curve inside a whole-plane polynomial SUBMERSION, strengthening the control while keeping its reducible special fibres visible.

Fresh Luna obligations: reconstruct the two coefficient identities, both inverse coordinate maps, irreducibility, all m+3 boundary points and orders, genus and residue weights, the sign in (7), and the exact failure of whole-plane polynomial matehood. Check c=0 and even m as outside the stated contract; adding y to H_m must break the claimed differential identity. No E, B0, C0 or JC2 closure is claimed.