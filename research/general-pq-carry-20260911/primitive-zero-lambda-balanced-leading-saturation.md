# Universal saturation of the balanced leading endpoint equation

11 September 2026. EXACT ALGEBRAIC CONTROL / AUTHOR PROOF; independent review pending. Original unrestricted JC2 remains OPEN.

This is a negative control for `primitive-zero-lambda-balance-cube-defect.md`. The bounded cube-defect theorem is correct, but the balanced leading equation itself cannot remove that defect. There is a universal algebraic family on which the complete leading square equation and the complete leading scalar-bracket balance vanish identically.

## 1. Balanced leading system

Keep a primitive lambda=0 endpoint balance

    a=3rho<5delta

with

    n^2=G q                                                   (1)

and

    (rho-2delta)n q' +(3delta-2rho)n' q
      +2delta G r' -2(4delta-3rho)G' r=0.                    (2)

No specialization of beta,d,delta or rho is made below.

## 2. Universal saturation family

Assume polynomials q,r are chosen so that

    r | q^2,
    r^2 | q^3.

Define

    **n=q^2/(6r),**
    **G=q^3/(36r^2).**                                    (3)

Then (1) holds identically:

    n^2=q^4/(36r^2)=Gq.

We claim that (2) also holds identically for every delta,rho.

Put logarithmic derivatives

    Qlog=q'/q,
    Rlog=r'/r.

From (3),

    n'/n=2Qlog-Rlog,
    G'/G=3Qlog-2Rlog.                                    (4)

The N,Q part of (2), after factoring `nq=q^3/(6r)`, is

    L=(4delta-3rho)Qlog-(3delta-2rho)Rlog.                (5)

The H,R part, after factoring `Gr=q^3/(36r)`, is

    -6L.                                                   (6)

Therefore the whole left side of (2) is

    q^3/r * ( L/6 - 6L/36 )=0.                           (7)

Thus:

**Universal saturation theorem.** Every polynomial pair q,r satisfying the divisibilities in (3) produces polynomial n,G for which both the leading square identity and the complete balanced leading scalar-bracket equation hold identically, for every endpoint weight delta and every balance order rho.

The constant 36 is forced by the relative coefficient 2 between the two brackets; it is not a sampled numerical artifact.

## 3. Relation to the cube-defect theorem

Equation (3) is equivalent to

    **q^3=36 G r^2.**                                    (8)

Hence G is a cube away from the zeros of r, exactly as predicted by the cube-defect theorem. But (7) shows that this factorization is not merely compatible with the balance equation: it can **saturate it completely**.

Consequently no proof using only

    n^2=Gq,
    the balanced leading bracket equation,
    and one-end primitive/marked factorization

can be expected to eliminate every bounded cube defect. An additional input is genuinely necessary.

## 4. Exact live beta5 control

For the current beta5 endpoint take kappa=0 and choose `c in C*` with

    c^3=36.

Set

    r=w^2,
    q=c w^3(w^5+1).                                      (9)

Then

    n=(c^2/6) w^4(w^5+1)^2,
    G=w^5(w^5+1)^3.                                     (10)

These have degrees

    deg r=2,
    deg q=8,
    deg n=14,
    deg G=20,                                             (11)

which are exactly the live beta5,s14 leading degrees. Moreover:

- G is monic and depressed;
- G is primitive, since its root multiplicities include 5 and 3;
- G contains the required marked factor `w^4` (in fact `w^5`);
- writing `G=w^4 E`, one has `deg E=16` and the `w^15` coefficient of E is zero, matching the marked coefficient condition at kappa=0;
- (1)-(2) hold for every beta5 balance rho.

Thus the leading endpoint system plus the one-end marked factor has a literal primitive polynomial control. This is not a Keller map or a full branch because no higher x-jets or opposite endpoint are supplied.

## 5. Frontier consequence

The next universal producer must use information absent from the saturated leading system. The valid candidates are now sharply restricted to:

1. a **next-jet obstruction** for the family (8);
2. incompatibility with the **opposite proper-power endpoint**;
3. a global Laurent/support argument coupling the two ends;
4. a different terminal route (digit defects, lambda!=0, nonprimitive endpoints, boundary normalization).

Do not spend further cycles trying to kill the nonresonant cube defect using only the same leading balance equation: (3)-(10) are an exact countercontrol to that strategy.
