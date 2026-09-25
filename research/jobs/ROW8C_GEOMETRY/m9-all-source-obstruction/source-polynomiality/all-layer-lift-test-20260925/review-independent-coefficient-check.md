# Independent coefficient check

25 September 2026. A separate gpt-6-luna subagent recomputed the coordinate
and chart expansions from the task excerpt.

With \(t=xy\), \(D=x^3y^2\), one has
\(x^iy^j=t^{3j-2i}D^{i-j}\), and source support is exactly
\(m+3a\ge0,\ m+2a\ge0\) for \(t^mD^a\). Also
\(dt\wedge dD=-D\,dx\wedge dy\), hence the exact Keller equation is
\(P_tQ_D-P_DQ_t=-D^{-1}\). Differentiating the finite Laurent pair gives
the convolution in equation (3) of result.md; the sign and shift \(a+b-1\)
on the \(D\) exponent agree.

For a chart error of order \(N\), the \(dt\wedge dw_i\) coefficient carries
the factor \(t^2\), so the Laurent residual must vanish only modulo
\(t^{N-2}\) after either chart substitution. On \(U_0\), its coefficient
at \(t^k w_0^j\) is
\(\sum_r {r\choose j}e_{k-2j,r}\). On \(U_1\), factor
\(1+t+t^2w_1=(1+t)(1+t^2w_1/(1+t))\); the coefficient at \(t^k w_1^j\)
is
\(\sum_{\ell,r}e_{\ell,r}{r\choose j}{r-j\choose k-\ell-2j}\).
These are finite truncation constraints, not coefficientwise vanishing.
The N-dependent construction changes pairs with N and asserts no exact
global equation; it yields no common support cutoff.

