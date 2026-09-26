# Complete rational-solvability shapes for the delta-one ODE

25 September 2026. **AUTHOR-PROOF ADDENDUM; independent review pending.** This
sharpens the ODE-only statement in `result.md`; it does not strengthen the
W16 conclusion.

## Claim

Let (S\in\mathbb C[s]\setminus\{0\}), (deg S=n\le 6), and
(\eta\in\mathbb C^*\). Classify rational solutions of

\[
2S Z'+S'Z=\eta. \tag{1}
\]

For (n=0), rational solutions always exist and are
\(Z=\eta s/(2S)+C\). For (n=1), they always exist and the unique rational
solution is \(Z=\eta/\operatorname{lc}(S)\). For (n=2), there is no rational
solution. For (3\le n\le6), rational solutions exist exactly for the
following root-multiplicity shapes (all listed distinct roots are distinct):

| degree | shape, up to nonzero scalar and translation |
|---:|---|
| 3 | \(x^3\) |
| 4 | \(x^4\), or \(x^3(x-a)\), \(a\ne0\) |
| 5 | \(x^5\) |
| 6 | \(x^6\), \(x^5(x-a)\), \(x^3(x-a)^3\), or \(x^4(x-a)(x+a)\), \(a\ne0\) |

In the final degree-six shape, the two simple roots must be symmetric about
the root of multiplicity four. Thus this is a complete ODE classification
for the degree range arising in the selected W16 carrier, subject to the
additional root-order divisibility restrictions from that carrier.

## Proof

Write the roots of (S) as (a_i), with multiplicities \(\nu_i\), and let
\(\rho\) be the number of distinct roots. First, a rational solution can
have finite poles only at roots of (S). If (Z) has a pole of order (e)
at a root of multiplicity \(\nu\), write locally
\(S=u x^\nu+O(x^{\nu+1})\) and \(Z=v x^{-e}+O(x^{-e+1})\), with (uv\ne0\).
The candidate leading term in the left side of (1) is
\[
uv(\nu-2e)x^{\nu-e-1}.
\]
If (e\ge\nu), then \(\nu-2e\ne0\) and \(\nu-e-1<0\), contradicting the
constant right side. Therefore (e\le\nu-1\), so the reduced denominator
of (Z) divides
\[
D_S=\prod_i(s-a_i)^{\nu_i-1},\qquad \deg D_S=n-\rho. \tag{2}
\]

For (n\ge2), (Z) has no polynomial part. Indeed, if its polynomial part
has degree (m\ge0), the highest term contributed to the left side by that
part has degree (m+n-1>0) and coefficient
\((2m+n)\operatorname{lc}(S)\operatorname{lc}(Z_m)\ne0\); the proper
rational part contributes terms of degree at most (n-2) at infinity and
cannot cancel it. Hence (Z) is proper. If (m_\infty\ge1) is its order of
vanishing at infinity and (b s^{-m_\infty}) its leading term, then, unless
\(n=2m_\infty\), the leading term of the left side of (1) is
\[
\operatorname{lc}(S)b(n-2m_\infty)s^{n-m_\infty-1}.
\]
For the result to be the nonzero constant \(\eta\), this exponent must be
zero: \(m_\infty=n-1\). In that case (2) and properness imply
\(n-1\le n-\rho\), so \(\rho\le1\). In the resonant case
\(n=2m_\infty\), properness and (2) give \(\rho\le n/2\).

For (n=2), the infinity-residue calculation in `result.md` applies:
on the normalization of \(Y^2=S\), the differential \(ds/Y\) has two
infinity residues \(\pm1/\sqrt{\operatorname{lc}(S)}\). Equation (1) would
make \((YZ)'=(\eta/2)ds/Y\), an exact differential, whose residues must
vanish. Thus (n=2) is impossible.

For (n=3,4,5,6), the root-count bounds leave these multiplicity
partitions:
\[
\begin{array}{c|l}
n&\text{partitions before finite-residue tests}\\\hline
3&(3)\\
4&(4),(3,1),(2,2)\\
5&(5)\\
6&(6),(5,1),(4,2),(3,3),(4,1,1),(3,2,1),(2,2,2).
\end{array}
\]
At a root of even multiplicity \(2k\), write
\(S(a+x)=x^{2k}U(x)\), \(U(0)\ne0\). The residue of \(ds/Y\) at the
two points above that root is
\[
\pm [x^{k-1}]U(x)^{-1/2}.
\]
If the multiplicity is exactly two, this is \(\pm U(0)^{-1/2}\ne0\),
so an exact differential is impossible. This removes every listed partition
containing a part 2.

The only remaining even root multiplicities above are 4 and 6. A root of
multiplicity 6 contributes residue coefficient \([x^2]U^{-1/2}=0\) when
it is the only root. For multiplicity 4, the coefficient is
\([x]U^{-1/2}\). If there are two other simple roots at offsets (a,b)
from that root, then (U(x)=c(x-a)(x-b)), and this coefficient vanishes
exactly when \(a+b=0\). This gives precisely the degree-six symmetry
condition in the table. A lone root of multiplicity 4 has constant (U),
so its coefficient also vanishes.

It remains to show that every listed shape does give a rational solution.
For the listed shapes, the normalization of (Y^2=S) has genus zero: after
removing square factors, there are at most two branch points, counting
infinity. The finite residues vanish by the preceding calculation, and the
infinity residue vanishes for (n=3,4,5,6) by the expansion in
`result.md`. A residue-free meromorphic differential on a genus-zero compact
curve has a meromorphic primitive. Thus \(ds/Y\) has a primitive, which
may be made anti-invariant under (Y\mapsto-Y); it then has the form (YZ)
with (Z\in\mathbb C(s)), giving (1). This proves sufficiency as well as
necessity.

For completeness, particular solutions in the translated coordinates of
the table are as follows; multiply each displayed (S) by (c\ne0), and
retain the same (c) in its solution:
\[
\begin{array}{c|c}
S&Z\\\hline
c x^n\ (n=3,4,5,6)&\displaystyle\frac{\eta}{c(2-n)}x^{1-n}\\[4pt]
c x^3(x-a)&\displaystyle\frac{\eta}{ca x^2}\\[4pt]
c x^5(x-a)&\displaystyle\frac{\eta(2x+a)}{3ca^2x^4}\\[4pt]
c x^3(x-a)^3&\displaystyle\frac{\eta(a-2x)}{ca^2x^2(x-a)^2}\\[4pt]
c x^4(x^2-a^2)&\displaystyle\frac{\eta}{2ca^2x^3}
\end{array}
\]
Direct substitution verifies each formula. For (n=0,1), the formulas in
the claim follow by integrating or solving the linear equation directly.
Every rational solution is the displayed particular solution plus
\(C/\sqrt S\) when (S\) is a square, and is unique when (S\) is not a
square; in the degree-zero case the added homogeneous term is simply a
constant.

## W16 scope

This exact classification replaces the generic degree-at-most-six residue
search by a short list of possible ODE-level root shapes. The actual W16
carrier further imposes \(\nu_i=2m_i/d\in\mathbb Z_{>0}\), so only shapes
satisfying those divisibility conditions can occur there. This result does
not show that any listed (S) extends to (A,B,G) satisfying
\(B^h-\lambda A^k\), the complete Jacobian equation, and all membership
rows. It neither excludes \(\delta=1\) nor closes W16_INTEGRALITY.

The next discriminating test remains the same-source full coefficient
system, now restricted to the listed multiplicity shapes and the carrier's
root-order divisibility. ODE solutions are controls for that system, not
candidate source pairs.
