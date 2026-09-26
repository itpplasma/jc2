# Two marked primes in one source boundary tree

24 September 2026. **SOURCE-TREE CONTROL; scoped no-go for cross-links.**
The actual boundary graph excludes a second path joining the two marked
prime-incidences, but it permits the two primes on separate branches. The
tree alone does not rule out the split ledger.

## Frozen claim and input boundary

Work at base `570518ba1380042ca20d526f0702443abc0bb823` with the 14
working-tree evidence hashes in `../source-pins.json`. All 14 hashes matched
at dispatch. The exact source-tree argument and its independent review are
the pinned `m9-source-incidence/result.md` and `review-luna-low/review.md`;
the complete two-slot curve profile and independent review are the pinned
`m9-split-prime/result.md` and `review-luna-max/review.md`.

Assume the reviewed split-chart completion by point blowups supported on the
source line at infinity. Its full reduced boundary graph \(G\) is a tree.
The actual primes \(M_0,M_1\) arise over the distinct smooth centers
\((t,s)=(0,0),(0,1)\) on \(E=(t=0)\). Before later blowups they are disjoint
and adjacent to \(E\); later smooth-point blowups add leaves and crossing
blowups subdivide edges. Thus the unique path \(\mathcal P\) from \(M_0\) to \(M_1\)
contains the strict transform of \(E\), possibly with subdivisions on either
side. At the generic point of \(E\), \((\operatorname{ord}_E(P),
\operatorname{ord}_E(Q))=(-2,-3)\); hence \(E\) is not a finite-normalizer
prime.

The two selected profile rows remain attached to **distinct** proposed
primes \(B_0,B_1\):

| Prime | Slot and marked root | \(\delta_B\) | \((m,k)\) | \((\rho,\beta)\) | Full marked contact |
|---|---|---:|---:|---:|---|
| \(B_0\) | \(q_0(u)=a+u^3,\ a\in Z_0\) simple; mark \(M_0\) | 3 | (1,0) | (2,0) | \(3=3I(C_{B_0},M_0)+T=3+0,\ I=1\) |
| \(B_1\) | \(q_1(v)=b+v^3,\ b\in Z_1\) simple; mark \(M_1\) | 3 | (1,0) | (2,0) | \(3=3I(C_{B_1},M_1)+T=3+0,\ I=1\) |

At each marked row \(e_b(q_B)=3\) and the pointwise source-Jacobian
identity is \(3(1-0)=2+1-0\). These are the selected rows only. All other
root fibers, contacts, and RH terms stay exactly as in the pinned split
profile; in particular the double \(Z_0\)-root has \((m,k)=(2,1)\), each
slot has its own complete fibers over both \(Z_0,Z_1\), and no terms are
transferred between \(B_0,B_1\). The complete per-slot RH ledger remains:

| Prime, index | \((K_i,\nu_i,\rho_i,\beta_i,R_i)\) | \((R_i^{out,fin},R^\infty)\) |
|---|---|---|
| \(B_0,0\) | (1,7,2,0,2) | (0,2) |
| \(B_0,1\) | (0,12,0,0,0) | (2,2) |
| \(B_1,0\) | (1,9,0,0,0) | (2,2) |
| \(B_1,1\) | (0,10,2,0,2) | (0,2) |

This task tests only whether the common source tree adds a restriction between
these two distinct marked primes.

## Tree lemma and proof

In any tree and for any path \(\mathcal P\), each connected component of \(G\setminus\mathcal P\)
attaches to at most one vertex of \(\mathcal P\). If it attached at two distinct
vertices, its internal path between the attachment points together with the
subpath of \(\mathcal P\) would be a cycle. In particular, if \(C_{B_0}\) and
\(C_{B_1}\) lie in branches off \(\mathcal P\) attached at \(M_0\) and \(M_1\), no
extra boundary vertex or path can join these branches. A direct edge
\(C_{B_0}C_{B_1}\), a common neighbor off \(\mathcal P\), or a chain of additional
vertices joining them would each give a second path between \(M_0\) and
\(M_1\), hence a cycle.

