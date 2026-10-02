# Exceptional-chain accounting over a target point

## Claim and result

For the identity Keller map (F=(P,Q)=(x,y)), blow up the boundary point
((p,infty)) and then form the generic chain of length (N\ge2) described
below. The complete relative-canonical coefficient on its terminal divisor is
(c_{V_N}=N-2), while the complete incidence residual is exactly
\[
\mathcal R_{V_N}:=H_{V_N}+R_{V_N}-2p_a(V_N)+2=N-1.
\]
This computes the entire neighboring-vertical contribution and retains the
horizontal pole contribution. It proves no contraction of the marked finite
branch sign: the example has no finite-valued horizontal (D_0), and the
terminal coefficient grows with the chosen boundary model.

## Actual source and chain

Keep the source (U=\mathbb A^2_{x,y}) and the identity map fixed. Start with
(X_0=\mathbb P^1_P\times\mathbb P^1_Q). Near ((p,\infty)), write
(t=P-p, w=1/Q). The horizontal pole (E=(Q=\infty)) has coefficient
(-2) in the complete relative-canonical divisor. Blow up (t=w=0) to obtain
(V_1), then repeatedly blow up a smooth point on the newest exceptional away
from its intersections with other components. All modifications are on the
boundary, so (X\to U) remains an isomorphism over the same source.

For (j\ge2), a chart at (V_j) is (t=s, w=s+s^j u_j); for (V_1),
(t=s, w=su_1). Thus, at each (V_j),
\[
m_j=\operatorname{ord}_{V_j}(t)=1,\quad
n_j=\operatorname{ord}_{V_j}(w)=1,\quad
\operatorname{ord}_{V_j}(dt\wedge dw)=j,
\]
so \(\epsilon_j^\infty=j-1\) and
\[
c_j=m_j-n_j-1+\epsilon_j^\infty=j-2.
\]
The complete fiber is (A+V_1+\cdots+V_N), all multiplicities one; its graph
is the chain (A-V_1-\cdots-V_N), while (E) meets (V_1). Self-intersections
are (A^2=-1), (V_j^2=-2) for (j<N), and (V_N^2=-1). Every component
is rational.

## Full residual by component

Use
\[
H_V=\sum_D k_D(D\cdot V)-\sum_E(q_E+1)(E\cdot V),\quad
R_V=\sum_{W\ne V}c_W(W\cdot V),\quad
\Theta_V=\sum_A(A\cdot V)+\sum_{W\ne V}m_W(W\cdot V).
\]
Here the sole horizontal pole is (E) with (q_E=1). For the chain, the
complete values are:

| component | (H_V) | (R_V) | (\Theta_V) | (c_V) | (\mathcal R_V=H_V+R_V+2) | ((1+c_V)\Theta_V) |
|---|---:|---:|---:|---:|---:|---:|
| (V_1), (N\ge2) | (-2) | (c_2=0) | 2 | (-1) | 0 | 0 |
| (V_j), (2\le j<N) | 0 | (c_{j-1}+c_{j+1}=2j-4) | 2 | (j-2) | (2j-2) | (2j-2) |
| (V_N) | 0 | (c_{N-1}=N-3) | 1 | (N-2) | (N-1) | (N-1) |

For (N=2), the middle row is empty. These are the exact identities
\[
m_V\mathcal R_V=(1+c_V)\Theta_V
\]
with every neighbor retained. The horizontal pole (E) contributes (-2) to
(H_{V_1}), and no horizontal term meets (V_j) for (j>1). The affine
component (A) has one simple pole of (Q|_A) at (A\cap V_1); its signed
differential order is (-2=(c_1-m_1)(A\cdot V_1)). The multiplicity-weighted
special-fiber equations therefore total the same (-2) as generic RH-P, with
all vertical terms cancelling.

The (N=1) initial blowup has (A^2=V_1^2=-1), (H_{V_1}=-2),
(R_{V_1}=0), (\Theta_{V_1}=1), (c_{V_1}=-1), and
\(\mathcal R_{V_1}=0=(1+c_{V_1})\Theta_{V_1}\). Thus the first exceptional
also has no missing horizontal or infinity contribution.

## Gain, limit, and falsifier

Before this calculation, the infinity coefficient was only known as
(c_V=m-n-1+\epsilon_V^\infty), with no forced sign. The chain makes the
orders and every incidence explicit: (c_{V_j}=j-2), and the complete
residuals are (0, 2j-2) on interior vertices, and (N-1) at the terminal
vertex. The gain is exact model-dependent accounting; there is no decrease or
contraction, since both terminal values grow with (N), while source and
RH-P stay fixed. This is a boundary-resolution control, not a positive
(k_{D_0}) example or a counterexample to UFC_SIGN.

The first falsifier for an attempted contraction is the terminal identity
(R_{V_N}=c_{N-1}=N-3): dropping this adjacent exceptional coefficient
would change the residual from (N-1) to (2) and falsely suggest a uniform
bound. At the first vertex, omitting the horizontal pole term (H_{V_1}=-2)
also breaks its exact zero residual. More generally, the finite-point formula
(c_V=m+n-1+\epsilon_V^{\rm fin}\) yields a nonnegative *complete* residual
only at a finite target point; it does not bound an individual marked branch
term or transfer that sign across the infinity chain.

**Review status:** the named source packet's corrected local theorem and chain
were independently audited PASS WITH SCOPE in
`research/coord-20260924/queue/ufc/vertical-divisor-incidence/review-independent.md`.
This recomputation has not received a fresh independent review. No UFC_SIGN
promotion is claimed.
