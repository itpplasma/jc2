# Complete exclusion of the beta=7,s=13,r=7 Cantor e=2 class

11 September 2026. AUTHOR PROOF with exact characteristic-zero elimination self-check; independent review pending. Original unrestricted JC2 remains OPEN.

This is the first live case after the perfect-square valuation obstruction. It uses the universal low-order torsion bracket first, preserves the `v3=0` stratum until it is excluded by an exact high row, and then reduces the surviving class to two source-invariant polynomial equations with gcd one.

## 1. Square core and Cantor data

Keep

    beta=7, d=3, g=21, s=13,
    R=c7 t^7+c0,   c7*c0!=0,

and

    N^2=H Q+R,
    [N,Q]-2[H,R]=(8/3)J !=0.

Here

    deg Q=2s-g=5.

Put

    u=lc_t(N),
    U=Q/u^2,
    N=K U+V,
    deg U=5,
    deg V<5.

For the reduced Cantor class e=2,

    R-V^2=lambda t^2 U.                                  (1)

Degree comparison at t^7 shows

    lambda=c7

and deg V<=3. The universal low-order bracket theorem gives

    v0^2=c0,
    v1=0,
    v2!=0,
    U(0)!=0.                                              (2)

After the same harmless constant normalization used in the beta=5 torsion proofs, take

    v0=1.

Write provisionally

    V=v3 t^3+v2 t^2+1.                                   (3)

No assumption `v3!=0` is made yet. Expanding (1) gives

    U=t^5-(v3^2/c7)t^4-(2v2v3/c7)t^3-(v2^2/c7)t^2
        -(2v3/c7)t-(2v2/c7).                             (4)

## 2. The forbidden t^12 row excludes v3=0

Write

    K=u t^8+k7 t^7+...+k0.                               (5)

Since `V^2-R=-c7 t^2 U`, the square identity is

    H=(K^2 U+2 K V-c7 t^2)/u^2.                          (6)

The degree-collapse theorem gives

    H=t^21+p14 t^14+terms of t-degree <=11,              (7)

with `p14 in C`. The eight rows at degrees 20,19,...,13 solve monically for `k7,...,k0`, with `p14` as the only nonzero target at degree 14. The coefficient of t^12 must then vanish.

If `v3=0`, that exact row reduces to

    -20480*c7^6*v2^6=0,                                  (8)

impossible because c7*v2!=0. Therefore

    **v3!=0.**                                            (9)

This is an actual zero-stratum exclusion, not a saturation assumption.

## 3. Six homogeneous beta-step integrals

For this branch

    h=3s-g-r=11,
    M=3s-g-1=17.

The beta-step integral theorem applies for j=0,...,6. The only congruence where a nonzero integration constant is allowed is

    j == 3s ==4 mod 7.

Thus j=0,1,2,3,5,6 are homogeneous:

    C_j+2 c7 [t^(11-j)]H=0,                              (10)

where

    N=sum_(i=0)^13 n_i t^(13-i),
    C_j=sum_(a+b+c=j)n_a n_b n_c.                        (11)

For the closure below only j=0,1,2,3 are needed. This deliberately leaves the remaining two equations unused.

## 4. Source-invariant coordinates

Source covariance gives the coefficient characters

    v2: -2 alpha,
    v3: -3 alpha,
    u:  -13 alpha == +alpha mod 7,

while c7 and p14 are complex constants. Since v2*v3*c7!=0, define

    A=v2^3/v3^2,
    X=v2^2 v3/c7,
    Y=u v2 v3^2,
    P=p14.                                                (12)

A,X,Y are source-invariant. The useful exact identities are

    v2^7=A X^2 c7^2,
    v3^7=X^3 c7^3/A^2.                                  (13)

Substitute the monic high-row solutions from Section 2 into the four equations (10) with j=0,1,2,3. After removing only common powers of the known nonzero quantities A,X,c7 and the common source-character monomial, every row has exactly the form

    D_j(A,X)+A_j(A,X)Y+C_j^(P)(A,X)(Y P)+B_j(A,X)Y^4=0, (14)

up to harmless nonzero powers of c7 absorbed in the displayed coefficient polynomials.

Introduce temporary auxiliaries

    W=Y P,
    S=Y^4.                                                (15)

Then the four equations are linear in Y,W,S.

## 5. First parameter-free equation

Let M4 be the 4 by 4 augmented coefficient matrix with rows

    (A_j,C_j^(P),B_j,-D_j),    j=0,1,2,3.                (16)

Every actual branch satisfies

    det M4=0.                                             (17)

The exact determinant factors as a nonzero rational number times a known nonzero monomial in A,X,c7 times one primitive polynomial

    **F(A,X)=0**                                          (18)

with

    deg_A F=13,
    deg_X F=15,
    number of nonzero terms=45.                          (19)

No rank assumption is used.

## 6. Eliminate the sole constant parameter without dividing a minor

Use the first three rows of (14). Let Delta be their coefficient determinant in `(Y,W,S)`, and Delta_Y,Delta_W the Cramer replacement determinants. For any actual solution, regardless of the rank of the coefficient matrix,

    Delta*Y=Delta_Y,
    Delta*W=Delta_W.

Since W=P Y,

    Delta_W-P Delta_Y=0.                                 (20)

After removing only known nonzero monomial factors, (20) is a polynomial equation linear in the single constant combination

    Z=c7 P.                                               (21)

Independently, the forbidden t^12 equation from Section 2 becomes another polynomial equation linear in the same Z. Its Z-coefficient is allowed to vanish; no division by it is made.

Eliminate Z by the exact resultant of these two linear equations. After removing the known nonzero factor A^4, the result is

    **G(A,X)=0**                                          (22)

with

    deg_A G=10,
    deg_X G=12,
    number of nonzero terms=30.                          (23)

The exact characteristic-zero gcd is

    **gcd_Q[A,X](F,G)=1.**                               (24)

Because both equations used to eliminate Z are linear, their resultant also covers every coefficient-zero/rank-drop stratum; no exceptional divisor is discarded.

## 7. Source-character contradiction

Equations (18),(22),(24) imply the common affine zero set in `(A,X)` has no curve component. Hence the image of any rational coefficient-field branch

    z -> (A(z),X(z))

is finite. Since the source line is irreducible,

    A,X in C.                                             (25)

They are nonzero. Equation (13) now gives

    v2^7=A X^2 c7^2 in C*.                               (26)

A rational function with nonzero constant seventh power is itself a nonzero complex constant. But source covariance says

    v2(zeta z)=zeta^(-2alpha)v2(z),
    zeta^7=1,
    gcd(alpha,7)=1,                                      (27)

which is a nontrivial character. Contradiction.

Therefore:

**The complete beta=7,d=3,g=21,s=13,deg R=7 Cantor e=2 branch is empty.**

## 8. Evidence and frontier effect

`check_beta7_s13_r7_e2_certificate.py` reconstructs (4)-(6), solves the eight high rows, verifies the exact `v3=0` contradiction, constructs the invariant rows, the determinant F and the Z-elimination polynomial G, and checks (19),(23),(24) over Q exactly.

This is self-check evidence for the author proof, not independent review. The next cheap class is beta=7,s=13,r=7 Cantor e=3. The structural lesson to test there is stronger than the local closure: high-row plus beta-step equations may eliminate the single constant high coefficient before any large resultant, yielding a parameter-free invariant gcd obstruction.
