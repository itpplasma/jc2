# Positive mixed volume does not imply a repeated face factor

Independent exact falsification of the edge inference in
research/counterexample-target-20260910/newton-trichotomy.md, input main
a0d3a14, reviewed file SHA-256
e0e449552c8de8e7638980925e48891abcfdcce2d2c077caf283ed66a2328736.
This is a scoped correction, not an audit of every assertion in that packet.

Put h=xy^2 and P=h^2+2h+y. Then

    P_x=2y^2(h+1),      P_y=4xy(h+1)+1.

The gradient vanishes nowhere. Indeed the exact polynomial certificate is

    8x^2(h+1)P_x+[1-4xy(h+1)]P_y=1.

Both derivatives are nonmonomial. The first derivative's Newton polygon is
the segment with endpoints (0,2),(1,4), whose direction is (1,2). The second
is the triangle with vertices (0,0),(1,1),(2,3). Its determinant-width
relative to (1,2) is max{0,-1,-1}-min{0,-1,-1}=1. Thus their BKK mixed
volume, area(K+L)-area(K)-area(L), is exactly one.

Nevertheless every edge polynomial of the support polygon of P is
squarefree in the Laurent ring C[x^±1,y^±1]:

    h^2+2h =h(h+2),
    h^2+y  =y(x^2y^3+1),
    2h+y   =y(2xy+1).

After removing monomial units, their binomials have primitive exponent
vectors (1,2),(2,3),(1,1). If the polygon convention adjoins the origin,
the additional vertical face is merely the Laurent unit y, so the same
conclusion holds.

At weight (2,-1), the face h^2+2h has weighted degree ZERO. Its two
derivatives have common torus factor h+1, although the face itself has
value -1 when h=-1. The gradient system is therefore degenerate without a
singular point of the face curve. The failed inference is the use of Euler's
weighted identity to conclude that a face critical point lies on that face's
zero locus: that requires nonzero weighted degree. This example also obeys
the asserted rectangle, pure top/right rows and signed strip for (A,B)=(2,4).

The valid conclusion to retain is degeneracy of the derivative initial
system. Requiring a repeated factor in a face of P would delete this exact
nowhere-critical control and is not a justified search filter. No Keller
mate or JC2 counterexample is asserted for this control.

The new packet's cases (1) and (2), after subtracting the constant, scaling
by their nonzero linear coefficient, and swapping x,y when needed, are
already excluded at every mate degree by ../diagonal.md. They need not be
reopened as unresolved small searches.

Local SymPy verified the polynomial certificate and the three face
squarefreeness checks; the mixed volume follows from the displayed exact
width calculation. No historical novelty is claimed.
