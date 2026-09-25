# Independent Luna Low review: retained-pole obstruction

**Disposition: ACCEPT AS A CONDITIONAL AUTHOR-LEVEL NO-GO, with scope unchanged.**

I independently checked the local derivation argument, its finite-module consequence, the exact-J and tangency controls, the ramified-cover qualification, and the frozen provenance. I find no mathematical gap in the stated conditional claim. This does not promote any W16 source or chart conclusion.

## Proof reconstruction

Let (S=\mathbb C[x,y]), (R=\mathbb C[P,Q]\subset S), and suppose (J(P,Q)=\kappa\in\mathbb C^*\). The operators
\[
\delta_P=\kappa^{-1}J(-,Q),\qquad \delta_Q=\kappa^{-1}J(P,-)
\]
are derivations of (S), hence of its fraction field. Directly,
\(\delta_P(P)=1,\delta_P(Q)=0\), and
\(\delta_Q(P)=0,\delta_Q(Q)=1\). Thus they preserve (R) (indeed they restrict to the two coordinate derivations on (R\cong\mathbb C[P,Q]\)).

At the generic point of (D=(x=0)), use the (x)-adic DVR, with residue field \(\mathbb C(y)\) and (v_D(x)=1\). The (x\)-coefficients of the two derivations are
\[
\delta_P(x)=Q_y/\kappa,\qquad \delta_Q(x)=-P_y/\kappa.
\]
If both had positive (v_D), then (P_y|_D=Q_y|_D=0), so
\(J(P,Q)|_D=P_xQ_y-P_yQ_x=0\), contradicting its constant nonzero value. Therefore one of these derivations, written \(\delta=a\partial_x+b\partial_y\), has (a_0=a|_D\ne0\).

For any leading term (c x^{-k}\) with (c|_D\ne0\), the unique contribution of valuation (-k-1) in its derivative is
\(-k a_0c x^{-k-1}\). The (b\partial_y\) term and derivatives of higher-(x)-order terms cannot contribute at that valuation. Starting with (x^{-1}\) gives by induction
\[
v_D(\delta^n(x^{-1}))=-(n+1),\qquad
\operatorname{in}_D(\delta^n(x^{-1}))=(-1)^n n!a_0^n x^{-n-1}.
\]
The leading coefficient is nonzero in characteristic zero.

For the root cover, take the extended valuation with the base normalization (v_D(x)=1\); ramification index (q\) then gives (v_D(w)=-1/q\) when (w^q=x^{-1}\). If the derivation extends to this cover, differentiating the root relation yields
\[
\delta w=-\frac{1}{q}w\frac{\delta x}{x}.
\]
Here (\delta x\) is a unit at the retained divisor, so each application lowers the valuation by exactly one. Induction gives (v_D(\delta^n w)=-1/q-n\), with nonzero leading factor. Equivalently, for the integer-normalized cover valuation (qv_D\), these values are (-1-qn\); the contradiction is invariant under this positive rescaling. The extension and exact ramification hypotheses are essential to this cover statement.

Finally, every (r\in R\subset S\) has nonnegative valuation along (D\). If (M=\sum_{i=1}^N Rm_i\) is finite, every element has valuation at least (c=\min_i v_D(m_i)\), by the valuation inequality applied to the finite sum and nonnegative valuations of coefficients. If (M\) contains (x^{-1}\) (or (w\)) and is stable under the chosen derivation, it contains every iterate above. Their valuations tend to (-\infty\), contradicting that common lower bound. This proves nonexistence of the proposed finite stable module.

## Controls and scope

The exact-J baseline (P=x,Q=y\) gives \(\delta_P=\partial_x\) and the displayed factorial pole growth exactly. It is a sharp algebraic control, not a W16 counterexample. The tangential operator (x\partial_x\) preserves the pole order of (x^{-1}\), confirming why transversality must be obtained from the pair of exact-J derivations. The argument for that transversality is valid. Finite-prefix arbitrary-jet controls with nonconstant full Jacobian do not verify the exact-J hypothesis and cannot be spliced with a separate pole model to create an actual source.

The result rules out only this finite (R\)-module formulation, conditional on an actual polynomial pair with constant nonzero Jacobian and retained divisor (x=0\) (or the stated ramified cover). It proves neither integrality nor nonintegrality of the reciprocal, constructs no source pair or admitted W16 chart, and says nothing against other finite objects or valuation methods. In particular, the impossibility of the proposed module supplies no premise for the literal-ring integrality consumer.

## Frozen-input and provenance audit

At review time the live `HEAD` is `7780bc1ca9b4e31a2990592e04a98e46a3de68cf`, while the packet records base `5dbb226b9f7143bef11317388d5f2f844c87bd3f`. The recorded base commit exists. The frozen worktree patch hashes to `f4917bcfcb4621bb14ef8646b6601414b7e4e258b2db4a9d727791036d411934` (25,719 bytes), matching both child and top-level intake provenance. All six input files listed in the child freeze match their recorded SHA-256 digests. The reviewed `result.md` hashes to `e06de44b03d045a8fedfd1165691ae53b2b1f2503ba802dc8cc9443255233b12`; the child freeze hashes to `65f5f555cd9161170fb6068e8b235f3bbc3b3e67eaef1197d28b0ef869feb8fd`. Both match the top-level final-provenance entries.

The top-level provenance records drift in `docs/proof-graph.yaml` and `docs/queue/w16.yaml` relative to the broader strategy freeze. These are not among this child freeze's six inputs, whose live hashes all match; I did not refresh or reinterpret them. Existing unrelated working-tree edits were left untouched.
