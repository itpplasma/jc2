# Same-source map for a retained index-three, residue-two component

**Disposition: uniform conditional narrowing; no R4/R6/R7 parent is closed.**
For every original plane Keller pair that actually has an index-three missing
normalizer component of residue degree two, the component's residue map and
all of its finite branch marks are forced, independent of the field degree
and of the polynomial degrees. This reconstructs the component on that one
source. It does not construct a Keller pair or complete the markings of the
rest of its carrier.

## Carrier and component map

Fix one actual Keller pair `F=(P,Q)∈ℂ[x,y]^2`, with
\(J_F=\kappa\in\mathbb C^*\). Put
\(R=\mathbb C[P,Q]\subset S=\mathbb C[x,y]\),
\(K=\operatorname{Frac}(R)\), \(L=\operatorname{Frac}(S)\),
\(\mu=[L:K]\), and let \(A\) be the integral closure of \(R\) in \(L\).
The finite normalization \(Y=\operatorname{Spec}(A)\) contains the original
plane \(U=\operatorname{Spec}(S)\) as the Zariski-main open image. Write
\(M=Y\setminus U\), \(\pi:Y\to\operatorname{Spec}(R)\), and
\(D=(\pi(M))_{\rm red}\). For each actual component \(E_j\subset M\), retain
the maps
\[
 E_j\simeq\mathbb A^1\xrightarrow{\psi_j}D_j^\nu\simeq\mathbb A^1
       \xrightarrow{\eta_j}D_j,
 \qquad e_j=\text{divisorial index},\quad
 f_j=\deg\psi_j.
\]
Here “actual” means these are the components and residue maps on this same
normalization, not labels assigned to an abstract cover.

Suppose one such actual component (E) has \(e=3,f=2\). The uniform C3
argument gives the following complete map on its affine normalizations, after
affine coordinates on those two lines:
\[
                      \psi(t)=t^2.
\]
Let \(q_0=0\) be its unique finite critical value. For every finite
\(q\ne q_0\), the fibre has the two distinct actual boundary points
\(t=\pm\sqrt q\), each with local residue degree \(k=1\). Over \(q_0\)
there is one point \(t=0\), with local residue degree \(k=2\). The selected
plane branch at \(\eta(q_0)\) has one Puiseux pair \((m_0,2m_0-1)\), with
\(m_0\ge2\), and its pointwise data are
\[
 k(0)=2,\qquad \ell(0)=4m_0,\qquad b(0)=\ell-3k=4m_0-6.
\]

For \(q\ne q_0\), the two points select the same intrinsic analytic branch
of \(D\) at \(\eta(q)\). Their corrections agree; call the common value
\(\beta(q)\). The complete finite mark on this component is
\[
\begin{array}{c|c|c|c|c}
q & \#\psi^{-1}(q) & k\text{ at each point}& b\text{ at each point}&
\ell\text{ at each point}\\ \hline
q_0 & 1 & 2 & 4m_0-6 & 4m_0\\
q\ne q_0 & 2 & 1 & \beta(q) & 3+\beta(q)
\end{array}
\]
The row is keyed by the individual normalization point \(q\) and its selected
branch. If different normalization points map to the same plane point, their
branch marks remain distinct.
Here \(b\) counts the retained source sheets approaching that actual missing
point along its selected target branch; it is not a count of another
boundary component. The intrinsic branch alternatives in C3 give
\(\beta(q)=0\) for a smooth branch, \(2m-2\) for first characteristic
exponent \(2m+1\), and \(2m-3\) for first characteristic exponent
\(2m-2\). Later characteristic pairs in the last case do not change this
mark. Only finitely many \(q\) have nonzero \(\beta(q)\).

The projective completion of this residue cover is also fixed:
\(\bar\psi:\mathbb P^1\to\mathbb P^1\) is the degree-two map
\([T:S]\mapsto[T^2:S^2]\). In addition to the one finite simple branch
point \(q_0\), it has one point over \(q=\infty\), of local degree two.
This infinity ramification is part of the completed residue-cover map, but
it is not a finite \(t\)-term in the boundary budget. It does not determine
the plane branch's full infinity germ or the other components' infinity
marks.

