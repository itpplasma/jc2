# Cube-defect confinement at balanced primitive lambda=0 endpoints

11 September 2026. AUTHOR PROOF; independent review pending. Original unrestricted JC2 remains OPEN.

This continues `primitive-zero-lambda-universal-endpoint-order-trichotomy.md`. The endpoint-order theorem reduces every nonexceptional sub-scalar survivor to a balance

    a=3rho<5delta,
    delta=d*(beta-alpha),

with leading data

    n^2=Gq                                                    (1)

and

    (rho-2delta)nq' +(3delta-2rho)n'q
      +2delta G r' -2(4delta-3rho)G'r=0.                     (2)

Here G is the primitive monic endpoint root and r is the leading polynomial coefficient of the hatted Euclidean remainder. The present theorem shows that, outside one narrow normal-order resonance interval, G is a cube away from the zero set of r. Equivalently all failure of cubicity is a bounded polynomial defect supported on r.

## 1. Local multiplicities

Fix an irreducible factor `pi=w-w0` of G. Put

    A=ord_pi G >0,
    B=ord_pi q >=0,
    C=ord_pi r >=0.                                      (3)

From (1),

    ord_pi n=(A+B)/2.                                    (4)

The N,Q part of (2) begins at pi-order

    E_N=(A+3B)/2-1,                                      (5)

and its leading coefficient is a nonzero scalar multiple of

    **(3delta-2rho)A-delta B.**                          (6)

Indeed substitute the leading powers into the first two terms of (2) and use (4).

The H,R part begins at pi-order

    E_R=A+C-1,                                           (7)

with leading coefficient a nonzero scalar multiple of

    **delta C-(4delta-3rho)A.**                          (8)

Thus there are exactly three local possibilities:

1. `3B < A+2C`, so E_N<E_R and (6) must vanish;
2. `3B > A+2C`, so E_R<E_N and (8) must vanish;
3. `3B = A+2C`, so the two local orders balance.

No division by a coefficient of the branch has been made.

## 2. Roots of G away from r

Assume now

    C=0,                                                  (9)

so the root of G is not a root of r.

If `A<3B`, then H,R is earlier. Equation (8) can vanish only when

    rho=4delta/3.                                        (10)

If `A>3B`, then N,Q is earlier. Equation (6) gives

    B/A=3-2rho/delta.                                    (11)

Since the left side lies in `[0,1/3)`, (11) is possible only when

    4delta/3 < rho <= 3delta/2.                          (12)

Therefore, whenever

    **rho < 4delta/3  or  rho > 3delta/2,**              (13)

neither strict local inequality is possible at a root of G away from r. One must have

    **A=3B.**                                             (14)

In particular A is divisible by three at every such root.

The closed interval

    4delta/3 <= rho <= 3delta/2                           (15)

is the only local resonance window in which a root of G away from r can avoid triple multiplicity at leading order. This is an exact structural exception, not a genericity condition.

## 3. Global cube-defect factorization

Assume (13). Factor G over C as

    G=c prod_i pi_i^(A_i).

For every factor `pi_i` not dividing r, Section 2 gives `3|A_i`. Write

    A_i=3k_i+e_i,   e_i in {0,1,2}.

Then every factor with `e_i!=0` must divide r. Hence there are polynomials T,D in C[w] such that

    **G=T^3 D,**                                         (16)

where D is cube-free in the sense that every irreducible exponent is one or two, and

    **D | rad(r)^2 | r^2.**                              (17)

Consequently

    **deg D <= 2 deg r.**                                (18)

Thus the entire noncubic part of the primitive endpoint root is supported on the leading remainder polynomial and has degree bounded by twice its degree.

This statement is independent of beta, d, the spectral factorization of R, or any later coefficient row.

## 4. Live beta5,s14 consequence

For the current tuple

    (alpha,beta,p,q)=(4,5,8,12),
    d=4,
    delta=4,
    g=20,

`primitive-zero-lambda-beta5-s14-endpoint-orders.md` leaves the balance orders

    a=3,6,9,12,15,18,
    rho=1,2,3,4,5,6.                                    (19)

The resonance interval (15) is

    16/3 <= rho <= 6.                                    (20)

Hence rho=1,2,3,4,5 all satisfy the cube-defect theorem, while rho=6 is the sole resonant balance order.

At a=3,6,9,12, the leading remainder coefficient comes only from the higher-band variable tail and has

    deg r<=2.                                             (21)

Equations (16)-(18) give

    G=T^3 D,
    deg D<=4.                                             (22)

Since deg G=20, one also has

    deg D == 20 mod 3.

The only nonnegative possibility in (22) is therefore

    **deg D=2,  deg T=6,  D|r^2.**                       (23)

Thus four formerly separate endpoint-order cases share one universal low-degree endpoint model: a cubic degree-eighteen core times a quadratic defect supported on the degree-at-most-two leading remainder.

At a=15 (rho=5), balance-degree quantization forces the leading `r` degree
to two, so the raw fixed `c5 w^5` candidate cannot survive. The universal
conclusion is therefore the same finite model

    G=T^3D,  D|r^2,  deg D=2.                             (24)

The a=18 case rho=6 lies at the endpoint of the resonance window and is intentionally not included in (16).

## 5. Why this is a universal mechanism

The falsified higher-row recursion attempted to control successively more coefficients of the square core. The present theorem controls instead the **factorization type of the entire primitive endpoint root** from one leading balance equation.

For any higher-band family in which the first remainder coefficient has bounded w-degree h, every nonresonant balance order reduces to

    G=T^3D,  deg D<=2h,  D|r^2.                          (25)

Thus if h stays small, the possible failure of cubicity remains uniformly low-dimensional even when the later coefficient recursion is nonintegrable.

## 6. Non-claims and next target

This theorem does not yet exclude the bounded cube defect D, nor the resonance interval (15). It does not assume exact marked multiplicity of `G=(w-kappa)^delta E`; that exactness is not presently known in general.

The next valid universal attack is to combine (16)-(18) with:

1. the marked factor `(w-kappa)^delta|G` from original descent;
2. the opposite proper-power endpoint;
3. the square equation `n^2=Gq`;
4. the finite degree bound on D.

A proof that the bounded defect D must itself be a cube (or vanish) would force G to be a proper cube and close all nonresonant balance orders at once.
