# REFUTED: square-convolution digit defects are exactly the Euclidean square remainder

11 September 2026. Historical author draft; its central bridge is refuted. Original unrestricted JC2 remains OPEN.

**STATUS: REFUTED.** The identification asserted in this file is false when
the canonical digit coefficients lie in `C[t]_<beta`. Products of digit
polynomials create Euclidean quotient carries, so comparing powers of `D` as
if `D` were an independent indeterminate is invalid. The exact countercontrol
is `canonical-carry-square-defect-countercontrol.md` with replay
`check_canonical_carry_square_defect_countercontrol.py`.

The actual t-polynomial square-core remainder `N` remains a valid separate
object. Nothing below is live proof of an identification with canonical digit
defects.

## Historical attempted identification (not valid)

The following was the former route. It claimed that for every `p=2d`, the
endpoint square-convolution digit defects are precisely the coefficients of the unique Euclidean square remainder `N` in

    A=H^2+N,   deg_D N<d.

That claim is withdrawn. The displayed coefficient-ring argument is valid only
when `D` is an independent indeterminate. Canonical digits instead lie in
`C[t]_<beta`, so Euclidean quotient carries intervene. The square-core normal
defect remains valid, but it is not identified with these naive digit defects.

## 1. Historical universal square completion in an independent D variable

Work over any characteristic-zero coefficient ring K and write the full D-adic state as

    A=D^(2d)+sum_(h=0)^(2d-2) C_h D^h,                  (1)

with no `D^(2d-1)` term.

There is a unique monic polynomial

    H=D^d+sum_(j=0)^(d-2) h_j D^j                       (2)

such that

    **A=H^2+N,   deg_D N<d.**                            (3)

This proof is an identity in `K[D]`; it does not apply after substituting a
polynomial `D=D(t)` with coefficient digits constrained by `deg_t<beta`.
There, every product of digits must first be divided by `D` and reduced.

Consequently the square locus in the independent-variable D-adic space is cut
out by the d coefficient functions of

    N=N_(d-1)D^(d-1)+...+N_0.                            (4)

They form a triangular generating set for that independent-variable square
locus, not for the canonical endpoint image.

## 2. Historical endpoint compression interpretation (invalid conclusion)

At a proper-power 2:3 endpoint

    A_0=G^2,
    B_0=G^3,

with `p=2d`. The endpoint p-root digits compress to the d-root digits of G. Equivalently, the D-adic digit polynomial (1) is a perfect square in K[D].

Before canonical carry reduction, uniqueness of (3) would give

    **N_(d-1)=...=N_0=0.**                               (5)

The inference to canonical digit defects is false. The exact endpoint statement
is finite carry compression via `Q_D,R_D`; see
`endpoint-gcd-root-compression.md` and the countercontrol named above.

Thus the contradiction below cannot be transferred to the naive canonical
defect route. The actual t-polynomial square-core route remains independent.

## 3. Exact p=6 packet (naive formulas only)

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

## 4. Exact p=8 packet (naive formulas only)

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

## 5. Historical two-ended identification (refuted)

The former draft asserted that, after signed-strip scaling, the hatted naive
defects `Psihat_i` were the D-adic coefficient functions of the hatted
Euclidean square remainder `Nhat`, up to fixed scalars and triangular change.
The countercontrol refutes this after canonical substitution `D=D(t)`.

Hence:

- these endpoint strictness statements apply to the actual `Nhat` support
  theorem, not to the naive `Psihat_i`;
- the first x-order of `Nhat` is not recoverable from the naive defect order
  without carrying the digit products.

Thus the universal endpoint-order trichotomy remains valid for the square-core
route, while the carry-corrected digit-defect producer is separate.

## 6. Research consequence (withdrawn)

For the 2:3 program, do not identify

    "force digit defects to vanish"

and

    "force the square-core remainder N to vanish"

the naive canonical digit defects with the square-core remainder. The latter is
an independent target; the former requires a new carry-corrected endpoint
ideal.

The hard step is now more sharply stated:

> prove that a polynomial normal defect Nhat, vanishing in the proper-power associated graded at both ends and obeying the canonical tail/scalar-bracket equations, must vanish identically; or exhibit an exact global nonzero Nhat satisfying both-end data.

The universal endpoint trichotomy classifies the first zero-end order of such an Nhat. The balanced-leading saturation control shows that one-end leading equations alone do not force it to zero. Therefore a successful universal producer must use a genuinely two-ended/global condition or a higher invariant, not duplicate square-defect and square-core calculations.

## 7. Scope of the refutation

The exact theorem that survives is the independent t-polynomial statement

    A=H^2+N,    deg_t N<deg_t H,

with `H` the monic approximate square root in `C(z)[t]`. Its two-ended support
analysis must not be transferred to the naive canonical-digit relations in
Sections 3-4. The endpoint digit state remains finite and carry-corrected,
but its explicit defining equations and any associated producer are open.
