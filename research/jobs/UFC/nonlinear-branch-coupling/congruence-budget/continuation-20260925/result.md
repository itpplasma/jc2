# Congruence budget from the integral vertical-column system

25 September 2026. **EXACT ARITHMETIC CRITERION WITH SCOPE; no UFC_SIGN conclusion.**

## Frontier packet

- **Terminal claim:** the graph target is to exclude or realize positive gradient-ideal order on a target-polar divisor of an actual Keller source.
- **Carrier:** one actual polynomial Keller pair, one smooth projective resolution of its \(P\)-pencil that is an isomorphism over the same \(\mathbb A^2\), and one fixed finite fibre \(F_p\).
- **Established:** the complete component equations (VS), branch contact split, and componentwise (RH-p) from the reviewed UFC specialization packets.
- **First gap:** the reviewed left-kernel result eliminates vertical coefficients over \(\mathbb Q\); it leaves integer-lattice consequences open.
- **Falsifier:** for the proposed sign route, an actual-source audit showing the torsion conditions impose no restriction on the marked profile. An integer solution violating (SNF) would refute the arithmetic criterion itself.
- **Forbidden transfer:** a matrix-only fibre graph is not a polynomial Keller source; an integral congruence alone is not a bound on a positive coefficient.
- **Check:** derive the full integer image criterion, then exhibit the distinction between its rational and torsion parts without claiming source realization.

## Exact source-side criterion

Fix an actual Keller pair \(F=(P,Q)\), a smooth projective \(X\to\mathbb P^1_P\) on which the complete relative-canonical identity holds, and a finite value \(p\). Write the entire fibre support as \(\mathscr C_p=\mathcal A_p\sqcup\mathcal V_p\), retaining every affine-fibre closure \(A\) and every boundary component \(V\). Let \(\mathcal D\) be all finite-valued horizontal divisors and \(\mathcal E\) all horizontal \(Q\)-poles. For each \(C\in\mathscr C_p\), put

\[
 H_C=\sum_{D\in\mathcal D} k_D(D\cdot C)
       -\sum_{E\in\mathcal E}(q_E+1)(E\cdot C),\qquad
 s_C=2p_a(C)-2-C^2,\qquad b_C=s_C-H_C.
\]

The reviewed component identity (VS) is exactly

\[
 b_C=\sum_{V\in\mathcal V_p}c_V(V\cdot C).
\]

Each \(c_V=\operatorname{ord}_V(\eta)\) is an integer: it is a coefficient of the divisor of a rational section of the relative dualizing line. Define the integer matrix \(M\in\mathbb Z^{|\mathscr C_p|\times|\mathcal V_p|}\) by \(M_{C,V}=C\cdot V\). Thus every actual source satisfies \(b=M c\) with \(c\in\mathbb Z^{|\mathcal V_p|}\), or equivalently \(b\in M\mathbb Z^{|\mathcal V_p|}\).

Take a Smith normal form

\[
 U M W=\operatorname{diag}(\sigma_1,\ldots,\sigma_\rho,0),
 \quad U\in\mathrm{GL}_{|\mathscr C_p|}(\mathbb Z),\quad
 W\in\mathrm{GL}_{|\mathcal V_p|}(\mathbb Z),
\]

with \(\sigma_i>0\), \(\sigma_i\mid\sigma_{i+1}\), and \(\rho=\operatorname{rank}M\). Then the complete necessary-and-sufficient criterion for an **integer solution of (VS)** is

\[
 \boxed{\ (Ub)_i\equiv0\pmod{\sigma_i}\quad(1\le i\le\rho),
 \qquad (Ub)_i=0\quad(i>\rho).\ }
\tag{SNF}
\]

The zero rows are exactly the rational left-kernel equalities already computed in the vertical-left-kernel packet. The divisibility rows are its missing torsion part: they say that \(b\) lies in the integral column lattice, not merely its rational span. This criterion is exact for the vertical component equations on this fixed model. It is not sufficient to realize the remaining data by a Keller source.

## Ramification and marked-contact form

