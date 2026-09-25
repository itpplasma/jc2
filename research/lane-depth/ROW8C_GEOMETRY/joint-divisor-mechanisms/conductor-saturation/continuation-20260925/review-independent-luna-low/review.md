# Independent review: marked conductor saturation

**VERDICT: INDEPENDENT-PASS-WITH-SCOPE.** The local conductor saturation
dichotomy, normalization length sequence, m7 common-ideal minimum, and m9
target-curve conductor calculation are correct at their stated carriers.
They do not produce a bound or new residue restriction on the complete
actual-source marked divisor ledger.

**Frozen review:** current base commit
`99e6908c17286b38e0cc497e09fe5fe709efb00a`, tree
`d4c1fe2ea2e962857a0ffda49a1d6f1deec57444`. The packet is untracked at this
base. Its content hash and every cited input hash are recorded in
`review-freeze.json`; all eight hashes in the author freeze match their
present files.

## Audit

Let (A) be a one-dimensional local domain, (ar A) its finite birational
normalization, (C=ar A/A), and (mathfrak c=(A:ar A)). The conductor
is nonzero: a common denominator for a finite set of (A)-module generators
of (ar A) gives a nonzero element in it. If (A) is normal,
(mathfrak c=A), so (J:mathfrak c^infty=J). If (A) is singular,
(mathfrak c) is proper and becomes the unit ideal at the generic point.
Since (A) has dimension one, (sqrt{mathfrak c}=mathfrak m). For a
finite marked intersection, (J) is (mathfrak m)-primary, so for some
(N), (mathfrak m^Nsubset J). Then
(mathfrak c^Nsubsetmathfrak m^Nsubset J), and
(J:mathfrak c^N=A). Thus saturation keeps the local quotient unchanged
at normal points and erases its full finite length at singular points in
the conductor support.

The displayed sequence is exact. The map (A/J\to\bar A/J\bar A) has
kernel \((J\bar A\cap A)/J\), and its cokernel is
\(\bar A/(A+J\bar A)=C/JC\). With all terms of finite length, alternating
lengths give
\[
\ell(A/J)=\sum_{b\mapsto y}\ell(\bar A_b/J\bar A_b)
 +\ell((J\bar A\cap A)/J)-\ell(C/JC).
\]
In each normalization branch, which is a DVR, the extended ideal length is
the minimum of the orders of its generators. Neither correction term is
known to vanish on an actual singular marked prime. So normalized orders
alone do not recover that prime's local length.

For m7, the frozen identities
\((\Delta,h_0)=(\Delta,h_1)=(h_0,h_1)=(\Delta,R(Q))\) hold after
pullback and restriction. At a branch over a root \(\omega\) of multiplicity
\(m_\omega\), the branch ideal has generators of orders (s_b) and
\(m_\omega e_b); its length is exactly
\(\min(s_b,m_\omega e_b)\). This is the common minimum, not either
individual cubic contact or its allocation to the complete marked ledger.
The hostile curve control checks that the common line ideal need not detect
an individual cubic zero: when (z^2=-1/3), (q=z^3+z=2z/3), and
\(R(q)=q^2+1/27=-1/9\), so both cubics are nonzero at the line roots.
This is correctly used only as a target-curve control, not as a Keller
source counterexample.

For m9, on the target curve
\(Y^2=X(X+1)^2\), the normalization
\(z\mapsto(z^2,z^3+z)\) has conductor support (z=\pm i), with ideal
\((z^2+1)\) upstairs. Substitution gives
\(\varphi_0(\pm i)=49/16\) and
\(\varphi_1(\pm i)=50/16\). Neither marked target zero divisor meets
that conductor, so saturation by this target-normalization conductor is
indeed a no-op at those marks. Pulling its support back by any residue map
does not put it over a selected marked root, since those roots are distinct
from (\pm i). The complete divisor and Riemann–Hurwitz controls retain
all other fibers, poles, and ramification and do not decide whether
\(B_0=B_1\) or bound \(\mu\).

## First missing bridge and boundary

**First bad bridge:** none in the stated local-algebra and carrier-specific
claims. The m9 conductor computation concerns the target curve
normalization. It does **not** prove that an actual prime (B) is normal at
a marked point or that its own conductor misses that point. Any assertion
that actual-prime saturation is a no-op at every m9 mark would be unsupported.
The general local dichotomy remains valid in either case, and the packet
correctly leaves the actual conductor and correction lengths uncontrolled.

The preserved implications are the exact local dichotomy and length formula,
the m7 shared-minimum identity, and the m9 target-conductor disjointness and
complete curve-level divisor identities. The exact scope is a local algebra
no-go for extracting complete actual-source individual contact data from
ordinary conductor saturation using these records. It is not an actual
source counterexample, m7/m9 exclusion, bound on (T_{i,B}), (δ_B), or
\(\mu\), or any parent/JC2 conclusion.

Reopening this route requires source-derived local data at every actual
marked prime: its conductor, both correction lengths (or a bound on their
difference), and the individual component-resolved contact ledger including
exceptional and infinity terms. For m9, actual (B_0,B_1), complete maps,
and unmarked fibers also remain unpinned.
