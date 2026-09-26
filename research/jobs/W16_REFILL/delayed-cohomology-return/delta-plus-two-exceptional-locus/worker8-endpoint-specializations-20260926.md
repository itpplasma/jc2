# Endpoint specialization audit for the exceptional resultants

**Disposition: precise block.** For the full same-source pair, the arguments
available here do not decide whether either endpoint affine gcd is nontrivial,
nor whether an endpoint-divided exceptional resultant can be constant. The
forced factors are consistent with degree loss at infinity. No source exclusion
or finite critical point follows.

Keep the frozen hypotheses: one finite (P,Q\in I=\mathbb C[s,t]\cap
\mathbb C[u,c]), (J(P,Q)=\kappa\ne0), every power and Jacobian row, every
literal membership row, and the actual (H=Q^2-P^3-P\in I), with
\(\deg_t(P,Q,H)=(2d,3d,d+1)\) and the complete exceptional correction.
The full identity is
\[
 dH=2Q\,dQ-(3P^2+1)\,dP,\qquad 3P^2+1=3(P-r_+)(P-r_-).
\]
Since \(dP,dQ\) are linearly independent at every point when
\(J(P,Q)=\kappa\ne0\), a critical point of \(H\) is equivalent to
\(Q=0\) and \(P=r_+\) or \(P=r_-\), where \(r_\pm^2=-1/3\).
Thus an affine critical point over \(s=i\), for
\(i\in\{0,1\}\), exists exactly when
\[
 \gcd_{\mathbb C[t]}(Q(i,t),P(i,t)-r_\pm)\ne1
\]
for at least one sign. This is the required direct endpoint test: the
fixed-degree Sylvester resultant is not that test because its leading
coefficients both vanish at the endpoint.

The endpoint specializations are finite polynomials of degree at most
\(3d-1\) and \(2d-1\), respectively, since their (t^{3d}) and (t^{2d}
coefficients are (R(i)^3=R(i)^2=0). Their lower coefficients are not
determined by the forced leading term of (H), by (K_0,K_1), or by the
residue equation. Membership is a coupled condition on all coefficients in
both variables; it does not specify these two univariate specializations.
Evaluating (J(P,Q)=\kappa) at a common root adds
\[
 P_s(i,t)Q_t(i,t)-P_t(i,t)Q_s(i,t)=\kappa,
\]
which asserts transversality of the full two-variable map and is compatible
with an isolated inverse-image point. It is not a contradiction.

For (D_\pm=\operatorname{Res}_t(Q,P-r_\pm)\), the exact-J hypothesis proves
\(D_\pm\not\equiv0\). The fixed-degree resultant has
\[
 D_\pm=s^{2d+2}(s-1)^{2d-2}E_\pm(s),\qquad
 \deg E_\pm\le24d^2-4d.
\]
The degree cap has no positive lower bound on \(\deg E_\pm\). A nonzero
constant (E_\pm), or a nonconstant residual whose roots are endpoint-only,
is therefore not ruled out by the resultant and valuation arguments. These
possibilities are **not** exhibited by a full Keller source: constructing one
would itself satisfy a major unresolved part of the source system. Whether
the complete coupled rows exclude them remains open.

The same-pair control requirement rules out using the rational pole controls
or the zero-J full-power controls to settle this. A next decisive argument
must either evaluate these specialized gcds from the complete arrays, or
derive an all-row identity that forces a non-endpoint root or excludes
constant/endpoint-supported (E_\pm). Another endpoint valuation or degree
cap cannot bridge that gap. This finding is scoped to the dispatched q=1
consumer and gives no chart transfer, integrality result, W16 conclusion, or
JC2 conclusion.

**Freeze:** base `8f80d6be36f361b5f86190bea776a5c936a6eca6`. This packet is
the only new analysis artifact under the assigned capsule; existing untracked
work elsewhere in the worktree was left untouched. Its patch digest is recorded
in the companion freeze manifest.