This description is uniform in \(\mu\). The component contributes exactly
\[
  3f+\sum_{t\in E}b(t)
     =6+(4m_0-6)+2\sum_{q\ne q_0}\beta(q)
     =4m_0+2\sum_{q\ne q_0}\beta(q)\ge8
\]
to the fixed whole-boundary budget
\(\mu=1+\sum_j e_jf_j+\sum_j\sum_{t\in E_j}b_j(t)\). C3's separate
single-component argument then yields \(\mu\ge11\). The number 11 is a
lower bound, not a source realization or a degree cutoff.

## Marks on the same image curve and what remains unmarked

If \(D\) carries this component, every other actual \(e=3,f=2\) component
over the same \(D\) has the same intrinsic critical value \(q_0\). Every
actual \(e=3,f=1\) component over \(D\) is an isomorphism on normalizations;
its unique singular point lies over \(q_0\), and it is smooth elsewhere.
Writing \(d_3(D)=\sum_{j:D_j=D,e_j=3}f_j\), the C3 same-image calculation
therefore gives the exact aggregate mark
\[
 \sum_{j:D_j=D,e_j=3}\left(3f_j+\sum_{t\in E_j}b_j(t)\right)
       =d_3(D)\left(2m_0+\sum_{q\ne q_0}\beta(q)\right)
       \ge4d_3(D).
\]
This preserves the common target branch and the fact that the marks belong
to one source. It does not classify components over other image curves,
components of index \(e\ne3\) over this \(D\), or the complete retained
sheet action. Those must remain separate entries in the same \((Y,M,\pi)\)
ledger; they cannot be filled by importing another control.

C3 is conditional on an actual source; it does not construct one. Its
finite polynomial models in §7 are expressly non-Keller, so this result does
not infer a Keller realization from a degree-eleven numerical contract.
Pinned FA/12 §2 labels R4 \(f=2\) “inside R6/R7”; I use that only to preserve
the overlap as an open transfer question. The C3 component record by itself
fixes none of this same \(F\)'s infinity type, intrinsic excess, depth,
protected-rigid/cable data, complete support/intersections, active and
retained marks, or common based generation/action.

## Exact residual and next test

The reconstructed residue map closes the per-component \((e,f)=(3,2)\)
contract for every actual source to which C3 applies. It does **not** close
\(\texttt{COVERING\_R4\_RESIDUAL}\): the residual is the source-level
existence/compatibility of the remaining full-carrier marks and the absence
of a same-source named exclusion that consumes this exact carrier. Neither a residue-one
conclusion from coprime irreducibility nor a bounded-degree argument is used.

**Consumer:** `COVERING_R4_RESIDUAL`.

**Next test:** on one unchanged actual \(F\), produce \((A,\pi,U,M,D)\) and
list every missing component over every image curve with its actual
\((e_j,f_j,\psi_j)\), projective infinity point, finite \((k_j,\ell_j,b_j)\)
marks, and selected analytic branches; retain the complete retained-sheet
and support markings. On that same record, fill the infinity type, intrinsic
\(I\), depth/protected-rigid/cable clauses needed by the named R6 adapters
and all support/end/intersection/active/based-action clauses needed by the
R7 adapters. Test each reviewed consumer clause on this one record and name
the first failed or unproved clause. A degree-eleven contract from a
different packet is not a substitute for this source record.

**Source scope:** the universal conditional map and same-image formula are
the stated C3 results in `docs/cubic-ramification-and-residue-cover-bound.md`
§§5–6, using the pointwise boundary marks in
`docs/normalization-boundary-budget.md` §§1,5 and the notation-transfer rule
in `docs/agent/mathematical-contract.md`. The historical overlap label is
pinned to `c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7`:
`research/final-assembly-20260921/12-coverage-refresh-20260923e.md`, §2.
C3 and its banked inputs remain author-proof pending independent review;
this artifact is not a fresh review or promotion and proves no R6/R7 transfer.
