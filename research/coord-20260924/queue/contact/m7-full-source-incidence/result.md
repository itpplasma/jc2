# m=7 scheme-theoretic line incidence on each actual boundary prime

24 September 2026. **AUTHOR-PROOF; exact source-carrier identity, with the off-line residual open.**

## Claim and exact carrier

This packet advances `NORMALIZER_DIVISOR_BRIDGE` only in the reviewed m=7 carrier. Fix one actual polynomial Keller pair and its actual finite normalizer from `ROW8C_M7_SOURCE_NORMALIZER_BUDGET`, with target coordinates \((X=P,Y=Q)\), an actual third component \(\Gamma_3\), and an actual missing prime \(B\to\Gamma_3\). Retain the common-frame cubics

\[
g_i(X,Y)=(Y-\theta X-\zeta)^2-\lambda^2(X-\beta_i)(X+\alpha+\beta_i/2)^2,
\]

the m=7 assumptions \(d=\beta_1-\beta_0\ne0\), \(A=\alpha+3(\beta_0+\beta_1)/4\ne0\), and the reviewed identity

\[
g_1-g_0=c(X-x_*),\qquad c=\lambda^2dA\ne0.
\]

Retain the actual Chau normalization \(\nu_3(\xi)=(p(\xi),q(\xi))\) with \(\deg p=2n\), \(\deg q=3n\), and \(\operatorname{lc}(q)^2=\lambda^2\operatorname{lc}(p)^3\). For each actual \(B\to\Gamma_3\), its normalization \(\widetilde B\) is a smooth affine curve finite over \(\widetilde\Gamma_3\simeq\mathbb A^1\), through a finite map \(q_B\) of degree \(\delta_B\). Put

\[
A_B=\Gamma(\widetilde B,\mathcal O),\quad
P_B=p\circ q_B,\quad Q_B=q\circ q_B,\quad
\Delta_B=P_B-x_*,\quad h_i=g_i(P_B,Q_B).
\]

The \(h_i\) and \(\Delta_B\) are nonzero: \(\Gamma_3\) differs from each marked cubic and \(p\) is nonconstant. Define the common quadratic

\[
R(Y)=g_0(x_*,Y)=g_1(x_*,Y).
\]

It has degree two, with its root multiplicities retained, including a possible double root. No simple-root hypothesis is used.

## Exact scheme-theoretic incidence

For each \(i=0,1\), polynomial division in \(\mathbb C[X,Y]\) gives a polynomial \(k_i\) such that

\[
g_i(X,Y)-g_i(x_*,Y)=(X-x_*)k_i(X,Y).
\]

After restriction to \(\widetilde B\),

\[
h_i-R(Q_B)=\Delta_B k_i(P_B,Q_B),
\]

so the following equality holds in the actual boundary coordinate ring, not just after taking radicals:

\[
\boxed{(h_i,\Delta_B)=(R(Q_B),\Delta_B)\quad(i=0,1).}
\]

Also $h_1-h_0=c\Delta_B$, hence

\[
\boxed{(h_0,h_1)=(R(Q_B),\Delta_B).}
\]

These are equalities of ideals in \(A_B\), and therefore of the corresponding finite closed subschemes of \(\widetilde B\). If \(b\in\widetilde B\) is a closed point, its local ring is a DVR. Writing

\[
m_b=\operatorname{ord}_b(\Delta_B),\quad
r_b=\operatorname{ord}_b(R(Q_B)),\quad
s_{i,b}=\operatorname{ord}_b(h_i),
\]

the exact local intersection multiplicities are

\[
\min(s_{i,b},m_b)=\min(r_b,m_b)\quad(i=0,1),
\qquad
\min(s_{0,b},s_{1,b})=\min(r_b,m_b).
\]

Thus, on every actual \(B\), each cubic pullback meets the \(P=x_*\) divisor in precisely the same scheme, and the common zero scheme of both cubic pullbacks is precisely that intersection scheme. Its effective divisor is

\[
G_B:=\operatorname{div}_0(\Delta_B)\wedge\operatorname{div}_0(R(Q_B))
= D_{0,B}\wedge D_{1,B}
= D_{i,B}\wedge D_{*,B},
\]

where \(D_{i,B}=\operatorname{div}_0(h_i)\), \(D_{*,B}=\operatorname{div}_0(\Delta_B)\), and \(\wedge\) takes the minimum of local multiplicities. In particular, \(\deg G_B\le\deg D_{*,B}=2n\delta_B\).

This is an intersection identity on \(\widetilde B\), not a global equality \(\operatorname{div}_0(h_i)=\operatorname{div}_0(R(Q_B))\). Zeros of $h_i$ away from $P=x_*$, and zeros of $R(Q_B)$ away from $P=x_*$, remain unrestricted by it. The source Jacobian and the actual normalizer are needed to select the carrier and the actual \(B\); the displayed ideal equalities themselves follow from the reviewed target equations after restriction to that actual curve.

## Degree cap and what it does not settle

The matched leading terms in $h_i$ are

\[
q^2:\;\operatorname{lc}(q)^2\xi^{6n},
\qquad
\lambda^2p^3:\;\lambda^2\operatorname{lc}(p)^3\xi^{6n}.
\]

They cancel by the Chau leading-ratio identity. More explicitly, \(q^2-\lambda^2p^3\) has degree at most \(6n-1\), the mixed \(qp\) terms have degree at most \(5n\), and the remaining terms have degree at most \(4n\); for \(n\ge1\), all are at most \(6n-1\). Hence

