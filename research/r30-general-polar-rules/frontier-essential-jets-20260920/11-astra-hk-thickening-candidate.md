# Astra candidate: canonical HK thickening and conductor class

20 September 2026. **AUTHOR-DERIVATION; fresh Luna review required.** Base
`main@1b5a110d1c5fa44a2c75d2a886318974f5e42b8b`; no JC2 conclusion.

## Setup and passed input

Use the reviewed surface
\[
S=\mathbf C[H,K,L,U,V,W]\subset B=\mathbf C[x,y],\quad
H=y^2-x^3-2x,\quad K=xH-1,
\]
with \(E=V(H,K)\), \(\operatorname{div}_Y(dx\wedge dy)=3E\), and
\(C=V(K)\), \(C_H=V(H)\). The primitive/conductor review gives, for
`P,Q in S` with `J=1`,
\[
P\,dQ=\alpha+dR,\qquad R\in S,
\quad \alpha=x\,dy-dR_0.
\]

## Three mechanisms

### A. Nonreduced canonical thickening

Let `T=S/(HK)`, retaining the nilpotent intersection structure of `E`, `C`
and `C_H`. Define the source-global class
\[
\Phi_{HK}(P,Q)=[\bar P\,d\bar Q-\bar\alpha]
\in\Omega^1_{T/\mathbf C}/dT,
\]
with its normalization, conductor and infinity presentation. Primitive descent
forces \(\Phi_{HK}=0\). A new obstruction would prove that nonconstant
`(P|E,Q|E)` forces \(\Phi_{HK}\ne0\). This couples nilpotent thickening,
both literal source curves, and the global section algebra; it is not a finite
node action.

### B. All-fiber Gelfand--Leray saturation

For \(\ell=aP+bQ\), \(m=-bP+aQ\), \(\Delta=a^2+b^2\ne0\), use
\(d\ell\wedge dm=\Delta\,dx\wedge dy\) and the normalized fiber form
\(\eta_\ell=\Delta^{-1}dm\). The candidate obstruction is a source-labelled
residue/period forced by an actual retained/missing endpoint. The formal and
localized controls show local exactness does not prove such a period.

### C. Hamiltonian pole-lattice saturation

Use the commuting derivations
\[
D_P(f)=J(P,f),\qquad D_Q(f)=J(f,Q),
\]
and intersect their leading pole-symbol module at `E` with derivations that
preserve `S`. The local pole fields exist for formal lifts and localized maps;
only the full polynomial section algebra could supply a new saturation law.

**Verdicts:** A is the strongest surviving mechanism; B and C remain
diagnostics only until a source-global nonzero period or saturation defect is
derived. The controls `P_c,Q_c`, `P_*=L,Q_*=H`, localized Keller maps, formal
`s^4` lifts, automorphisms, `F_m`, `G_N`, cusps and unibranch models do not
falsify the scoped claims; they kill local/finite versions.

## Theorem candidate and proof boundary

For `P,Q in S` with `J=1` and nonconstant boundary image, conjecture
\[
\boxed{\Phi_{HK}(P,Q)\ne0.}
\]
The known suffix is rigorous:
\[
J=1\Longrightarrow P\,dQ-\alpha=dR,\ R\in S
\Longrightarrow \Phi_{HK}=0.
\]
In the chart `t=V,s=W`, the compatibility equations are
\[
P_tQ_s-P_sQ_t=s^3u(t,s),\quad
R_t=PQ_t-A,\quad R_s=PQ_s-B,
\]
where \(d\alpha=A\,dt\wedge ds\) and \(dx\wedge dy=s^3u\,dt\wedge ds\).
The first unsupported implication is exactly:
\[
\boxed{(P|_E,Q|_E)\text{ nonconstant}\Rightarrow
\Phi_{HK}(P,Q)\ne0\text{ in the global conductor/infinity quotient}.}
\]

## Controls and scope

The finite non-Keller pair `P_c,Q_c` passes the finite conductor actions but
has `H^2|J(P_c,Q_c)`. `P_*=L,Q_*=H` has nonconstant boundary image but an
explicit critical divisor. Formal lifts solve finite recurrences without
algebraizing in `S`; localized Keller maps lack the `S/(HK)` section algebra.
The candidate does not cover other boundary components, target infinity
choices, singular boundary images, `V=0`, cusps without nodes, or a full
normalization record.

## Finite Luna handoff

1. Compute `Omega^1_{S/(HK)}/d(S/(HK))`, including nilpotent `E` terms.
2. Normalize `E`, `C`, and `C_H`; compute the conductor/infinity restriction
   lattice and the first class component invisible to the two node actions.
3. Replay `Phi_HK` for `P_c,Q_c`, `P_*=L,Q_*=H`, and the formal lift.
4. Test finite parity ansatzes only as exact controls, never as universal proof.

**VERDICT: NEW STRUCTURAL LEMMA WITH CLEAR NEXT BRIDGE**
