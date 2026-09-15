# R9-04: complete-mode quotient and the corrected two-row dual

Status: **AUTHOR PROOF; independent review pending** for the source-free/polar row-module statement at the literal H5 marked scope. The finite source-column value is isolated as the next lemma; no terminal A/B promotion is made in this file.

## 1. Frozen notation

Let

    s=m+n,       h=mn,       K=h-s,
    E=3s-2,      I=6s+1=2E+5,
    ell0=6h-2E=6K+4,
    ell3=ell0-3=6K+1,
    p0=K+2/3,
    varrho=p0/m.

At the polar endpoint write the normalized first component as `fbar(epsilon,z)`. The full marked face gives

    fbar(0,z)=L_c(z)^m,
    L_c=lambda_c^3,
    lambda_c=(z-c)^2(z-4c)/z,
    c!=0.                                                   (1)

The coefficient of `z^(6m-j)` in `fbar` will be denoted `f_j(epsilon)`.

The polar source equation is written with the explicit orientation

    O_inf(fbar,gbar)
      := epsilon*(fbar_z*gbar_epsilon-fbar_epsilon*gbar_z)
         +6m*fbar*gbar_z-6n*fbar_z*gbar.                  (2)

For an H5 Keller pair, `O_inf=-kappa epsilon^I`.

## 2. Every complete source-free mode and the parity obstruction

For an integer e>=0 put

    alpha_e=(6n-e)/(6m),
    M_e=C_e epsilon^e fbar^alpha_e.                       (3)

Here the fractional power is taken only in the completed polar coefficient field with the branch fixed by (1). It is NOT asserted to be a global polynomial or rational function.

A direct differentiation gives

    O_inf(fbar, epsilon^e fbar^alpha)
      =(e+6m*alpha-6n)
        epsilon^e fbar^alpha fbar_z.                     (4)

Hence (3) is an exact homogeneous solution of (2).

Conversely, after all lower epsilon orders have been removed in the completed coefficient field, let `q_e(z)` be the first nonzero coefficient at order e of a homogeneous remainder. The coefficient of order e in (2) is

    6m L_c^m q_e' +(e-6n)(L_c^m)' q_e=0.                 (5)

Thus

    d/dz (q_e / (L_c^m)^alpha_e)=0,

so `q_e` is a scalar multiple of the leading coefficient of (3). Subtracting the COMPLETE mode (3), not just its leading coefficient, removes that order without changing (2). This recursively classifies every homogeneous polar mode.

The leading angular factor of (3) is

    (L_c^m)^alpha_e
      =L_c^(n-e/6)
      =lambda_c^(3n-e/2).                                (6)

If e is odd, rationality of the actual coefficient `q_e` would require a rational square root of `lambda_c`. But

    ord_0(lambda_c)=-1,
    ord_(4c)(lambda_c)=+1,

so such a rational square root cannot exist. Therefore every actual rational homogeneous mode has EVEN e. No zero stratum or root of an auxiliary coefficient is divided by here.

## 3. Fixed-total-order collapse, including all nonlinear products

The leading source-free relation is the e=0 mode `fbar^(n/m)`. Expand any product of m complete modes occurring in `gbar^m`. If their epsilon orders are `e_1,...,e_m` and

    r=e_1+...+e_m,

then their total `fbar` exponent is

    sum_i alpha_(e_i)
      = n-r/(6m).                                        (7)

Consequently EVERY nonlinear product at the same total order r is a scalar multiple of ONE complete direction

    epsilon^r fbar^rho_r,
    rho_r=n-r/(6m).                                      (8)

This is an identity in the completed coefficient algebra. It includes products of arbitrarily early modes and does not treat their scalar coefficients as independent at the two endpoints. Their aggregate scalar is a polynomial expression in the coefficients of the SAME original `F,G`.

Equation (7) is the reason no omitted nonlinear product can create a second angular direction at the source-sensitive orders.

## 4. Why formal subtraction is legitimate without global polynomiality

The proof uses complete modes only as an ENLARGED nuisance space in endpoint jet coordinates.

At each lower order, (5) identifies the unique formal complete-mode direction containing every actual rational source-free coefficient. Quotient the common recovered row-coordinate module by these formal directions recursively. Equivalently, one may subtract their exact recovered row-coordinate vectors from both endpoint descriptions. This is bookkeeping in the finite-dimensional row module, not subtraction of a polynomial from `F` or `G`.

This enlargement is safe for an exclusion proof:

    actual globally descending source-free image
      subset of formal complete-mode image.               (9)

Therefore a source class that remains nonzero after quotienting by the larger formal image is certainly not in the actual global image.

The exact original-plane reversal proved in the companion R9-04 row-transfer lemma is what makes the quotient a COMMON-coordinate operation. We never identify independently chosen endpoint germs. All mode scalars are first read from the polar jet of the original pair; their effect on a recovered coefficient `a_r` is then the exact reversed-row coefficient of that same jet.

The hostile nonterminating formal examples therefore do not falsify this argument: they show only that a formal mode need not descend globally. Such modes are deliberately included in the larger nuisance space in (9).

## 5. Only two total orders can matter at the selected rows

For the source-free defect direction (8), the top spectral degree is

    6m*rho_r = 6h-r.                                      (10)

The first total order whose top reaches the critical source row is

    r0=2E,
    m*rho_(r0)=p0=K+2/3,
    6h-r0=ell0.                                           (11)

