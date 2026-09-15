# R9-07 closed form of the two B16 family source roots

Base: `main@2eee20e8262c66033c8242ba76061f175d71436d`.
Status: AUTHOR PROOF of the elementary root formulas below; no terminal exclusion is claimed.

## Lemma 1: source root `xi`

On the B16 family write

    j=d-1,
    m=2j+1=2d-1=:p,
    n=3j+1=3d-2,
    nu=n/m=(3d-2)/(2d-1).

The reviewed source dictionary uses either root `xi` of

    b4(nu;xi)
      = binom(nu,4)+3 binom(nu,3) xi+binom(nu,2) xi^2
      =0.

For the family range `d>=3`, `binom(nu,2)!=0`. Division by it gives

    xi^2 +(nu-2)xi +(nu-2)(nu-3)/12=0.

Since

    nu-2 = -d/p,
    nu-3 = -(3d-1)/p,

this becomes

    xi^2 -(d/p)xi + d(3d-1)/(12p^2)=0.                  (1)

Its discriminant is

    d^2/p^2 - d(3d-1)/(3p^2)
      = d/(3p^2).

Put

    theta=sqrt(d/3).

Then the two retained roots are exactly

    xi_+ = (d+theta)/(2p),
    xi_- = (d-theta)/(2p).                               (2)

Both are nonzero for every integer `d>=3`: `d>sqrt(d/3)>0`. Thus every fixed source invariant

    psi_(d,+/-)=(-3)^p xi_(+/-)^2

is nonzero. No conjugacy shortcut is used; the two values remain distinct and are treated separately unless a later polynomial identity is proved uniformly in `theta` modulo `theta^2=d/3`.

Useful symmetric identities are

    xi_+ + xi_- = d/p,
    xi_+ xi_- = d(3d-1)/(12p^2),
    xi_+ - xi_- = theta/p.                               (3)

## Lemma 2: GGV leading coefficient roots

The corrected normalized ODE has `q` monic of degree `d` and `A` of degree `2d`. Its leading coefficient `a` satisfies the reviewed leading equation

    (64d-48)a^2+24a-3=0.                                 (4)

Using `d=3theta^2`, the discriminant is `576+12(64d-48)=768d=2304 theta^2`, so the roots are

    a_1 = (-24+48theta)/(2(64d-48))
        = 1/[4(2theta+1)],

    a_2 = (-24-48theta)/(2(64d-48))
        = -1/[4(2theta-1)].                              (5)

For integer `d>=3`, neither denominator vanishes. These are the same two leading branches encoded by the quadratic leading-root algebra; this lemma does not yet assert which `a_i` is paired with which `xi_+/-` in every repository convention. Any use requiring that pairing must derive it explicitly rather than infer it from the signs.

## Consequence for the actual-source fibre

The fixed source equation can be written without an unspecified quadratic root as

    c^p = (-3)^p xi_+^2 b^(p-1)

or

    c^p = (-3)^p xi_-^2 b^(p-1),                          (6)

where (2) gives both constants explicitly in `K_d=Q(theta)` with `theta^2=d/3`.

This form is convenient for hostile nonvanishing checks: `xi=0`, `psi=0`, and accidental coincidence of the two source fibres are excluded algebraically for all `d>=3`.

## PERSISTENCE DECISION

FOLLOW THROUGH. The two actual-source constants are now explicit and nonzero with no lost branch. Next executable step: reconstruct the full `m0=0` differential/norm system directly from the corrected ODE and specialize immediately to `c=-3b`; then inspect both the coprime divisor split and the nonbranch common-root branch for a fixed-source obstruction.
