# Exact prime-extension certificate for the split m=9 ledger

**Disposition: NARROWED, conditional admission test only.** Base commit:
`570518ba1380042ca20d526f0702443abc0bb823`. Source inputs, including the
independently reviewed split-prime source-boundary adapter, are pinned in the
package-level `source-pins.json`.

## Claim and scope

The degree-three maps in the reviewed split ledger provide two abstract
residue-field extensions of the same curve function field. They do not
provide two primes of one finite normalizer. The exact adapter needed to
turn them into such primes is a common-source valuation certificate below.
Combined with the reviewed source-boundary form-order result, admission of
the exact two slots forces \(\mu\ge24\). No upper bound on \(\mu\) or actual
realization is established.

Write \(K=\mathbb C(P,Q)\), \(L=\mathbb C(x,y)\), and
\(\mu=[L:K]\) for one actual generically finite Keller map. Let \(v_3\)
be the divisorial valuation of the target component \(\Gamma_3\). The
height-one primes of its finite normalizer over \(v_3\) correspond to all
extensions \(w\) of \(v_3\) to \(L\), with generic divisorial index
\(\epsilon_w\) and residue degree
\(\delta_w=[\kappa(w):\kappa(v_3)]\). In characteristic zero the extension
is separable, and the full DVR degree formula is
\[
  \mu=\sum_{w\mid v_3}\epsilon_w\delta_w. \tag{1}
\]
The sum includes every prime above \(\Gamma_3\), whether retained in the
source or in the boundary. No prime is dropped. For a boundary prime \(B_w\),
its curve normalization map has degree \(\delta_{B_w}=\delta_w\).

## Test on the reviewed split ledger

The two curve slots are
\[
 q_0(u)=a+u^3,\qquad q_1(v)=b+v^3,
\]
where \(a\in Z_0\) and \(b\in Z_1\) are selected simple roots. Each is
a finite degree-three map on affine normalizations and gives a residue
extension \(\mathbb C(z)\hookrightarrow\mathbb C(u)\) or
\(\mathbb C(z)\hookrightarrow\mathbb C(v)\). The reviewed table places
the \(M_0\) incidence only on slot 0 and the \(M_1\) incidence only on
slot 1. It retains every listed \(T,\rho,\beta,k\) term separately per
slot and root, and passes the curve equations and each slot's
Riemann--Hurwitz ledger; see the pinned split-prime result and review.

The two maps alone give neither a common extension \(L/K\) nor two
extensions \(w_0,w_1\) of \(v_3\) in that field. If a source certificate
identifies them with distinct actual normalizer primes, it must preserve
\(\delta_{w_0}=\delta_{w_1}=3\) and the two marked incidences. The
independently reviewed source-boundary adapter proves that any actual
boundary prime meeting either marked \(M_i\) has generic divisorial index
\(\epsilon_w\ge4\). This \(\epsilon_w\) is not the root-map ramification
\(e_b(q_B)\), which equals three only at the selected branch point. Thus
(1), including all other nonnegative prime summands, forces
\[
  \mu\ge3\epsilon_{w_0}+3\epsilon_{w_1}\ge24. \tag{2}
\]
This is conditional on two actual distinct primes and the assigned
incidences. It does not rule out the curve ledger: no source-valid bound
\(\mu<24\) is known, and (1) does not construct \(w_0,w_1\). Divisibility
of a curve degree by three does not certify prime admission.

## What a source-valid certificate must contain

A certificate realizing these slots must supply, from one unchanged Keller
source and its finite normalizer:

1. The common fields \(K\subset L\), the actual map with \(J(P,Q)=1\),
   and the complete list of valuations \(w\mid v_3\), with every
   \((\epsilon_w,\delta_w)\) satisfying (1). If the two marked incidences
   occur, the original-source blowup history must also certify
   \(\epsilon_{w_0},\epsilon_{w_1}\ge4\).
2. Two distinct listed valuations \(w_0,w_1\) and explicit residue-field
   identifications over \(\mathbb C(z)=\kappa(v_3)\) with the two degree-three
   maps. Two independent curve maps are not this datum.
3. For every actual prime over \(\Gamma_3\), its own normalized root
   fibers and complete local table: each \(m_i(\alpha)\), \(e_b\),
   \(k_i(\alpha)\), \(\rho_b\), \(\beta_b\), and every weighted
   intersection \(c_{i,D}I_b(C_B,D)\) in
   \(S_{i,B,b}=e_bm_i(\alpha)\). Retain all \(B\)'s, signed \(a_B\)
   terms, retained components, missing components, and exceptional
   components. Do not reassign or cancel terms across primes.
4. The incidence of each \(C_B\) with \(M_0,M_1\) on the same original
   source completion. The reviewed tree result forbids both marks on one
   \(B\); the reviewed form-order adapter adds \(\epsilon_B\ge4\) at
   either marked incidence. Neither result establishes that either prime
   exists.

With these data, the residue maps and full local divisor identities would
verify transfer of the split ledger to the actual source. Without them, the
ledger remains an equation-compatible pair of curve slots.

**First gap:** no common \(L/K\) with two identified degree-three places,
complete prime list, and component-resolved local incidence certificate is
known. The reviewed source-boundary adapter gives the conditional cost
\(\mu\ge24\), but neither a source-valid upper bound nor actual
prime-admission data.

**Non-claims:** no actual split-prime realization, source-valid
\(\mu<24\) ceiling, exclusion of other m=9 incidence profiles, or JC2
conclusion. The \(\mu\ge24\) consequence applies only to this exact
conditional two-prime profile.
