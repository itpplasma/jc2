# Luna review: finite contact capacity and smooth base change

20 September 2026. **PASS-WITH-SCOPE.**

Reviewed packet:
`research/frontier-parallel-20260920/B0/33-finite-contact-capacity-and-basechange.md`.

## Passed exact capacity

For an irreducible nonproper component with birational normalization
\((U,V)=(p_\alpha(\xi),q_\alpha(\xi))),
\(\deg p_\alpha=m'_\alpha r\), and
\(\deg q_\alpha=m'_\alpha s\), the pulled-back cusp polynomial

\[
G_\alpha=q_\alpha^r-\beta^r p_\alpha^s
\]

is nonzero and

\[
I_{\rm fin}(D_\alpha,C_\beta)=\deg G_\alpha\le m'_\alpha rs.
\]

Both projective curves meet infinity at the stated common point, giving

\[
I_\infty(\overline D_\alpha,\overline C_\beta)
 =m'_\alpha s^2-\deg G_\alpha\ge m'_\alpha s(s-r).
\]

Thus \(I_{\rm fin}(A_F,C_\beta)\le rs\sum m'_\alpha\), with equality
exactly when the leading terms of \(q_\alpha^r\) and
\(\beta^r p_\alpha^s\) do not cancel.  This is a capacity calculation,
not an upper bound on finite ramification.

## Passed local formula at repaired scope

At a genuinely clean smooth intersection, after supplying the tame local
cover/base-change hypotheses made explicit by the cross-model repair, the
normalization of \(w^e=t^I\) has \(g=\gcd(e,I)\) branches and total
ramification \(f(e-g)\), where \(f\) is the horizontal residue degree.
Consequently ramification vanishes exactly when \(e\mid I\).  This does
not imply either rejected inequality \(e_p-1\le I\) or
\(R_{\rm fin}\le I_{\rm fin}\).

In the all-\(f_i=1\) split branch, the restricted cover has trivial
monodromy; at a clean intersection the cusp loop therefore gives
\(\rho(m_\alpha)^{I_y}=1\).  Singular roots and component collisions are
outside this local statement.

## Boundary

The exact finite capacity and the repaired clean-point arithmetic are useful
inputs.  They do not force the RNS-specific degree drop, a perfect-power
pattern, or the required contradiction with the unit-lattice/ramification
budgets.  B0 and JC2 remain open.

Finite replay: normalize \(w^e=t^I\) for small \(e,I\), replay the
projective subtraction with and without leading cancellation, and test that
introducing a second branch divisor invalidates the one-equation local model.
