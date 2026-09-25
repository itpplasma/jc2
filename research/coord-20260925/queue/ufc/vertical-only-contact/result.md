# Vertical-only contact at a finite target point

25 September 2026. **SOURCE-VALID ORBITAL NO-GO WITH SCOPE; UFC_SIGN remains open.**

## Claim

Fix an actual polynomial Keller pair F=(P,Q) and a horizontal boundary
prime D_0 on which both outputs are finite and Q|_{D_0} is
nonconstant. Write
\[
  \mu=[\mathbb C(x,y):\mathbb C(P,Q)],\qquad
  k_0=\operatorname{ord}_{D_0}(dP\wedge dQ).
\]
For every integer N >= 1, a determinant-one target shear preserving this
same affine source gives a finite branch b of the new first coordinate on
the same valuation D_0 with contact order exactly N. After finitely
many boundary blowups over its finite target point, that branch's entire
contact with the complete fibre is carried by point-centred vertical
components. Thus
\[
  N=\sum_{V\text{ over }(p_N,q_0)}m_V\,\iota_b(D_0,V).
  \tag{1}
\]
The source, \(\mu\), and k_0 stay fixed as N grows. In particular,
there is no \(\mu\)-only upper bound on the weighted vertical contact of one
branch across the legal target-coordinate orbit.

## Proof of arbitrary branch order

Take the normalization of D_0. Since Q|_{D_0} is nonconstant and the
field has characteristic zero, choose b away from its poles and
ramification, and away from the poles of P|_{D_0}. Put
\(q_0=Q(b)\). Then \(z=Q-q_0\) is a local parameter and, in the completed
local ring at (b\),
\[
 P|_{D_0}=p_0+\sum_{j\ge1}a_jz^j.
\]
For a chosen (N\), set
\[
 h_N(Q)=-\sum_{1\le j<N}a_j(Q-q_0)^j+c(Q-q_0)^N.
\]
Choose c != -a_N, and avoid the at most one value of c for which
\(P+h_N(Q)\) is constant on D_0. The latter exception is at most one
because the difference for two such values would be a nonzero constant
multiple of the nonconstant function \((Q-q_0)^N\). Then
\[
 (P+h_N(Q))|_{D_0}-p_0=(a_N+c)z^N+O(z^{N+1}),
\]
so the branch order is exactly N, and D_0 remains horizontal for the
new first coordinate. The map
\((P,Q)\mapsto(P+h_N(Q),Q)\) has determinant one. It preserves the source,
\(\mu\), the normalizer valuation (D_0\), and
\[
 k_0=\operatorname{ord}_{D_0}(d(P+h_N(Q))\wedge dQ)
    =\operatorname{ord}_{D_0}(dP\wedge dQ).
\]

## Moving this branch contact onto vertical components

Resolve the sheared pair as a morphism to \(\mathbb P^1\times\mathbb P^1\),
and resolve the boundary and fibre at \(p_N=p_0\). The selected point of
\(D_0\) maps to the finite target point \((p_N,q_0)\). Blow up, over this
point, the intersections of the strict transform of the selected branch
with affine-fibre closures and with any vertical component on which Q is
nonconstant, until those strict transforms separate. Embedded resolution of
the branch against those fibre components terminates after finitely many
blowups. Every center is on the boundary and maps to \((p_N,q_0)\), so the
affine source is unchanged; each new exceptional component is vertical and
point-centred over \((p_N,q_0)\). Any remaining branch intersections are
therefore with point-centred vertical components. The branchwise
complete-fibre intersection is preserved through the blowups, which gives
(1).

## What the vertical equations say

For a point-centred finite vertical component V over \((p_N,q_0)\), put
\(m_V=\operatorname{ord}_V(P_N-p_N)\),
\(n_V=\operatorname{ord}_V(Q-q_0)\), and retain its excess
\(\epsilon_V\ge0\). The reviewed local coefficient formula gives
\[
 c_V=m_V+n_V-1+\epsilon_V\ge1.
\]
With every horizontal divisor and neighbouring vertical coefficient
retained, the complete incidence equation is
\[
 \mathcal R_V:=H_V+R_V-2p_a(V)+2
   ={1+c_V\over m_V}\,\Theta_V
   ={m_V+n_V+\epsilon_V\over m_V}\,\Theta_V\ge0,
 \tag{2}
\]
where
\[
 H_V=\sum_D k_D(D\cdot V)-\sum_E(q_E+1)(E\cdot V),\quad
 R_V=\sum_{W\ne V}c_W(W\cdot V),\quad
 \Theta_V=\sum_A(A\cdot V)+\sum_{W\ne V}m_W(W\cdot V).
\]
The selected branch contributes \(k_0\iota_b(D_0,V)\) to the marked
horizontal term in the equation for V. Across the selected vertical
components, weighting those equations by m_V makes the branch's marked
contribution exactly
\[
 k_0\sum_Vm_V\iota_b(D_0,V)=k_0N. \tag{3}
\]
Equation (2) signs only the complete residual; it gives no upper bound on
that marked summand. The complete multiplicity-weighted sum over the whole
fibre again cancels all vertical terms by \(V\cdot F_{p_N}=0\) and recovers
generic RH-P. So (3) is not an additional source budget. If \(k_0>0\), its
value can grow without bound at fixed \(\mu,k_0\); if \(k_0=0\), the contact
still grows but its marked coefficient is zero.

## Scope and non-claims

This is a conditional theorem for any actual source carrying such a
finite-valued common boundary prime; it does not construct a non-automorphic
Keller pair. The shear preserves common-dicritical status and the degree d_Q(D_0),
but this argument does not preserve a separate minimal-pencil
strong-non-equisingularity profile or the marked polar-gap data. It rules
out a \(\mu\)-only bound on this branch's vertical contact across the legal
target orbit, not a bound on a specified normalized model or a theorem using
additional orbit-invariant data. It proves no pointwise \(\Gamma_A\) sign,
no UFC_SIGN exclusion, and no JC2 result.

## Frontier record

- **Mode/result:** DISCOVER; exact source-valid orbital narrowing.
- **First gap:** none in the jet interpolation or contact transfer; the
  source-side sign problem remains open.
- **Surviving suffix:** the finite-point complete residual in (2) is
  nonnegative on every chosen model, with all terms retained.
- **Next distinct test:** determine whether the minimal-output representative
  or another target-orbit invariant controls this branch order after the
  unbounded shear freedom is removed.

## Provenance

Base: `80932048f0b64c9ab831334902cac7f1c68e458f`. The frozen patch contains
only this result. Related reviewed controls are listed with hashes in
`freeze.json`. No authoritative file, commit, or push was changed. This
packet has not received independent review.
