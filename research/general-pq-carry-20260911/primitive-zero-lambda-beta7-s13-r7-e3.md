# Complete exclusion of the beta=7,s=13,r=7 Cantor e=3 class

11 September 2026. AUTHOR PROOF with exact characteristic-zero determinant/gcd self-check; independent review pending. Original unrestricted JC2 remains OPEN.

This closes the second and final finite torsion class left in the beta=7,s=13,deg R=7 branch. The mechanism is cleaner than the e=2 proof: the forbidden high row joins four homogeneous beta-step rows as five linear equations in three auxiliary monomials, yielding two parameter-free augmented determinants whose primitive factors are coprime.

## 1. Cantor e=3 data

Keep

    beta=7, d=3, g=21, s=13,
    R=c7 t^7+c0,   c7*c0!=0,

and the primitive lambda=0 square core

    N^2=H Q+R,
    [N,Q]-2[H,R]=(8/3)J !=0.

Put

    u=lc_t(N),
    U=Q/u^2,
    N=K U+V,
    deg U=5,
    deg V<5.

For Cantor class e=3,

    R-V^2=lambda t^3 U.                                  (1)

Degree comparison forces `deg V=4` and

    lambda=-v4^2,
    v4!=0.                                               (2)

The universal low-order torsion bracket theorem gives

    v0^2=c0,
    v1=v2=0,
    v3!=0.                                               (3)

Normalize the nonzero constant v0 to one, exactly as in the earlier torsion proofs. Then

    V=v4 t^4+v3 t^3+1.                                   (4)

Expanding (1) gives the monic quintic

    U=t^5+((-c7+2v3v4)/v4^2)t^4+(v3^2/v4^2)t^3
        +(2/v4)t+(2v3/v4^2).                             (5)

No coefficient-zero stratum is discarded: v3 and v4 are already proved nonzero.

## 2. High square-root rows

Write

    K=u t^8+k7 t^7+...+k0.                               (6)

Since `V^2-R=v4^2 t^3 U`,

    H=(K^2 U+2 K V+v4^2 t^3)/u^2.                       (7)

Degree collapse gives

    H=t^21+p14 t^14+terms of t-degree <=11,              (8)

with `p14 in C`. The eight rows at degrees 20,...,13 solve monically for `k7,...,k0`, with p14 as the only nonzero target at degree 14. The row

    [t^12]H=0                                             (9)

is retained as an additional equation.

For beta=7,s=13,r=7 one has h=11 and M=17. The homogeneous beta-step equations at

    j=0,1,2,3,5,6

are

    C_j+2c7[t^(11-j)]H=0.                                (10)

Only j=0,1,2,3 are needed below.

## 3. Source-invariant coordinates

The source characters are

    v3: -3alpha,
    v4: -4alpha,
    u:  -13alpha == +alpha mod 7.

Define

    A=v3^4/v4^3,
    X=v3 v4/c7,
    Y=u v4^2.                                             (11)

These are source-invariant and nonzero. They satisfy

    v3^7=A X^3 c7^3,
    v4^7=X^4 c7^4/A.                                    (12)

After substituting the solved high rows, passing to A,X,Y, and removing only common powers of known nonzero A,X,c7 and the common source-character monomial, each of the four equations (10) for j=0,1,2,3 has exactly the form

    D_j(A,X)+A_j(A,X)Y+C_j^(P)(A,X)(Y p14)+B_j(A,X)Y^4=0. (13)

Set

    W=Y p14,
    S=Y^4.                                                (14)

Thus the four equations are linear in `(Y,W,S)`.

The forbidden row (9) has the still simpler form

    D_*(A,X)+A_*(A,X)Y+C_*^(P)(A,X)W=0,                 (15)

with no S term.

## 4. Two parameter-free augmented determinants

Form the 4 by 4 augmented matrix from the four rows j=0,1,2,3, using columns

    (coefficient of Y, coefficient of W, coefficient of S, -constant).

Its determinant factors as a nonzero rational number times a known nonzero monomial in A,X,c7 times a primitive polynomial

    **F(A,X)=0**                                          (16)

with

    deg_A F=4,
    deg_X F=19,
    number of nonzero terms=55.                          (17)

Now form the analogous 4 by 4 augmented determinant from the forbidden row (15) together with the j=0,1,2 rows. It factors as a known nonzero monomial times

    **G(A,X)=0**                                          (18)

with

    deg_A G=4,
    deg_X G=16,
    number of nonzero terms=42.                          (19)

No coefficient determinant is divided out, so all rank-drop strata are retained.

The exact characteristic-zero gcd is

    **gcd_Q[A,X](F,G)=1.**                               (20)

Hence the common zero set in A^2 has no curve component.

## 5. Source-character contradiction

Any rational coefficient-field branch has image in the common zero set of F,G. Since the source line is irreducible and the common zero set is finite,

    A,X in C*.                                            (21)

Equation (12) then gives

    v3^7=A X^3 c7^3 in C*.                               (22)

Thus v3 is a nonzero complex constant. But source covariance requires

    v3(zeta z)=zeta^(-3alpha)v3(z),
    zeta^7=1,
    gcd(alpha,7)=1,                                      (23)

which is nontrivial. Contradiction.

Therefore:

**The complete beta=7,d=3,g=21,s=13,deg R=7 Cantor e=3 branch is empty.**

Together with the e=2 theorem, the entire squarefree beta=7,s=13,degree-seven spectral branch is closed.

## 6. Evidence and mechanism extracted

`check_beta7_s13_r7_e3_certificate.py` reconstructs the Cantor identity, solves the high rows, constructs both augmented determinants and verifies (17),(19),(20) exactly over Q.

The reusable mechanism is now clear: when the degree-collapse leaves one forbidden high row and at least four homogeneous beta-step rows, normalize by source characters and treat `(Y,Y p_const,Y^4)` as auxiliary monomials. Two augmented determinants can remove the auxiliary data and the constant high coefficient simultaneously, producing parameter-free invariant equations. The next question is whether this determinant mechanism can be stated uniformly for remaining finite torsion classes rather than repeated case by case.

This remains an author proof/self-check, not independent review and not unrestricted JC2.
