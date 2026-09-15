# R8-6 continuation: exact source primitives at both H5 endpoints

**Status.** AUTHOR PROOF, independent review pending. This note extracts the source-sensitive one-variable primitives at the two reviewed H5 endpoints. It does not assume that the raw binomial defect has no lower resonant rows, and it does not claim A/B emptiness. Its purpose is to replace an unspecified source-order local solve by explicit formulas that the common-coefficient transfer can consume.

Work over `C`. Normalize the polar parameter to `c!=0`. At the finite endpoint use the reviewed family forms

    A: H=z(z-beta)^4(z-b beta),  2b^2-5b+5=0;
    B: H=z(z-beta)^5,

with `beta!=0`. At the polar endpoint put

    L_c(z)=((z-c)^2(z-4c)/z)^3.

The source scalar below is denoted `kappa`.

## 1. Finite source primitive

The source-order quotient in the finite H5 normal form satisfies

    3 R' - 2(H'/H) R = kappa.                              (1)

This is exactly the reviewed primary source equation; the formulas below merely solve it explicitly without choosing a root numerically.

**Theorem 1.** On family B the unique polynomial solution of degree at most four is

    R_B(z) = -kappa*z*(z-beta)
             *(14 beta^2-21 beta z+9 z^2)/(14 beta^3).   (2)

On family A, in the quadratic coefficient field
`C(b)/(2b^2-5b+5)`, the unique polynomial solution of degree at most four is

    R_A(z) = kappa*z*(z-beta)
      *[2b z(z-beta)-7z^2+15 beta z-10 beta^2]
      /(10 beta^3).                                      (3)

Both quadratic roots are retained simultaneously.

*Proof.* Substitute a general quartic into (1). The coefficient map is triangular after fixing the constant source. Direct substitution of (2) gives (1). For (3), substitution followed by reduction modulo `2b^2-5b+5` gives zero identically. Uniqueness follows because the homogeneous equation has solutions `C*H^(2/3)`, and `H^(2/3)` is not rational: `H` has the simple zero at `z=0`. Thus no nonzero rational, hence no polynomial, homogeneous solution exists. QED.

In particular the repeated nonzero root contributes exactly one extra zero through `R`: the source-sensitive defect coefficient `H^K R`, `K=mn-m-n`, has local order

    4K+1 in A,       5K+1 in B.                           (4)

These are the selected-contact exponents already seen after the secondary blowup.

## 2. Polar source primitive

At the opposite endpoint the corresponding source-order quotient satisfies

    6 S' + (L_c'/L_c) S = -kappa.                         (5)

The sign is the reviewed infinity sign of the complete plane Jacobian.

**Theorem 2 (unique rational polar primitive).** Equation (5) has exactly one rational solution:

    S_c(z) = -kappa*z*(z-4c)/(12*(z-c)).                  (6)

The homogeneous solution is proportional to

    L_c^(-1/6)
      = const/(z-c) * sqrt(z/(z-4c)),                     (7)

and is not rational because `z/(z-4c)` has odd valuations at `0` and `4c`.

*Proof.* Direct differentiation verifies (6). The standard integrating factor is `L_c^(1/6)`; hence the difference of any two solutions is (7). The displayed square obstruction proves that a rational difference must be zero. QED.

Therefore the source-sensitive Laurent coefficient after factoring the common power `L_c^K` is completely explicit:

    L_c(z)^K S_c(z)
      = -kappa/12
        *(z-c)^(6K-1)*(z-4c)^(3K+1)*z^(1-3K).             (8)

Every zero and pole order is exact. In particular, at the polar marked points its divisor orders are

    ord_(z=c)   = 6K-1,
    ord_(z=4c)  = 3K+1,
    ord_(z=0)   = 1-3K.                                  (9)

No generic coefficient, root choice, or rank stratum enters these numbers.

## 3. What this does and does not solve

Equations (2)--(3) and (8) give the source-sensitive primitives at the two ends of the SAME H5 coefficient system. They are stronger data than the unit-triangular statement that two endpoint jets are merely two bases of one row space.

However the raw defect `G^m-F^n` can contain lower source-free resonant rows. Those rows feed the source-order coefficient through the recursive equations. This note does **not** discard them and therefore does not assert that the complete source-order coefficient equals `H^K R_A`, `H^K R_B`, or `L_c^K S_c` without the corresponding normal-form subtraction.

The useful consequence is narrower and exact: once the source-free forcing at a given end is fixed, the coefficient of the nonzero source has no rational homogeneous ambiguity. The finite and polar source columns are the explicit primitives above. A future common-coefficient elimination can therefore separate the `kappa` column from source-free forcing symbolically, with both A roots and all B strata retained.

## First gap

Prove that the common-coefficient transfer cannot carry the finite source column (2) or (3) to the polar source column (8) after allowing every legitimate source-free resonant row. Equivalently, construct a source-sensitive cokernel functional that kills the full resonant image but not these two explicit columns. This is the remaining nonlinear/all-stratum compatibility problem, now with both endpoint source columns written in closed form.
