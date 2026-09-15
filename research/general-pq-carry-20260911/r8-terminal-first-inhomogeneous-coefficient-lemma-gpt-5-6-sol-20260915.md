# R8 terminal: a chart-independent first-inhomogeneous-coefficient lemma

15 September 2026. GPT-5.6 Sol. **AUTHOR PROOF; independent review pending.**
Branch: `worker/r8-jc2-terminal-adjoint-cokernel-gpt-5-6-sol-20260915`.

This is an abstract algebra lemma extracted from the literal H5 closure.  It
is intended as a consumer for the general H6/H9/H10 terminal equations.  No
claim is made here that every universal terminal system has already been put
in the hypotheses below.

## Lemma

Let `H in C[z]` be monic of degree `W>0`.  Let `D,nu,kappa` be nonzero
scalars, put

    theta = nu/D,       d = theta W,

and assume `d` is a nonnegative integer.  Let `R in C[z]` solve

    D R' - nu (H'/H) R = kappa z^(a-1),                  (1)

for an integer `a>=1`.  Suppose `deg R=d`, and let `r_d` be its leading
coefficient.  Assume `a<d` and `a!=d` (the latter is redundant under the
written inequality).  At infinity choose the unique branch

    U=H^theta=z^d(1+O(z^-1)).                             (2)

Then

    R-r_d U = kappa/[D(a-d)] z^a + O(z^(a-1)).            (3)

Equivalently, after the leading homogeneous mode is fixed, all polynomial
coefficients of degrees `d,d-1,...,a+1` agree with `r_d H^theta`, and the
first coefficient altered by the nonzero source is the coefficient of `z^a`.
It is nonzero.

The same statement holds formally over any characteristic-zero coefficient
field in which the displayed scalars are defined.

### Proof

Write

    L = D(d/dz-theta H'/H).

By construction `L(U)=0`.  Set `P=R-r_d U`.  Equation (1) gives

    L(P)=kappa z^(a-1).                                   (4)

Since `H` is monic,

    H'/H = W/z + O(z^-2),

so for every Laurent monomial

    L(z^j)=D(j-d)z^(j-1)+O(z^(j-2)).                     (5)

Starting below degree `d`, compare coefficients descending from infinity in
(4).  At every degree strictly above `a-1` the right side is zero and the
factor `D(j-d)` in (5) is nonzero for `j<d`; hence the corresponding
coefficient of `P` is zero recursively.  At degree `a-1` the only new top
contribution is

    D(a-d)[z^a]P.

Therefore

    [z^a]P = kappa/[D(a-d)],                              (6)

which is nonzero and proves (3).

No convergence is involved: the argument takes place in the Laurent-series
field at infinity and uses only finitely many coefficients.

## Resonant boundary

If `a=d`, the leading coefficient in (5) vanishes at the source degree, so
(6) is unavailable.  This is a genuine resonance and must be treated
separately; the lemma does not divide by `a-d`.  If `a>d`, the source lies
above the assumed polynomial degree and (1) has no solution of degree `d`
unless additional cancellation changes the hypotheses.  Thus the useful
terminal regime is exactly `a<d`, with the equality stratum retained as a
separate branch.

## H5 calibration

For the H5 A/B source primitive,

    D=3,       theta=2/3,       W=6,       d=4,       a=1.

Formula (6) gives

    kappa/[3(1-4)] = -kappa/9,

which is precisely the coefficient found in
`r8-terminal-first-source-mismatch-gpt-5-6-sol-20260915.md`.

## Intended universal use

The general H10 common-power source equation already has the form of a
first-order linear equation after the exact homogeneous resonances are
subtracted.  The task is to identify its normalized `(D,theta,W,a)` and then
compare the coefficient (6) with the exact opposite-endpoint row map.
Likewise, an H9 terminal contact supplies an explicit first nonzero binomial-
defect monomial; if its radial primitive can be put in (1), the same lemma
locates the first source-sensitive coefficient without solving the complete
contact.

The remaining universal work is therefore endpoint geometry, not this local
ODE coefficient.
