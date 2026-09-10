# A Newton-polygon trichotomy for nowhere-vanishing gradient, and the search it dictates

10 September 2026. CONTROLLER DERIVATION with exact checks. Novelty NOT claimed;
a literature lane is checking prior art. Corrects and supersedes the criterion
this controller first proposed and immediately refuted by its own test.

## 1. What was wrong, then right

FIRST ATTEMPT, REFUTED BY ITS OWN TEST. "grad P nowhere zero implies some edge
face polynomial has a repeated factor." False: P=x^2y^4+y has nowhere-vanishing
gradient and no edge face with a repeated factor.

THE MISSING HYPOTHESIS is the mixed volume. By Bernstein, the number of common
zeros of P_x,P_y in the torus equals MV(N(P_x),N(P_y)) unless the system is
degenerate. So no torus critical point forces EITHER MV=0 OR degeneracy. The
refuting example has N(P_x)={(1,4)}, a single point, so MV=0 and no degeneracy
is required. Computed: MV=0 for it and for x^2y^4+2x+3, while MV=4 for the
generic member x^2y^4+2xy^3+5xy^2+y^2+3y+7, which is indeed degenerate.

For an EDGE face, quasi-homogeneity makes a torus critical point the same as a
singular point of the face curve, hence a repeated factor. A VERTEX face is a
monomial and never has one.

## 2. The trichotomy

Let P have the sector shape (rectangle, corner coefficient 1, pure top row,
pure right column, signed strip) with A=alpha*p>=2, B=beta*p>=2, and suppose
grad P vanishes nowhere. Then exactly one of:

  (1) P_y is a monomial, i.e. P = x^A y^B + f(x);
  (2) P_x is a monomial, i.e. P = x^A y^B + g(y);
  (3) MV(N(P_x),N(P_y))>0, hence the system is Bernstein-degenerate and some
      EDGE face polynomial of P has a repeated factor.

MV=0 for two lattice polytopes in the plane means one is a point or both are
parallel segments; the pure top row and right column make the corner a vertex
of both derivative polygons, so the point case is exactly (1) or (2).

## 3. Cases (1) and (2) collapse to two parameters, using the Keller identity

THEOREM. In case (1) the Keller identity forces deg f = 1, so

    P = x^A y^B + a x + b,    a != 0.

Proof. B>=2 makes P_y = B x^A y^(B-1) vanish identically on y=0. Restricting
[P,Q]=c to y=0 leaves f'(x) Q_y(x,0) = c. A product of polynomials is a nonzero
constant only if each factor is a nonzero constant, so f' is constant. QED

Symmetrically, in case (2), restricting to x=0 with A>=2 gives
-g'(y) Q_x(0,y) = c and

    P = x^A y^B + a y + b,    a != 0.

Both families really do have nowhere-vanishing gradient: verified for
(A,B)=(2,4) and (3,6) in both cases, zero critical points each.

This is stronger than the corrected interior classification of
interior-collapse.md Section 5, because it uses the EXISTENCE OF A KELLER MATE,
not only the gradient condition. The four-parameter branch B found there
survives the gradient condition alone but its members with a nonmonomial P_x,
such as x^2y^4+2xy^3+5xy^2+y^2+3y+7, are pushed into case (3), where the
repeated-face condition applies.

## 4. The search strategy this dictates

For each sector, the search splits into three finite, structurally different
problems instead of one large coefficient system:

  (1) and (2): TWO-parameter families, explicitly x^A y^B + a x + b and
      x^A y^B + a y + b. Decide directly whether a Keller mate exists. These are
      small enough to settle by hand or by the repository's own tail recurrence.
  (3): impose that some edge face polynomial has a repeated factor. The pure
      top row and right column already fix the faces meeting the corner, so this
      is a condition on the remaining boundary coefficients of the Newton
      polygon, not on the full interior. It is a discriminant condition, so it
      is a hypersurface in each face's coefficients, cutting the dimension by
      one per face used.

That is the first search organisation here that is driven by the geometry
rather than by brute coefficient elimination, and it acts on the interior data
that both boundary lanes identified as load-bearing.

## 5. Non-claims

Nothing here excludes any sector. Cases (1) and (2) are not shown to be free of
Keller mates; that is the immediate next question. Case (3) is not shown to be
restrictive enough to be decidable. Bernstein's theorem and the Kouchnirenko
non-degeneracy notion are standard and quoted, not proved here. The novelty of
this combination is under separate literature review and is NOT asserted.
