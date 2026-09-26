# Marked content root: full-array status

**Outcome: precise unresolved block.** The corrected reversed-array fibre rows do not decide whether a marked ODE root can be a content root in a single unchanged polynomial Keller pair. No full-array exclusion or counterexample is established here.

## Fixed setup and retained constraints

Use the v4 convention (z=1/t), (W=t^wG(s,z)), with (G) polynomial in (z). Keep one pair (P,Q\in\mathbb C[s,t]) unchanged throughout, with the exact source identity

\[
B^h-\lambda A^k=W,
\]

all coefficient powers in that identity, the full exact Jacobian (P_sQ_t-P_tQ_s=\kappa\ne0), the endpoint conditions, polynomial termination, and every literal membership row. The marked point is (s=a), and the content-root hypothesis is (P(a,t)=0\) identically. The v4 receipt and its corrected independent review are the only prior-work inputs used.

## Necessary fibre equations

Specializing the full Jacobian at (s=a) gives
\[
P_s(a,t)Q_t(a,t)=\kappa.
\]
Since both factors are polynomials in (t), each is a nonzero constant; hence (Q(a,t)=ct+e\) with (c\ne0\). Reversal in (z=1/t) gives
\[
B(a,z)=z^{q-1}(c+ez),\qquad
G(a,z)=z^{w-h}(c+ez)^h.
\]
The latter is the specialization of the exact power identity, not an independently chosen fibre polynomial.

The other content-root row is also retained: if a common fibre root is being tested through (Q(a,t)=0), the exact Jacobian specializes to
\[
-P_t(a,t)Q_s(a,t)=\kappa,
\]
so (P(a,t)=ct+e\) with (c\ne0), and reversal yields
\[
G(a,z)=-\lambda z^{w-k}(c+ez)^k.
\]
These are the corrected v4 equations; no divisibility assertion in the unreversed variable is made.

For the retained (d\ge3) filter and coprime (h,k\ge2), put (K=\max(h,k)\). The exponent estimate (w-K\ge(d-1)(K-2)>0\) shows these fibre expressions are polynomial. Thus polynomial termination at the marked fibre does not by itself contradict either row.

## Exact block

The remaining discriminator is the coefficient-level intersection of these specialized rows with the same pair's full (B^h-\lambda A^k=W) array, every coefficient of the Jacobian, endpoint equations, and the full set of membership equations. The corrected v4 review explicitly leaves that same-pair compatibility question open. The fibre equations above neither solve those rows nor exhibit values satisfying them simultaneously. Therefore the status is **unresolved** at the full-array intersection; a valid next result must either provide one common coefficient array satisfying all rows (including κ\ne0) or derive an incompatibility from those rows without weakening to separate pairs or dropping an endpoint/membership condition.

This block concerns only the marked content-root branch. It gives no conclusion for the separate no-content boundary \(\Pi=1\), actual source admission, universal coverage, or W16/JC2.
