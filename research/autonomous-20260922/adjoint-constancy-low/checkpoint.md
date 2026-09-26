# Constancy of the finite adjoint kernel: Low checkpoint

22 September 2026. OPEN; no constancy theorem or source counterexample.
Owner: adjoint_constancy_low. Source revision at freeze is recorded separately.
Original carrier throughout is S=C[x,y], B=C[u], K=C(u).

## Exact attempted implication

For nonsingular u of degree d with geometrically integral generic fibre,
alpha=-dx/u_y and a legitimate reduced boundary marking D, determine whether
W_D=K(W_D intersect V_d), V_d=C[x,y]_{<=d-2}. The carrier theorem proves
W_D lies in K V_d and M_D=W_D intersect B V_d; it does not prove the
requested descent to C. Neither full E nor actual polynomial-mate D is
resolved in this checkpoint. No result is promoted.

## First unresolved bridge

Resolve the polynomial pencil u:P2 -->> P1 by blowups at its fixed
indeterminacy points. Generic fibre singularities are then resolved by a
fixed surface, but the intersection of the generic fibre with a horizontal
boundary divisor moves with u. To prove constancy one must show that the
low-degree adjoint conditions at those moving intersections are generated
by C-linear conditions in the original degree-at-most-d-2 coefficients.
The mere existence of the fixed resolution does not establish this.
In a boundary valuation, a coefficient in K has valuation zero but a
nonconstant residue; cancellation between terms with coefficients in K
therefore cannot be dismissed using the valuations of the original
C-monomials alone. The carrier degree bound is the possible missing
rigidity, not a justification already supplied by resolution.

A useful exact next checkpoint for Max is to construct the fixed-resolution
log-adjoint restriction sequence and prove that its image in K V_d is the
K-extension of a C-subspace, or exhibit a horizontal valuation where this
fails within the degree cutoff. For actual D, keep precisely the mate-polar
horizontal components; proving a statement for all E need not settle D.

## A suggested moving-coefficient example collapses algebraically

The strategy worker suggested z=x^3 y-1, T=z^2+x^4, P=xT,
u=P-T^2 z/5, and rational slice v=1/(2P^2), with a proposed full
rank-ten marked coefficient basis

    xP, x^2, x^2P, x^3/P, x^3, x^3P,
    x^4/P^2, x^4/P, x^4, x^4P.

I did not audit the geometric model, nonsingularity, slice sign, or
completeness of that suggested basis: no source theorem is claimed here.
The proposed coefficient dependence itself disappears by exact identities:

    u*x^3/P = x^3-x^2*T*z/5,
    u*x^4/P^2-x^4/P = -x^2*z/5,
    u*x^4/P = x^5-x^3*T*z/5.

Replacing x^3/P by the first polynomial is invertible over K. Replacing
the pair (x^4/P^2,x^4/P) by the last two polynomials has determinant u^2,
nonzero in K. All replacement polynomials are fixed elements of C[x,y].
Their degrees are 14, 6, 15; all unchanged entries have degree at most 13.
Since deg u=20, every entry lies inside V_d. Thus IF the proposed full
basis is valid, its entire marked space is defined over C. This identity
check rejects this particular proposed dependence mechanism; it is not
another independently audited constant-family calibration and gives no
universal implication. Further work on this example is unnecessary for
the present question.

## Scope and handoff

No arbitrary selected subspace was offered as a control. No relaxed
full-E counterexample, actual-D counterexample, or rational-mate obstruction
was obtained. Briancon, cyclic and quadratic constant calibrations remain
consistent with either outcome. The first attempt has reached the moving
horizontal-adjoint bridge above; escalate this exact bridge to Astra Max.
No authority file, index, commit or push was changed.
