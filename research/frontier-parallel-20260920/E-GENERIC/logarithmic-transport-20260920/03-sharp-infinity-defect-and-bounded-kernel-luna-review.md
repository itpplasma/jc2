# Luna review: sharp infinity defect and bounded kernel

20 September 2026. **INDEPENDENT-PASS-WITH-SCOPE.**
Reviewed against author note 03 on the actual generic-curve setup.

## Passed statements

Let \(k=\mathbf C(t)\), \(q\) be the generic fibre coordinate, and use the
complete divisor spaces \(\mathcal F,\mathcal A\) with
\[
K_q=\operatorname{div}(dq)=Z-E-S.
\]
The unnormalised Hamiltonian cannot preserve a nonzero finite-dimensional
\(k\)-space: its commutator with multiplication by \(t\) is
\(\Delta_q\), nonconstant in \(q\). Zeroth-order terms and nonzero base
scalars do not change this obstruction.

For the normalized lift
\[
\nabla_c=D_0+D_q(c\,\cdot),
\]
the local Laurent calculation, including the \((r,m)=(3,1)\) resonance, gives
\[
\nabla_c(\mathcal F)\subseteq\mathcal F
\quad\Longleftrightarrow\quad
\deg_q c\le1
\]
under the note's complete-divisor, genus and retained-finite-ramification
hypotheses. The Riemann--Roch jet-surjectivity bound and the resonance repair
are valid.

The residue projection has the stated sign:
\[
\Lambda(f)=\sum_{p\mid\infty}\operatorname{Res}_p(q\nabla_cf\,dq)
=-\sum_{p\mid\infty}\operatorname{Res}_p(cf\,dq).
\]
A nonzero infinity defect can lie in the kernel of this scalar projection.
The odd hyperelliptic control explicitly realizes \(\beta_c\ne0\) with
\(\Lambda=0\), so raw normalized failure cannot be promoted to a scalar
contradiction.

## Scope boundary

The packet proves a complete generic-curve obstruction/criterion, not that an
actual polynomial Keller source supplies a regular lift, bounded correction,
or nonzero scalar residue. Genus \(0/1\), incomplete boundary strata, and
source-global production of the required \(c\) remain outside scope.

## First unsupported implication

\[
\boxed{\text{infinity defect or }\beta_c\ne0
\Longrightarrow \text{nonzero }\Lambda\text{ or a bounded-E contradiction
for the actual polynomial Keller source}.}
\]

Finite replays required: the RR jet bound and resonance, the residue sign,
the odd-sector dimension/indefinite correction, and the \(n=5\) control.

No JC2 closure follows.
