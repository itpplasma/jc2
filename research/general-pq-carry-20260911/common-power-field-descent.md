# Conditional common-power descent for nonprimitive endpoints

12 September 2026. AUTHOR PROOF / EXACT CONDITIONAL REPAIR; independent review
pending. Original unrestricted JC2 remains OPEN.

This isolates the missing hypothesis in the `c_*>1` nonprimitive endpoint
route. It gives an exact all-depth field/descent reduction for a finite
Kummer polynomial, but the current canonical tail theory does not prove that
the finite polynomial is the actual complete retained element or that it lies
in the original plane field.

## 1. The field lemma

Let a common endpoint power be represented by

    A=Y^(2c),
    P_c(Y)=Y^(3c)+sum_(ell in L) a_ell Y^ell,

where `L` is the support of the nonzero retained modes. Put

    g=gcd(2c, 3c, L).                               (1)

The descent hypothesis is specifically

    P_c(Y) is the complete algebraic retained element and
    P_c(Y) in L_orig=Frac(C[x,y]).                       (H)

It is not enough to know that the polynomial part is in `C[x,y]`, or that a
formal negative tail has finitely many regular displayed coefficients. If the
actual complete element is denoted `S_E(Y)=B+S_-`, one must first prove the
exact identity `S_E(Y)=P_c(Y)` in the relevant extension and then verify
`S_E(Y) in L_orig`.

Then `Z=Y^g` makes both `A` and `P_c(Y)` polynomials in `Z`. After writing
`A=Z^(2c/g)` and `P_c(Y)=F(Z)`, the exponent gcd of `Z^(2c/g)` and the
support of `F` is one. The generic stabilizer of the map

    Z -> (Z^(2c/g), F(Z))

is therefore trivial, so

    C(Z)=C(A,P_c(Y)).                                  (2)

Consequently `Z` is rational over `C(A,P_c(Y))`. Under (H), this field is
contained in the original plane fraction field. Then `Z` is integral over
`C[x,y]` because
`Z^(2c/g)=A` is monic. Normality of `C[x,y]` forces

    Z in C[x,y].                                       (3)

This is genuine plane polynomial descent, not merely coefficient-field
finiteness.

## 2. The c_*=2 consequence

After the standard target normalizations, the `c_*=2` lower retained modes
have odd exponents `1,3,5` in `Y`, while the top exponent is `6`. If any such
mode is nonzero, `gcd(4,6,ell)=1`; hence (3) descends the common root itself.
If all lower modes vanish, the branch is already in the square-core lane.
Thus the `c_*=2` positive-mode problem would close if the exact finite element
`P_c(Y)` were identified with the actual complete retained expression and
were known to lie in `Frac(C[x,y])`.

For `g>1`, the same argument descends `Y^g` and reduces the common-power
index from `c` to `c/g`, retaining all zero coefficient strata.

## 3. Exact survivor of the missing hypothesis

The hypothesis cannot be silently replaced by finite low-order regularity.
Take

    A=J^4+epsilon*J^3,
    P(Y)=Y^6+Y^5,
    Y=A^(1/4).

The exact coefficient of `epsilon^6` in `P(Y)` is

    7*(64J+55)/(65536J),                               (4)

so a pole first appears only at the sixth deformation order. This survives
the displayed one-end regularity tests through lower order but is not a
complete polynomial retained expression.

In the actual JC2 target, the formal retained expression is `B+S_-`; the
canonical tail has negative terms whose exact algebraic identification,
rationality and pole cancellation are not yet controlled. Therefore (2)--(3)
are a conditional consumer, not a construction of (H).

## 4. Exact boundary

This repair does not prove complete-tail rationality, exclude cancellations
across the scalar boundary, couple the two endpoints, or close the original
nonprimitive `c_*>1` branch. The first missing implication is precisely

    canonical tail/source data
      -> exact finite-element identity P_c(Y)=B+S_-
      -> P_c(Y) in Frac(C[x,y]).

Replay:
`check_common_power_field_descent.py`.
