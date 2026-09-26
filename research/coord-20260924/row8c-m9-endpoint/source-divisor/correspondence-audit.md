# Exact normalizer divisor formula for the m=9 pencil

24 September 2026. **Continuation audit; no new exclusion.** This computes
the exact form of the missing \(\Gamma_3\)-to-source correspondence and
records which terms the reviewed data do and do not fix.

## Pullback formula

Use the actual finite normalizer \(\pi:Y\to\mathbb A^2_{P,Q}\) and open
source immersion \(X=\mathbb A^2_{x,y}\hookrightarrow Y\). Let
\(B\subset Y\setminus X\) be any boundary prime mapping dominantly to the
actual component \(\Gamma_3\). Its normalization has a finite map
\(q_B:\widetilde B\to\widetilde\Gamma_3\cong\mathbb A^1\) of some degree
\(\delta_B\ge1\). In the reviewed \(m=9\) frame,
\(g_0=H\) and \(g_1=H+\kappa\), \(\kappa\ne0\). Put
\[
\varphi_i=g_i\circ\nu_3\in\mathbb C[z],\qquad
d=\deg\varphi_0=\deg\varphi_1>0.
\]
The equality of degrees follows from \(\varphi_1=\varphi_0+\kappa\).
Pullback of their finite zero divisors along \(q_B\) gives the exact identity
\[
\deg\operatorname{div}_0((g_i\circ\pi)|_{\widetilde B})
=\delta_B d,\qquad i=0,1. \tag{1}
\]

To read (1) in source-divisor terms, resolve the normalizer near the finite
set where \(B\) meets \(\pi^{-1}(\Gamma_i)\), keeping the strict transform
\widetilde B. Write the total zero divisor of \(g_i\circ\pi\) there as
\(\sum_D m_{i,D}D\), including all exceptional components created by the
resolution. Restricting its local equation to \widetilde B gives
\[
\delta_Bd
=\sum_{p\in\widetilde B\cap\operatorname{div}_0(g_i\circ\pi)}
  \sum_{D\ni p}m_{i,D}\,I_p(\widetilde B,D). \tag{2}
\]
Here \(I_p\) is local intersection multiplicity; the sum includes every
source and missing divisor over \(\Gamma_i\) that meets \(\widetilde B\).
Equivalently, before resolution each summand is the order of
\(g_i\circ\pi\) in the discrete valuation of the normalized curve
\(\widetilde B\) at \(p\). This formulation needs no choice of a global
compactification or a boundary framing.

The exact source-side calculation in the reviewed addendum fixes
\(m_{0,M_0}=3\) and \(m_{1,M_1}=3\). Thus their contributions to (2) are
multiples of three. If a component of \(\pi^{-1}(\Gamma_i)\) is contained
in the retained source \(X\), its generic coefficient is instead one:
\(F\) is étale there and \(\Gamma_i\) is generically smooth and reduced.
Other missing divisors can have their own coefficients and intersections.
The reviewed carrier neither excludes these terms from (2) nor determines
their residue modulo three; it also gives no value for \(\delta_B\).

## Why this stops short of the endpoint

To conclude \(3\mid d\) from (1)--(2), one would need (at minimum) an
actual-source statement controlling the full weighted sum on the right
modulo three and the degree \(\delta_B\). Knowing the two particular
order-three primes only controls two summands. The degree-four target-curve
control in \(result.md\) shows that \(d\) need not be divisible by three
from the cubic and Chau data alone. If a new theorem forced \(3\mid d\),
then the two equal-degree polynomials \(\varphi_0,\varphi_1=\varphi_0+\kappa\)
would both have all zero multiplicities divisible by three only under the
stronger pointwise condition, and the frozen conditional cube argument
would apply. A degree congruence by itself is not sufficient for that
factorization.

Thus the precise missing input is now: the actual normalizer degrees
\(\delta_B\), every local intersection in (2), and the coefficients
\(m_{i,D}\) for all source and missing divisors over both critical fibers,
with enough control to force the required multiplicities on
\(\widetilde\Gamma_3\). The reviewed full-complement and projection data do
not currently supply it. No all-prime capacity ledger or G17 transfer is
used here.

**Disposition:** endpoint remains OPEN; the source divisor-order result is
NARROWED and independently reviewed PASS WITH SCOPE. This note is an exact
accounting identity and a statement of the remaining divisor data, not a
proof of their values.
