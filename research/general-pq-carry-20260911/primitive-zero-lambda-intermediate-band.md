# Constant Euclidean remainder in the first intermediate square band

11 September 2026. AUTHOR PROOF; independent review pending. This continues the exact square-reduction system in `primitive-zero-lambda-square-reduction.md`.

## 1. Setup

In the primitive lambda=0 branch write

    A=H^2+N,
    N^2=H Q+R,

with

    deg_t H=g,
    deg_t N=s<g,
    deg_t R<g,

and the exact bracket identity

    [N,Q]-2[H,R]=(8/3)J,                                 (1)

where J=[A,B] is a nonzero coefficient-field scalar.

Assume the first intermediate degree band

    g/2 <= s < 2g/3.                                     (2)

Then

    deg_t Q=2s-g >=0.                                    (3)

## 2. The N,Q bracket lies strictly below degree g-1

For polynomials of t-degrees a,b, their bracket has t-degree at most a+b-1. Hence

    deg_t [N,Q]
      <= s+(2s-g)-1
      =3s-g-1
      < g-1                                                (4)

by (2).

The right side of (1) has t-degree zero.

Therefore every coefficient of [H,R] in t-degree >=g-1 must vanish.

## 3. Every coefficient of R is z-constant

Write

    R=sum_(j=0)^(g-1) r_j(z)t^j.

Suppose some r_j has nonzero z-derivative, and let

    j0=max{j : r'_j(z)!=0}.

Because H is monic of degree g,

    H_t=g t^(g-1)+lower,

while H_z has t-degree at most g-1 and, in the depressed normalization used in the residual chart, at most g-2.

In

    [H,R]=H_z R_t-H_t R_z,

its coefficient at t^(g+j0-1) comes only from

    -g r'_(j0)(z) t^(g+j0-1).

The term H_z R_t has degree at most

    (g-2)+(j0-1)=g+j0-3,

and lower r_j cannot reach t^(g+j0-1) by maximality of j0. Thus

    deg_t[H,R]>=g+j0-1>=g-1,

contradicting (4) and (1).

Hence

    **r'_j(z)=0 for every j,**                            (5)

so

    **R in C[t].**                                       (6)

No genericity or leading-coefficient noncancellation assumption is used.

## 4. Source-root symmetry sparsifies R

The unique approximate square root H inherits the actual source-root symmetry of A, and so do N,Q,R by uniqueness of monic Euclidean division. Thus

    R(zeta z,zeta^alpha t)=R(z,t),
    zeta^beta=1,
    gcd(alpha,beta)=1.                                   (7)

Since the coefficients of R are now complex constants, a nonzero monomial t^j can occur only if

    zeta^(alpha*j)=1

for every beta-th root zeta. Therefore

    beta divides j.                                      (8)

Consequently

    **R in C[t^beta],  deg_t R<beta*d=g.**               (9)

So in the whole band (2), the Euclidean remainder has at most d constant coefficients:

    R=c_0+c_1 t^beta+...+c_(d-1)t^(beta(d-1)).            (10)

## 5. Two important subcases

If all c_k with k>=1 vanish, then R is constant in t and

    [H,R]=0.

Equation (1) becomes

    **[N,Q]=(8/3)J !=0,**                                (11)

so (N,Q) is the lower-degree polynomial Keller pair from the R=0 descent mechanism, with the same conclusion even for a nonzero scalar R.

Thus any genuinely new branch in the intermediate band must have

    R notin C,                                           (12)

hence at least one nonzero t^(beta k) term with 1<=k<=d-1.

The remaining obstruction is therefore finite-dimensional: it is encoded by the d-1 nonconstant complex coefficients in (10), not by arbitrary coefficient-field functions.

## 6. Genuine frontier sizes

For the cheapest frontier tuple

    beta=5,d=4,g=20,

the intermediate band is

    10<=s<=13,

and

    R=c_0+c_1 t^5+c_2 t^10+c_3 t^15.                    (13)

For the next tuple

    beta=7,d=3,g=21,

the band is

    11<=s<=13,

and

    R=c_0+c_1 t^7+c_2 t^14.                             (14)

## 7. Scope

This theorem does not yet exclude nonconstant R in C[t^beta]. The next valid attack is to insert (10) into the exact identity (1) and use the proper-power endpoint/descent conditions on H,N,Q to eliminate the finitely many constants c_1,...,c_(d-1), or to produce a further lower-degree Keller descent.
