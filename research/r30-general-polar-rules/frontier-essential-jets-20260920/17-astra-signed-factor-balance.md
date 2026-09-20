# Astra author derivation: signed factor and infinity balance

20 September 2026. **AUTHOR-DERIVATION; fresh Luna review required.** Base
main@8ebf503e; no JC2 conclusion.

## Candidate object

Use the reviewed surface section algebra \(S\subset B=\mathbf C[x,y]\), with
boundary \(E\) and \(\operatorname{div}_Y(dx\wedge dy)=3E\). Assume, at the
stated surface scope, \(P,Q\in S\), \(J_{x,y}(P,Q)=1\), and the image of \(E\)
is a nonconstant irreducible target curve \(D\subset\mathbf A^2\). Let
\(h(U,V)\) define \(D\), and set \(f=h(P,Q)\in S\subset B\).

At a generic smooth point of \(D\), choose a target coordinate \(\ell\) tangent
along \(D\) with \(J(h,\ell)|_D\ne0\). If

\[
f=s^e u,\qquad u|_E\ne0,
\]

in a local boundary parameter \(s\), then

\[
d f\wedge d\ell(P,Q)
 =J(h,\ell)(P,Q)\,dP\wedge dQ
 =J(h,\ell)(P,Q)\,dx\wedge dy.
\]

The left side has order \(e-1\) and the right side order \(3\), hence

\[
\boxed{\operatorname{ord}_E h(P,Q)=4.}
\]

On the original polynomial plane, \(F\) is étale. Therefore the generic
pullback of the reduced divisor \(D\) is reduced, so

\[
f=c\prod_i\rho_i,\qquad
\rho_i\in\mathbf C[x,y]\text{ pairwise nonassociate},\qquad
\sum_i\nu_E(\rho_i)=4. \tag{A}
\]

The individual \(\rho_i\) need not be regular on \(Y\), so their boundary
valuations are signed. To state the global divisor identity, choose a smooth
completion \(\overline Y\supset Y\), write
\(B_\infty=\overline Y\setminus Y\), and define the signed infinity divisor
\[
D_\infty^{\rm sgn}(f):=-\operatorname{div}_{\overline Y}(f)|_{B_\infty}.
\]
Thus positive coefficients record poles and negative coefficients record
zeros at infinity. With \(\overline E\) and \(\overline{V(\rho_i)}\) denoting
the closures of the corresponding interior divisors, factorization gives
\[
\operatorname{div}_{\overline Y}(f)
=4[\overline E]+\sum_i[\overline{V(\rho_i)}]
-D_\infty^{\rm sgn}(f),
\]
and hence the divisor-class balance

\[
4[\overline E]+\sum_i[\overline{V(\rho_i)}]
-[D_\infty^{\rm sgn}(f)]=0. \tag{A'}
\]

This couples a finite-target boundary order, actual polynomial factors,
retained source curves, and the complete signed infinity contribution. It is
invisible to finite \(s\)-jets of the HK quotient. The effective pole divisor
alone is insufficient; possible infinity zeros must remain in the signed
term.

## Three mechanisms and verdicts

1. **Signed factor/conductor/infinity partition.** Use (A), (A') and the
   retained/missing incidence of the curves \(V(\rho_i)\). This is an exact
   survivor class, but no impossibility of the signed partitions
   \(4,3+1,2+2,2+1+1,1+1+1+1\) is proved.

2. **Hamiltonian determinant/Fitting lattice.** For
   \(D_P=J(P,-)\), \(D_Q=J(-,Q)\), saturate
   \(S D_P+S D_Q\) inside rational derivations on \(Y\). Its divisorial
   Fitting defect could compare the canonical order \(3E\) with the endpoint,
   but no positive defect theorem is derived.

3. **Fourth-root meridian balance.** On \(X\setminus V(f)\),
   \(d\log f=\sum_i d\log\rho_i\) gives a source-labelled relation
   \(4\mu_E+\sum_i\mu_i+\mu_\infty=0\). A universal nontrivial class after
   filling is not established.

Mechanism 1 is strongest because it uses the UFD \(B=\mathbf C[x,y]\), exact
Keller étaleness, the actual boundary valuation, and the complete infinity
divisor of one polynomial \(f\), rather than anonymous local sheets.

## Strongest proved lemma at this scope

If \(P,Q\in S\), \(J(P,Q)=1\), and \(E\) has nonconstant image \(D\), then
the generic pullback \(h(P,Q)\) is squarefree in \(B\), has boundary order four,
and its irreducible factors satisfy (A). After choosing a smooth completion and
the signed divisor above, its principal-divisor identity is (A'). This is only
a scoped surface lemma; it does not assert that such a pair exists or that the
signed balance is impossible. In the completed identity, each
\(\overline{V(\rho_i)}\) means the closure of the effective zero divisor on
\(X=Y\setminus E\), with \(\overline E\) excluded; all signed \(E\)-orders
are aggregated in the displayed \(4[\overline E]\) term.

## First unsupported implication

\[
\boxed{
\text{No signed factor/conductor/infinity data satisfying (A), (A') can be
realized by one actual polynomial source.}
}
\]

This is the remaining global bridge. In particular, squarefreeness and the
order-four equation do not by themselves rule out negative individual
\(\nu_E(\rho_i)\) compensated by positive ones.

## Controls and exceptional scope

The non-Keller controls \(P_c,Q_c\), \(P_*=L,Q_*=H\), \(F_m\), \(G_N\), and
the coherent normal-depth shadows do not satisfy the exact étale pullback
hypothesis. Localized Keller maps have inverted factors and therefore do not
obey the polynomial-plane UFD/divisor balance. Nodes, cusps, unibranch germs,
automorphisms, and the boundary-unit model do not supply a single source
factor record. The argument still needs explicit treatment of \(V=0\), all
other missing components, \(C/C_H\) conductors, target/source infinity,
singular \(D\), branch switching, and signed negative valuations.

## Finite Luna tasks

1. Verify the order-four calculation and squarefree generic pullback with all
   hypotheses stated, including the choice of \(\ell\).
2. Compute the valuation/divisor semigroup of irreducible \(\rho\in B\) at
   the fixed \(E\)-valuation and test which signed partitions of four survive
   the \(C,C_H,E\) conductor incidences.
3. Build the infinity divisor and source-labelled meridian quotient for one
   frozen factor record; test whether the relation survives the actual filling
   quotient.
4. Keep all outputs conditional on this single source record; no local or
   non-Keller configuration is a JC2 counterexample.

**VERDICT: NEW STRUCTURAL LEMMA WITH CLEAR NEXT BRIDGE**
