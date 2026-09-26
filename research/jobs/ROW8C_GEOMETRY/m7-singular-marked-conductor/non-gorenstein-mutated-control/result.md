# Non-Gorenstein mutated local control

**Disposition: scoped algebraic control; no actual-source transfer.** The exact
branch orders of the two generators can be held fixed while changing the
source curve ring from Gorenstein to non-Gorenstein. In this example the
normalization correction changes from −2 to −1. Thus branch data alone do
not determine the correction length. The varied local hypothesis is
Gorensteinness (equivalently here, symmetry of the numerical semigroup):
\(A_G\) has type one and \(A_N\) has type two. This is an extra local
hypothesis toggled by the controls, not a source hypothesis known to hold or
fail for any actual m=7 marked prime. The controls preserve the abstract
normalization, one-branch condition, named ideal generators, and their orders,
but do not preserve or verify the full polynomial Keller-source hypotheses.

The dispatched packet gives the actual ideal's form
\(J=(\Delta_B,R(Q_B))\), but supplies no concrete singular marked \((B,y)\),
completed local ring, or branch expansions for those generators. Accordingly,
the lengths below are computed for matched-order algebra controls with the
same two-generator form; they are not values of either correction term at an
actual m=7 point. Substituting \((\Delta_B,R(Q_B))=(t^3,t^5)\) is a control
choice, not source-derived data.

## Matched branch data

Use the common normalization \(\bar A=\mathbb C[[t]]\), with
\(\Delta=t^3\), \(r=R(Q)=t^5\), and \(J=(\Delta,r)\). Compare
\[
 A_G=\mathbb C[[t^3,t^5]],\qquad
 A_N=\mathbb C[[t^3,t^4,t^5]].
\]
Both are complete local one-branch domains in the same DVR, and the two
normalized generator orders are respectively \((3,5)\) in both. The value
semigroup of \(A_G\) is \(\langle3,5\rangle\), with gaps \(1,2,4,7\) and
Frobenius number 7; it is symmetric, so this plane-branch ring is Gorenstein.
The semigroup of \(A_N\) is \(\langle3,4,5\rangle\), with gaps \(1,2\) and
Frobenius number 2. Its pseudo-Frobenius numbers are 1 and 2, so its type is
two. Equivalently it is not symmetric (1 and its complement 2−1 are both
gaps), hence \(A_N\) is not Gorenstein.

## Exact correction computation

For either ring the normalization branch length is
\[
 \ell_{\bar A}(\bar A/J\bar A)=\ell(\mathbb C[[t]]/(t^3))=3.
\]
Use the exact identity
\[
 \ell(A/J)-3=\ell(K)-\ell(C/JC),\quad
 C=\bar A/A,\quad K=(J\bar A\cap A)/J.
\]

For \(A_G\), the quotient \(A_G/J\) has basis \(1\), so length 1.
The conductor quotient \(C\) has gap basis \(t,t^2,t^4,t^7\). Multiplication
by \(J=(t^3,t^5)\) kills classes \(t^4,t^7\) and produces no classes
\(t,t^2\), so \(\ell(C/JC)=2\). Also \(J\bar A=(t^3)\), and
\((t^3)\cap A_G=J\), so \(\ell(K)=0\). The correction is therefore
\(1-3=0-2=-2\).

For \(A_N\), \(A_N/J\) has basis \(1,t^4\), so length 2. Here
\(C\) has gap basis \(t,t^2\), and \(JC=0\) in \(C\), so
\(\ell(C/JC)=2\). The contraction \((t^3)\cap A_N\) contains the semigroup
monomials of value at least 3; modulo \(J=(t^3,t^5)A_N\), its only surviving
class is \(t^4\). Thus \(\ell(K)=1\), and the correction is
\(2-3=1-2=-1\).

The change is exactly in contraction excess \(K\) (0 to 1); the conductor
cokernel length remains 2. Therefore the non-Gorenstein mutation changes the
two-output correction by +1 while preserving the common normalization and
both generator orders. The common-branch minimum \(\min(3,5)=3\) is unchanged.

## Scope, verifier, and next falsifier

This verifies the stated formal complete-local-ring arithmetic directly from
semigroup monomial bases and the exact normalization sequence. No repository
source verifier applies to these abstract controls, and no independent review
has been performed. They are not Keller sources, actual marked primes, or
counterexamples to an actual-source assertion. The varied property is the
local ring's Gorenstein status; the setup does not preserve the full polynomial
source hypotheses or global m=7 incidence/conductor data.

**Hostile actual-source falsifier:** give a frozen literal m=7 Keller pair and
one actual singular marked \((B,y)\), then derive on that same source chart its
completed image ring \(A\subset\bar A\), the restrictions of the original
\(\Delta,R(Q_B)\) to every normalization branch, and its conductor. If the
actual ring is forced Gorenstein and the actual ideal has matched branch
orders \((3,5)\), this non-Gorenstein mutation is inadmissible for that source
and cannot explain its correction. If the actual \(K_J,C/JC\) contradict
either matched-control value under a verified ring-and-ideal identification,
the control computation or that identification is false. Conversely, an
actual non-Gorenstein ring with these orders alone is insufficient: transfer
of the \(-1\) value requires the same-source adapter to identify the full
local ring and actual two-output ideal. Until that adapter exists, this is a
discriminator showing only that branch orders do not fix the correction over
the class of abstract local rings.

## Proof-graph and global-path status

No proof-graph edge is closed by this local result. `NORMALIZER_DIVISOR_BRIDGE` remains open, including the source-specific-intersection input to `ROW8C_GEOM_CONSUMPTION`. The controller path map keeps an actual-source joint-geometry bridge as a global backup; these results supply neither the same-source marked-ring adapter nor the complete component and infinity data needed by that route.
