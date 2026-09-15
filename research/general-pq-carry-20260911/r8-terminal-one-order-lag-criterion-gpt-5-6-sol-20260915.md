# R8 terminal: an exact one-order-lag source-cokernel criterion

15 September 2026. GPT-5.6 Sol. **AUTHOR PROOF; independent review pending.**
Branch: `worker/r8-jc2-terminal-adjoint-cokernel-gpt-5-6-sol-20260915`.

This note isolates the endpoint-linear algebra used in the H5 A/B closure.
It is deliberately abstract: applying it to an arbitrary H6/H10 corner still
requires checking the row-degree and resonance inequalities from that corner's
actual support.

## 1. Two complete endpoint windows

Let

    A(T)=sum_(r=0)^D a_r T^r

be one global polynomial row.  Suppose a finite endpoint window reconstructs
exactly `a_0,...,a_E` and an opposite endpoint window through source order `I`
reconstructs exactly

    a_(D-I),...,a_D.                                       (1)

This is the standard Taylor/reversed-Taylor situation; no rank assertion is
needed because the transforms are triangular with unit diagonal.

Assume

    D-E=I-1.                                               (2)

Then `a_E` is a common recovered coefficient, but at the opposite endpoint it
occurs at order `I-1`, exactly one order BEFORE the direct opposite source.

## 2. Source and homogeneous forcing

Suppose that, after every source-free homogeneous mode of lower order has been
fixed, the finite value has the form

    a_E^(fin)=H0 + sigma,       sigma != 0,                (3)

where `H0` is the contribution of the primary homogeneous mode and `sigma` is
the first inhomogeneous coefficient of the source primitive.

Suppose further that at the opposite endpoint:

1. the same primary homogeneous mode contributes exactly `H0` to `a_E`;
2. every additional legitimate source-free mode has opposite transformed
   degree at most `I-2`, hence contributes zero to `a_E`;
3. the direct opposite source begins at order `I`, hence contributes zero to
   `a_E`.

Then the same global coefficient gives

    H0+sigma=H0,

contradicting `sigma!=0`.

**Theorem (one-order-lag criterion).** Under (1)--(3) and conditions 1--3,
no nonzero-source global completion exists.

The proof is literally equality of the one common coefficient `a_E`.  It uses
neither a determinant nor a dimension count, and no coefficient is inverted.

## 3. A convenient degree formulation

Let `x` be the reversed endpoint coordinate.  Conditions 1--3 can be checked
without reconstructing the complete opposite jet:

- `a_E` is the coefficient of `x^(D-E)=x^(I-1)`;
- the primary mode must have transformed degree exactly `I-1` and top
  coefficient `H0`;
- every secondary mode must have transformed degree at most `I-2`;
- the direct source has an overall factor `x^I`.

Thus a strict one-degree separation suffices.  Intermediate free coefficients
inside a mode are harmless if they occur below that mode's top transformed
degree.

## 4. H5 instantiation

For the row `ell3=ell0-3` in
`r8-terminal-ellminus3-source-cokernel-gpt-5-6-sol-20260915.md`,

    D=3E+4,
    I=2E+5,
    D-E=2E+4=I-1.

The first-inhomogeneous-coefficient lemma gives

    sigma=-kappa/9.

The primary mode has transformed degree `2E+4`; the new even mode has degree
at most `2E+3`; and the direct polar source starts at `2E+5`.  Hence the
criterion reproduces the H5 A/B contradiction.

## 5. Universal checklist

For each routed universal terminal chart it is now enough to compute four
integers/data from the ACTUAL marked support:

    (D_row, E_src, I_opp, d_secondary),

where `D_row` is the row-polynomial degree at the first inhomogeneous spectral
row, `E_src` the finite source order, `I_opp` the direct opposite source order,
and `d_secondary` the largest transformed degree of any newly available
source-free resonance.

The favorable inequalities are

    D_row-E_src = I_opp-1,
    d_secondary <= I_opp-2.                               (4)

Together with the local ODE lemma, (4) is a terminal theorem.  If (4) fails,
the amount of failure tells exactly how many additional overlap coordinates
must be stacked; no generic-rank argument is needed.
