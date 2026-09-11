# Finite digit-carry algebra for canonical D-adic normalization

11 September 2026. AUTHOR PROOF; independent review pending. This note isolates the finite algebra underlying the full D-adic carry process. It is the mechanism that replaces an unbounded quotient hierarchy by a fixed beta-dimensional digit space.

## 1. The digit space

Let K be a characteristic-zero field and let

    D=t^beta+d_(beta-1)t^(beta-1)+...+d_0

be monic. Put

    V=K[t]_{<beta}.                                      (1)

For U,V in this space, monic Euclidean division gives unique bilinear maps

    Q_D(U,V), R_D(U,V) in V                               (2)

such that

    **U V=D Q_D(U,V)+R_D(U,V).**                         (3)

Indeed deg(UV)<=2beta-2, so the quotient has degree at most beta-2 and the remainder has degree below beta.

Thus BOTH the multiplication remainder and its carry stay in the same beta-dimensional vector space V.

## 2. Multiplication of canonical D-adic digits

For denominator positions i,j>=1,

    (U D^-i)(V D^-j)
      =R_D(U,V)D^(-(i+j))
       +Q_D(U,V)D^(-(i+j-1)).                            (4)

So multiplying two normalized digits can only:

- leave their total denominator index unchanged through R_D; or
- move it ONE step toward zero through Q_D.

No new polynomial coefficient of degree >=beta appears.

Repeated multiplication of any finite collection of digits is therefore computed by a finite carry network whose states all lie in V.

## 3. Canonicalization of the universal blocks

The raw full-D-adic compiler produces block coefficients F_k which are polynomials in the digit variables C_h. Expand each monomial in those digits and normalize all products using (3). Equation (4) routes each resulting V-valued contribution to neighboring denominator indices.

Therefore the canonical coefficients

    R_1,R_2,...

of `canonical-d-adic-tail-normal-form.md` are obtained from the raw blocks by a finite composition of the two bilinear maps

    Q_D, R_D : V x V -> V.                               (5)

For every fixed pre-scalar level only finitely many raw F_k can enter by `general-pre-scalar-finite-cutoff.md`. Hence the complete pre-scalar normalization is an EXACT FINITE ALGEBRAIC CIRCUIT over V.

There is no functional carry of unbounded polynomial degree.

## 4. Square size of the zero-root system

The complete approximate-root state is

    A=D^p+sum_(h=0)^(p-2) C_hD^h,
    C_h in V.                                             (6)

There are

    beta(p-1)                                             (7)

scalar coefficients in the p-1 digit polynomials.

The forced-tail normal form requires

    R_1=...=R_(p-1)=0,                                   (8)

and each R_j belongs to V. Thus (8) is exactly

    beta(p-1)                                             (9)

scalar polynomial equations.

So, for fixed D and fixed Magnus constants, the entire pre-scalar zero-root system is a SQUARE finite polynomial system in the full digit state.

The remaining canonical coefficient

    R_p=sigma t+rho                                      (10)

then supplies the beta forced-carrier coefficient equations: beta-2 high coefficients vanish, the t coefficient is sigma, and the constant is rho.

## 5. Genuine cheapest frontier

For

    (alpha,beta,p,q)=(4,5,8,12),

one has

    dim_K V=5,
    p-1=7.                                                (11)

Thus the seven zero root blocks are exactly

    35 equations in the 35 scalar coefficients of C_0,...,C_6. (12)

The approximate root D itself has four nonleading coefficients after depression. The eighth carrier R_8 then gives the remaining finite constraints involving those root coefficients, sigma=eta z and rho in C.

At either proper-power endpoint, `endpoint-gcd-root-compression.md` reduces the 35 digit coefficients further to the coefficients of only three degree-at-most-four gcd-root digits u,v,w before marked descent is imposed.

## 6. Relation to generic finiteness

The square count does NOT by itself prove that (8) is finite or that its Jacobian with respect to the digit coefficients is invertible. Generic finiteness of the full canonical scalar system is prior art and is recorded separately; a block-triangular proof for the digit subsystem would be an additional theorem.

The next load-bearing target is therefore precise:

    prove that the digit Jacobian

      d(R_1,...,R_(p-1))/d(C_0,...,C_(p-2))              (13)

    has controlled determinant or controlled kernel on an actual branch,

and identify its degeneration on the gcd-root endpoint varieties.

If (13) is invertible away from those endpoint varieties, the full residual branch becomes a finite-dimensional boundary-value problem in the beta-1 approximate-root coefficients rather than in n-1 arbitrary coefficient functions.

## 7. Scope

This note establishes the finite carry algebra and exact equation count only. It does not assert invertibility of (13), inconsistency of the square system, or unrestricted JC2.
