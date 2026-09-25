# Retained m=9 cusp–genus budget

25 September 2026. **NARROWED / SOURCE-SCOPED NO-GO.** On the unchanged
m=9 source, the double-root branch on a retained prime contributes plane
singularity defect 17, not the chart defect 1. For the actual source factor
carrying that branch, plane adjunction and Riemann–Hurwitz give the exact
coupling below. Its complete remaining proximity and ramification divisors
are not supplied, so it yields no residue-degree ceiling.

## One source, two genera, and the full correction

Fix the same Keller pair and its retained prime \(B\) at the double-root
incidence. Let \(f_B=0\) be its reduced irreducible source-plane factor, of
degree \(d_B\), with multiplicity one in the source equation. Let
\(q_B:\bar B\to\mathbb P^1_z\) be its normalization map, of degree
\(\delta_B\), and let \(g_B\) be the geometric genus of \(\bar B\).
These are distinct degrees/invariants: \(d_B\) belongs to the source-plane
closure, while \(\delta_B\) is the residue-map degree. Let \(r\ge0\) be
the number of distinct forced index-three marked points on this same prime.
The adapter does not establish that this cusp-carrying prime also carries
either simple-root mark. Define \(R_B^{\rm rest}\) to include every other
ramification contribution, including every point over \(z=\infty\).
Then
\[
2r+R_B^{\rm rest}=2g_B-2+2\delta_B. \tag{1}
\]

For the projective source-plane closure, let \(p_a=(d_B-1)(d_B-2)/2\) be
its arithmetic genus and let \(\Delta_B^{\rm plane}\) be the sum of all local
\(\delta\)-invariants, finite and infinite, including multibranch
corrections. Normalization gives the geometric genus
\[
g_B=p_a-\Delta_B^{\rm plane}.
\]
Thus arithmetic genus is not substituted for geometric genus. Combining
with (1) gives the exact identity
\[
R_B^{\rm rest}+2\Delta_B^{\rm plane}
=(d_B-1)(d_B-2)+2\delta_B-2r-2. \tag{2}
\]

The actual (M_0)-chart has \(t=\sigma^2\),
\(w-w_0=a\sigma^3+O(\sigma^4)\), \(a\ne0\), and
\(x=D/t^2,\ y=t^3/D,\ D=1+t^2w\). On the source projective plane at
infinity, \(U=y/x\), \(V=1/x\), so
\[
V=\sigma^4-w_0\sigma^8-a\sigma^{11}+O(\sigma^{12}),\qquad
U=\sigma^{10}-2w_0\sigma^{14}-2a\sigma^{17}+O(\sigma^{18}).
\]
This branch is at \([1:0:0]\). Its source-plane multiplicity/proximity
sequence is \((4,4,2,2,2,2,2)\), hence its defect is
\(\sum_j m_j(m_j-1)/2=6+6+5=17\). This is the plane-branch defect;
the smooth normalizer-chart cusp has sequence \((2,1,1)\) and defect 1.
The chart defect cannot replace the source-plane correction in (2).

Write \(\Delta_B^{\infty}\) for the total source-plane defect at
\([1:0:0]\), and \(\Delta_B^{\rm other}\) for all other finite and
infinite source-plane singularities. The forced branch gives
\(\Delta_B^{\infty}\ge17\); additional branches and their pairwise
intersections at that point are included in this total. Splitting (2),
\[
R_B^{\rm rest}+2\Delta_B^{\rm other}
=(d_B-1)(d_B-2)+2\delta_B-2r-2\Delta_B^{\infty},
\]
so the exact nonnegative remainder implies
\[
(d_B-1)(d_B-2)+2\delta_B\ge2r+2+2\Delta_B^{\infty}\ge2r+36. \tag{3}
\]
No other source-plane singularity or target-map ramification term has been
set to zero.

## Disposition and nearest falsifier

This is a necessary same-factor relation, not an upper bound: it contains
\(d_B\), \(\delta_B\), the complete remaining proximity defect, and the
complete remaining ramification. When the same factor also carries an r-mark block to which the reviewed
floor \(d_B\ge2r+2\) applies, that floor and \(\delta_B\ge3\) make
the left lower estimate \(4r^2+2r+6\). It implies (3) for \(r\ge3\); at
\(r=1,2\) the estimates 12 and 26 are below the required 38 and 40. They
neither exclude nor realize those blocks. No such global grouping is
established for the cusp-carrying factor, and the full divisor ledgers are
not supplied.

**Precise missing data:** for this same \((P,Q)\) and factor \(f_B\), the
complete projective source-plane proximity/multibranch divisor (including
all points over line infinity), together with the full divisor of the
normalized parameter map \(z\) on \(\bar B\), especially all points over
\(z=\infty\), and their grouping with the forced marks. Equivalently one
needs actual \(d_B,\delta_B\), every local singularity correction, and every
ramification term in (2), preserving the other source factors and contact
terms. The nearest falsifier is a same-source calculation of these full
ledgers on the unique retained factor carrying the double-root branch: a
strict source-derived upper bound on the left side of (3) below \(2r+36\)
would rule out that grouping; complete compatible ledgers would show that
this relation alone does not exclude it. Neither the abstract rational-map control nor a
different polynomial pair supplies this datum.

**Scope:** retained factor carrying the double-root branch, conditional on
its same-prime marked block. No m=9 exclusion or JC2 conclusion follows.
