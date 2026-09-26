# m=9 all-source profile exhaustion after prime admission

24 September 2026. **NARROWED.** The remaining root data admit exact
per-prime and complete weighted contact ledgers, but current evidence does
not determine their source incidences or bound their total contact capacity.
A degree-two curve profile satisfies the reviewed numerical identities
without the excluded marked rows; it is not an actual Keller source or a
counterexample.

## Frozen source and reviewed boundary

Capsule snapshots at the initial dispatch, the controller refresh, and the
final refresh are preserved in `context.txt`, `context-bda5.txt`, and
`context-current.txt`; exact input hashes are in `source-pins.json`. The
base commit is `174a539913dec584bfda74d25249a4ac957855c8`, equal to fetched
`origin/main`; the current working-tree capsule and graph are separately
hash-pinned. The child packets retain their own earlier base commits. All
claims concern the original Keller pair, its finite normalizer, and one
common source completion. No target curve is used as a substitute source.

The reviewed root data are disjoint sets with
\[
 Z_0:(m_0(\alpha))=(2,1,1),\qquad
 Z_1:(m_1(\alpha))=(1,1,1,1),\qquad d_0=d_1=4.
\]
The exact split ledger assigning a selected simple root of each output to
the two marked degree-three slots is excluded as an actual missing-prime
incidence. The local-rings review audits that exact same-source marked
profile; the newer prime-admission review proves distinct actual missing
primes cannot meet over the affine target. These reviews do not realize or
exclude the abstract curve slots. The separation result is scoped to missing
primes; possible contacts of retained primes over \(\Gamma_3\) with the
marked \(M_i\) remain open.

## Exhaustive necessary ledger

Let \(\mathcal P_3\) be every height-one prime of the finite normalizer over
\(\Gamma_3\). Keep its disjoint retained and missing parts
\(\mathcal R_3\) and \(\mathcal B_3\). For each \(B\in\mathcal P_3\),
retain the actual normalization, the finite residue map
\(q_B:\widetilde B\to\widetilde\Gamma_3\simeq\mathbb A^1\), its degree
\(\delta_B\), and each point \(b\) above every root \(\alpha\in Z_i\),
with ramification index \(e_b\). At each root fiber
\[
 \sum_{b\mapsto\alpha}e_b=\delta_B.
\]

For every component \(D\) in the resolved zero divisor of
\(g_i\circ\pi\), record its full coefficient
\(c_{i,D}=\operatorname{ord}_D(g_i\circ\pi)\) and intersection
\(I_b(C_B,D)\), retaining the component's retained, missing, or
exceptional provenance. The exact divisor restriction is
\[
 S_{i,B,b}:=\sum_{D\ni b}c_{i,D}I_b(C_B,D)
     =e_bm_i(\alpha),\qquad
 \sum_{\alpha\in Z_i}\sum_{b\mapsto\alpha}S_{i,B,b}=4\delta_B.
\]
Thus each point's contact mass has the exhaustive category partition
\[
 S^{\rm ret}_{i,B,b}+S^{\rm miss}_{i,B,b}+S^{\rm exc}_{i,B,b}
     =e_bm_i(\alpha),
\]
where each category is itself the full sum of coefficient-times-
intersection terms. The equation gives necessary integer data only; it does
not assert that any chosen partition is realized by a source.

For a missing prime \(B\), the reviewed source-completion result gives
\(\widetilde B\simeq\mathbb P^1\), so its full ramification sum is
\(\sum_{b\in\bar B}(e_b-1)=2\delta_B-2\). For a retained prime, keep its
actual smooth projective completion of genus \(g_B\); the general formula
is
\[
 \sum_{b\in\bar B}(e_b-1)=2g_B-2+2\delta_B.
\]
No rationality or genus bound for retained primes is supplied by the
boundary result. In either case, partition this entire sum into the fibers
over \(Z_0\sqcup Z_1\), finite values outside those roots, and infinity.
Count each source point once in the disjoint-union equation.

On each missing boundary prime retain the reviewed full-J relation
\[
 e_b\bigl(m_i(\alpha)-k_i(\alpha)\bigr)
   =\rho_b+1-\beta_b,\qquad
 \rho_b=\sum_{C\ne C_B}r_C I_b(C_B,C),\quad
 r_C=\operatorname{ord}_C(dx\wedge dy).
\]
Keep every signed \(r_C\), the full residual branch term \(\beta_b\), and
the actual polar order \(k_i\). The cited pointwise adapter is for missing
boundary primes; no unproved transfer to a retained-prime completion is
used here. The prime-admission review further forces
\(S^{\rm miss}_{i,B,b}=0\) on a missing \(B\) whenever the terms would come
from distinct missing primes over \(\Gamma_i\); retained and exceptional
terms remain in its contact sum. It does not settle contacts involving a
retained prime \(B\).

