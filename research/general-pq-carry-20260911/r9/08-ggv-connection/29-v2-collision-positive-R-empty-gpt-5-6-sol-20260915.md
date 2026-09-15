# R9-08 theorem: the v=2 collision branch with v(R)>0 is empty

Status: AUTHOR PROOF. This uses the repaired root equation `K(r)=0`; the scalar source equation is not needed.

Retain the v=2 notation

    z=delta/theta,
    R=B/A,
    x=zR-1,
    C=4/R+1+2z(3k-1)-2k*pi,
    r=(C-2z)/C,

and the normalized residual cubic `Kbar=theta^-2 K`.

Assume

    z=1 (mod pi),
    rho:=v(R)>0.                                          (1)

Then x is a unit with

    x=-1 (mod pi).                                        (2)

## 1. The quotient root approaches 1 at exactly the R scale

Because `4/R` is the unique negative-valuation term in C,

    v(C)=-rho.

Put

    u=1-r=2z/C.                                           (3)

Then

    v(u)=rho.

Moreover

    C R=4+R[1+2z(3k-1)-2k*pi]=4 (mod maximal ideal),

so

    u/R=2z/(CR)=2  (mod pi).                              (4)

Thus the missing root equation from checkpoint 27 would require a root of Kbar at `r=1-u` with the precise first displacement (4).

## 2. Exact endpoint data of Kbar

The identities from checkpoint 24 are

    Kbar(1)=2 z^2 R,                                      (5)

    Kbar'(1)=2z(1+R+zR)-4kzR*pi.                         (6)

Hence under (1),

    Kbar(1)/R =2  (mod pi),
    Kbar'(1)   =2  (mod pi).                              (7)

The coefficients of Kbar are integral here because z and x are integral units. Therefore Kbar''(1) and Kbar''' are integral.

## 3. Taylor expansion contradicts Kbar(r)=0

Expand at y=1:

    Kbar(1-u)
      =Kbar(1)-u Kbar'(1)
        +(u^2/2)Kbar''(1)-(u^3/6)Kbar''' .                (8)

Divide by R. By (1),(3), every term from u^2 onward has strictly positive valuation after division by R. The residue of the first two terms is, using (4),(7),

    2 - (2)(2) = -2 =1  (mod 3).                         (9)

Thus

    Kbar(1-u)/R =1  (mod pi),

so Kbar(r) is nonzero. This contradicts the indispensable quotient-root condition `K(r)=0`.

## Theorem

No full corrected next-band v=2 solution in the Laguerre collision disc has `v(R)>0`.

No assumption on the collision depth `v(z-1)`, root simplicity, or the scalar source equation is used. Repeated degree-three defect placements are included because every v=2 configuration still requires the quotient root r to be an actual root of the same cubic K.

## Remaining collision branch

After checkpoints 28-29, only

    v(R)<0

remains in `z=1 mod pi`.

## Persistence decision

**FOLLOW THROUGH.** For `v(R)<0`, x=zR-1 has the same negative valuation as R. Rescale Kbar by x before reduction. The quotient-root formula has C integral to leading order rather than dominated by 4/R. Classify the possible residue of r from the rescaled cubic and the exact contact formula; then compare with the scalar source equation. If no contradiction appears, spend the sparse polynomiality congruence.
