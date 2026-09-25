# The global primitive gives no extra row or boundary bound

25 September 2026. Scoped continuation on the single primitive in
\(P\,dQ=\kappa x\,dy+dH\). The result is a no-go for extracting a new
source restriction from the primitive alone, after the full exact-J rows and
the reviewed all-boundary principal-part identity are imposed. It records the
universal degree estimate but does not exclude an actual source.

## Carrier

Fix one hypothetical pair \(P,Q\in S=\mathbb C[x,y]\) with
\(J(P,Q)=\kappa\in\mathbb C^*\). Let \(R=\mathbb C[P,Q]\),
\(K_0=K_{\rm target}=\operatorname{Frac}(R)\), and
\(L=K_{\rm source}=\operatorname{Frac}(S)\). Let \(A\) be the actual
integral closure of \(R\) in \(L\), with the reviewed open
\(X=\operatorname{Spec}(S)\subset Y=\operatorname{Spec}(A)\) and complete
nonempty actual boundary \(D=\bigcup_i M_i\), \(p_i=I(M_i)\). On a
resolution isomorphic over \(X\), let \(E\) include all strict transforms
and all exceptional boundary components. Throughout, \(R\subset A\subset S\);
no Kummer field replaces \(L\), and no boundary component is omitted.

## Source-polynomial equations for the one \(H\)

The reviewed volume identity says that there is one \(H\in S\), unique up
to a constant, satisfying
\[
 P\,dQ=\kappa x\,dy+dH.
\]
Comparing coefficients of \(dx,dy\) gives exactly
\[
 H_x=P Q_x,\qquad H_y=P Q_y-\kappa x.                 \tag{1}
\]
The compatibility condition for (1) is
\[
 \partial_y(PQ_x)-\partial_x(PQ_y-\kappa x)
 =-J(P,Q)+\kappa=0.                                  \tag{2}
\]
Conversely, when the full exact-J identity \(J(P,Q)=\kappa\) holds, the
polynomial one-form \(P Q_x\,dx+(P Q_y-\kappa x)\,dy\) is closed, so
polynomial integration gives an \(H\in S\) solving (1). The integration
constant is the only freedom. Thus adjoining coefficient variables for \(H\)
and imposing (1) projects exactly onto the already imposed full exact-J
source arrays; it adds no further equation on the coefficients of \(P,Q\).

There is a universal degree-support estimate. If
\(p=\deg P\), \(q=\deg Q\), then \(p,q\ge1\), and each partial derivative
in (1) has degree at most \(p+q-1\). In characteristic zero a nonconstant
polynomial of degree \(d\) has a partial derivative of degree \(d-1\), so
\[
 \deg H\le p+q.                                        \tag{3}
\]
This bound comes only from (1)'s support and is sharp as a general Keller
identity: for \(P=x, Q=y+x^n, \kappa=1\), one has
\(H=\frac{n}{n+1}x^{n+1}\), with \(\deg H=\deg P+\deg Q=n+1\).
That example has no nonempty actual boundary and is only a sharpness check for
the polynomial identity; it is not transferred to the actual-boundary
carrier. Bound (3) is not an additional restriction beyond the full
coefficient data and provides no boundary-degree bound independent of
\(\deg P,\deg Q\).

## Joint boundary valuations and the first gap

On the complete resolution, the reviewed theorem already gives the single
identity
\[
 [\kappa x\,dy]_E=-[dH]_E
 \quad\text{in }\Omega^1_{\widetilde Y}(*E)/\Omega^1_{\widetilde Y},
\]
for every strict transform of every actual \(M_i\) and every exceptional
component. It also gives zero normal residue on every component. These are
the complete joint principal-part data supplied by the common source \(H\).
The source equations (1) add no distinct valuation row: they are the
coefficient form of that same primitive identity, while (2) is exactly the
full exact-J equation.

No further numerical bound on the joint pole orders of \(H\) across the
actual \(p_i\) and exceptional components follows from the reviewed scalar
volume/different orders, the exact-J rows, and zero residues alone. In
particular, the cited results give no restriction on the divisor of the
source polynomial \(H\) at the complete boundary beyond the already recorded
principal-part equality. This is a scoped no-go, not a claim that a stronger
bound is false.

The first remaining bridge would be an independent source theorem constraining
the boundary pole divisor or leading coefficients of this same \(H\), in a
way not already implied by (1), (2), and the full principal-part identity.
For example, a uniform degree bound depending only on the actual boundary
ramification data, or an incompatible joint valuation condition on all
\(E\), would be new. None of the reviewed inputs supplies such a theorem.
No assertion that \(A=S\), that any derivation preserves \(A\), or that a
Keller pair with nonempty boundary exists is used.

## Evidence and status

The complete source-boundary principal-part theorem and its independent pass
are in `volume-boundary-residues/result.md` and
`review-independent-luna-low-20260925/review.md`. The reviewed weighted tower
shows its \(g=P,Q\) residue rows reduce to the full exact-J rows and
polynomial exactness; its independent review confirms that solution-set
redundancy. The present packet uses those conclusions only to identify the
first gap and does not repeat their residue derivations. Source/target fields,
\(R\subset A\subset S\), and every strict and exceptional component are
retained. This packet is an author no-go with independent review pending.