Finally keep generic DVR data separate from root ramification. Write
\(\epsilon_B\) for the generic coefficient of \(\pi^*f_{\Gamma_3}\) and
\(\delta_B\) for residue degree. The full sum is
\[
\boxed{\mu=\sum_{B\in\mathcal P_3}\epsilon_B\delta_B}.
\]
For retained primes, etaleness gives \(\epsilon_B=1\); on missing boundary
primes the reviewed source-order formula is
\(\epsilon_B=r_{C_B}+1\). Neither coefficient is the pointwise
ramification \(e_b(q_B)\), and there is no identity
\(\sum_B\delta_B=3\). The separate signed source exponent
\(s_B=v_B(xy)\) (called \(a_B\) in the m=7 budget) is not this positive
generic coefficient; keep its sign wherever that separate source ledger
applies and do not transfer the m=7 capacity inequality to m=9.

The independently reviewed complete-sheet budget strengthens this to an
exact weighted contact identity. For either output \(i\), define
\[
 I_{i,B}=\sum_{\alpha\in Z_i}\sum_{b\mapsto\alpha}I_b(C_B,M_i),
 \qquad
 T^{\rm ret}_{i,B}=\sum_{\alpha,b}\sum_{D\in\mathcal R_i}
       c_{i,D}I_b(C_B,D),
\]
and define \(T^{\rm miss}_{i,B}\) and \(T^{\rm exc}_{i,B}\) by the same
sum over other missing components and exceptional components, respectively;
\(\mathcal R_i\) is the retained part of the pullback divisor excluding
\(M_i\). All sums use the complete root fibers, full coefficients, and
actual intersections. Since \(M_i\) has coefficient three, summing the
per-prime identity with weight \(\epsilon_B\) gives
\[
 4\mu=3\sum_{B\in\mathcal P_3}\epsilon_B I_{i,B}
 +\sum_{B\in\mathcal P_3}\epsilon_B\bigl(
 T^{\rm ret}_{i,B}+T^{\rm miss}_{i,B}+T^{\rm exc}_{i,B}\bigr).
\]
For a missing \(B\), reviewed separation kills \(I_{i,B}\) and
\(T^{\rm miss}_{i,B}\), so its complete finite-root contact is
\[
 4\delta_B=T^{\rm ret}_{i,B}+T^{\rm exc}_{i,B}.
\]
The retained-plus-exceptional contacts are required terms, not omissions
licensed by the no-crossing theorem. For retained \(B\), keep possible
\(M_i\), other missing, retained, and exceptional contacts in the full
weighted sum. The displayed capacity equals \(4\mu\) by identity; the
reviewed inputs supply no independent bound on it and hence no upper bound
on \(\mu\). The complete-sheet identity and this no-ceiling scope are
independently audited in the pinned `m9-degree-ceiling/sheet-budget` review.
The separate post-separation review also audits that the source-tree lemma,
intersection form, and same-field degree formula add no restriction to the
remaining no-crossing profiles from the stated evidence. Those controls do
not provide actual prime placements, proximity data, or a bound on the
retained and exceptional contact terms; they are not a source-wide exclusion.

## Nonlinear RH test and exact residual

The independent `nonlinear-rh` review verifies an equation-level profile
with
\[
 q(u)=\frac{\eta u^2+\gamma}{u^2+1},\qquad \eta\ne\gamma,
 \qquad \gamma,\eta\notin Z_0\cup Z_1.
\]
This degree-two map has index two over \(\gamma\) and \(\eta\), simple
unramified poles over infinity, and two distinct unramified preimages of
each root. Taking \(k_i=m_i-1\), \(e_b=1\), and numerical ledger values
\(\rho_b=\beta_b=0\) satisfies the pointwise identity; putting the entire
contact mass in an aggregate residual \(S^{\rm ret}+S^{\rm miss}+S^{\rm
exc}=e_bm_i\) gives totals \(8=\delta d_i\) for both outputs. Root
ramification is zero, while the two nonroot finite branch points contribute
\(2=2\delta-2\). This shows that the displayed numerical identities do
not force root triplicity after the marked rows are removed. It assigns no
actual component incidence, boundary order, \(\epsilon_B\), signed
\(s_B\), or DVR summand.

The remaining alternatives are therefore exhaustive only as a source-data
table: (i) retained primes over \(\Gamma_3\), including possible \(M_i\)
contacts; (ii) missing primes, separated from every distinct missing
prime over \(\Gamma_i\), with contact carried by retained and exceptional
components; and (iii) all mixtures of these cases across every actual
prime, root, and branch, subject to the complete divisor, local Jacobian
where reviewed, genus-dependent RH, and full DVR equations above. No
current input selects or eliminates every such table.

The conditional cost \(\mu\ge24\) remains valid if the two degree-three
slots are realized as distinct actual missing primes with their marked
\(M_i\) incidences and the source-order hypotheses. The reviewed
missing-prime separation rules out that antecedent. It gives no \(\mu\)
bound for retained-prime slots or the remaining profiles.

**First gap / falsifier.** A universal exclusion needs a new actual-source
constraint on the remaining retained, exceptional, and residual terms, or
an independent bound on the complete weighted contact capacity in the
all-prime identity. For each missing \(B\), the remaining contact terms reduce to
retained-plus-exceptional contacts; a global bound must also cover retained
\(B\)'s and their full contact terms. A source-valid full incidence table
for the same \((F,Y,\pi,S)\), after removing the forbidden missing-prime
marked rows, would refute universal exclusion. The curve-level degree-two
profile is not such a table. No all-root triplicity, m=9 exclusion, \(\mu\)
upper bound, or JC2 conclusion follows.
