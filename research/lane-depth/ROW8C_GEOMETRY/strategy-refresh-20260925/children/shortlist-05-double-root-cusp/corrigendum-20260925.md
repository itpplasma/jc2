# Corrigendum: push the cusp down to the source plane

This add-only corrigendum supersedes the source-plane genus calculation and
the universal coarse-bound assertion in the frozen `result.md`. The original
file, patch, and freeze remain unchanged.

## Local chart cusp and its source-plane image

The local calculation on the smooth normalizer chart remains valid: the
double-root branch has \((\operatorname{ord}t,\operatorname{ord}(u-u_0))=(2,3)\),
so it is an \(A_2\) cusp with strict-transform multiplicity sequence
\((2,1,1)\), local delta invariant 1, and chart adjunction loss 2. Those
numbers describe the germ on the chart surface. They are not the singularity
correction of the degree-\(d_B\) curve in the original source plane, because
the birational chart map is not a local coordinate isomorphism at this point.

Use the exact \(M_0\)-chart identities
\[
t=xy,\quad w=x-t^{-2},\quad D_0=1+t^2w,\quad
x=D_0/t^2,\quad y=t^3/D_0.
\]
At the marked point, \(M_0\to\Gamma_0\) is locally an isomorphism, so for
a uniformizer \(\sigma\) of the normalized cusp branch,
\(t=\sigma^2\) and \(w-w_0=a \sigma^3+O(\sigma^4)\), with \(a\ne0\).
Substitution gives
\[
D_0=1+w_0\sigma^4+a \sigma^7+O(\sigma^8),\quad
x=\sigma^{-4}+w_0+a \sigma^3+O(\sigma^4),\quad
y=\sigma^6-w_0\sigma^{10}-a \sigma^{13}+O(\sigma^{14}).
\]
In the source projective plane chart at infinity \(X\ne0\), put
\(U=Y/X=y/x\), \(V=Z/X=1/x\). Then
\[
V=\sigma^4-w_0\sigma^8-a \sigma^{11}+O(\sigma^{12}),\qquad
U=\sigma^{10}-2w_0\sigma^{14}-2a \sigma^{17}+O(\sigma^{18}).
\]
With \(\tau=V^{1/4}\), the characteristic exponents are \((4;10,14,17)\)
if \(w_0\ne0\), and \((4;10,17)\) if \(w_0=0\). The gcd chain is
\(4\to2\to2\to1\); either case gives source-plane branch delta
\[
\delta_{\infty,\mathrm{branch}}
=\frac{(4-2)10+(2-2)14+(2-1)17-4+1}{2}=17,
\]
with the zero-weight 14 term omitted when \(w_0=0\). Equivalently its
source-plane multiplicity sequence is \((4,4,2,2,2,2,2)\), whose genus
loss is \(6+6+1+1+1+1+1=17\). The forced branch lies at the source-plane
point at infinity \([1:0:0]\). Any other branches there add further total
singularity defect.

## Corrected genus/RH identity

Condition on \(r\) forced marked residue points sharing the same actual
retained prime and corresponding irreducible source factor of degree \(d_B\).
Let \(\delta_B\) be the degree of that factor's normalization map to
\(\widetilde\Gamma_3\), and let \(R_B^{\rm rest}\ge0\) contain every other
ramification contribution, including all points above target infinity. Let
\(\Delta_B^{\rm plane}\) be the sum of all source-plane singularity delta
invariants, finite and infinite, including multiple-branch corrections.
Riemann--Hurwitz and plane adjunction give
\[
2r+R_B^{\rm rest}=2g_B-2+2\delta_B,
\qquad
g_B=\frac{(d_B-1)(d_B-2)}2-\Delta_B^{\rm plane},
\]
and therefore
\[
\boxed{R_B^{\rm rest}+2\Delta_B^{\rm plane}
=(d_B-1)(d_B-2)+2\delta_B-2r-2.} \tag{C1}
\]
Isolating the entire singularity correction \(\Delta_B^{\rm other}\) away
from the source-plane point \([1:0:0]\), write its total defect there as
\(\Delta_B^\infty\ge17\). Then
\[
R_B^{\rm rest}+2\Delta_B^{\rm other}
=(d_B-1)(d_B-2)+2\delta_B-2r-2\Delta_B^\infty,
\]
so necessarily
\[
(d_B-1)(d_B-2)+2\delta_B\ge2r+2+2\Delta_B^\infty\ge2r+36.
\]
All other finite and infinite source-plane singularities remain in
\(\Delta_B^{\rm other}\); all other finite and infinite target-map
ramification remains in \(R_B^{\rm rest}\). If the selected branch is the
only branch at that source-plane point, \(\Delta_B^\infty=17\).

The reviewed coarse bounds \(d_B\ge2r+2\) and \(\delta_B\ge3\) imply
\((d_B-1)(d_B-2)+2\delta_B\ge(2r+1)(2r)+6\). This implies the required
\(2r+36\) only for \(r\ge3\) (difference \(4r^2-30\)). At \(r=1,2\),
the floor estimates are 12 and 26, versus required 38 and 40. Those blocks
need additional degree or residue-degree budget; the estimates neither
exclude them nor show that they occur.

## Disposition and remaining bridge

Withdraw from the frozen result the identification of chart delta 1 with the
source-plane defect at degree \(d_B\), its equation (1) using that defect,
and the assertion that the resulting coarse inequality is automatic for all
block sizes. Retain the \((2,1,1)\) chart resolution with its explicit chart
scope, and replace the source-plane correction by the multiplicity-four,
delta-17 branch and (C1). The seven local incidences remain proved, but their
global grouping into retained primes is open. The corrected relation is
conditional on a same-factor block; it supplies no partition exclusion or
promotion without actual grouping and complete remaining singularity and
ramification data.
