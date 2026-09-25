# Retained-pole obstruction to finite derivation modules

25 September 2026. Scoped to an actual polynomial pair (P,Q\in S=\mathbb C[x,y])
with (J(P,Q)=\kappa\in\mathbb C^*\), (R=\mathbb C[P,Q]\), and the retained
irreducible source divisor (D=(x=0)\). No existence of an admitted W16 chart
or source pair is asserted. This tests a proposed producer for the literal-ring
integrality consumer.

## Theorem (impossibility)

Let (v_D) be order along (D), and define the two lifted derivations on
\(\operatorname{Frac}(S)\) by

\[
 \delta_P(f)=\kappa^{-1}J(f,Q),\qquad
 \delta_Q(f)=\kappa^{-1}J(P,f).
\]

There is **no** finitely generated (R)-submodule
\(M\subset\operatorname{Frac}(S)\) with (1/x\in M) and
\(\delta_P(M),\delta_Q(M)\subset M\). More generally, on a cover with
\(w^q=x^{-1}\), there is no such finite module containing (w) stable under
the lifted derivations, provided the retained valuation has ramification index
exactly (q) and the derivations extend to that cover.

Both derivations preserve (R): they send (P,Q) to (1,0) or (0,1).
Also, they cannot both be tangent to (D). In the convention
\(J(f,g)=f_xg_y-f_yg_x\),
\[
 \delta_P(x)=Q_y/\kappa,\qquad \delta_Q(x)=-P_y/\kappa.
\]
If both had positive (v_D), then (P_y,Q_y\) would vanish on (D), making
\(J(P,Q)|_D=0\), contrary to (J(P,Q)=\kappa\). Choose a derivation
\(\delta=a\partial_x+b\partial_y\) among them with (v_D(a)=0\).

Work in the DVR at the generic point of (D), whose residue field is
\(\mathbb C(y)\). If (a_0=a|_D\ne0\), a direct induction gives
\[
 v_D(\delta^n(x^{-1}))=-(n+1),\qquad
 \operatorname{in}_D(\delta^n(x^{-1}))=(-1)^n n!a_0^n x^{-n-1}.
\]
Indeed, differentiating the displayed leading term in the (x)-direction
produces the unique term one order more polar; derivatives of its coefficient,
and the (b\partial_y\) part, have smaller pole order. Characteristic zero
ensures (n!\ne0\). On the ramified root (w^q=x^{-1}), differentiation of
\(w^q=x^{-1}\) gives \(\delta w=-(1/q)w\,\delta(x)/x\); induction yields
\(v_D(\delta^n w)=-1/q-n\), with nonzero leading coefficient.

On either field, every (r\in R\subset S\) has (v_D(r)\ge0\). If
\(M=\sum_{i=1}^N Rm_i\) is finite, every element of (M\) therefore has
valuation at least \(c=\min_i v_D(m_i)\). Stability and membership of the
reciprocal/root put all \(\delta^n(x^{-1})\) or \(\delta^n(w)\) in (M\),
contradicting this common lower bound as (n\to\infty\). This proves the claim.

## Relation to integrality and scope

The proposed module is not a valid weaker producer for integrality: under the
stated retained-divisor and exact-J hypotheses the module cannot exist at all.
The obstruction is local pole growth and uses the full constant Jacobian. It
does not establish that (x^{-1}\) is integral or nonintegral over (R\), and
does not furnish a module criterion whose existence follows from integrality.
In particular, derivative stability of a finite normalization module cannot
be assumed: even for the finite integral extension
\(\mathbb C[t]\subset\mathbb C[z]\), (t=z^2\), the base derivation
\(d/dt\) extends with \(d z/dt=1/(2z)\notin\mathbb C[z]\).

This no-go is distinct from the reviewed uniform conditional consumer: for an
admitted q=1 chart, integrality of the chart reciprocal over the literal
\(\mathbb C[A,B]\) would transfer to integrality of \(x^{-1}\) over the
normal source ring, contradicting normality of \(\mathbb C[x,y]\) and
\(x^{-1}\notin\mathbb C[x,y]\). The current result does not derive that
integrality premise. Nor does it turn the finite-prefix arbitrary-jet control
into an exact-J source control; that control has nonconstant full Jacobian.

### Independent hostile controls and limits

1. **Exact-J baseline:** \(P=x,Q=y\), \(\kappa=1\), gives
   \(\delta_P=\partial_x\), \(\delta_Q=\partial_y\), and
   \(\delta_P^n(x^{-1})=(-1)^nn!x^{-n-1}\). The claimed valuation slope is
   sharp, although this pair is an automorphism and is not a W16 counterexample.
2. **Tangency stress test:** a single derivation \(x\partial_x\) preserves
   pole order of \(x^{-1}\); it cannot by itself support the proof. The
   Jacobian identity is used precisely to ensure that at least one of the two
   specified derivations is transverse.
3. **Control boundary:** the reviewed arbitrary-jet controls agree with
   constant-J rows to any fixed order but have nonconstant full Jacobian. They
   cannot test the theorem's exact-J premise. Combining them with a separate
   rational pole model would not make an actual polynomial source.

No CAS was needed. No literature claim is used. No source-wide admission,
finite generation, module closure, or source pair is assumed.

## Disposition

Precise no-go: every finite (R)-module in the indicated rational function
field (or specified root cover) has a uniform lower bound at the retained
divisor, while exact-J transverse derivation iterates violate every such bound.
The hypothesis would encode an impossible closure, so this module scheme adds
no all-order information to the W16 integrality consumer. A finite object with
different operations or a different valuation could still be useful, but no
candidate is supplied here. **First checkpoint:** a proposed replacement must
state its ambient field, retained valuation, operators, and what follows from
literal-ring integrality; test it first on \(P=x,Q=y\) and on the tangential
single-operator control above. **Stop/falsifier:** stop this route unless a
specific finite object avoids the unbounded valuation orbit without assuming
the desired integrality or replacing the actual pair; an example satisfying
the theorem's exact-J hypotheses with a finite stable module would refute the
valuation argument and must expose which asserted order/valuation calculation
fails.

Original carrier: \(R=\mathbb C[P,Q]\subset S=\mathbb C[x,y]\), retained
source divisor \(x=0\), and (separately) its explicitly ramified root cover.
This is conditional on the stated exact-J source equations, not on a surrogate
coefficient chart.
