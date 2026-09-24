# m=9 all-root support after the split-profile exclusion

24 September 2026. **AUTHOR RESULT; no independent review.** This classifies
the source data still needed after the independently reviewed local-rings
result excludes the exact paired split profile. It does not realize an
alternative profile or exclude the m=9 carrier.

## Frozen source and inherited exclusions

Inputs and hashes are in `freeze.json`; `context.txt` is the capsule context.
The frozen checkout is `1ff40d382b9ffa295d94fac0f0531bd9b5b7d024`, equal to
the fetched `origin/main` at capture. The source remains the actual Keller
map (F=(P,Q):mathbb A^2_{x,y}\tomathbb A^2_{P,Q}), its finite normalizer

\[
 X=\mathbb A^2_{x,y}\hookrightarrow Y\xrightarrow{\pi}
 \mathbb A^2_{P,Q},\qquad J(P,Q)=1,
\]

and a common smooth completion with the full reduced SNC boundary. No target
curve is substituted for this source. In the reviewed m=9 frame,
\(g_0=H\), \(g_1=H+\kappa\), \(\kappa\ne0\), and
\(\varphi_i=g_i\circ\nu_3\) have root multiplicities
\[
 Z_0:(2,1,1),\quad Z_1:(1,1,1,1),\quad d_0=d_1=4.
\]
The sets are disjoint. The exact split ledger that marks one simple root of
each set by \(M_0,M_1\) is excluded by the reviewed local-rings result
(`PASS WITH SCOPE`). I use only that stated exclusion here; I do not extend
its proof to other rows.

## Exhaustive necessary incidence data

Let \(\mathcal P_3\) be **all** actual finite-normalizer primes over
\(\Gamma_3\), split into missing boundary primes
\(\mathcal B_3=\{B\in\mathcal P_3:B\subset Y\setminus X\}\) and retained
primes \(\mathcal R_3=\{B\in\mathcal P_3:B\subset X\}\). For each
\(B\in\mathcal P_3\), retain its actual normalization \(\widetilde B\),
finite residue map \(q_B:\widetilde B\to\widetilde\Gamma_3\), degree
\(\delta_B\), and every point \(b\) above each root \(\alpha\in Z_i\),
with ramification index \(e_b\). For every resolved component \(D\) of
the zero divisor of \(g_i\circ\pi\), record its actual category
\(D\in\{\mathrm{retained},\mathrm{missing},\mathrm{exceptional}\}\),
its full coefficient \(c_{i,D}=\operatorname{ord}_D(g_i\circ\pi)\), and
its local intersection \(I_b(C_B,D)\). The exact pointwise and per-prime
constraints are
\[
 \sum_{D\ni b}c_{i,D}I_b(C_B,D)=e_bm_i(\alpha),\qquad
 \sum_{\alpha\in Z_i}\sum_{b\mapsto\alpha}\sum_{D\ni b}
 c_{i,D}I_b(C_B,D)=\delta_Bd_i=4\delta_B.
\]
Equivalently, the three category totals at each \((i,B,b)\) are
nonnegative integers \((R_{i,B,b},M_{i,B,b},E_{i,B,b})\) satisfying
\[
 R_{i,B,b}+M_{i,B,b}+E_{i,B,b}=e_bm_i(\alpha),
\]
where each total is itself the sum of the full coefficient-times-
intersection terms in that category. This is an exhaustive numerical
partition of the possible support; it is necessary, not a source-realization
criterion. In particular it retains every component rather than assigning
the residual to a coefficient-one or coefficient-three divisor. The only
specified special coefficients are \(c_{0,M_0}=3\) and \(c_{1,M_1}=3\),
and they contribute only at actual intersections. The excluded exact split
ledger is removed from this family; the remaining actual incidence values
are not determined by the equations.

The source-form terms also stay complete wherever the reviewed boundary
identity applies, namely for \(B\in\mathcal B_3\). At every such point retain
\[
 \rho_b=\sum_{C\ne C_B}r_C I_b(C_B,C),
\]
over all actual boundary components on the common completion, with each
signed order \(r_C=\operatorname{ord}_C(dx\wedge dy)\) intact. Retain the
full residual branch intersection \(\beta_b\), the actual polar order
\(k_i(\alpha)\), finite nonroot ramification, and ramification at infinity.
The reviewed source-Jacobian identity on these missing boundary primes is
\[
 e_b(m_i(\alpha)-k_i(\alpha))=\rho_b+1-\beta_b,
\]
For every \(B\in\mathcal P_3\), take the smooth projective completion
\(\bar B\) of its actual normalization, let \(g_B\) be its genus, and extend
\(q_B\) to \(\bar q_B:\bar B\to\mathbb P^1\). The general
Riemann--Hurwitz sum is
\[
 \sum_{b\in\bar B}(e_b-1)=2g_B-2+2\delta_B.
\]
For missing boundary primes, the reviewed source-completion theorem gives
\(\widetilde B\simeq\mathbb P^1\), so \(g_B=0\) and the sum specializes
to \(2\delta_B-2\). No genus-zero claim is made for retained primes. These
constraints do not determine the category terms.

Finally, preserve the generic coefficient separately from pointwise
ramification. For each actual prime let
\[
 a_B=\operatorname{ord}_B(\pi^*f_{\Gamma_3})=\epsilon_B,
 \qquad
 \boxed{\mu=\sum_{B\in\mathcal P_3}a_B\delta_B}.
\]
This is the full DVR sum over every actual prime, both retained and missing.
For missing boundary primes the reviewed source-boundary order identity also
gives \(a_B=r_{C_B}+1\); no such boundary-order formula is asserted here for
retained primes. The generic coefficient \(a_B\) is not \(e_b(q_B)\); no
identity \(\sum_B\delta_B=3\) is available.
The conditional lower bound \(\mu\ge24\) applies only if the two distinct
degree-three marked primes are realized. It supplies no upper bound and does
not constrain the unmarked support by itself.

## Disposition and first gap

After excluding the exact marked split profile, the exhaustive admissible
bookkeeping consists of the root fibers above, arbitrary actual ramification
partitions for each \(q_B\) with the genus-dependent Riemann--Hurwitz sum,
and category partitions of each contact mass
\(e_bm_i(\alpha)\), subject jointly to the full-divisor identities for every
prime, the reviewed source-Jacobian identity on missing boundary primes, the
Riemann--Hurwitz sums, and the all-prime DVR sum. Current
evidence supplies no further source-valid restriction that selects or
eliminates those retained/missing/exceptional allocations. The equation-level
degree-three profile in the all-root ledger is not a counterexample: it has
no Keller source or actual component incidence table, and its two marked
rows are now excluded.

**First gap / falsifier:** produce the complete incidence table from this same
\((F,Y,\pi,S)\): all \(B\in\mathcal B_3\), the maps \(q_B\), every root
preimage and \(e_b\), all \((c_{i,D},I_b(C_B,D))\) split by the three
component categories, the signed \(r_C\) terms in \(\rho_b\), \(\beta_b\),
\(k_i\), nonroot and infinity ramification, and every \(a_B\delta_B\) in
\(\mu\). A source-valid table satisfying these constraints after removing
the exact split rows would refute universal exclusion; a proved constraint
on these actual incidences that makes every remaining table impossible would
exclude this residual. Neither is present in the frozen evidence.

Scope remains the distinct-image literal m=9 source sector. There is no
all-root triplicity, m=9 exclusion, or unrestricted JC2 conclusion here.
