# Luna review: B0 Euler-potential continuation

Date: 20 September 2026. **INDEPENDENT-PASS-WITH-SCOPE.**

After centering `P0=P-P(0)` and `Q0=Q-Q(0)`, the displayed Euler-potential
identities and the derivation `X` with `X(P0)=rP0`, `X(Q0)=sQ0` are correct.
Under the cited plane-kernel theorem, the finite spectral criterion

\[
\prod_{j=0}^{sDe}(X-j)S=0
\iff S\in\mathbf C[P_0,Q_0]
\iff F\text{ is an automorphism}
\]

passes with the convention `r<s` (otherwise use `max(r,s)`), and the stated
degree cutoff follows from the top-`H` cancellation in `dS`.  The source-field
adapter and closed-one-form/right-inverse consumer are valid for genuine
polynomial Keller pairs; rational controls are explicitly outside scope.

**First unsupported implication:** the proper-power RNS residual forces the
spectral annihilator to vanish (equivalently, forces `S` into the target
field).  No legal descent, coefficient argument or target operation proving
that bridge is supplied.  This is not B0 or JC2 closure.

