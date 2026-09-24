# M9 split residue-map extension classification

24 September 2026. **BLOCKED AT ACTUAL-SOURCE INCIDENCE; no extension or
nonextension theorem.** The pinned evidence classifies the degree-three maps
only as curve-ledger candidates. It rules out placing both marked rows on
one actual normalizer prime, but does not distinguish either one-mark slot
from an actual prime over \(\Gamma_3\).

## Frozen setup and scope

Use the reviewed m=9 frame
\[
H=y^2-x(x-3/4)^2,\quad \kappa=1/16,\quad
\nu_3(z)=(z^2,z^3+z),\quad
\varphi_0=\tfrac7{16}z^2(8z^2+1),\quad \varphi_1=\varphi_0+\tfrac1{16}.
\]
Thus \(d_0=d_1=4\), \(Z_0\) has multiplicities \((2,1,1)\), \(Z_1\)
has four simple roots, and the sets are disjoint. Every selected branch is
smooth, so retain \((m,k)=(1,0)\) at each simple root and \((2,1)\) at
the double root.

The equation ledger gives two separate degree-three maps
\[
q_0(u)=a+u^3,\qquad q_1(v)=b+v^3,
\]
where \(a\) is a chosen simple root in \(Z_0\), \(b\in Z_1\). Each map
has a complete fiber over every finite root (it does not partition the
roots), total ramification \(4=2\cdot3-2\), and one assigned marked
simple-root row: \(q_0\) at \(a\) with \(M_0\), \(q_1\) at \(b\) with
\(M_1\). Their degrees \(3\) are degrees of abstract curve maps. They
become actual residue degrees \(\delta_B=3\) only under the unproved
identification of a slot with an actual prime \(B\).

All pinned inputs were checked against the SHA-256 values in
`source-pins.json`; the base is exactly
`570518ba1380042ca20d526f0702443abc0bb823`.

## What the source equations require

For an actual prime \(B\) over \(\Gamma_3\), write
\(q_B:\widetilde B\to\widetilde\Gamma_3\), \(\delta_B=\deg q_B\), and
\(e_b=e_b(q_B)\). On the pinned same-source completion
\(\widetilde B\simeq\mathbb P^1\). At every root \(\alpha\) and every
\(b\mapsto\alpha\), the reviewed unchanged-Jacobian and full-divisor
identities are
\[
e_b(m_i(\alpha)-k_i(\alpha))=\rho_b+1-\beta_b,
\qquad
e_bm_i(\alpha)=\sum_{D\ni b}c_{i,D}I_b(C_B,D).
\]
Here \(\rho_b\) retains every boundary component contributing to the form
order, \(\beta_b\) retains the full residual intersection, and the second
sum retains every retained-source, missing, and exceptional divisor \(D\),
with its coefficient \(c_{i,D}\) and local intersection. In particular
\(T_b\), when the known \(M_i\) term is split off, is the full sum of all
the other terms; no term is set to zero by ledger convention.

At either assigned marked simple-root incidence the actual equations force
\[
e_b=3,\quad \rho_b=2,\quad \beta_b=0,\quad T_b=0,\quad
I_b(C_B,M_i)=1,
\]
so the entire local contact is \(3=3I_b(C_B,M_i)+T_b\). This is
conditional on the incidence. The known source-tree result excludes both
marks on one \(B\); the split ledger avoids that pairing by assigning one
mark to each of two slots. No across-prime prohibition is pinned.

The generic divisorial valuation must also be kept separate from residue
ramification. Put
\[
r_{C_B}=\operatorname{ord}_{C_B}(dx\wedge dy),\qquad
a_B=\operatorname{ord}_B(\pi^*f_{\Gamma_3})=r_{C_B}+1=\epsilon_B.
\]
The source-boundary adapter proves conditionally that if an actual \(B\)
meets either \(M_i\), then \(r_{C_B}\ge3\), hence \(a_B=\epsilon_B\ge4\).
It does not identify such a prime or determine its exact signed form order.
For two distinct actual primes carrying the two marked rows, the generic-DVR
degree formula would give
\[
\mu=\sum_{B\mid\Gamma_3}\epsilon_B\delta_B
\ \ge\ 4\cdot3+4\cdot3=24,
\]
with every other prime's \((\epsilon_B,\delta_B)\) term retained and
nonnegative. This conditional lower bound neither proves admission nor gives
the missing upper bound \(\mu<24\).

## Classification of the two slots

