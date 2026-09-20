# Polynomialized endpoint collision filter

**Evidence class:** `INDEPENDENT-PASS-WITH-SCOPE` (fresh Luna review,
20 September 2026). This is a conditional source-collision filter, not a
global boundary contradiction.

## Conditional chart and conclusion

Assume an endpoint admits the polynomialized chart

\[
R(z,w)=(z^{-m},\phi(z)+z^{m+e}w),
\qquad G=F\circ R\in\mathbf C[z,w]^2,
\qquad J(G)=-m z^{e-1}.
\]

For a slice (G_s), write its polynomial normalization as

\[
h_s(z)=a_sz^{n_s}+b_s,qquad 1\le n_s\le e.
\]

If \(\zeta^m=\zeta^{n_s}=1\) and

\[
\Delta_{\zeta,s}(z)=\phi_s(z)-\phi_s(\zeta z)\ne0,
\]

then a nonzero root of the corresponding divided difference would identify
two distinct chart branches at one original source point but only one target
branch, contradicting local invertibility. Consequently

\[
\Delta_{\zeta,s}\text{ is a Laurent monomial}.\tag{1}
\]

The (m=2,e=4,\phi=z^{-3}+z) control gives (n_s\in\{1,3\}), so the
filter does not eliminate one-term jets or the (n_s=1) branch.

## Exact bridge failure

The reviewed endpoint construction does not yet prove that every actual
missing divisor supplies such a chart with (G\in\mathbf C[z,w]^2), (d=1),
and the actual (e). Even under that adapter, (1) does not connect the central
curve to the retained ideal or exclude (n_s=1). Thus the first unsupported
implication is

\[
\text{actual missing divisor}
\Longrightarrow
\text{polynomialized chart with the hypotheses above and a forbidden collision}.
\]

Localized endpoint controls, one-term jets, and automorphisms survive. No
trace-regularity or JC2 claim follows. Finite Luna checks are the divided-
difference calculation, the (m=2,e=4) alternatives, and the chart/source
adapter hypotheses on any future actual record.