The next possible order is even:

    r1=2E+2,
    m*rho_(r1)=K+1/3,
    6h-r1=ell0-2.                                         (12)

Every later order satisfies `r>=2E+4`, hence its top spectral degree is at most

    6h-(2E+4)=6K=ell3-1,                                 (13)

so it cannot contribute to either selected spectral row `ell0` or `ell3`.

All orders below `r0` have already been quotiented by the recursive lower-order complete-mode nuisance space of section 4. Their nonlinear feed into r0 and r1 is retained by the fixed-total-order identity (7).

## 6. Corrected primary vector: the omitted cubic is essential

For the size-m rows of spectral deficits j=1,2,3, the original-plane row formula gives

    f_j(epsilon)=(1-epsilon)^(15m-3j) P_j(epsilon),

where `P_j` is homogeneous in `epsilon,1-epsilon` of degrees

    d_1=1,       d_2=3,       d_3=4.                      (14)

Under `X=epsilon/(1-epsilon)` define their exact reversals

    Q_j(X)=(1+X)^d_j P_j(X/(1+X)).                        (15)

The highest X coefficients of `Q_j` are the SAME finite-face coefficients

    A_j=[z^(6m-j)]H^m.                                    (16)

At total order r0=2E, the deficit-three coefficient of the primary complete power is

    C0*epsilon^(2E)*[
      varrho f0^(varrho-1)f3
      +varrho(varrho-1)f0^(varrho-2)f2 f1
      +binom(varrho,3)f0^(varrho-3)f1^3].                (17)

The common `(1-epsilon)` factor in (17) is `(1-epsilon)^(15p0-9)`. For the `ell3` row the exact original-plane reversal has outer exponent

    v3+D3=15p0+2E-5.                                     (18)

After substituting `epsilon=X/(1+X)` and removing `X^(2E)`, the three terms in (17) therefore become respectively

    Q3,
    Q2 Q1,
    (1+X) Q1^3.                                          (19)

The third term has degree FOUR, not three. Thus the selected `X^4` coefficient is

    C0*[varrho A3
        +varrho(varrho-1)A2 A1
        +binom(varrho,3)A1^3]
      =C0*[z^ell3]H^p0.                                  (20)

This independently repairs the normalization error in the old Omega proof. The equality on the right is simply the coefficient formula for the formal Laurent expansion of `H^p0` at infinity; no global fractional power is asserted.

At the critical row `ell0`, the same r0 direction has top spectral coefficient one, so its selected recovered coefficient is just `C0`. Therefore the primary source-free vector in the two selected common coordinates is

    C0*(1, h3),
    h3:=[z^ell3]H^p0.                                    (21)

No family-specific formula for `C0`, `r4`, `A1`, beta or b is used.

## 7. The next even mode misses the selected coordinate

The r1 direction starts at epsilon order `2E+2` and top spectral row `ell0-2`. To reach `ell3` it uses spectral deficit one. Equation (14) with j=1 gives, after removing the common `X^(2E)`, exactly a factor

    X^2 Q1(X),                                            (22)

of degree at most three. But in the `ell3` row the selected coefficient `a_E` is the coefficient of

    X^(D3-E)=X^(2E+4),                                    (23)

so after stripping `X^(2E)` it is the residual `X^4` slot. Equation (22) has zero there. The r1 direction also has no contribution to `ell0`, since its top spectral degree is `ell0-2`.

Thus its two selected coordinates are `(0,0)`. Every later mode is zero there by (13). Odd orders do not exist by section 2.

## 8. Direct polar source also misses the dual coordinates

The direct polar source begins at epsilon order

    I=2E+5.                                               (24)

At `ell3`, `a_E` is recovered at reversed order `I-1` by the original-plane row-transfer lemma. An overall factor `epsilon^I` cannot contribute to that coefficient. Its spectral top is only `ell3`, so it also has no `ell0` entry.

Hence the direct polar source has selected vector `(0,0)`.

## 9. The corrected two-row dual

Define on the two common recovered row coordinates

    Lambda(a0,a3)=a3-h3*a0,                               (25)

where `a0` denotes `a_E` in row `ell0` and `a3` denotes `a_E` in row `ell3`.

By (21)--(24), Lambda annihilates:

- the COMPLETE primary direction, including the repaired `f1^3` term;
- every nonlinear product of all earlier homogeneous modes, because at fixed total order they collapse to that same complete direction;
- the next even complete mode;
- every later or odd source-free mode;
- the direct polar source through its actual source order.

It therefore annihilates a nuisance space LARGER than the actual globally descending source-free image. This is the desired normalized dual of the full finite row module.

The only remaining task for H5 A/B is to compute Lambda on the finite nonzero-source column from the original source equation. The prediction is `-kappa/9`; that computation is independent of the disputed Omega formula and is proved separately.

## Checker

`check_r9_04_h5_repair_original_plane.py` independently verifies the low-degree identities (14)--(23), including the extra `(1+X)` in the cubic term and the zero selected coefficient of (22). Its finite tests are regression evidence; sections 2--9 are the quantified author proof.

## Persistence decision

FOLLOW THROUGH. The family-specific Omega_A/Omega_B route is discarded. The two-row dual survives the R9 correction and is stronger: it requires no positivity polynomial, no A-root case split, and no division by any family parameter.
