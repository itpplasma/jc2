# Newton-valuation endpoint trichotomy

11 September 2026. AUTHOR PROOF; independent review pending. Original unrestricted JC2 remains OPEN.

The signed-strip endpoint-order theorem is an instance of a more general valuation statement. The same UFD mechanism applies at ANY strict proper-power Newton endpoint, including the opposite infinity endpoint. This puts the two ends of the square normal defect N into one common formalism.

## 1. Newton endpoint setup

Keep a primitive 2:3 lambda=0 square core

    A=H^2+N,
    N^2=HQ+R,
    [N,Q]-2[H,R]=(8/3)J.

Let W be a monomial weighted degree with

    W(z)=1,
    W(t)=sigma>0,                                        (1)

such that the endpoint associated graded is a proper power

    A_*=G^2,
    B_*=G^3,
    H_*=G,                                               (2)

with G monic, primitive and of t-degree g.

Write `sigma` rational and choose h>0 so that all relevant weights become integers. Define

    **kappa=h*g*sigma.**                                  (3)

For the original scalar bracket

    [A,B]=const*z^(Delta-1),
    Delta=beta-alpha,

the top possible bracket degree from weights `2g*sigma,3g*sigma` is

    (5g-1)sigma-1.

Thus after multiplication by h the gap from the top bracket to the scalar is

    **Lambda=h*((5g-1)*sigma-Delta).**                    (4)

A strict proper-power infinity endpoint has `Lambda>0`; equality is the balanced non-proper-power calibration boundary already recorded in the repository.

## 2. Normal and remainder losses

Define integer losses

    **eta=2*kappa-h*W(N),**
    **zeta=4*kappa-h*W(R).**                              (5)

At a strict proper-power endpoint, `eta>0` because the leading square parts of A and H^2 agree.

Assume first

    2eta<zeta.                                            (6)

Then the leading square equation gives

    n^2=Gq,                                               (7)

where the leading degrees are

    deg_W(n)=2kappa-eta,
    deg_W(q)=3kappa-2eta                                 (8)

in the h-scaled convention.

The N,Q bracket loses exactly

    **3eta**                                             (9)

from the top bracket degree, while the H,R bracket loses exactly

    **zeta.**                                            (10)

This is the valuation form of the signed-strip orders `3rho` and `a`.

## 3. Unique N,Q term below the scalar gap is impossible

Suppose

    3eta<min(zeta,Lambda).                                (11)

Then the N,Q bracket is uniquely leading before the scalar. Write the associated-graded polynomials as functions of the weight-zero endpoint coordinate tau. For homogeneous terms of scaled degrees a,b, the bracket coefficient is

    a f g' - b f' g.

Using (8), vanishing of the N,Q coefficient gives

    kappa*n'/n=(2kappa-eta)*G'/G.                         (12)

Hence

    **n^kappa=C G^(2kappa-eta).**                         (13)

For primitive G, UFD forces

    kappa | eta.                                         (14)

Equation (13) also gives

    deg_t n=g*(2kappa-eta)/kappa.

Since the normal defect has t-degree below g, one needs `eta>kappa`. From (7), nonnegative degree of q requires `eta<=3kappa/2`.

There is no positive multiple of kappa strictly between kappa and `3kappa/2`. Contradiction.

Thus a primitive endpoint has no uniquely leading pre-scalar N,Q bracket under (6).

## 4. Unique H,R term below the scalar gap

Suppose

    zeta<min(3eta,Lambda).                                (15)

The leading H,R coefficient vanishes only if

    kappa G r'-(4kappa-zeta)G'r=0.                       (16)

If `zeta<4kappa`,

    **r^kappa=C G^(4kappa-zeta).**                        (17)

Primitivity forces `kappa|zeta`, while `deg_t r<g` forces `zeta>3kappa`. There is no multiple of kappa strictly between `3kappa` and `4kappa`.

At

    **zeta=4kappa**                                      (18)

one gets the single exceptional possibility

    **r in C*.**                                         (19)

For `zeta>4kappa`, equation (16) would make a product of positive polynomial powers constant and is impossible.

Thus (18)-(19) are the only unique-H,R pre-scalar resonance.

## 5. General primitive endpoint trichotomy

Under (6), every bracket contribution strictly before the scalar gap Lambda is therefore of one of two types:

1. **balance**

       zeta=3eta<Lambda;                                  (20)

2. **constant-tail resonance**

       zeta=4kappa<Lambda,
       r in C*.                                           (21)

If neither bracket occurs before Lambda, the first nonzero endpoint constraint is at the scalar level itself.

This is exactly the signed-strip trichotomy with

    kappa -> delta,
    eta -> rho,
    zeta -> a,
    Lambda -> 5delta,

but now applies to the infinity coefficient-slope valuation as well.

## 6. Nonprimitive extension

If

    G=J^e

with J not a proper power, Sections 3-4 change only in the UFD divisibility step. Equation (13) is polynomial only if

    kappa/gcd(kappa,e) | eta,                             (22)

and (17) only if

    kappa/gcd(kappa,e) | zeta.                           (23)

Thus the finite nonprimitive power-resonance lattices are valuation-invariant as well.

## 7. Two-ended consequence

At the zero signed-strip endpoint the repository already has explicit integer losses `rho_0,a_0`. At the opposite infinity endpoint, the present theorem supplies corresponding losses `eta_inf,zeta_inf` and scalar gap Lambda_inf.

Together with `two-ended-normal-defect-support.md`, this means the same global polynomial N is now constrained by:

- a zero-end endpoint-order trichotomy;
- an infinity-end Newton trichotomy;
- an exact finite Laurent support polytope;
- the same scalar-bracket and canonical-tail equations.

This is the correct symmetric formulation of the global two-ended producer.

## 8. Scope and next target

The theorem does not by itself force the two endpoint losses to overlap enough to kill N. At the scalar level a single bracket coefficient may equal the prescribed nonzero constant rather than vanish, and must be analyzed separately.

The next universal target is to combine the two endpoint trichotomies with the support count to show that no nonzero support pattern can realize compatible zero and infinity balances, or isolate the finite arithmetic patterns which can.
