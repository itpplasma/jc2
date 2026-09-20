# B0 — Equilibrium algebra and all-face formal control

20 September 2026. **AUTHOR-PROOF / EXACT CONTROL; independent Luna review required.**

This packet records a global necessary condition for a polynomial Keller eigenpair and an explicit control showing that complete dominant-face rational-time compatibility plus all-order formal Keller compatibility is still insufficient for a polynomial source.

## 1. Global equilibrium-ideal condition

Let

    X=(C x+S_y) partial_x-S_x partial_y,
    C=r+s,

and suppose P,Q are polynomials with

    J(P,Q)=1, XP=rP, XQ=sQ.

Then

    (Xx,Xy)=(P,Q).

Indeed

    [Xx,Xy]^T =
      [[r Q_y,-s P_y],[-r Q_x,s P_x]] [P,Q]^T,

and the coefficient matrix has constant nonzero determinant rs.

Differentiating the eigen-equations and reducing modulo (P,Q)=(Xx,Xy) gives

    d(P,Q) DX = diag(r,s) d(P,Q).

Since d(P,Q) is invertible, every finite zero of X has linearization similar to diag(r,s). In particular

    det DX-rs belongs to (Xx,Xy).

For the canonical potential this is

    det Hess(S)-C S_xy-rs
      in (C x+S_y,S_x).                              (1)

This is an original-ring global condition, not a face condition.

## 2. Explicit all-face/formal control

Take

    r=8, s=9, C=17,

and

    S=x^2(x y^2-1)^6-9xy+(9/2)x^2 y-(25/8)y^4.

Let X=(17x+S_y)partial_x-S_x partial_y.

The support polygon has vertices

    (2,0), (8,12), (0,4), (1,1).

Every strictly dominant minimum Hamiltonian face has an exact rational time in its own zero-fiber localization.

The two nonmonomial strictly dominant faces are

    h1=x^2(xy^2-1)^6,
    h2=x^8 y^12-(25/8)y^4,

with exact times

    R1=-y/[2x(xy^2-1)^5],
    R2=-xy/(4h2),

and direct differentiation gives

    J(h1,R1)=1,
    J(h2,R2)=1.

The remaining relevant strictly dominant vertices are monomials c x^i y^j with i!=j and have

    R=xy/[(i-j)h].

The other polygon edges have minimum face weight equal to the Jacobian weight sum and are not strictly dominant. Thus the complete dominant-face test passes.

## 3. Yet no polynomial Keller eigenpair exists

The point (1,1) is an actual finite zero of X. Direct differentiation gives

    DX(1,1)=[[17,-75/2],[-9,0]],

so

    det DX(1,1)=-675/2,

whereas rs=72. This violates (1). Therefore no polynomial P,Q with J(P,Q)=1 and eigenvalues 8,9 can exist for this X.

This is not a Keller counterexample; it is a falsifier of the implication

    all dominant faces have localized rational times
      => polynomial Keller eigenpair.

## 4. All-order formal Keller compatibility nevertheless holds

Use linear coordinates

    z=x, w=y-2x.

The linear part of X is

    D0=8 z partial_z+9 w partial_w.

For every homogeneous degree n>=2, all eigenvalues 8i+9j are at least 16. Hence D0-8 and D0-9 are invertible on that degree. Homogeneous recursion therefore constructs unique formal series

    Phat=z+O(2), Qhat=w+O(2)

satisfying

    X Phat=8 Phat, X Qhat=9 Qhat.

Since div X=17,

    X J(Phat,Qhat)=0.

The positive linear spectrum implies every formal invariant is constant, and the linear terms give

    J(Phat,Qhat)=1.

Thus this finite polynomial S satisfies every formal coefficient equation to all orders while failing the global polynomial eigenpair condition.

## 5. Exact lesson for B0

Neither arbitrarily deep compatible prefixes, nor complete formal Keller solvability, nor rational-time compatibility of every strictly dominant Hamiltonian face proves polynomial continuation. A closing B0 argument must use an additional global source constraint such as (1), finite support termination with a proved source adapter, or an equivalent global algebraic condition.

The control has genuinely independent nonlinear directions and therefore lies outside the special one-ray family classified in B0/15--16 and outside the nonlinear-ray exclusion in B0/17.

Independent review should directly differentiate h1,R1,h2,R2, reconstruct the support polygon and dominance inequalities, verify X(1,1)=0 and the determinant, and rebuild the homogeneous formal recursion. No CAS/gate/Lean or independent review is claimed here.