For each \(A\in\mathcal A_p\), let \(g_A\) be the genus of its normalization, \(\delta_A=p_a(A)-g_A\), \(d_A=\deg(Q|_{\widetilde A})\), and \(r_A=\#(Q|_{\widetilde A})^{-1}(\infty)\). By (RH-p), its finite-\(Q\) ramification total is \(R_A=d_A+r_A+2g_A-2\). Hence

\[
 b_A=(R_A-d_A-r_A+2\delta_A-A^2)
 -\sum_D k_D(D\cdot A)+\sum_E(q_E+1)(E\cdot A).
\]

This writes the Smith congruences in terms of the actual component ramification and the complete horizontal incidence. If a finite-valued \(D_0\) is marked, separate its term: \(D_0\cdot C=\sum_{b:P|_{D_0}(b)=p}\iota_b(C)\), with every normalized branch retained. For \(1\le i\le\rho\), the corresponding congruence has the form

\[
 \sigma_i\mid T_i-k_{D_0}a_i,\qquad
 a_i=\sum_{b:P|_{D_0}(b)=p}\sum_{C\in\mathscr C_p}U_{iC}\,\iota_b(C),
\]

where \(H_C^{\ne D_0}=H_C-k_{D_0}(D_0\cdot C)\) and \(T_i=\sum_C U_{iC}(s_C-H_C^{\ne D_0})\) retain every other finite-valued horizontal and every pole. Thus the exact arithmetic obstruction can restrict \(k_{D_0}\) to residue classes, or make a proposed local incidence profile impossible when the divisibility fails. No intersection, pole, vertical, or branch term is dropped.

## Falsifying control: rational elimination misses torsion

As a matrix-only illustration, use component order \((A,V_1,V_2)\) and intersection matrix

\[
 G=\begin{pmatrix}-2&2&0\\2&-3&1\\0&1&-1\end{pmatrix},
 \qquad m=(1,1,1).
\]

It satisfies \(Gm=0\). Its vertical columns are

\[
 M=G_{*,\{V_1,V_2\}}=
 \begin{pmatrix}2&0\\-3&1\\1&-1\end{pmatrix}.
\]

The gcd of its entries is \(1\), and the gcd of its \(2\times2\) minors is \(2\), so its Smith factors are \((1,2)\). Rational elimination gives only \(b_A+b_{V_1}+b_{V_2}=0\). Integral solvability adds \(b_A\equiv0\pmod2\): indeed \(b_A=2c_1\), \(b_{V_1}=-3c_1+c_2\), and \(b_{V_2}=c_1-c_2\). These divisibility and equality conditions are sufficient as well, by setting \(c_1=b_A/2\) and \(c_2=c_1-b_{V_2}\). The integer vector \(b=(1,-1,0)\) satisfies the rational equality and has rational solution \(c=(1/2,1/2)\), but has no integer solution.

This only demonstrates that the rational projection can miss a genuine lattice condition. The graph and \(b\) are not asserted to arise from a compactified Keller pair or from its \(H_C\); the example is not source evidence or a hostile source counterexample. The reviewed rational full-\(J\) specialization in `research/coord-20260924/queue/ufc/vertical-specialization/falsifier/result.md` has an empty vertical vector, so it cannot test torsion.

## Disposition and first failure bridge

**Result:** (SNF) gives every congruence consequence of integer solvability for the complete vertical-column system on one fixed fibre. It sharpens the rational left-kernel scope without claiming an actual-source sign restriction.

The next bridge would be from the Smith data and the full vector \(b\) of one actual critical fibre to an incompatibility or uniform bound for \(k_{D_0}>0\). This continuation supplies no source-valid fibre with nontrivial Smith torsion and all horizontal, pole, branch, and vertical data. Even a congruence \(a k_{D_0}\equiv t\pmod n\) by itself leaves an unbounded arithmetic progression whenever it is solvable. Therefore no source exclusion, positive-gradient sign theorem, or JC2 conclusion follows. All congruences are for the stated model and may change under boundary blowups.

Closest controls are the independently reviewed rational left-kernel projection (which leaves integer lattices open), the reviewed (VS)/(RH-p) source identities, and the branchwise contact adapter. No fresh independent review is claimed for this continuation, and no authoritative status or plan is changed.
