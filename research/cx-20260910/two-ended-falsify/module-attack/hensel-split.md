# Exact separation of the maximal Smith exponents

STATUS: Controller-proposed statement, independently reconstructed and
audited by the module worker: PASS under the hypotheses below. The earlier
module equivalence is a separate dependency, still subject to integration
review. This is not a JC2 exclusion or an actual-boundary classification.

Retain the full coupled equations and notation of
`multiplication-module.md`. Work over Rhat=C[[x]], set H=L(p+q), and let
E=Rhat[w]/(f), with f=Ahat_w/n monic of degree n-1. The exact identity is

    V Bhat_w = c*x^H in E,
    V=x Ahat_x-Lp Ahat,  c nonzero.

Assume the common proper-power special fiber supplies
A0'=divisor of B0', with A0 and B0 having the same roots. Let s be the
number of distinct roots of A0. Then the Smith exponents of the actual
tail matrix consist of exactly s-1 copies of H and n-s further exponents
in the interval [1,H-1]. In particular

    N=H(s-1)+N_root,
    n-s <= N_root <= (H-1)(n-s).                           (1)

## Proof of the algebra splitting

Factor A0 over C as product (w-rho)^(m_rho), up to its monic leading
coefficient. At rho the derivative A0' has multiplicity m_rho-1.
Thus the factor of f0 supported on roots of A0 has degree

    sum_rho (m_rho-1)=n-s.

The remaining factor has degree s-1 and has no root in common with A0.
The two factors are coprime. Hensel lifting gives a product decomposition

    E = E_root direct-product E_off,

with these respective finite free ranks. Rank-zero factors are simply
omitted. No claim is made that either factor is a domain or normal.

On E_off/x E_off, A0 is a unit, hence V0=-Lp A0 is a unit. Its lift V
is a unit in E_off: the multiplication matrix has determinant nonzero
modulo x and so has an inverse over Rhat. The exact coupled identity gives

    multiplication(Bhat_w)|off
       = c*x^H multiplication(V)|off^(-1).

Consequently the off-root cokernel is exactly
(Rhat/(x^H))^(s-1).

On E_root/x E_root, A0 is zero as an element, not merely zero on its
reduced support. Indeed the defining factor is product
(w-rho)^(m_rho-1), which divides A0. Therefore V is in x E_root and its
multiplication matrix is divisible by x. Dividing the exact matrix
identity by x shows that x^(H-1) kills the root cokernel. All its Smith
exponents are at most H-1.

Finally B0' is divisible by A0', so multiplication by Bhat_w is zero
on the entire E/xE. Hence every Smith exponent is at least one. These
facts prove the exact count and (1), using the polynomial unimodular
equivalence between the tail matrix and multiplication by Bhat_w.

## What the off-root block means for target valuations

Let a valuation with v(x)>0 be centered on an off-root point. Its residue
w=rho satisfies A0(rho) nonzero. Since the two proper-power symbols have
the same root set, also B0(rho) is nonzero. Thus

    v(Ahat)=v(Bhat)=0,
    v(P)=-Lp*v(x)<0,  v(Q)=-Lq*v(x)<0.

Such a center cannot supply finite target coordinates. This remains true
after normalization or ramified extension of its local valuation. It
locates the known H(s-1) portion of the determinant at infinite target
coordinates in this coefficient/critical-point model.

The root block is only the complement of this excluded locus. To identify
any of it with an actual removed boundary component one must still check

    v(Ahat)>=Lp*v(x),  v(Bhat)>=Lq*v(x),

and the original-source escape condition. Vanishing of the special-fiber
symbols alone does not establish those inequalities or escape. E itself
has not been identified with the finite normalization in the actual
inverse-sheet field.

## Numerical and logical consequences

Compared with the bound N>=n-1, the exact block yields

    N >= (n-1)+(H-1)(s-1).

The earlier upper bound is recovered exactly as
N<=(n-1)H-(n-s). Both inequalities constrain the determinant and hence,
through N=L-1+2d+e, its accounting identity. They do not split the
trace-dual quotient into corresponding blocks: that would require an
additional module comparison not proved here.

FIRST BAD BRIDGE: none in the proposed Hensel/Smith statement. The tempting
but invalid continuation would identify E_root with the actual finite-
target removed boundary solely because its symbols vanish. The exact
valuation inequalities and the original-source condition are the missing
input for that continuation.

All components of the auxiliary algebra are retained. No smoothness,
finite-freeness, or formal factorization is used to infer inverse-sheet
degree one. No external proof prose or implementation was imported.
