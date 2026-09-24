# Two-output Jacobian coupling on an actual m=7 boundary prime

**Disposition: NARROWED / residue-only route blocked at the transverse-jet adapter.**
This records the exact local consequence of the unchanged full Jacobian and the
first missing input needed to turn it into a restriction on the (P=x_*) line
incidence and (Q)-residue derivatives. It is not a source counterexample.

## Frozen scope and claim

Work in the actual m=7 carrier of `ROW8C_M7_SOURCE_NORMALIZER_BUDGET`, with
one original polynomial Keller pair (F=(P,Q)), (J(P,Q)=1), its full finite
normalizer (pi:Y\to\mathbb A^2_{P,Q}), and an actual prime
(B\to\Gamma_3). Keep its normalization parameter, residue degree
(delta_B), and all actual source primes. Use the common-frame cubics
(g_0,g_1), their difference (g_1-g_0=c(P-x_*)), the line-root scheme
((h_0,h_1,Delta_B)=(R(Q_B),Delta_B)), and the complete ledger
\[
\delta_B d_i=3I_{iB}+T_{iB}.
\]
Here (T_{iB}) retains every retained-source, other-missing, and exceptional
intersection with its multiplicity. Every sign of (a_B=v_B(xy)) is retained.

**Claim.** On the smooth generic locus of each actual (B), the full source
Jacobian yields a two-output differential identity. In local transverse and
tangential coordinates it necessarily involves both tangential residue
derivatives (D(P|_B),D(Q|_B)) and unknown transverse jets of (P,Q) (and of
(x,y)). The reviewed data contain no adapter determining those transverse
jets from (P|_B,Q|_B), the line scheme, and the signed scalar ledger. Thus this
identity alone gives no new divisor bound on individual off-line zeros or on
(T_{iB}).

## Exact local identity, including valuation signs

At the generic point of (B), choose a uniformizer (u) and a nonzero
C-linear derivation (D) of its residue function field. Write the Laurent
expansions
\[
 x=u^a(X_0+O(u)),\quad y=u^b(Y_0+O(u)),\qquad a=v_B(x),\ b=v_B(y),
\]
with (X_0,Y_0\ne0), so (a_B=a+b), with no sign restriction. Since
(P,Q) are regular on the finite normalizer along (B), write
\[
 P=P_0+uP_1+O(u^2),\qquad Q=Q_0+uQ_1+O(u^2),
\]
where (P_0=P|_B=p\circ q_B) and (Q_0=Q|_B=q\circ q_B). Taking the
coefficient of (du\wedge dz), with (D=\partial_z), in the function-field
identity (dP\wedge dQ=dx\wedge dy) gives the exact equality
\[
 (\partial_uP)D(Q)-(D(P))\partial_uQ
 = (\partial_ux)D(y)-(D(x))\partial_uy.                 \tag{J_B}
\]
Its boundary coefficient on the (P,Q) side is
\[
 P_1D(Q_0)-D(P_0)Q_1.
\]
The source-coordinate side begins, when its displayed coefficient is nonzero,
\[
 u^{a+b-1}\bigl(aX_0D(Y_0)-bY_0D(X_0)\bigr),
\]
with higher terms retained if this coefficient cancels. This leading coefficient
is not assumed nonzero. Formula (J_B), not a nonvanishing claim, covers
(a_B>0), (a_B=0), and (a_B<0); for nonpositive (a_B), any apparent
negative-order terms must cancel to the order forced by regularity of (P,Q).

At a point of the line scheme (P_0=x_*), the desired residue derivative
(D(Q_0)) still appears multiplied by the unrecorded (P_1) and coupled to
(D(P_0)Q_1). No reviewed identity fixes (P_1,Q_1) there. The (t,s) full-
Jacobian coefficient tower in the split chart fixes the common coefficients
and the restrictions on (M_0,M_1); it gives no identified map from an
arbitrary (B\to\Gamma_3) into that chart and no normal (u)-jet on (B).
Consequently one cannot eliminate these terms using the current one-variable
normalization ledger.

## Evidence and stopping point

The exact line-scheme evidence remains valid: on each actual (B),
\[
 (h_i,\Delta_B)=(R(Q_B),\Delta_B),\qquad
 (h_0,h_1)=(R(Q_B),\Delta_B).
\]
The resultant evidence remains exactly the common-zero statement
\(\operatorname{Res}_Y(g_0,g_1)(P_B)=c^2\Delta_B^2\); it excludes simultaneous
off-line zeros only. Neither identity contains the transverse coefficients in
(J_B), and neither bounds the individual off-line divisor. The reviewed
source ledger therefore remains
\(\delta_Bd_i=3I_{iB}+T_{iB}\), with
\(0\le T_{iB}\le\delta_B(6n-1)-3I_{iB}\); this grows with \(\delta_B\).
The CAP inequality applies only to the stated (a_B>0) weighted sum and has
no reviewed upper bound for (C(P)). No terms or signs are dropped here.

The split-chart full Jacobian identities (the vanishing coefficients at
(t^{-5},t^{-4},t^{-3})) are source-global constraints on the single
polynomial pair, but their established consumer is the (M_0,M_1) coefficient
tower and the (m=7/9) contact split. The available proofs explicitly leave
the bridge from that target-contact data to an arbitrary Γ₃ source divisor
open. Reusing those identities without an actual (B)-to-chart map would be
the first unsupported implication.

**First gap.** Supply, from the same actual normalizer, transverse expansions
(P_1,Q_1) and (x,y) along every actual (B\to\Gamma_3), or a source
identity eliminating them from (J_B), with all signed (a_B) and all divisor
terms intact. The resulting relation must constrain (D(Q_0)) or individual
(h_i)-zero multiplicities strongly enough to improve the complete
(T_{iB}) ledger. Without that adapter, full-J coupling is local but does not
become the requested line-incidence/residue-derivative bound.

**Falsifier of this disposition.** An exact derivation on an actual Keller
source that eliminates (P_1,Q_1) (or bounds them source-uniformly) in (J_B)
and gives a nontrivial constraint on (D(Q_0)) at the (P_0=x_*) scheme,
while retaining all (a_B) signs and every (T_{iB}) term, would overturn the
stated stopping point. A target-curve or isolated local model does not suffice.

**Return condition.** Resume this same subclaim when such a transverse-jet
formula or a branch-labelled map from each actual (B) to the split chart is
available. Then substitute it into (J_B), compare with the complete ledger,
and either prove a sharper residual estimate or identify its first exact
failure. Consumer: `ROW8C_GEOM_CONSUMPTION` / `NORMALIZER_DIVISOR_BRIDGE` m=7
residual only.

## Provenance and review boundary

Frozen source base: `570518ba1380042ca20d526f0702443abc0bb823`. Input hashes and
artifact hash are in the adjacent `freeze.json`. Principal inputs are the
reviewed full-J split-chart derivation, the exact actual-prime line ideal and
independent review, the source-normalizer budget, and the resultant/common-zero
result. Disposition is author-level narrowed/no-go for the residue-only bridge;
no independent review of this new local packaging is claimed. No m=9,
unrestricted row-8c, or JC2 conclusion follows.
