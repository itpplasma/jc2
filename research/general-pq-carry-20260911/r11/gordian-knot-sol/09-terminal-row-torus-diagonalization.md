# Exact terminal row diagonalization: composition mode plus angular translation

2026-09-16. Evidence: AUTHOR PROOF, independent review pending.
Decision: FOLLOW THROUGH.

This note rewrites the complete terminal linear row operator of R10-07 in the two logarithmic target-torus directions from R11 note 03. It proves that the unique resonant angular mode is exactly infinitesimal translation of the terminal Belyi coordinate.

## 1. Terminal row operator

At a terminal positive contact write

    F=h(z)t^s + lower,
    G=k(z)t^q + lower,                                  (1)

with

    s=mD,
    q=nD,
    S=s+q=(m+n)D,                                       (2)

and

    D*(n h'k-m h k')=-H*kappa,
    c=H/D.                                               (3)

At relative drop r, let f,g be the new linear variations of the F,G rows. R10-07 proves the exact linear row operator

    L_r(f,g)=U'+(S-r)V1,                                (4)

where

    U=q k f-s h g,
    V1=h'g-k'f.                                         (5)

The nonlinear forcing from earlier rows is separate; (4) is the homogeneous/new-column operator.

## 2. Relative multiplicative coordinates

Write

    a1=f/h,
    b1=g/k.                                              (6)

Choose Bezout integers A,B with

    A*m+B*n=1.                                           (7)

Define the radial/common coordinate and angular coordinate

    rho=A*a1+B*b1,
    theta=m*b1-n*a1.                                    (8)

The transformation is unimodular, with exact inverse

    a1=m*rho-B*theta,
    b1=n*rho+A*theta.                                   (9)

The interpretation is intrinsic:

- theta is the infinitesimal logarithmic variation of

      psi=k^m/h^n,

  since `delta log psi=m delta log k-n delta log h`;

- theta=0 gives `(f,g)=rho*(m h,n k)`, the common-power/radial composition direction.

Let

    R0=h^A k^B.                                          (10)

This is the terminal leading coefficient of the target radial character `P^A Q^B`.

## 3. Diagonalized row formula

From (2),(5),(6),(8),

    U=D*h*k*(n*a1-m*b1)
      =-D*h*k*theta.                                    (11)

Also

    V1/(h*k)
      =(h'/h)b1-(k'/k)a1
      =rho*(n h'/h-m k'/k)
       +theta*(A h'/h+B k'/k).                          (12)

Using (3) and (10),

    V1=-c*kappa*rho+h*k*(R0'/R0)*theta.                 (13)

Substitution into (4) gives the exact torus-diagonal form

    L_r
      =-D*(h*k*theta)'
       +(S-r)*[-c*kappa*rho
                +h*k*(R0'/R0)*theta].                   (14)

No root, resultant, coefficient or minor was inverted. Only the prescribed unit kappa and positive integers enter the coordinate interpretation.

## 4. Every nonresonant row solves the radial/common coordinate

For

    r != S,                                              (15)

the coefficient of rho in (14) is the nonzero constant

    -(S-r)c*kappa.                                      (16)

Hence for any chosen theta and any prescribed row forcing W(z), the equation

    L_r=W                                                (17)

has a UNIQUE rational rho:

    rho=
      [-D*(h*k*theta)'
       +(S-r)h*k*(R0'/R0)*theta-W]
      /[(S-r)c*kappa].                                  (18)

Polynomial/source-mark compatibility of the resulting f,g remains nontrivial, but there is no intrinsic local differential obstruction in the radial/common variable away from r=S. This is the torus-coordinate version of R10-07's observation that the unrestricted local row map is surjective.

## 5. The unique resonant row

At

    r=S,                                                 (19)

the entire rho direction disappears and

    L_S=-D*(h*k*theta)'.                                (20)

Thus the homogeneous resonant row `L_S=0` is equivalent to

    h*k*theta=C0                                        (21)

for a constant C0, while rho is completely free at this row.

The free rho direction is exactly the infinitesimal common-power mode

    (f,g)=rho*(m h,n k)                                 (22)

when theta=0. It is the terminal face shadow of polynomial target composition modes and must be fixed only by global marks/gauges, not by another local source ODE.

## 6. The angular resonance is infinitesimal Belyi translation

The terminal contact identity (3) gives

    psi'/psi
      =m k'/k-n h'/h
      =c*kappa/(h*k).                                   (23)

Since theta is `delta log psi`, (21)-(23) yield

    theta=(C0/(c*kappa))*psi'/psi.                      (24)

Hence

    delta psi=psi*theta
             =(C0/(c*kappa))*psi'.                      (25)

But (25) is exactly the infinitesimal variation produced by translating the terminal angular coordinate

    z -> z+epsilon*C0/(c*kappa).                        (26)

**Theorem 6.1.** The only nontrivial angular homogeneous resonance of the complete terminal row operator is infinitesimal translation of z. There is no separate hidden angular deformation at the resonant row.

This agrees with the exact terminal passport: the face contact family is rigid modulo the coordinate translation and the common/radial composition direction.

## 7. Relation to the two global torus derivations

R11 note 06 proved that the second global target-torus derivation W induces on the terminal residue field

    Wbar=(h*k/(c*kappa)) d/dz,
    Wbar(psi)=psi.                                      (27)

Therefore the resonant angular variation (24) is equivalently

    theta=(C0/(h*k))
         =(C0/(c*kappa)) d(log psi)/dz,                 (28)

while Wbar is the logarithmic Euler derivation in psi. The row resonance is thus the tangent to changing the ORIGIN of the angular z-coordinate, not a deformation of the Belyi passport.

## 8. Consequence for H9/H10 architecture

The local terminal row complex now has exactly two geometrically transparent freedoms at its unique resonance:

1. common-power/composition mode rho;
2. angular coordinate translation.

Both are gauge-like at the face level. Therefore any genuine source obstruction must come from the fact that the original globally marked polynomial pair fixes these freedoms across all rows/endpoints.

This sharply matches the R10-09 dual picture:

- the face adjoint alone cannot exclude a contact;
- legal target gauges remove the polynomial composition kernel;
- only global lower-row/endpoint compatibility can create a nonzero source separator.

The remaining Gordian-knot target can now be stated as:

    prove that after quotienting the two exact terminal gauge directions,
    the complete globally marked lower-row complex has no sourced solution.

Equivalently, prove that H10 compatibility would integrate the local radial eigenfunction to a global rational object; R11 note 08 then gives an immediate contradiction.

## 9. Exact boundary

Equation (14) diagonalizes the NEW-row operator. It does not by itself diagonalize the nonlinear forcing from earlier rows or the literal source-column graph. Polynomiality of rho in (18) and compatibility with original support marks remain load-bearing.

No statement that all lower rows are globally solvable or globally impossible is made.

NEXT ACTION: transport the two gauge directions through the exact original-source dictionary and R10-09's canonical target gauge, then compare the first nongauge compatibility functional with the all-m moment `I_1`. The desired theorem is that this functional is precisely the obstruction to globalizing the local V-eigenfunction.