\[
0\le d_i:=\deg g_i(p,q)\le6n-1,
\qquad
\deg\operatorname{div}_0(h_i)=\delta_Bd_i\le\delta_B(6n-1).
\]

Use the reviewed complete source ledger with every term retained:

\[
\delta_Bd_i=3I_{iB}+T_{iB},\qquad
I_{iB}\ge0,\quad T_{iB}\ge0.
\]

Here \(T_{iB}\) remains the sum of every non-\(M_i\) contribution, including retained-source, other missing, and exceptional components with their full contact multiplicities. The degree cap gives the valid per-prime inequality, for every sign of \(a_B=v_B(xy)\),

\[
\boxed{0\le T_{iB}\le\delta_B(6n-1)-3I_{iB}\le\delta_B(6n-1).}
\]

The actual CAP identity also gives the limited positive-\(a_B\) aggregate

\[
\sum_{B\to\Gamma_3,\ a_B>0}a_BT_{iB}
\le\frac{6n-1}{2n}(C(P)-4),
\]

using \(C(P)\ge4+2n\sum_{B\to\Gamma_3,\ a_B>0}a_B\delta_B\). This does not constrain primes with \(a_B\le0\), and no chart bound on \(C(P)\) or \(\delta_B\) is available. The per-prime cap therefore grows with \(\delta_B\); it does not give the source-uniform residual bound needed to finish the m=7 budget. No exceptional term or sign class is discarded in the complete ledger; CAP is used only on its stated positive-(a_B) sector.

## Hostile control, added information, and remaining gap

**Closest hostile control:** the reviewed target curve has \( (\lambda,\theta,\zeta,\alpha,\beta_0,\beta_1)=(1,0,0,0,0,1)\) and \( \((p,q)=(z^2,z^3+z)\)\). Then \(x_*=-1/3\), \(R(Y)=Y^2+1/27\), and the two roots of \(p-x_*\) satisfy \(z^2=-1/3\), \(q^2=-4/27\), so \(R(q)=-1/9\). Both \(h_0=h_1=-1/9\) at those points. Thus \(G_B=0\) there: the line divisor need not be contained in either cubic zero divisor. This is a target-curve control, not an actual Keller source or a counterexample to a stronger theorem using the full source.

The previous reviewed fibre-only result already showed this set-level avoidance and the absence of an assignment from the completed affine fibre to each \(B\). The new information is the exact local scheme identity on every actual \(\widetilde B\): it fixes all multiplicities where the line divisor meets either cubic pullback, including the common-zero scheme, without identifying the whole cubic divisors or invoking an unsupported fibre-to-boundary map. A full incidence attack can now mark the line-root subscheme by $R(Q_B)$ and direct its remaining work to the non-\(M_i\) pullback terms.

**First remaining gap:** the ideal identity controls only intersections with \(P=x_*\). It gives no bound on the complete individual zero divisors away from that line, nor on other source, missing, and exceptional components through their zeros. A source theorem must still bound the complete non-\(M_i\) intersection sum \(T_{iB}\), retaining every \(a_B\) sign, contact, and exceptional contribution. The degree cap above is too coarse and has no \(\delta_B\)-independent control for (a_B\le0\).

**Minimum stronger source datum:** a source-derived upper bound for the complete non-$M_i$ divisor after restriction to each \(\widetilde B\), including (i) residual components at the line-root scheme \(G_B\) and (ii) all zeros of \(h_i\) away from \(P=x_*\), with the local multiplicities of retained-source, missing, and resolution-exceptional components. Equivalently, supply a complete source incidence ledger that computes or bounds $T_{iB}$ per actual prime, plus a separate signed aggregate if the consumer needs to sum over all $a_B$.

**Cheap falsifier of a stronger claim:** in the hostile curve above, check $R(q)=-1/9$ at \(z^2=-1/3\). This immediately falsifies the stronger inclusion \(D_{*,B}\le D_{i,B}\); it agrees with the boxed intersection identity. A future actual-source falsifier must use an actual normalizer prime and retain all terms.

**Consumer and next test:** `NORMALIZER_DIVISOR_BRIDGE`, m=7 affine intersection/residue-degree budget. On every actual \(B\to\Gamma_3\), record \(G_B\) from the exact equality, then independently bound the full non-\(M_i\) divisor at and away from \(G_B\). Carry the existing complete ledger and CAP signs unchanged. This packet does not advance m=9, arbitrary row-8c admission/exclusion, or unrestricted JC2.

## Dependencies and nonclaims

Exact assumptions and dependencies are the m=7 actual-source carrier, common-frame cubic equations, \(2n,3n\) Chau degrees and leading ratio, and complete pullback ledger in `ROW8C_M7_SOURCE_NORMALIZER_BUDGET`; the common line restriction and previously reviewed fibre-only hostile control in `ROW8C_M7_SOURCE_FIBRE_LEDGER`; and the cubic equations in the reviewed `ROW8C-MULTICHART-GLUING` source. The CAP corollary uses the reviewed source CAP identity in `row8c-global-active-support`.

No actual Keller source is constructed or refuted. No equality of full cubic and line divisors, no bound on \(T_{iB}\) independent of \(\delta_B\), no control of \(a_B\le0\) by CAP, no m=9 result, no arbitrary row-8c conclusion, and no JC2 conclusion follows. The fibre-only no-go remains scoped exactly as reviewed.
