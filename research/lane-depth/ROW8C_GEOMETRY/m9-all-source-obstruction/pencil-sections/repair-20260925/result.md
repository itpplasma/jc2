# Status-sensitive m=9 pencil budgets

25 September 2026. **CORRECTED / NARROWED.** For every actual prime B over
\(\Gamma_3\), retained or missing, the induced pencil map and its complete
pole divisor are fixed up to the actual residue degree \(\delta_B\). The
source-boundary rationality and genus-zero Riemann–Hurwitz budget apply only
to missing primes \(B\subset Y\setminus X\). The marked primes are retained;
their genera and remaining ramification are open.

## Map and complete pole fiber for every actual prime

In the unchanged m=9 frame,
\[
\nu_3(z)=(X,Y)=(z^2,z^3+z),\quad
H=Y^2-X(X-3/4)^2,\quad
\varphi=H\circ\nu_3=\tfrac7{16}z^2(8z^2+1).
\]
Thus \(\deg\varphi=4\) and \((\varphi)_\infty=4[\infty]\). For every
actual prime B dominating \(\Gamma_3\), its normalization map extends to a
finite map \(\bar q_B:\bar B\to\mathbb P^1_z\) of degree
\(\delta_B\ge1\), where \(\bar B\) is its smooth projective normalization.
Consequently
\[
h_B=\varphi\circ\bar q_B,\qquad \deg h_B=4\delta_B,
\qquad (h_B)_\infty=4\bar q_B^*[\infty]
 =4\sum_{j=1}^{r_B}f_j[b_j],\qquad \sum_j f_j=\delta_B.
\]
The full pencil pole orders are \(4f_j\). This calculation requires no
assumption that \(\bar B\) is rational; the number \(r_B\) and partition
\((f_j)\) are not determined.

## Ramification, separated by prime status

For a missing prime \(B\subset Y\setminus X\), the reviewed
source-boundary completion proves \(\bar B\simeq\mathbb P^1\). Hence
\[
\sum_{b\in\bar B}(e_b-1)=2\delta_B-2.
\]
The pole fiber uses \(\delta_B-r_B\) units, leaving finite ramification
\(\delta_B+r_B-2\). This statement is restricted to missing primes.

For a retained prime, including either marked \(B_i\), no cited source
result proves rationality. With \(g_B=g(\bar B)\), the valid identity is
\[
\sum_{b\in\bar B}(e_b-1)=2g_B-2+2\delta_B,
\qquad
R_{B,\mathrm{finite}}=2g_B+\delta_B+r_B-2.
\]
Here the pole contribution remains \(\delta_B-r_B\); neither \(g_B\) nor
the other branch values are bounded by the retained-prime adapter.

At each marked simple root \(\alpha_i\), the actual unchanged-normalizer
chart gives a unique retained prime \(B_i\), with
\[
\epsilon_{B_i}=1,\quad I_{p_i}(B_i,M_i)=1,\quad
e_{b_i}(\bar q_{B_i})=3,\quad \delta_{B_i}\ge3,
\quad (\rho_{b_i},\beta_{b_i},T_{i,B_i,b_i})=(2,0,0).
\]
The same prime may carry both marked points. For one or both marks on a
retained B, their contribution is counted in its genus-dependent RH sum;
no bound \(2k\le2\delta_B-2\) is asserted. The complete identity
\(\mu=\sum_{B\mid\Gamma_3}\epsilon_B\delta_B\) keeps every prime. Signed
\(a_B\), exceptional terms, and all other contact summands remain in their
source ledgers unchanged.

## Curve-only arbitrary-degree control

This control concerns rational maps only and makes no claim that a retained
actual prime has genus zero. Let \(\alpha_0\ne\alpha_1\) be the marked
values, \(p(u)=10u^3-15u^4+6u^5\), and for each \(n\ge6\) choose c so the
cubic coefficients at u=0 and u=1 do not cancel. Then
\[
q_n(u)=\alpha_0+(\alpha_1-\alpha_0)p(u)
                +c\,u^3(u-1)^3u^{n-6}
\]
has degree n, exact local index three over \(\alpha_0\) at 0 and
\(\alpha_1\) at 1, and pole fiber \(n[\infty]\). Its total RH defect is
\(2n-2\), and \(\varphi\circ q_n\) has degree \(4n\) and pole divisor
\(4n[\infty]\). Thus the curve-map pencil and marked-index data allow
arbitrary degree and concentrated poles.

The family also satisfies the reviewed scalar all-root ledger numerically:
at each root preimage set \(k_i=m_i-1,\rho=e-1,\beta=0,S=e m_i\). The
pointwise identity and summed contact/RH identities then hold; at the two
marked simple-root rows put the whole contact 3 in the \(M_i\) slot, with
\(I=1,T=0\). These assigned values are not source-divisor incidences. This
is not a finite normalizer, a polynomial Keller source, or an actual-prime
construction, so it gives no source-level genus or residue-degree bound.

## First remaining source-specific bridge

For the retained \(B_i\), one needs a genus/branch adapter derived from the
same original \(P,Q\) and full Jacobian: control the smooth completion of
the actual retained source curve, its points added at infinity, and the
divisor of the normalized parameter z there, while preserving all other
primes and contact terms. Equivalently, constrain \(g_{B_i}\) and the full
ramification partition of \(\bar q_{B_i}\) (including z=infinity) from the
actual source, not from a rational-map model. For every status, the complete
\(\epsilon_B\), signed \(a_B\), and exceptional divisor ledgers must remain
attached to the same prime.

**Nonclaims:** no retained-prime rationality or genus bound; no upper bound
on any actual \(\delta_B\), pole support, or pole indices; no actual
realization of \(q_n\); no m=9 exclusion or JC2 conclusion. This corrects
the scope error identified in the independent review
`../continuation-20260925/review-independent-luna-20260925/review.md`.
