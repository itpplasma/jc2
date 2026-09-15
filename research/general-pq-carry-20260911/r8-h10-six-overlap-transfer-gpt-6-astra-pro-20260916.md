# R8-6: the critical defect row is exactly a six-overlap transfer problem

**Status.** AUTHOR PROOF, independent review pending. This is an exact linear theorem about one row of the SAME descended polynomial; it does not discard resonant forcing and does not claim A/B emptiness.

Let a putative A/B solution be given and put

    s=m+n,       h=mn,
    E=3s-2,      I=6s+1.

The scalar-adjusted binomial defect has size `h`. Its finite source primitive has top spectral exponent

    ell_* = 6h-2E = 6h-6s+4.                             (1)

We study the literal size-h H5 row at this `ell_*`. Both outer faces of the defect cancel, so both endpoint face entries of this row are zero.

## 1. Exact row dimensions

For a size-h row write, as in reviewed R6,

    P(u)=u^q (u-1)^v A(u-1),
    A(T)=sum_(r=0)^D a_r T^r.

At (1) one has identically

    q=3h-E,
    v=15h-6E,
    D=3E,             base=0.                            (2)

Moreover

    a_0=0,             a_D=0,                            (3)

because `ell_*>h` and the finite and polar leading faces of the defect both vanish.

*Proof.* Substitute `ell=6h-2E` in R6 Theorem 1. Since `ell` is even,
`q=ell/2=3h-E`; since `ell>h`, `v=3ell-3h=15h-6E` and `base=3h-3ell+v=0`. Then

    D=6h+2ell-q-v=3E.

The face equations are exactly R6 (4)--(5), now homogeneous for the defect. QED.

## 2. The two windows reconstruct the row from opposite ends

The normalized finite row is

    F(delta)=(1+delta)^q A(delta).                       (4)

Thus its coefficients through order E recover exactly

    a_r=[delta^r](1+delta)^(-q) F(delta),   0<=r<=E.     (5)

At the polar endpoint put

    B(eps)=(1-eps)^v sum_(r=0)^D
             a_r eps^(D-r)(1-eps)^r.                    (6)

Introduce `x=eps/(1-eps)`. Then the identity

    (1+x)^(v+D) B(x/(1+x))
        = sum_(r=0)^D a_r x^(D-r)                       (7)

is exact. Hence the polar coefficients through order I recover exactly

    a_(D-j)=[x^j](1+x)^(v+D)B(x/(1+x)),  0<=j<=I.       (8)

Since

    D-I = 3E-I = E-5,                                   (9)

the polar window reconstructs `a_(E-5),...,a_D`.

## 3. Six-overlap theorem

**Theorem 1.** Given arbitrary finite jet data `F mod delta^(E+1)` and polar jet data `B mod eps^(I+1)`, there exists a UNIQUE row polynomial (2) producing both jets if and only if the following SIX equations hold:

    [delta^(E-j)] (1+delta)^(-q) F(delta)
      = [x^(2E+j)] (1+x)^(v+D) B(x/(1+x)),
      j=0,1,2,3,4,5.                                    (10)

If (10) holds, every `a_0,...,a_D` is already fixed by the two windows; there is NO unobserved middle coefficient.

*Proof.* The finite block (5) is `a_0,...,a_E`. The polar block (8) is `a_(D-I),...,a_D=a_(E-5),...,a_D`. Their union is every index `0,...,D` and their intersection is precisely the six indices

    E-5,E-4,E-3,E-2,E-1,E.

For the index `E-j`, its reversed index is

    D-(E-j)=2E+j,

which gives (10). Necessity is immediate. Conversely, if the six common values agree, splice the two recovered blocks; equations (4) and (7) then reproduce both prescribed prefixes. Uniqueness follows because the union covers every coefficient. QED.

This is stronger than a rank count. It explicitly identifies the six compatibility functionals and has determinant one in the recovered `a` coordinates. No coefficient-dependent pivot, generic stratum, or finite extrapolation is used.

## 4. Source-column location

After local source-free normal-form subtraction, the finite source primitive of the companion note is

    delta^E H^(h-s) R_(A/B).

Its top z exponent is exactly `ell_*`; therefore in the finite critical row its source contribution through order E has only

    [delta^E z^ell_*] != 0,                              (11)

with value equal to the nonzero leading coefficient of `R_A` or `R_B`.

By contrast, the polar source primitive

    eps^I L_c^(h-s) S_c

has maximal z exponent

    6(h-s)+1 = ell_*-3.                                  (12)

Thus its DIRECT source contribution to the same critical row is zero through the entire polar source window.

Equations (11)--(12) do not yet prove incompatibility: legitimate source-free resonant forcing can alter the six recovered overlap coefficients before the source order. What they prove is that the nonzero source enters (10) in a single explicit finite-end direction, while the direct polar source column is absent from this row.

## 5. Exact remaining problem

The full A/B theorem is now reduced, on this critical row, to one finite-dimensional statement:

> The six-overlap image of every legitimate source-free resonant forcing does not contain the finite source direction (11).

This statement must be proved with the resonances linked by the SAME global F,G coefficients; allowing independent formal resonances at the two ends is too large and is forbidden. The existing composition gauge removes the genuine global `C[F]` kernel, but fractional/approximate-root resonances must still be accounted for.

The reduction (10) is valid before any such quotient and therefore provides an exact target for that final source-cokernel calculation.
