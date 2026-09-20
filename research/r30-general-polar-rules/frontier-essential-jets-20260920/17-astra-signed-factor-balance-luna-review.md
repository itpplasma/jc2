# Luna review: signed factor and infinity balance

20 September 2026. **FAIL WITH SCOPE.** Reviewed against main@97564b31;
candidate digest before repair:
cf94f6b5dc42b98c2c3a56b26f43573eae26b1f17adb4df154d15186599a3eb8.
The repair is recorded in the companion author note.

## Passed core

At a generic smooth point of the nonconstant boundary image \(D\), choose
\(\ell\) with \(d\ell|_D\ne0\) and \(J(h,\ell)|_D\ne0\). If
\[
h(P,Q)=s^e u,\qquad u|_E\ne0,
\]
then
\[
d(h(P,Q))\wedge d(\ell(P,Q))
=J(h,\ell)(P,Q)\,dx\wedge dy.
\]
The left side has order \(e-1\), while the reviewed canonical divisor gives
order \(3\) on the right. Hence \(e=4\) generically.

The generic pullback of the reduced divisor \(D\) is squarefree in
\(\mathbf C[x,y]\): \(J(P,Q)=1\) makes \(F|_{\mathbf A^2}\) étale, so every
divisorial component over the generic smooth point has multiplicity one.
Thus the factorization and valuation sum
\[
h(P,Q)=c\prod_i\rho_i,\qquad
\sum_i\nu_E(\rho_i)=4
\]
are valid at this scoped surface endpoint.

## Failed statement and repair

The displayed divisor-class equation (A') was not certified as originally
written. A smooth completion \(\overline Y\) was not specified, \([E]\) should
be the class of its closure, and an “infinity pole divisor” omits possible
zeros at infinity. Moreover, effective closures of the \(\rho_i\)-zero curves
do not encode their signed valuations along the interior divisor \(E\).

The safe formulation is the principal-divisor identity for \(f=h(P,Q)\) on a
chosen smooth completion, with
\[
D_\infty^{\rm sgn}(f)
=-\operatorname{div}_{\overline Y}(f)|_{\overline Y\setminus Y}
\]
a fully signed boundary term. This is the repair made in the author note.
It preserves the order-four and squarefree lemma but does not produce a
non-realizability theorem.

## Exact first unsupported implication

\[
\boxed{\text{No signed factor/conductor/infinity realization satisfying the
order-four factor sum can occur on one polynomial source.}}
\]

Nothing in this review proves that bridge. The candidate is not a JC2 proof,
counterexample, or universal boundary contradiction.

**Verdict: FAIL WITH SCOPE; retain only the repaired order-four/squarefree
survivor class.**