| Curve slot | Assigned mark | Curve data | If realized by an actual \(B\) | Status from pinned source data |
|---|---|---|---|---|
| \(q_0(u)=a+u^3\) | simple \(a\in Z_0\), \(M_0\) | \(\delta=3\); index 3 at \(a\) and infinity; other finite roots unramified | actual \(\delta_B=3\), marked \(e_b=3\), \(\beta_b=T_b=0\), and \(a_B=\epsilon_B\ge4\) | not ruled out individually; no actual extension certificate |
| \(q_1(v)=b+v^3\) | simple \(b\in Z_1\), \(M_1\) | \(\delta=3\); index 3 at \(b\) and infinity; other finite roots unramified | actual \(\delta_B=3\), marked \(e_b=3\), \(\beta_b=T_b=0\), and \(a_B=\epsilon_B\ge4\) | not ruled out individually; no actual extension certificate |

The one-mark source identities and the rational-map RH budget are compatible
for each slot by itself. The pinned controls therefore leave both candidate
maps individually undetermined: neither is shown to extend, and neither is
excluded. The exact split ledger assigning both to distinct primes is also
undetermined; if it were realized, its two generic-prime terms alone force
\(\mu\ge24\). Do not replace this conditional statement by an assertion
that the ledger supplies actual primes.

The complete assigned root ledger is retained below. “Number; \(e\)” gives
the number of preimages in that fiber and the index at each; \(S=em\) is
the full contact at each point. Every \(T\) is the sum over all pullback
components except the displayed \(M_i\), including any retained-source,
other missing, and exceptional components.

| Slot and fiber | Number; \(e\) | \((m,k)\) | \((\rho,\beta)\) | Full contact at each preimage |
|---|---:|---:|---:|---|
| \(B_0\), marked simple \(a\in Z_0\), on \(M_0\) | 1; 3 | (1,0) | (2,0) | \(3=3I(M_0)+T=3+0\), \(I=1\) |
| \(B_0\), other simple root in \(Z_0\) | 3; 1 | (1,0) | (0,0) | \(1=T\) |
| \(B_0\), double root in \(Z_0\) | 3; 1 | (2,1) | (0,0) | \(2=T\) |
| \(B_0\), each of four roots in \(Z_1\) | 3; 1 | (1,0) | (0,0) | \(1=T\) |
| \(B_1\), each of two simple roots in \(Z_0\) | 3; 1 | (1,0) | (0,0) | \(1=T\) |
| \(B_1\), double root in \(Z_0\) | 3; 1 | (2,1) | (0,0) | \(2=T\) |
| \(B_1\), marked simple \(b\in Z_1\), on \(M_1\) | 1; 3 | (1,0) | (2,0) | \(3=3I(M_1)+T=3+0\), \(I=1\) |
| \(B_1\), each of other three roots in \(Z_1\) | 3; 1 | (1,0) | (0,0) | \(1=T\) |

These \(\rho,\beta,T\) values outside the two marked rows are
curve-ledger assignments, not actual source intersections. For each slot and
each index, the full contact sum is \(12=\delta d_i\), with \(d_i=4\)
and assigned \(\delta=3\). All roots and multiplicities are present.
The maps have ramification 2 over the selected finite root, 2 over infinity,
and 0 at other finite values; each full RH total is 4. No root, divisor, or
ramification contribution is pooled between \(B_0\) and \(B_1\).

## Extension certificate needed; first actual-source gap

To classify extension, a source certificate must identify the actual generic
DVR decomposition above \(\Gamma_3\): every prime \(B\), its
\((\delta_B,\epsilon_B)\), the signed \(a_B=r_{C_B}+1\), and which
strict transforms meet \(M_0,M_1\). For each such \(B\), it must give the
actual root fibers and ramification indices, satisfy full RH including
finite nonroot values and points over infinity, and provide the complete
component-resolved restriction at every root: \(k_i(\alpha)\), \(\rho_b\),
\(\beta_b\), every \(c_{i,D}I_b(C_B,D)\), and the split \(M_i\)/\(T_b\)
where applicable. The actual total must satisfy
\(\delta_Bd_i=\sum_{\alpha,b,D}c_{i,D}I_b(C_B,D)\) separately for every
prime and index. Retained-source and exceptional terms cannot be omitted or
transferred between primes.

The first unsupported step is identifying either abstract slot's domain with
the normalization of an actual prime while supplying that full source
incidence table. Matching degree, branch value, or RH totals does not supply
that identification. The conditional \(\mu\ge24\) lower bound is useful
only after two distinct marked primes have been certified; a separate
source-valid upper bound is then needed for contradiction. **Disposition:**
both slots remain curve-level candidates; actual extension classification is
open. No m=9 exclusion or JC2 conclusion follows.
