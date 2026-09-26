# Marked retained ramification does not bound the m=9 residue degree

25 September 2026. **NARROWED / SCOPED NO-GO.** The actual source forces
ramification index three at each of the two marked simple-root incidences,
on retained primes. This gives a lower bound and a partial Riemann–Hurwitz
budget for each actual δ_B, while retaining the complete pole fiber. The
reviewed data still give no upper bound on δ_B or on its pole support.

## Actual-source constraints

Fix the unchanged m=9 normalizer and every actual prime B over Γ_3. Keep
its retained/missing status, ε_B, signed a_B, and every other prime in the
existing source identities. The pencil entrance gives

\[
h_B=\varphi\circ\bar q_B,\qquad \deg h_B=4\delta_B,
\qquad (h_B)_\infty=4\bar q_B^*[\infty].
\]

The reviewed retained-prime adapter says that each marked simple root
\(\alpha_i\in Z_i\) lies on a unique actual retained prime B_i, with
\(\epsilon_{B_i}=1\), local index \(e_{b_i}(\bar q_{B_i})=3\), and
\(\delta_{B_i}\ge3\). The primes B_0 and B_1 may coincide. At the marked
point the full local divisor terms are retained: \(3=3I(B_i,M_i)+T\),
with \(I=1,T=0\), and the full-J local data are \((\rho,\beta)=(2,0)\).
No boundary estimate for a missing prime is transferred to these retained
primes.

The source-boundary result gives \(\overline B\simeq\mathbb P^1\) for every
actual B and the complete identity
\[
\sum_{b\in\mathbb P^1}(e_b-1)=2\delta_B-2.
\]
If a given B carries k of the marked incidences, their distinct points use
2k units, so \(2k\le2\delta_B-2\). If the pole fiber of \(\bar q_B\) has
r_B distinct points with indices \(f_1,\ldots,f_{r_B}\), then
\[
\sum_j f_j=\delta_B,\qquad
(\bar q_B^*[\infty])=\sum_j f_j[b_j],\qquad
\sum_j(f_j-1)=\delta_B-r_B.
\]
Thus the pencil poles have orders \(4f_j\), and the finite ramification
budget is exactly \(\delta_B+r_B-2\). These are exact necessary
source-compatible constraints. By themselves they give no ceiling for
\(\delta_B\), no fixed \(r_B\), and no individual pole indices. The generic degree identity
\(\mu=\sum_{B\mid\Gamma_3}\epsilon_B\delta_B\) still includes every
retained and missing B. No term involving signed \(a_B\) is altered or
discarded by this argument.

## Hostile control for the reviewed constraints

The absence of a ceiling is visible already at the rational-map level. Let
\(\alpha_0\ne\alpha_1\) be the two marked values and
\(p(u)=10u^3-15u^4+6u^5\). For every n\ge6 choose c\ne0 so the cubic
coefficients at u=0 and u=1 do not cancel, and put
\[
q_n(u)=\alpha_0+(\alpha_1-\alpha_0)p(u)
             +c\,u^3(u-1)^3u^{n-6}.
\]
This is a degree-n polynomial, with ramification index exactly three over
\(\alpha_0\) at u=0 and over \(\alpha_1\) at u=1. Its projective pole
fiber is \(n[\infty]\), and its total ramification is \(2n-2\), as required
for \(\mathbb P^1\to\mathbb P^1\). Composing with the frozen \(\varphi\)
gives pencil degree \(4n\) and pole divisor \(4n[\infty]\). Therefore the
pencil identity, rationality, both marked local indices, and the complete
Riemann–Hurwitz budget are compatible with arbitrarily large degree and
maximally concentrated pole support.

The family also admits the reviewed all-root equations (1)--(7) as a
numerical contact ledger. At every preimage b of every root \(\alpha\), set
\(k_i(\alpha)=m_i(\alpha)-1\), \(\rho_b=e_b-1\), \(\beta_b=0\), and
\(S_{i,B,b}=e_bm_i(\alpha)\). Then the pointwise full-J identity reads
\(e_b=e_b\), the complete contact sum has its required value, and summing
gives the exact all-root and Riemann--Hurwitz identities. At the two marked
simple-root rows, assign the entire contact 3 to the named \(M_i\) slot,
with \(I=1,T=0\); elsewhere the displayed contact is left in the residual
sum. This is only numerical ledger compatibility:
the assigned \(\rho,\beta,T\) are not derived from actual source divisors.

The control is not an actual prime in the fixed normalizer, has no original
polynomial pair with full Jacobian one, and does not model the global signed
\(a_B\) ledger or the other primes. It refutes an attempted ceiling derived
from the rational-map, marked-local, all-root numerical, and RH identities
alone; it is not a counterexample to the full source hypotheses.

## Exact remaining datum and disposition

The missing source datum is the global restriction of the fixed function
field extension \(\mathbb C(x,y)/\mathbb C(P,Q)\) to \(\Gamma_3\): its
factorization into the actual primes B together with the valuations of the
normalized parameter z on every \(\overline B\), including every place over
z=\infty. Equivalently, one needs the actual full-J boundary expansions of
P and Q that determine those residue maps, all remaining contact terms,
and their compatibility with the complete \(\mu=\sum\epsilon_B\delta_B\)
and signed \(a_B\) identities. The reviewed inputs fix two local germs and
their retained status but supply no such global valuation table or bound.

**Consumer:** ROW8C_GEOM_CONSUMPTION. **First gap:** a global constraint on
the actual residue maps, not another estimate for an abstract rational map.
All actual primes, retained/missing marks, \(\epsilon_B\), signed \(a_B\),
and exceptional/contact summands remain in scope. No m=9 exclusion or JC2
conclusion follows.
