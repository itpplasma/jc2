# The terminal scalar row over a polynomial normalization factor

10 September 2026. Author derivation, independent review pending. Assumes the normalized all-parameter equations have been supplied with h∈C[x] nonzero and rational normalization coefficients. This assumption is automatic in the coprime adapter, but NOT for arbitrary noncoprime vertical degrees.

Let F=T_(n−1) be the last negative Laurent coefficient in the sign convention of universal-pole-initial.md. The full nonzero scalar Jacobian row is

 n h F'=c,                    c∈C*, F∈C(x).                 (1)

This equation is separate from the higher coefficient equations. If h is constant, it forces F to be nonconstant affine. If h is nonconstant, then necessarily

 h=η(x−r)^e,                  e>=2,
 F=F0+c/[nη(1−e)](x−r)^(1−e).                              (2)

Proof. A simple root of h would give a simple pole of F', impossible for the derivative of a rational function. If the distinct roots have multiplicities e_1,...,e_s, each e_i>=2, F has poles exactly at those roots with orders e_i−1. Set d=deg h. Since F'=c/(nh)=O(x^-d) at infinity and d>=2, F has a finite limit F∞ and F−F∞ has a zero of order exactly d−1 at infinity. On the other hand its reduced denominator has degree Σ(e_i−1)=d−s. A nonzero rational function with that denominator and a polynomial numerator has vanishing order at infinity at most d−s. Hence d−1<=d−s, giving s<=1. Integration now gives (2).

For an actual polynomial input with leading coefficients h^n,h^m, the explicit normalization introduces denominators ONLY from h. Indeed k=[y^(n−1)]P/(n h^(n−1)), and substituting y=(t−k)/h expresses every u_j and every coefficient of normalized Q in C[x,h^-1]. The canonical resonance coefficients d_j and Laurent tails are rational polynomials in these normalized coefficients with constant Magnus parameters, so they also belong to C[x,h^-1]. Consequently (2) places every possible finite pole of every normalization and resonance coefficient at the same point r. No additional denominator loci are introduced by the formal root recurrence.

Thus the scalar row forces a single finite denominator point for h and an exact pole order for F. It does not yet force the free parameters k,d_2,...,d_(g−1) of the noncoprime resonance algebra to be regular at that point. Those parameters can still have poles compatible with their higher-row equations, and relative integrality does not remove poles of the base parameters themselves.

One must not extend this conclusion to algebraic h without another argument. For example a rectangular leading form x^a y^b naturally suggests h=x^(a/b) in a monic vertical normalization; when b does not divide a, this h is not in C(x). In that case the correct scalar equation lives on a ramified coefficient curve, where periods and pole divisors require separate treatment. No universal rationalization or descent of that ramified case is asserted.
