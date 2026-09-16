# Every smooth affine branch point permits the polynomial primitive locally

Status: AUTHOR-PROOF / NEGATIVE CONTROL. Independent review pending.

## 1. Exact local different exponent

Work on the actual generic P-fibre, after geometric scalar extension only to describe a single geometric point. Let v be an AFFINE point where x has ramification index e>=2. The unit Jacobian implies that P_x and P_y never vanish simultaneously. Since dx vanishes at v and the fibre is smooth, P_y(v)=0 and P_x(v)!=0. Equivalently, if P_y were a unit, x-x(v) would itself be a local parameter.

Thus t=y-y(v) is a uniformizer. Write x-x(v)=c t^e+O(t^(e+1)), c!=0. Differentiating the defining equation gives the exact series identity

    P_y(x(t),y(v)+t)=-P_x(x(t),y(v)+t) x'(t).

Consequently

    ord_v(P_y)=e-1,
    dx/P_y=-dt/P_x.                                      (1)

This proves the different exponent here; it does not guess it from the projection degree. The same argument proves ord(P_y)=0 at an affine unramified point of x.

## 2. Primitive recurrence

Write P_x(t)=u(t)=sum_{j>=0}u_j t^j, u_0!=0, and 1/u(t)=sum_{j>=0}b_j t^j. Then

    b_0=1/u_0,
    b_n=-(1/u_0)sum_{j=1}^n u_j b_(n-j),
    Q(t)=Q(v)+kappa sum_{n>=0} b_n t^(n+1)/(n+1).         (2)

There is no logarithm, pole or forbidden scalar division in (2). In particular Q-Q(v) is a uniformizer: its first coefficient is kappa/u_0!=0. The exact differential is regular and nowhere zero at this branch point for EVERY e.

This is a local necessary consequence of the actual Keller equation, not a proof that arbitrary P has a global mate. Arbitrary local germs in (2) need not glue to a rational or polynomial Q.

## 3. The arbitrary-e analogue of the quadratic pole multiplier

Normalize the tame local covering as z=x-x(v)=t^e, absorbing a unit after geometric extension. In a character 0<=j<e,

    d/dz (z^(-m) t^j)=(j/e-m) t^(j-e*m-e).              (3)

For j=1,...,e-1 and integer m>=1, j/e-m never vanishes. For j=0 it vanishes only at m=0. This is the same finite-pole exclusion as the quadratic factor 1-2m, expressed in the local character basis. It excludes poles of the PRIMITIVE, not ramification of x. The regular source in (1) requires the allowed first-order t term instead.

More intrinsically, in characteristic zero a meromorphic function with a pole of order m has derivative with a pole of order m+1 and nonzero leading coefficient. Hence a rational Q with dQ regular at an affine point cannot have a pole there. For a monic P, the entire affine generic fibre is finite and normal over K[x], so such Q belongs to K[x,y]/(P-p). This generalizes the finite-pole step of U1; it does not generalize its scalar infinity conclusion.

## 4. Two exact falsifiers of proposed Puiseux shortcuts

For P=x+y^e, Q=y one has x-p=-t^e, P_y=e t^(e-1), dx/P_y=-dt. The projection is genuinely ramified of index e and the primitive is a global polynomial.

For P=x+y^3+y, Q=y, the relation near x=p has y=-(x-p)+(x-p)^3-3(x-p)^5+... . The polynomial Q=y has an infinite algebraic expansion in x-p. Finite monomial support in C[x,y] does NOT imply a finite Taylor/Puiseux expansion on the algebraic branch. Fractional exponents are likewise allowed for restrictions of polynomial y at a ramified point.

The only unrestricted local obstruction to a meromorphic primitive of a Laurent differential is its ordinary residue: integrate each t^n dt for n!=-1, while t^(-1)dt has no meromorphic primitive. This agrees with P1's individual principal-part calculation, rather than contradicting it.

## 5. Boundary scope

A point with finite x but a pole of y need not belong to the original affine fibre when the leading coefficient a_d(x) vanishes. Formula (1) was proved at affine points only. At an arbitrary puncture, if ord_v x=-a<0, then

    ord_v(dx/P_y)=-a-1-ord_v(P_y).

A pole of Q of order c>0 would force ord_v(P_y)=c-a. Finite-Q punctures instead require the differential to have nonnegative order. These are exact valuation constraints; they supply neither a global pole bound nor a prohibition of P2's contracted attachments. In particular the index e of the x-projection above is not P2's Q-ramification label a_E.
