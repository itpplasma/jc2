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

## Complete horizontal-component ledger

The preceding \(\Gamma_3\) term sits inside an exact formula for every
component of the complete nonproper set. Write its irreducible curve
components as \(D_a\). Choose generic \(c\) outside the finitely many
values of \(H\) on components where \(H\) is constant, critical values of
each nonconstant restriction \(H|_{\widetilde D_a}\), and branch values
of the finitely many residue maps. Also avoid the \(H\)-images of the
finite codimension-two bad locus of the finite normalizer, including its
singular points and intersections of distinct primes over the \(D_a\).
For each remaining (horizontal) component put
\[
 d_a=\deg(H|_{\widetilde D_a}:\widetilde D_a\to\mathbb A^1).
\]
Then \(E_c\cap D_a\) consists of \(d_a\) distinct smooth transverse points.
For every prime \(w\) of the actual finite normalizer over the generic
point of \(D_a\), write \((\epsilon_w,\delta_w)\) for its transverse index
and residue degree. This list includes every prime, whether its generic
point lies in the retained source or in the missing boundary. The DVR
degree formula and the generic unramified choice give, at each
\(p\in E_c\cap D_a\),
\[
 \mu=\sum_{w\mid D_a}\epsilon_w\delta_w,
 \qquad n_p=\sum_{w\mid D_a}\delta_w,
 \qquad R_p=\sum_{w\mid D_a}(\epsilon_w-1)\delta_w=\mu-n_p.
                                                               \tag{4}
\]
Here \(n_p\) counts the distinct points on the compactified source cover,
and \(R_p\) is its curve ramification. Therefore the complete
finite-boundary contributions are
\[
 s_c=\sum_{a\;\mathrm{horizontal}}d_a,\qquad
 r_{\mathrm{finite}}=\sum_a d_a\sum_{w\mid D_a}\delta_w,\qquad
 R_{\mathrm{finite}}=\sum_a d_a\sum_{w\mid D_a}
                    (\epsilon_w-1)\delta_w.                 \tag{5}
\]
The \(\Gamma_3\) term is the summand with \(d_3=4\). It retains every
residue degree and every transverse index, including unmarked and retained
primes. The reviewed missing-prime separation does not delete or reassign
any term.

Let \(n_\infty\) be the number of distinct points in the full compactified
source fiber over the unique point at infinity of \(\bar E_c\). It includes
every branch supplied by the projective source completion, including
exceptional branches over target infinity. The complete ramification there
is exactly \(R_\infty=\mu-n_\infty\). For generic \(c\), exceptional
curves contracted to fixed affine target points are avoided; components
over target infinity remain in \(n_\infty\). Thus the all-component
Riemann--Hurwitz and end formulas are
\[
 \boxed{2G_c-2n_c=\sum_a d_a\sum_{w\mid D_a}
                    (\epsilon_w-1)\delta_w+\mu-n_\infty},
 \qquad
 \boxed{r_c=\sum_a d_a\sum_{w\mid D_a}\delta_w+n_\infty.}  \tag{6}
\]
They recover (2) exactly. They also yield nonnegative inequalities such as
\[
 0\le d_3\sum_{w\mid v_3}(\epsilon_w-1)\delta_w
       \le 2G_c-2n_c,
\]
with every other horizontal component and the infinity term still present.
The formula does not bound \(G_c\), \(n_\infty\), any \(d_a\), or the
complete weighted valuation sum. Retained primes contribute in (4) on the
same footing as missing primes. The no-crossing theorem for distinct
missing primes therefore gives no estimate for the retained terms.
Exceptional source components supply no omitted negative correction:
their fixed affine images are avoided generically, and all branches at
infinity are counted in \(n_\infty\).

The exact pencil input is the reviewed
\(H=y^2-\lambda^2x(x-a)^2\), whose fibers are smooth genus-one curves for
\(c\notin\{0,-\kappa\}\); the actual source normalization has
\(H|_{\Gamma_3}=(7/16)z^2(8z^2+1)\), of degree four. The reviewed
source-divisor order and boundary-RH results give the two named order-three
coefficients and rationality of actual boundary normalizations, but do not
enumerate or bound all \(D_a\), their \(d_a\), or the complete
\((\epsilon_w,\delta_w)\)-lists. Separation rules out the marked finite
crossings only for two distinct actual missing primes; target-only curve
controls supply neither a prime list nor a Keller source. These are the
scope limits in (4)--(6).

**First gap:** a source-wide upper bound on the full genus/end expression
in (6), or an equivalent bounded intersection invariant that includes
all horizontal components and target infinity. The pinned evidence has no
bound on the complete \(\sum_a d_a\sum_w\epsilon_w\delta_w\).

**Scope:** actual smooth pencil restriction; componentwise RH; every
horizontal component, residue degree, \(\Gamma_3\)-prime, retained or
missing prime, and target-infinity end retained. No prime realization,
degree ceiling, source counterexample, or JC2 conclusion is asserted.
