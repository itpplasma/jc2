# Trace rank and residue conductors over the m=9 component

24 September 2026. **SCOPED NO-GO: the generic residue algebra recovers the
complete DVR degree formula; no new source ceiling follows from it.** This
addresses remaining no-crossing profiles only. It does not revisit the
excluded marked crossings of two distinct actual missing primes and does not
use the conditional \(\mu\ge24\) profile.

## Generic rank lemma

Let \(R=\mathcal O_{\mathbb A^2,\eta_{\Gamma_3}}\), a DVR with fraction
field \(K_0=\mathbb C(P,Q)\), uniformizer \(\pi\), and residue field
\(k=\mathbb C(\Gamma_3)\). Let \(L/K_0\) be the finite separable
extension of degree \(\mu\) defined by the actual finite normalizer, and
let \(S\) be the integral closure of \(R\) in \(L\). Then
\(S\) is finite torsion-free, hence free, of rank \(\mu\) over \(R\).
Its localizations at the primes \(B\mid\Gamma_3\) are DVRs. Write
\[
 \pi S_B=u_B^{\epsilon_B}S_B,\qquad
 k_B=S_B/(u_B),\qquad [k_B:k]=\delta_B.
\]
The residue extension degree is the degree of the actual normalization map
\(\widetilde B\to\widetilde\Gamma_3\). Since \(S/\pi S\) is an
Artinian \(k\)-algebra with these local factors, its filtration by powers of
\(u_B\) has \(\epsilon_B\) successive quotients, each one-dimensional over
\(k_B\). Therefore
\[
 \dim_k(S/\pi S)=\sum_{B\mid\Gamma_3}\epsilon_B\delta_B
 =\operatorname{rank}_R S=\mu.                 \tag{1}
\]
This is the generic finite-normalizer rank formula, with every retained and
missing prime included. The indices \(\epsilon_B\), \(\delta_B\), and the
pointwise residue ramification \(e_b(q_B)\) are distinct.

The reduced residue algebra has dimension \(\sum_B\delta_B\); the nilpotent
part accounts for the remaining \(\sum_B(\epsilon_B-1)\delta_B\). In
characteristic zero, the trace of multiplication on each Artinian factor
depends only on its residue class and is multiplied by its length
\(\epsilon_B\). Thus trace rank, residue fields, and nilpotent length
repackage (1); the trace or the dimension of the reduced algebra supplies
no upper bound for \(\mu\) unless an independent source bound is supplied
for these dimensions or lengths.

## Conductor and the complete m=9 contact ledger

The conductor of a curve model \(B\) in its normalization is supported at
closed points of \(B\). It does not change the generic residue field
\(k_B/k\), hence does not change \(\delta_B\), and it does not add a term
to (1). At the selected finite roots, a conductor or branch correction may
refine the local polar/contact data \((k_i,\rho,\beta,T)\); the reviewed
all-root identity already keeps those terms and every total-transform
component. For the m=9 frame \(d_i=4\), it gives, for each \(i\) and each
actual \(B\),
\[
 4\delta_B=3I_{i,B}+T^{\rm ret}_{i,B}
                    +T^{\rm miss}_{i,B}+T^{\rm exc}_{i,B}.       \tag{2}
\]
Multiplying by the actual \(\epsilon_B\) and summing the full prime list
recovers
\[
 4\mu=\sum_{B\mid\Gamma_3}\epsilon_B\bigl(
       3I_{i,B}+T^{\rm ret}_{i,B}+T^{\rm miss}_{i,B}
                        +T^{\rm exc}_{i,B}\bigr).                \tag{3}
\]
No conductor term remains outside the complete local intersections in (2).

For a missing \(B\), reviewed separation of distinct actual missing
primes over affine target points forces \(I_{i,B}=T^{\rm miss}_{i,B}=0\).
Thus its complete finite contact identity is
\[
 4\delta_B=T^{\rm ret}_{i,B}+T^{\rm exc}_{i,B},
 \qquad
 4\epsilon_B\delta_B=
      \epsilon_B(T^{\rm ret}_{i,B}+T^{\rm exc}_{i,B}).           \tag{4}
\]
The retained-source and exceptional capacities are not bounded. For retained
\(B\), the possible \(M_i\) contact and all other missing, retained, and
exceptional terms remain in (2) and (3); missing-prime separation does not
remove them. Every actual prime remains in (1) and (3).

The signed source values \(a_B=\operatorname{ord}_B(xy)\) are not weights
in the rank or effective contact identities. They remain separate data for
every \(B\), including zero and negative values; no sign is canceled,
discarded, or converted into a positive capacity estimate here.

## Disposition, first gap, and falsifier

The residue-algebra computation is an exact lemma but not a new ceiling:
its length is exactly the full DVR sum \(\sum\epsilon_B\delta_B\), while
the conductor support is at closed points and the associated contact totals
scale as \(4\delta_B\). A conductor jump therefore records local
redistribution/defect; from the reviewed data it does not bound the sum of
all retained, missing, and exceptional contacts. The abstract local model
\(\mathbb C[[s]]\subset\mathbb C[[u]]\), \(s=u^N\), has one factor with
\((\epsilon,\delta)=(N,1)\) and special-fiber length \(N\). It illustrates
that the DVR rank identity alone permits arbitrary length; it is only an
algebraic DVR control, not an actual Keller source or a source-compatible
family.

**Consumer:** `NORMALIZER_DIVISOR_BRIDGE`, for the remaining m=9
no-crossing profiles.

**First source gap:** a source-valid uniform bound on the complete weighted
contact/conductor capacity, or an independent bound for \(\mu\), derived
from the same finite normalizer and retaining every \((\epsilon_B,\delta_B)\),
all retained/missing/exceptional terms, and every signed \(a_B\). The
reviewed rank, divisor, separation, root, and RH identities provide no such
upper bound. The excluded two-missing-prime marked-crossing profile cannot
be reused to supply it.

**Decisive falsifier:** exhibit a source-valid trace/conductor identity with
an independently bounded right side that strictly caps (1) or (3), while
including all actual primes and all listed divisor classes and signs. An
abstract finite-algebra family, rank equality, or equation-level contact
allocation does not falsify this scoped no-go.

**Nonclaims:** no source-compatible unbounded family; no \(\mu<24\) or
other numerical ceiling; no use of the conditional \(\mu\ge24\) antecedent;
no m=9 exclusion or JC2 conclusion. Retained-prime and exceptional contacts
remain open.
