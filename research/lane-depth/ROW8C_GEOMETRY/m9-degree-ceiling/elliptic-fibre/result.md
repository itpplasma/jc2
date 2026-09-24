# Elliptic-fiber restriction: componentwise RH and exact overlap

**Disposition: NO NEW CEILING.** Restricting the actual finite source map to
a smooth pencil member yields componentwise Riemann–Hurwitz, but its complete
sum is exactly the already recorded end-degree identity. The Γ₃ terms
give a conditional lower bound only; the other horizontal components and
the infinity fiber leave the genus/end budget unbounded in the pinned data.

## Actual cover and componentwise formula

Take generic $c\notin\{0,-\kappa\}$, also avoiding the finitely many
exceptional values for the component intersections and residue maps. The
projective closure \(\bar E_c\) of \(E_c=(H=c)\) is smooth of genus one,
with one target point at infinity. Let
\[
 X_c=F^{-1}(E_c\setminus D)\longrightarrow E_c\setminus D
\]
be the restriction of the same Keller source, where $D$ is the complete
nonproper-value set. Over \(\mathbb A^2\setminus D\), the map is proper,
quasi-finite and étale, hence finite étale of degree \(\mu\); therefore
\(X_c\) is finite étale of degree \(\mu\). Write the normalizations of
the projective completions of its connected components as
\[
 f_j:\bar C_{c,j}\longrightarrow\bar E_c,
 \qquad d_j=\deg f_j,
 \qquad \sum_j d_j=\mu.
\]
Each \(f_j\) is finite. Riemann–Hurwitz over a genus-one target gives the
componentwise exact equation
\[
 R_j:=\sum_{x\in\bar C_{c,j}}(e_x(f_j)-1)=2g(\bar C_{c,j})-2\ge0.
 \tag{1}
\]
Thus every component has genus at least one. This supplies no upper bound
on its genus or on its degree.

For every \(p\in\bar E_c\setminus(E_c\setminus D)\), let
\(n_p=\#f^{-1}(p)\), counting distinct points over all components. These
punctures are exactly the \(s_c\) points in \(D\cap E_c\) and the one
point at target infinity. Their source fibers are precisely the removed
ends counted by \(r_c\), so \(\sum_p n_p=r_c\). The local degree sum is
\(\sum_{x\mapsto p}e_x=\mu\), and hence the ramification above each
puncture is
\[
 \sum_{x\mapsto p}(e_x-1)=\mu-n_p.
\]
There is no ramification over the affine open $E_c\setminus D$, since
that cover is étale. Summing (1) over components and then over all
punctures therefore gives
\[
 2G_c-2n_c=\sum_jR_j
   =\mu(1+s_c)-r_c,
 \qquad
 \mu(1+s_c)=2G_c+r_c-2n_c.                 \tag{2}
\]
This is exactly the existing end-degree identity, now resolved component
by component. Keeping the infinity fiber and every component is essential
to the equality; omitting them would not yield a source-valid inequality.

## Marked Γ₃ contribution and failure to bound

The actual \(H|_{\Gamma_3}\) has degree four, so generic \(E_c\) meets
\(\Gamma_3\) in four distinct finite points. Retain every prime
\(w\mid v_3\), including unmarked primes, with residue degree \(\delta_w\)
and transverse index \(\epsilon_w\). At each of these four points the
degree sum is \(\sum_w\epsilon_w\delta_w=\mu\), while the number of
distinct points contributed by these primes is \(\sum_w\delta_w\).
Consequently their total contribution to \(\sum_jR_j\) is
\[
 R_{\Gamma_3}=4\sum_{w\mid v_3}(\epsilon_w-1)\delta_w
             =4\bigl(\mu-\sum_{w\mid v_3}\delta_w\bigr).       \tag{3}
\]
All other points over \(D\cap E_c\), every other horizontal component,
and the target-infinity fiber contribute the remaining nonnegative
ramification and the corresponding ends in (2). If the conditional
marked profile were realized by actual primes with \(\epsilon_w\ge4\),
(3) would be at least 72 and would force
\(\sum_j(g(\bar C_{c,j})-1)\ge36\). The source-admission review
rules out its required finite marked crossings when both primes are
distinct actual missing primes. It does not establish a realization
through retained or exceptional primes. This is a conditional lower bound,
with no upper bound on genus or degree.

The source-admission review forbids the exact finite marked crossing of
two distinct actual missing primes used by the split ledger. Abstract
curve slots, residual components, and \(\mu\) remain open. Accordingly
the 72 estimate is only a conditional accounting identity; it does not
assert that its marked incidences occur on the actual source.

The remaining right side of (2) contains the total source genus and every
removed end. Neither is bounded by this pencil restriction or the pinned
local m=9 chart. The number \(s_c\) also depends on all other components
of the complete $D$. Equation (3) is one ramification summand of (2),
not a new capacity estimate. No source-valid \(\mu<24\) inequality or
actual-source unbounded family follows.

**First gap:** a source-wide upper bound on the full genus/end expression
in (2), or an equivalent bounded intersection invariant that includes
all horizontal components and target infinity.

**Scope:** actual smooth pencil restriction; componentwise RH; every
\(\Gamma_3\)-prime and every end retained. No prime realization, degree
ceiling, source counterexample, or JC2 conclusion is asserted.
