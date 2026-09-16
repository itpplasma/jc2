# R9-07 characteristic-three specialization: exact falsifier of the naive Frobenius route

Status: FAILED INFERENCE / PRIMARY-SOURCE AUDIT / AUTHOR PROOF of the leading-coefficient obstruction below. No B16 sector is excluded by this checkpoint.

## Primary GGV equations rechecked

The four first-order equations were rechecked directly in Valqui--Guccione--Guccione, arXiv:1310.8249v3, Section 3 (the displayed system immediately after the bracket formula). With

    P=x^3 y+x^2 p2(y)+x p1(y)+p0(y),
    Q=x^2 y+x q1(y)+q0(y),

and `[P,Q]=x^4 y+mu3 x^3+mu2 x^2+mu1 x+mu0`, they are

    mu3 = 3y q1' - q1 +2p2 -2y p2',                       (1)

    mu2 = 3y q0' +2p2 q1' -p2' q1 +p1 -2y p1',           (2)

    mu1 = 2p2 q0' +p1 q1' -p1' q1 -2y p0',               (3)

    mu0 = p1 q0' -p0' q1.                                 (4)

These agree with a direct coefficient expansion of the Jacobian bracket. The known printed defect in the later reduced initial condition is irrelevant to (1)-(4): this checkpoint uses the original four equations themselves.

The same primary source records

    q1(0)=mu3,
    q1'(0)=0,
    p2(0)=mu3,
    p2'(0)=0.                                              (5)

## The tempting but invalid mod-3 inference

If one *assumes* all coefficients of (1) are integral at a place above 3, reduction modulo 3 gives

    (y d/dy -1) p2 = mu3+q1.                              (6)

On a monomial `y^k`, the operator on the left acts by `k-1`. Thus (6) would force every coefficient of `q1` in degree `k==1 (mod 3)` to vanish. Since the residual normalization has `q1` monic of degree `d`, this appears to contradict `d==1 (mod 3)`.

That apparent contradiction is FALSE because the required integrality fails exactly in that residue class.

## Lemma: the leading `p2` coefficient has the compensating 3-adic pole

Let

    q1=y^d+lower,

and write

    p2=a_d y^d+lower.                                     (7)

Taking the degree-`d` coefficient of (1) (for `d>0`) gives

    0=(3d-1)+2(1-d)a_d,

hence

    a_d=(3d-1)/(2(d-1)).                                  (8)

If

    d == 1 (mod 3),

then `3d-1` is a 3-adic unit while `d-1` has positive 3-adic valuation. Therefore

    v_3(a_d)=-v_3(d-1)<0.                                 (9)

Consequently there is no coefficientwise integral model of (1) in which the monic leading coefficient of `q1` remains a unit and `p2` also reduces as a polynomial modulo 3. The term

    2(1-d)a_d

has precisely the denominator needed to cancel the unit `3d-1` in characteristic zero.

Thus the naive reduction (6), and with it the proposed Frobenius support obstruction on `q1`, is not a legal specialization for the very degrees where it looked contradictory.

## Relation to the scalar fixed-source equation

The same warning is visible from the source fibre. Writing `c=[y^2]A`, the actual representative has `c=-3b`; but after a weighted orbit normalization only

    psi=c^p/b^(p-1)=(-3)^p xi^2

is invariant. A characteristic-three model must control denominators of *all* original GGV coefficients, not merely note the explicit factor `3^p` in this coordinate expression.

Moreover the current `m0=0,c=0,b!=0` R9-08 lane has only exact differential/Pell/connection reformulations and explicitly no exclusion theorem. Hence even a lawful specialization to `psi=0` would presently land on an open boundary rather than close B16.

## What survives from the characteristic-three idea

The formal scalar reduction modulo 3, under a genuinely integral model with `c=0`, gives a Frobenius-type equation for `A`; and the original first ODE gives (6). These may be useful after a denominator-controlled integral model is built. They are not source-fibre exclusions as presently stated.

Any future revival must first choose a valuation/gauge and prove simultaneously that the normalized coordinates needed in (1)-(4) are integral. Equation (8) is a mandatory falsifier for such a claim.

## PERSISTENCE DECISION

PIVOT AWAY FROM THE NAIVE CHARACTERISTIC-THREE SPECIALIZATION. Reason: the first original GGV equation exhibits an unavoidable 3-adic pole exactly where the proposed monic-support contradiction would occur, and the `psi=0` boundary is independently still open. Next executable step: return to characteristic zero and exploit the actual-source-specific algebraic factorization / forced-cover matrix, where no denominator specialization is needed. A future arithmetic route must incorporate (8) from the outset rather than reduce the already-singular coordinate system.
