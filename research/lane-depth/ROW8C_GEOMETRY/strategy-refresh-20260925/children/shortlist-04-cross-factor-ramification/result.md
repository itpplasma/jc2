# Shortlist 04: cross-factor ramification on a retained m9 source

25 September 2026. **SCOPED NO-GO / AUTHOR-PROOF DERIVATION.** On an actual
retained prime satisfying the canonical-incidence adapter hypotheses, the
complete cofactor divisor rewrites the remaining ramification exactly, but the
available source controls give no independent bound beyond Riemann–Hurwitz.
This is not a counterexample and does not rule out a new simultaneous
source-global estimate.

## Scope and exact input

Fix one actual Keller pair (J(P,Q)=1), one retained prime (B) whose generic
point lies in the source plane, and a reduced irreducible equation (f_B) of
its source-plane closure. Assume (f_B) occurs with multiplicity one in

\[
G(P,Q)=Q^2-P(P+1)^2=f_BK_B.
\]
Let (q_B:\bar B\to\mathbb P^1_z) be the finite map of degree
\(\delta_B\) on the smooth projective normalization, with
\((P,Q)=(z^2,z^3+z)\). The adapter fixes the intrinsic, patchwise residue
differential
\[
\eta_B=\operatorname{Res}_{f_B=0}\frac{dx\wedge dy}{f_B}
=\frac{dx}{(f_B)_y}=-\frac{dy}{(f_B)_x}.
\]
Missing primes and factors not generically in the source plane are outside this
adapter. These are the precise hypotheses of the reviewed canonical-incidence
identity; the carrier is conditional on an actual source and is not asserted
to be realized by a Keller pair in the cited evidence.

The chain rule gives
\(J(P,G(P,Q))=G_Q(P,Q)=2Q\). Restricting the derivative of
\(G=f_BK_B\) to (B), then using
\(d_BP=J(P,f_B)\eta_B\), yields
\[
K_BJ(P,f_B)=2Q,\qquad d_BP=2z\,dz=J(P,f_B)\eta_B.
\]
Canceling \(2z\) in the function field gives the reviewed identity
\[
\boxed{K_B\,dz=(z^2+1)\eta_B.}
\]
Writing (E_\pm=q_B^*[\pm i]), (\Xi_B=q_B^*[\infty]), and
\(R_q=\sum_b(e_b-1)[b]\), one has
\(\operatorname{div}(dz)=R_q-2\Xi_B\) and
\(\operatorname{div}(z^2+1)=E_++E_--2\Xi_B\). Therefore the complete
same-source divisor identity is
\[
\boxed{\operatorname{div}(\eta_B)-\operatorname{div}(K_B)
=R_q-E_+-E_-.} \tag{1}
\]
At every point away from the two node fibers, including every point over
infinity, its coefficient is (e_b-1). At a point over either node fiber it
is (-1).

## Complete expression for the residual

Let (M_B) be the forced marked points on this same prime, (k_B=|M_B|), and
\(r_\pm=|\operatorname{Supp}(q_B^{-1}(\pm i))|\). The marked points are
finite and outside the node fibers, with index three, so each contributes two
to ramification. Splitting (1) point by point gives the requested expression,
with the infinity fiber displayed separately:
\[
\begin{aligned}
R_{\mathrm{other}}(B)
&=\sum_{\substack{b\in q_B^{-1}(\mathbb C\setminus\{i,-i\})\\b\notin M_B}}
  \bigl(\operatorname{ord}_b(\eta_B)-\operatorname{ord}_b(K_B)\bigr)\\
&\quad+\sum_{b\in q_B^{-1}(\infty)}
  \bigl(\operatorname{ord}_b(\eta_B)-\operatorname{ord}_b(K_B)\bigr)\\
&=\sum_{b\notin M_B\cup q_B^{-1}(\{i,-i\})}(e_b-1).
\end{aligned}
\]
Thus no point over infinity is dropped. The complete Riemann–Hurwitz split is
\[
\boxed{2g_B-2=2k_B+R_{\mathrm{other}}(B)-r_+-r_-.} \tag{2}
\]
Indeed, the node fibers contribute
\((\delta_B-r_+)+(\delta_B-r_-)\); adding these, the \(2k_B\) marked
contribution, and \(R_{\rm other}\) to the left-hand RH sum
\(2g_B-2+2\delta_B\) gives (2).

## Why this supplies no additional bound

Summing (1) over all points gives only
\[
\deg\operatorname{div}(\eta_B)-\deg\operatorname{div}(K_B)
=(2g_B-2)-0=2g_B-2,
\]
which is the degree form of RH. In particular, (1) does not bound the partial
sum defining \(R_{\rm other}\): it requires control of the individual signed
orders of the complete cofactor (K_B) relative to (\eta_B), including its
contacts with every other source factor and its orders at every added point
over infinity.

The tempting sign
\(\operatorname{ord}_b(\eta_B)-\operatorname{ord}_b(K_B)\le0\)
outside the node fibers is already false at each forced marked index-three
point: equation (1) gives \(+2\). The reviewed seven-root adapter therefore
requires retaining these positive defects, not deleting them to obtain a
support-only estimate.

The archived B0/42–43 controls establish the analogous same-source
cross-factor divisor identity and explicitly leave its sign open; total degree
again collapses to RH. B0/49–50 give polynomial controls with literal support,
an actual factor and arbitrarily deep finite Keller jets along that factor, yet
the desired sign is positive at two points. Those controls fail the global
Keller identity away from the factor, so they are not actual Keller
counterexamples. They show that finite-jet or one-factor data cannot supply
the missing estimate. The m9 scalar pencil ledger likewise leaves retained
genus and remaining ramification open.

**First missing bridge:** a source-specific, simultaneous estimate for the
full signed divisor of \(K_B\) relative to \(\eta_B\) on this same actual
normalization, retaining all other factors, the forced (+2) marks, every
point over infinity, and the same \((g_B,\delta_B)\). No such estimate is in
the frozen evidence. Stop here: the expression is exactly (2), with no
independent source-controlled contribution. No retained-genus or
residue-degree bound follows.

## Provenance and status

This is an author derivation from the independently reviewed canonical
incidence result, not a fresh source computation or an independent review. The
canonical-incidence review passed with scope and explicitly identifies the
same first missing bridge. The B0 controls are scoped negative controls, not
Keller sources. No literature search or formalization was needed. In this
checkout the requested `docs/repo-atlas.md` and `docs/results-registry.md`
paths are absent; I consulted their historical lookup entries in
`research/coord-20260922/atlas` and `research/coord-20260922/registry` and the
current proof graph/strategy packet instead.

**Non-claims:** no actual pairwise full-divisor computation; no contradiction,
retained rationality, genus/degree bound, m9 exclusion, or JC2 result. A future
reopening must supply independent same-source control of the complete signed
cofactor/adjunction divisor, including infinity.
