# R9-07 exact pairing of the source root with the ODE leading branch

Status: AUTHOR PROOF of an elementary consequence of the reviewed dictionary. No exclusion claim.

The reviewed dictionary `h2ii-family-resj-astra-20260914.md`, Section 4, gives the affine relation between the GGV leading coefficient

    lambda=[y^(2d)]A

and the tied source root `xi` (called `x` there):

    xi = ((4d-3)lambda + 3(2d+1)/4)/(3(2d-1)).           (1)

Let

    theta=sqrt(d/3),     p=2d-1.

The preceding checkpoint derived the two leading roots

    lambda_+ =  1/[4(2theta+1)],
    lambda_- = -1/[4(2theta-1)],                          (2)

and the two source roots

    xi_+ = (d+theta)/(2p),
    xi_- = (d-theta)/(2p).                                (3)

## Lemma: the pairing is branchwise `+` with `+`, `-` with `-`

Since

    4d-3 = 3(4theta^2-1)=3(2theta-1)(2theta+1),

substitution of `lambda_+` into (1) gives

    xi = [3(2theta-1)/4 + 3(6theta^2+1)/4]/(3p)
       = theta(3theta+1)/(2p)
       = (d+theta)/(2p)
       = xi_+.

Similarly substitution of `lambda_-` gives

    xi = [-3(2theta+1)/4 + 3(6theta^2+1)/4]/(3p)
       = theta(3theta-1)/(2p)
       = (d-theta)/(2p)
       = xi_-.

Thus the exact source fibres are paired with the ODE leading branches as

    (lambda_+,xi_+),    (lambda_-,xi_-).                  (4)

No sign argument, real ordering, or Galois-conjugacy shortcut is needed.

## Fixed-source leading data in the `m0=0` normalization

On the actual source representative

    b=xi_±^2,
    c=-3b,
    psi_±=(-3)^p xi_±^2.

If one uses the dimensionless zero-source variables

    x=(c/b)y=-3y,
    D=A/y,
    F(x)=D(-x/3)/b,
    Q(x)=(-3)^d q(-x/3),

then `Q` is monic and, for a choice `s^2=psi_±`,

    H=Q/(2sx)

has

    lc(H)^2 = 1/(4psi_±).

The leading coefficient of `F` is

    lc(F)=lambda_±/psi_±.                         (5)

Indeed `deg F=p` is odd, so the substitution contributes `(-1/3)^p`, while `psi_±=(-3)^p b`. Consequently

    lc(F)/lc(H)^2 = 4lambda_±.                         (6)

Equations (4)-(6) retain the exact source/leading-branch pairing for both roots. Any later cover argument may use them branchwise, but may not replace one branch by the other without an explicit field automorphism preserving all source equations.

## PERSISTENCE DECISION

FOLLOW THROUGH. The leading branch/source fibre pairing is now exact. Next executable step: reconstruct the `m0=0` full factorization directly from the corrected ODE and specialize `c=-3b`, then use (5)-(6) in the divisor/differential branches.
