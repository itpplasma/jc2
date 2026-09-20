# Luna review: trace-dual determinant counting candidate

2026-09-20. **PASS-WITH-SCOPE after correction.** The queue candidate is
useful finite-normalizer bookkeeping, not a new obstruction.

For finite \(q:Y\to\mathbf A^2\) with \(Y\) normal and finite degree \(d\),
\(E=q_*\mathcal O_Y\) is finite torsion-free/reflexive over the regular target
surface and hence free. The trace-dual inclusion has a determinant
\(\delta_F\). At a generic smooth point \(c\) of a target divisor, over
\(\mathbf C\),
\[
v_c(\delta_F)=\sum_{P\mid c} f_P(e_P-1),
\qquad
d=\#F^{-1}(c)+\sum_{\mathrm{missing}\ P}e_P.
\]
For retained points \(e_P=1\), so the valid identity is
\[
d=\#F^{-1}(c)+v_c(\delta_F)+m(c)
\]
when the residue fields are geometric.

The candidate's stronger claims are false without an extra hypothesis:
\[
\#F^{-1}(c)+2m(c)\le d
\]
requires every missing branch to have \(e_P\ge2\), and
\(V(\delta_F)=S\) requires every missing divisor to be ramified. An omitted
unramified branch with \(e_P=1\) contributes to \(m(c)\) but not to the
different. The \(\mu_2\) slice checks only the ramified case.

## First unsupported implication

\[
\boxed{\text{missing/nonproper branch}\Longrightarrow e_P\ge2.}
\]
No such implication is established by the packet. The corrected identity is
degree/different bookkeeping, not an independent M1 restriction or JC2
closure. Localized \(B_*\) is outside the finite-normalizer hypotheses.
