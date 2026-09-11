# Square-convolution digit defects are exactly the Euclidean square remainder

11 September 2026. AUTHOR PROOF; independent review pending. Original unrestricted JC2 remains OPEN.

This identifies two previously parallel-looking mechanisms in the 2:3 program. For every `p=2d`, the endpoint square-convolution digit defects are precisely the coefficients of the unique Euclidean square remainder `N` in

    A=H^2+N,   deg_D N<d.

Thus the two-ended digit-defect route and the primitive lambda=0 square-core normal defect are the same algebraic object written in two coordinate systems.

## 1. Universal square completion in the D variable

Work over any characteristic-zero coefficient ring K and write the full D-adic state as

    A=D^(2d)+sum_(h=0)^(2d-2) C_h D^h,                  (1)

with no `D^(2d-1)` term.

There is a unique monic polynomial

    H=D^d+sum_(j=0)^(d-2) h_j D^j                       (2)

such that

    **A=H^2+N,   deg_D N<d.**                            (3)

Proof: compare coefficients from degree `2d-2` downward through degree `d`. At each step the new coefficient of H occurs linearly with coefficient 2, so characteristic zero gives a unique solution. Subtracting H^2 leaves degree below d. This is exactly monic Euclidean square completion.

Consequently the square locus in the D-adic digit space is cut out by the d coefficient functions of

    N=N_(d-1)D^(d-1)+...+N_0.                            (4)

They form a triangular generating set for the ideal of square-convolution relations.

## 2. Endpoint compression interpretation

At a proper-power 2:3 endpoint

    A_0=G^2,
    B_0=G^3,

with `p=2d`. The endpoint p-root digits compress to the d-root digits of G. Equivalently, the D-adic digit polynomial (1) is a perfect square in K[D].

By uniqueness of (3), this is equivalent to

    **N_(d-1)=...=N_0=0.**                               (5)

Therefore any chosen homogeneous square-convolution defect generators `Psi_i` differ from the N_i only by an invertible triangular change of generators over Q. Global vanishing of all digit defects is exactly the statement `N=0`.

This makes the contradiction in `two-ended-digit-defects.md` transparent: if all defects vanish globally, then A is globally a square and the nonzero scalar Jacobian is impossible at a root of its square root.

## 3. Exact p=6 packet

For `p=6,d=3`, write

    A=D^6+C4 D^4+C3 D^3+C2 D^2+C1 D+C0.

The unique square root polynomial part is

    H=D^3+(C4/2)D+C3/2.

Hence

    N_2=(4C2-C4^2)/4,
    N_1=(2C1-C4*C3)/2,
    N_0=(4C0-C3^2)/4.                                   (6)

For the defects in `two-ended-digit-defects.md`,

    Psi_2=4C2-C4^2,
    Psi_1=2C1-C4*C3,
    Psi_0=4C0-C3^2,

so exactly

    **(N_2,N_1,N_0)=(Psi_2/4,Psi_1/2,Psi_0/4).**         (7)

## 4. Exact p=8 packet

For `p=8,d=4`, put

    W0=4C4-C6^2.

The unique square-completion polynomial is

    H=D^4+(C6/2)D^2+(C5/2)D+W0/8.                       (8)

Subtracting its square gives

    N_3=(2C3-C6*C5)/2,
    N_2=(8C2-2C5^2-4C6*C4+C6^3)/8,
    N_1=(8C1-C5*W0)/8,
    N_0=(64C0-W0^2)/64.                                  (9)

Thus for the existing defects

    Psi_3=2C3-C6*C5,
    Psi_2=8C2-2C5^2-4C6*C4+C6^3,
    Psi_1=8C1-C5*W0,
    Psi_0=64C0-W0^2,

one has exactly

    **(N_3,N_2,N_1,N_0)
      =(Psi_3/2,Psi_2/8,Psi_1/8,Psi_0/64).**             (10)

These identities were also replayed symbolically in characteristic zero.

## 5. Two-ended support is support of the normal defect

After signed-strip scaling, the hatted defect polynomials `Psihat_i` are therefore the D-adic coefficient functions of the hatted Euclidean square remainder `Nhat`, up to fixed nonzero rational scalars and the triangular square-completion coordinate change.

Hence:

- zero-end strictness of every `Psihat_i` is the statement that `Nhat` vanishes at the proper-power zero endpoint;
- infinity strictness is the corresponding vanishing of the top associated-graded normal defect at the opposite proper-power endpoint;
- the first x-order at which any square defect is nonzero is precisely the first normal order `rho=ord_x Nhat` used in the endpoint transversality/trichotomy theorems.

Thus the universal endpoint-order trichotomy and balance cube-defect theorem are already the first-order geometry of the two-ended digit-defect producer.

## 6. Research consequence

For the 2:3 program, do not treat

    "force digit defects to vanish"

and

    "force the square-core remainder N to vanish"

as independent proof routes. They are the same target.

The hard step is now more sharply stated:

> prove that a polynomial normal defect Nhat, vanishing in the proper-power associated graded at both ends and obeying the canonical tail/scalar-bracket equations, must vanish identically; or exhibit an exact global nonzero Nhat satisfying both-end data.

The universal endpoint trichotomy classifies the first zero-end order of such an Nhat. The balanced-leading saturation control shows that one-end leading equations alone do not force it to zero. Therefore a successful universal producer must use a genuinely two-ended/global condition or a higher invariant, not duplicate square-defect and square-core calculations.

## 7. Scope

This theorem is exact algebra for p=2d. It does not prove the two-ended normal defect vanishes, does not resolve primitive lambda!=0 or nonprimitive endpoints, and does not by itself extend the identification to arbitrary ratios p:q other than the square endpoint case.
