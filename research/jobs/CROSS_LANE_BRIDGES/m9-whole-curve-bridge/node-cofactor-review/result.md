# Fresh L2 next-test: divisor/Riemann–Hurwitz budget

**Verdict: scoped no-go.** Taking the divisor of the already verified cofactor differential and combining it with Riemann–Hurwitz produces the complete cofactor budget, with every omitted finite and infinite place retained. The result is exactly the diagonal-free row/column identity in L2; it yields no forbidden retained-factor edge or incompatible budget.

Fix one actual factor \(B_i\), write \(n=n_i\), \(g=g(\bar B_i)\), \(\Delta=D_i(+i)+D_i(-i)\), and \(N_{ii}\) for its self-nodes. On its normalization,

\[
\operatorname{div}(C_i)=\operatorname{div}(\eta_i)+\operatorname{div}(z^2+1)-\operatorname{div}(dz),
\qquad \eta_i=dx/(h_i)_y.
\]

This is an equality of divisors on the full projective completion, so it includes omitted points above every finite \(z\)-value and infinity. The affine divisor of \(\eta_i\) has one simple pole on each branch of each self-node and no other zeros or poles: at a smooth affine point the curve parameter is étale and \(\eta_i\) is a local unit. Thus its omitted order sum is \(2g-2+2N_{ii}\).

Set \(\lambda=\operatorname{div}(z^2+1)-\operatorname{div}(dz)\). Its total degree is \(2-2g\). On retained affine points, \(z\) is étale; \(\lambda\) has order one at each retained point over \(+i\) or \(-i\), and order zero elsewhere. There are \(n-D_i(+i)\) and \(n-D_i(-i)\) such points, respectively. Consequently the sum of \(\lambda\) over *all omitted places*, including finite omissions, is

\[
2-2g-2n+\Delta.
\]

Adding the omitted orders in the divisor equality gives

\[
\sum_{b\notin B_i^\nu}\operatorname{ord}_b(C_i)
   =2N_{ii}-2n+\Delta,
\qquad
\deg\operatorname{div}_{\rm aff}(C_i)=2n-2N_{ii}-\Delta.
\]

By the actual incidence margins, this last quantity is also

\[
\sum_{j\ne i}(N_{ij}+N_{ji})
=(n-D_i(+i))+(n-D_i(-i))-2N_{ii}.
\]

The diagonal self-node contribution cancels exactly, as required. The equality remains valid when \(B_i\) contains both branches of a self-node; those branches contribute two poles of \(\eta_i\), while that node contributes no affine cofactor zero.

This computation checks the candidate complete-budget route and closes it as a no-go: genus and the differential divisor eliminate each other, leaving only the existing complete margins. The remaining budget depends on actual omissions and the diagonal self-node count; no further relation on the off-diagonal \(N_{ij}\) is forced. Missing-prime separation still gives no restriction on retained crossings. No m9 exclusion follows.

Review base: `cad573c12911ab688aa21afc9cea734e9539237a`. This is a fresh divisor/Riemann–Hurwitz reduction, not a repeat of the L2 node census; it establishes no independent source theorem.
