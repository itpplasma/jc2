# B0 — Global equilibrium ideal and finite-zero budget

20 September 2026. **AUTHOR-PROOF; fresh Luna review required.** B0 remains OPEN.

## 1. Exact source identity

Let P,Q in C[x,y] satisfy J(P,Q)=1 and

    X(P)=rP, X(Q)=sQ, r,s>0.

Write X=A partial_x+B partial_y. The eigen-equations give

    [A,B]^T =
      [[r Q_y,-s P_y],[-r Q_x,s P_x]] [P,Q]^T.          (1)

The coefficient matrix has determinant rs. Its inverse is polynomial with constant denominator rs. Hence the generated ideals are equal:

    (A,B)=(P,Q).                                         (2)

This is stronger than equality of zero sets.

For the canonical potential,

    A=(r+s)x+S_y, B=-S_x.                                (3)

Therefore the finite zero scheme of X is exactly the reduced single point cut out by P=Q=0 whenever that target fibre exists; after centering at an actual source point over target zero, that point is the chosen source origin.

## 2. Linearization congruence in the original polynomial ring

Differentiate X(P)=rP and X(Q)=sQ. In matrix form,

    d(P,Q) DX + X(d(P,Q)) = diag(r,s) d(P,Q).

Every entry of X(d(P,Q)) lies in the ideal (A,B)=(P,Q), because X applied to any polynomial is A f_x+B f_y. Reducing modulo I=(P,Q),

    d(P,Q) DX = diag(r,s) d(P,Q) mod I.

Since det d(P,Q)=1, its inverse is polynomial. Thus in M_2(C[x,y]/I),

    DX = d(P,Q)^(-1) diag(r,s) d(P,Q).                    (4)

Consequently the complete characteristic polynomial is fixed modulo I:

    tr(DX)-(r+s) in I,
    det(DX)-rs in I.                                      (5)

The trace identity is globally zero because div X=r+s. The determinant condition is the substantive one.

Using (3),

    DX=[[r+s+S_xy,S_yy],[-S_xx,-S_xy]],

so

    det DX
      = S_xx S_yy-S_xy^2-(r+s)S_xy
      = det Hess(S)-(r+s)S_xy.

Therefore every polynomial Keller eigenpair satisfies the literal ideal membership

    G_S:=det Hess(S)-(r+s)S_xy-rs
       in ((r+s)x+S_y,S_x).                               (6)

No evaluation at a guessed point, genericity, or formal completion is needed.

## 3. A stronger quotient statement

Because (A,B)=(P,Q) and J(P,Q)=1, the quotient

    C[x,y]/(A,B)

is one-dimensional over C after centering at a source point over (0,0). Thus (6) is equivalent to the scalar condition G_S(z0)=0 at that unique zero, but the ideal form is the reusable algebraic certificate.

More generally, without centering, any common zero z of A,B satisfies P(z)=Q(z)=0 by (1) and conversely. Since J(P,Q)=1, every such zero is simple. Hence:

**Theorem 23.** A polynomial vector field X with positive polynomial Keller eigenpair has no extra finite equilibria, and its equilibrium ideal is maximal and reduced. At its unique equilibrium the eigenvalues of DX are exactly r,s.

This supplies a global obstruction that the face and formal controls do not see.

## 4. Interaction with the RNS potential

For the canonical RNS potential of B0/01, (6) is an additional exact equation on the SAME polynomial S and its literal rectangle. It is independent of the finite spectral endpoint: no assumption S in C[P,Q] is used.

After any lawful source affine translation used to normalize pure potential edges, the statement transports by conjugating X; the equilibrium ideal remains the pullback of (P,Q). One must also transport the canonical-potential correction, as in packet 14. The determinant/eigenvalue statement is coordinate invariant under determinant-one affine source changes.

Thus a possible closing route is now sharply formulated:

    native rectangle + canonical first-order equations
      => force a second zero of ((r+s)x+S_y,S_x),
         OR force G_S nonzero in the one-point quotient
      => contradiction.

The all-order formal control in B0/18--19 shows why local formal eigenfunctions at the origin do not prevent a second bad finite equilibrium. The new requirement is genuinely global polynomial information.

## 5. Exact limitations

A general constant-divergence polynomial field can have one good equilibrium and other bad equilibria, or no polynomial eigenpair at all. The B0/18 control exhibits precisely this. Therefore constant divergence plus the correct origin spectrum is insufficient.

Equation (6) alone is also not a support-only contradiction: arbitrary polynomials S can satisfy it at one chosen point. A B0 closer must derive the extra equilibrium or determinant failure from the COMPLETE RNS support/eigenpair equations, not from a Newton polygon count alone.

No terminal node is removed.

## 6. Finite Luna obligations

1. Rebuild (1) with the repository Jacobian sign convention.
2. Verify the matrix determinant rs and the two-sided ideal equality (2).
3. Derive (4) in the quotient, checking the derivative-product rule.
4. Recompute det DX from (3), including the sign of the (r+s)S_xy term.
5. Check the centered quotient has length one using J(P,Q)=1 and the actual target-zero source point.
6. Replay B0/18's explicit bad-equilibrium control against (6) as a negative control.
7. Test transport under the affine edge normalization of packet 14.

No CAS/gate/Lean or independent review is claimed.