This is the full cross-branch consequence of the tree property. It does not
forbid the two separate incidences themselves. For example, start with the
path \(M_0-E-M_1\), then blow up a smooth point of \(M_0\) away from
\(M_0\cap E\), and likewise a smooth point of \(M_1\) away from
\(M_1\cap E\). The two exceptional curves \(D_0,D_1\) are distinct leaves
adjacent to their respective \(M_i\); the resulting graph

\[
D_0-M_0-E-M_1-D_1
\]

is still a tree. Any number of further blowups confined to either private
branch adds or subdivides vertices there without connecting the branches.
This is an abstract blowup-graph control, **not** a realization of either
leaf as a finite-normalizer prime over \(\Gamma_3\). The shared target label
\(\Gamma_3\) does not itself add a source-graph edge.

The placement of an actual \(C_{B_i}\) relative to \(\mathcal P\) is not classified
by the current incidence rows: a prime meeting \(M_i\) is a neighboring
vertex, and it could be on \(\mathcal P\) or in a branch off \(\mathcal P\). The tree argument
therefore supplies no contradiction even before choosing the separate-arm
control. It only prohibits extra connections that would close a cycle.

## Surviving conditional degree cost

The separately pinned and reviewed source-boundary adapter proves that if an
actual \(C_{B_i}\) meets \(M_i\), then its generic divisorial index satisfies
\(\epsilon_{B_i}\ge4\). This is a source-order statement; it is distinct
from the boundary-tree argument above. If both proposed slots are realized
by actual distinct primes, their separate residue degrees stay
\(\delta_{B_0}=\delta_{B_1}=3\), so the generic DVR degree formula gives
\[
\mu=\sum_{B\mid\Gamma_3}\epsilon_B\delta_B\ge
3\epsilon_{B_0}+3\epsilon_{B_1}\ge24.
\]
Every other prime over \(\Gamma_3\) contributes its own nonnegative term.
This is conditional on the two actual marked primes and does not contradict
the tree: the tree allows separate branches, while the adapter charges each
branch its own source-order cost. No source input supplies an upper bound
\(\mu<24\), so this remains a conditional restriction, not an exclusion.
The full nonmarked, retained, exceptional, and residual terms remain attached
to their own prime and indexed root as in the pinned split profile; none is
combined across \(B_0,B_1\).

## Result, first gap, and falsifier

**Scoped result.** For two distinct actual primes \(B_0,B_1\) with the
selected contacts, the boundary tree forbids an additional source-boundary
path connecting their two incidences when both lie on separate branches
off \(\mathcal P\). It permits disjoint private branches and supplies no across-prime
exclusion. There is no new forbidden cycle from the split profile itself.

**First missing source information.** Determine the actual final boundary
vertices \(C_{B_0},C_{B_1}\) and their positions relative to \(\mathcal P\), including
whether either is on \(\mathcal P\), and enumerate the actual generic-DVR primes over
\(\Gamma_3\) with each \((\epsilon_B,\delta_B)\). Then supply, separately
for every such prime, the complete root-by-root incidence ledger, including
all signed source coefficients and retained, missing, exceptional, and
residual terms. Neither the equation-level maps nor tree topology provides
those data.

**Falsifier for the no-cross-link claim.** An actual reviewed completion
whose full boundary dual graph has a cycle or whose two defining centers are
not distinct smooth points on the same \(E\) invalidates the graph premise.
An actual placement of two proposed primes on separate branches with no
second path confirms that the tree supplies no further obstruction. No
source realization, \(m=9\) exclusion, or unrestricted JC2 conclusion is
claimed.

## Provenance

- Dispatch/base pin: `570518ba1380042ca20d526f0702443abc0bb823`.
- Frozen working-tree inputs and SHA-256 values: `../source-pins.json`.
- Reviewed source tree and independent review: pinned
  `research/coord-20260924/queue/contact/m9-source-incidence/` files.
- Complete split profile and independent review: pinned
  `research/coord-20260924/queue/contact/m9-split-prime/` files.
- Conditional source-order adapter and independent review: pinned
  `research/coord-20260924/queue/contact/m9-split-primes-source-adapter/`
  files. Its \(\epsilon_B\ge4\) conclusion is used only conditionally as above.
