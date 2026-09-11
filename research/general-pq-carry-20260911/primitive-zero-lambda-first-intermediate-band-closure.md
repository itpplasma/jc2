# Universal closure of the primitive lambda=0 first intermediate band

11 September 2026. AUTHOR PROOF; independent review pending. Original unrestricted JC2 remains OPEN.

This combines the complete scalar-remainder descent theorem with the universal nonconstant-remainder endpoint window and its leading endpoint equation. It closes the entire band

    g/2 < s < 2g/3

for arbitrary primitive 2:3 lambda=0 data, with no spectral squarefreeness, singularity, Cantor-class or fixed tuple assumption.

## 1. Setup

Let

    p=2d, q=3d, g=beta*d,
    Delta=beta-alpha>0,

and keep the primitive lambda=0 square core

    A=H^2+N,
    deg_t H=g,
    deg_t N=s,
    N^2=H Q+R,
    [N,Q]-2[H,R]=(8/3)J !=0.                             (1)

Assume

    **g/2 < s < 2g/3.**                                  (2)

The endpoint cases `s<g/2` and `s=g/2` are already excluded in the preceding square-reduction chain and are not re-proved here.

The intermediate-band theorem gives

    R in C[t^beta].                                      (3)

We prove that no branch satisfying (1)-(3) exists.

## 2. Scalar R is already impossible

If R is t-constant, `scalar-remainder-complete-descent.md` proves original-plane polynomial descent of the lower pair `(N,Q)` via quartic integrality, strict degree descent, and the lift PDE. The result is a contradiction.

Thus only

    deg_t R=beta*k,
    1<=k<d,                                               (4)

needs to be considered.

## 3. Retained endpoint window

`primitive-zero-lambda-nonconstant-remainder-valuation-window.md` gives, in the actual signed-strip chart,

    dDelta < rho <= ((4d-k)/3)Delta,                      (5)

where

    rho=ord_x Nhat.

It also gives

    2rho<(4d-k)Delta,                                    (6)

and therefore leading polynomials

    Nhat=x^rho n(w)+...,
    Qhat=x^(2rho) q0(w)+...,
    Hhat=G(w)+...                                        (7)

with

    n^2=G q0.                                             (8)

Here G is primitive monic of degree g, while

    deg n<=s,
    deg q0<=deg Q=2s-g.                                  (9)

Let

    a_R=(4d-k)Delta.                                     (10)

There are only two possibilities in (5): `3rho<a_R` or `3rho=a_R`.

## 4. Strict-interior orders are impossible by degree alone

Assume

    3rho<a_R.                                             (11)

Then `x{N,Q}` is strictly more singular than `x{H,R}`, so its leading coefficient vanishes. As proved in `primitive-zero-lambda-remainder-endpoint-quantization.md`, this gives

    rho=dDelta*(2-m/g),
    m=deg n.                                              (12)

But `m<=s` and (2) imply

    rho>=dDelta*(2-s/g) > (4d/3)Delta.                   (13)

On the other hand (11) gives

    rho<((4d-k)/3)Delta < (4d/3)Delta,                   (14)

contradiction.

Therefore no strict-interior order exists.

## 5. Boundary equality: nonzero roots force triple multiplicities

It remains to exclude

    3rho=a_R.                                             (15)

The leading boundary equation from `primitive-zero-lambda-remainder-endpoint-quantization.md` is

    (d+2k)n' q0-(2d+k)n q0'
      -6k c_k w^(beta*k-1)(wG'-gG)=0.                   (16)

Let r!=0 be a root of G. Write

    a=ord_r G,
    b=ord_r q0.

Equation (8) gives

    ord_r n=(a+b)/2.                                     (17)

At r!=0, the right side of (16) has exact order `a-1`: the term `wG'` has a nonzero coefficient `r*a` one order before G itself.

The first two terms in (16) have initial order

    (a+3b)/2-1,                                          (18)

with leading coefficient proportional to

    (d+2k)a-3d b.                                        (19)

If `a<3b`, (18) is later than `a-1`, impossible. If `a>3b`, (18) is earlier. To remove it one would need (19)=0, which gives

    a=3d b/(d+2k)<3b,

again impossible. Hence necessarily

    **a=3b**                                              (20)

at every nonzero root of G. In this case (19)=6k b is nonzero, so the orders indeed match.

Thus every nonzero root multiplicity of G is exactly three times its multiplicity in q0.

## 6. Degree counting forces the wrong inequality at w=0

Put

    a0=ord_0 G,
    b0=ord_0 q0,
    j=deg q0.                                             (21)

Let B be the sum of the multiplicities of q0 at the nonzero roots of G. By (20),

    g-a0=3B.                                              (22)

The polynomial q0 may have additional roots away from G, but their multiplicities are nonnegative. Therefore

    j>=b0+B=b0+(g-a0)/3.                                 (23)

Hence

    a0-3b0>=g-3j.                                        (24)

From (9) and (2),

    j<=2s-g<g/3.                                         (25)

So (24) gives the strict inequality

    **a0>3b0.**                                           (26)

If `a0=g`, then monicity forces `G=w^g`, contradicting primitivity immediately. Thus assume `a0<g`.

## 7. The zero root gives the opposite inequality

At w=0, the right side of (16) contains the extra factor `w^(beta*k-1)`. Since `a0<g`, the factor `wG'-gG` has exact order a0. Therefore the right side has order

    a0+beta*k-1.                                         (27)

The first two terms again begin at order

    (a0+3b0)/2-1.                                        (28)

By (26), (28) is strictly earlier than `a0-1`, hence certainly earlier than (27). Its leading coefficient must vanish. Equation (19) at zero therefore gives

    (d+2k)a0=3d b0,

or

    a0=3d b0/(d+2k)<3b0,                                (29)

contradicting (26).

Thus the boundary equality (15) is impossible.

## 8. Universal conclusion

Sections 4 and 7 exhaust the endpoint window. Therefore no nonconstant R can occur in the band (2). Section 2 already excludes scalar R.

Hence:

**The primitive lambda=0 first intermediate band
`g/2 < deg_t N < 2g/3` is empty for every admissible d, alpha and beta.**

This is a family theorem, not finite casework.

## 9. Frontier consequences

All beta5/beta7 spectral case closures in this band remain valid independent regressions but are no longer needed for the family exclusion. In particular the former beta5 s13 degree-five boundary equation cannot actually have a polynomial solution: it is exactly the boundary case ruled out in Sections 5-7.

The direct primitive lambda=0 frontier must now move beyond the first intermediate band. The next unresolved degree regime is

    **2g/3 <= s < g**

subject to the exact square-core equations and all retained endpoint/tail data, unless a prior theorem in the repository excludes part of that range. Before launching new coefficient searches, recompute the square-reduction dependency graph and determine the first genuinely unclosed higher-band subcase.

Parallel terminal routes remain primitive lambda!=0, nonprimitive endpoints, and arbitrary-p,q digit-defect production.

## 10. Non-claims

This theorem does not close the higher `s>=2g/3` lambda=0 regime, primitive lambda!=0, nonprimitive `G=J^e`, or arbitrary-p,q digit defects. It uses neither the retracted immediate endpoint-linear detector nor any identification of source-root and Keller-sheet covers.
