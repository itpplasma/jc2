# Terminal torus leading system: the face logarithmic class is automatically exact

2026-09-16. Evidence: AUTHOR PROOF, independent review pending.
Decision: FOLLOW THROUGH, but record a negative result for any leading-face-only H9/H10 obstruction.

This note combines the global second torus derivation of 03 with the exact terminal contact equations. It proves that the angular logarithmic class left by radial Euler inversion has no obstruction at the leading face: the first possible obstruction must occur in lower/global marked rows.

## 1. Terminal contact data

Assume the supplied terminal radial interface for an actual Keller pair has

    F(z,t)=h(z)t^(mD)+lower_t,
    G(z,t)=k(z)t^(nD)+lower_t,                          (1)

with `D,H>0`, `1<m<n`, `gcd(m,n)=1`,

    R-H=(m+n)D,
    D*(n h' k-m h k')=-H*kappa.                         (2)

Put

    c=H/D.                                               (3)

Choose Bezout integers `a,b` with

    a*m+b*n=1.                                           (4)

The global polynomial derivations from 03 are

    V=m P dP+n Q dQ,
    W=-b P dP+a Q dQ,                                   (5)

and satisfy

    V(P)=mP, V(Q)=nQ,
    W(P)=-bP, W(Q)=aQ,
    [V,W]=0.                                             (6)

## 2. W cannot have a positive terminal radial excess

Write the transformed polynomial derivation as a finite Laurent vector field

    W_chart=xi(z,t) d/dz+eta(z,t) d/dt.                 (7)

Let

    p=maxdeg_t xi,
    q=maxdeg_t eta.                                     (8)

Suppose

    L=max(p,q-1)>0.                                     (9)

The coefficient of `t^(mD+L)` in `W(F)=-bF` must vanish. If both possible leading terms occur it is

    xi_L h'+eta_(L+1) mD h=0;                           (10)

if one is absent its coefficient is simply zero. Likewise `W(G)=aG` gives

    xi_L k'+eta_(L+1) nD k=0.                           (11)

The determinant of this 2x2 system is

    D*(n h'k-m h k')=-H*kappa !=0.                      (12)

Thus both leading coefficients vanish, contradicting the definition of L. Hence

    maxdeg_t xi<=0,
    maxdeg_t eta<=1.                                    (13)

So the second target-torus derivation preserves the terminal radial valuation ring just as the Euler field does. This is not assumed from polynomiality; it follows from the TWO simultaneous terminal eigen-equations and the sourced Wronskian (2).

## 3. Exact residue derivation on the terminal boundary

Write

    xi=xi0(z)+lower_t,
    eta=eta1(z)t+lower_t.                               (14)

The top rows of `W(F)=-bF`, `W(G)=aG` give

    xi0 h'+mD eta1 h=-b h,
    xi0 k'+nD eta1 k= a k.                              (15)

Cramer's rule using (2),(4) yields

    xi0=D*h*k/(H*kappa)=h*k/(c*kappa),                  (16)

and

    eta1=-(a h'k+b h k')/(H*kappa).                     (17)

Thus W induces on the terminal residue field `C(z)` the polynomial derivation

    Wbar=(h k/(c*kappa)) d/dz.                           (18)

Define the target invariant face map

    psi=k^m/h^n.                                        (19)

Equation (2) gives

    Wbar(psi)=psi.                                      (20)

Thus the exact terminal Belyi/contact function is the coordinate in which the residue derivation is the logarithmic Euler field.

This recovers the R9-02 differential identity in Lie-theoretic form:

    psi'/psi=c*kappa/(h k).                              (21)

## 4. The canonical radial character and its invariant factor

Put the global target rational character

    r=P^a Q^b.                                          (22)

Then V(r)=r and W(r)=0. Its terminal top row is

    r=R0(z)t^D+lower_t,
    R0=h^a k^b.                                         (23)

Let `Yhat` be ANY nonzero formal terminal solution of

    V(Yhat)=-c Yhat                                     (24)

with leading term

    Yhat=t^(-H)+lower_t.                                (25)

After adjoining the rational power `r^c`, define

    Phi=Yhat*r^c.                                       (26)

Then exactly

    V(Phi)=0.                                           (27)

The terminal leading coefficient is

    Phi=R0^c+lower_t.                                   (28)

Thus the unresolved H9 formal tail is exactly the horizontal lift of the residue-field invariant `R0^c` for V.

## 5. The leading angular logarithmic class is automatically exact

Define as in 03

    ghat=W(Yhat)/Yhat.                                  (29)

It is V-invariant. Its terminal residue is determined only by (17),(25):

    g0=-H*eta1
      =(a h'k+b h k')/kappa.                            (30)

On the other hand (16),(23) give

    Wbar(log(R0^c))
      =c*xi0*R0'/R0
      =(a h'k+b h k')/kappa
      =g0.                                               (31)

Therefore the leading angular class is an EXACT logarithmic derivative in the algebraic residue field:

    g0=Wbar(R0^c)/R0^c.                                 (32)

Equivalently, the residue of `W(Phi)/Phi` is exactly the logarithmic derivative of its residue `R0^c`, as it must be.

**Consequence.** No leading-face-only residue/semi-invariant functional can be the missing H10 obstruction. The first possible obstruction lies in whether the V-horizontal lift of `R0^c` is an ACTUAL global invariant satisfying all source/endpoint/descent marks, i.e. in lower-row/global gluing.

This explains structurally why the H9 source face and exact Belyi passport can be completely consistent while universal H9/H10 remain open.

## 6. Relation to the exact terminal passport

R9-02 proves under the full terminal face hypotheses that

    psi=k^m/(Lambda h^n)

is a genus-zero three-value cover with passport

    over 0:        m^(nE),
    over infinity: n^(mE),
    over 1:        ((m+n)E-1), 1^((mn-m-n)E+1).          (33)

Multiplying psi by the nonzero Lambda merely rescales its value coordinate and does not alter (20)-(21) after the corresponding normalization.

The change

    R0=h^a k^b,
    psi=k^m/h^n                                          (34)

has unimodular exponent matrix, with inverse

    h=R0^m psi^(-b),
    k=R0^n psi^a.                                        (35)

So `(R0,psi)` are the two multiplicative face characters: R0 is the radial target character and psi the invariant angular character.

## 7. Exact new boundary

The face level is now fully diagonalized:

    V acts on the radial character r,
    W acts on the angular character psi,
    the formal negative V-eigenfunction is r^(-c) times a V-constant,
    its residue V-constant is R0^c,
    the residue angular logarithm is automatically exact.

Therefore the Gordian knot is NOT another leading/contact/Belyi identity. It is the failure (or impossibility) of the local invariant `R0^c` to globalize through the COMPLETE lower-row U1 source/descent system.

This makes the comparison with R10-09's last sourced moment `I_1` even sharper: any genuine H9-to-H10 identification must occur beyond the leading face, in the first nontrivial correction to the V-horizontal invariant Phi.

NEXT ACTION: compute the first correction of the V-horizontal lift Phi in terms of the lower terminal rows, and compare its angular logarithmic derivative with the first sourced U1/H10 moment. If an exact match is unavailable from the current coordinate dictionary, formulate the obstruction intrinsically as the failure of `R0^c` to lie in the image of the global V-constant field `L^V` under residue.