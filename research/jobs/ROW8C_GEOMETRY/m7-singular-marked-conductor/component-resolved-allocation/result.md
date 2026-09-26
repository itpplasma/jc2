# Component-resolved allocation at singular marked points (m=7)

**Disposition: precise block with an exact conditional allocation formula.** The
reviewed identities determine the common marked scheme on every actual prime
and the normalized branch order of each output. They do not provide the
source-specific common-resolution labels and coefficients needed to evaluate
the retained, missing, and exceptional parts of \(T_{iB}\) at a
singular marked point. In particular, the normalization correction is a
length difference, not a signed component divisor that can be assigned from
target \(Q\)-values.

**Actual-source hypothesis.** All identities below are conditional on one
original m=7 split-chart Keller pair with its full finite normalizer and a
single common resolution of every actual prime over \(\Gamma_3\), both
outputs, and all exceptional divisors. The dispatched evidence supplies the
carrier and identities, but no such concrete source with evaluated local
tables. The graph edge advanced is therefore only a narrowing of
`NORMALIZER_DIVISOR_BRIDGE`: it isolates the exact local correction and the
component data required to allocate it; the edge remains open.


**Global path boundary.** No proof-graph edge is closed. The controller-paths
map retains the actual-source joint-geometry backup, but this conditional
allocation formula supplies neither the same-source marked-ring adapter nor a
complete component and infinity ledger feeding the downstream intersection
bound. `NORMALIZER_DIVISOR_BRIDGE` remains open.

## Fixed source identities

Fix one actual m=7 split-chart Keller source, its full finite normalizer, the
common resolution, the active \(\Gamma_3\), and **every** actual prime
\(B\to\Gamma_3\). For each prime retain its original source-centre pair
\((v_B(x),v_B(y))\), its signed \(a_B=v_B(xy)\), and its residue degree
\(\delta_B\); retained primes have both valuations nonnegative, while a
missing prime has at least one negative valuation. The sign of \(a_B\) does
not replace this pair and no \(a_B\le0\) prime is discarded.

Write \(\Delta_B=P_B-x_*\), \(h_i=g_i(P_B,Q_B)\), and
\(R(Y)=g_0(x_*,Y)=g_1(x_*,Y)\). The reviewed actual-prime identity is
\[
(h_0,h_1)=(h_i,\Delta_B)=(\Delta_B,R(Q_B)).
\]
At a marked normalizer branch \(b\mapsto y\), put
\[
s_b=\operatorname{ord}_b\Delta_B,\quad
r_b=\operatorname{ord}_bR(Q_B),\quad
\alpha_{i,b}=\operatorname{ord}_b h_i.
\]
The common normalized marked-scheme length is \(\min(s_b,r_b)\), counted
once on each branch. This is the intersection of the two output divisors with
the line divisor; it does not determine either \(\alpha_{i,b}\) separately.

## Same-point labels and the component formula

Use one common resolution for \(B\), \(P-x_*=0\), both marked divisors
\(M_i\), every other retained or missing source component, and every
exceptional divisor. At a point \(b\) over a singular marked point \(y\), let
\(\mathcal C_B(b)\) be the set of completed fibre-branch labels whose strict
transforms meet the lift of \(b\) at **that same normalizer point**. For a
label \((j,\gamma)\), keep its own component and contact
\(I_{b,j\gamma}=I_b(\widehat B,\widehat C_{j,\gamma})\). Keep separately
each other source component \(Z\), with its retained/missing status,
coefficient \(\rho_Z\), signed source coefficient where applicable, and
contact \(I_{b,Z}\). Keep each exceptional divisor \(E\) separately with its
total-transform coefficient \(\epsilon_E\) and contact \(I_{b,E}\).
Distinct labels or components remain distinct even if their target
\(Q\)-values agree.

The line-intersection identity, including vertical and exceptional excess, is
\[
s_b=\sum_{(j,\gamma)\in\mathcal C_B(b)}I_{b,j\gamma}
   +\sum_V\nu_V I_{b,V}+\sum_E\epsilon_E I_{b,E}.
\tag{1}
\]
Here \(\nu_V\) is the actual coefficient of the indicated vertical/missing
component in the total transform of \(P-x_*\). An empty label set is allowed;
then (1) records the vertical/exceptional terms that supply \(s_b\). A
target-value match alone does not put a label in \(\mathcal C_B(b)\).

For each output \(i=0,1\), write the complete divisor of \(h_i\) on this
same resolution as the marked component plus all other components. Its
branchwise ledger is
\[
\alpha_{i,b}=3 I_{b,M_i}+\tau_{i,B,b},\qquad
\tau_{i,B,b}=\sum_{Z\ne M_i}m_{i,Z}I_{b,Z}
                 +\sum_E m_{i,E}I_{b,E}\ge0.
\tag{2}
\]
The sum over \(Z\ne M_i\) is componentwise: it includes every retained and
missing strict-transform component with its own actual coefficient
\(m_{i,Z}\). The exceptional sum is kept separate. If a common-resolution
convention already includes exceptional components among the \(Z\), count
them in just one sum. No term is reassigned by comparing target values.
Summing (2) over all zero branches on each \(B\) gives the full two-output
ledger
\[
\delta_B d_i=3I_{iB}+T_{iB},\qquad
T_{iB}=\sum_b\tau_{i,B,b},\qquad i=0,1.
\tag{3}
\]
The complete sums include finite points and infinity. Equations (1)--(3) are
conditional allocation formulas: they become numerical only after the same
source supplies every label, coefficient, and contact.

At a singular point, put \(A=\mathcal O_{B,y}\), \(\bar A\) its semilocal
normalization, \(C=\bar A/A\), and \(J=(\Delta_B,R(Q_B))A\). The reviewed
normalization sequence gives
\[
0\to K_J\to A/J\to\bar A/J\bar A\to C/JC\to0,
\quad K_J=(J\bar A\cap A)/J,
\]
and therefore
\[
\ell(A/J)=\sum_{b\mapsto y}\min(s_b,r_b)
          +\underbrace{\ell(K_J)-\ell(C/JC)}_{\kappa_y(J)}.
\tag{4}
\]
The two terms in \(\kappa_y(J)\) must both be retained. This correction
adjusts the singular-ring length relative to branch lengths; it is not an
effective divisor and does not specify which retained, missing, or
exceptional component contributes to (2). Thus even evaluating (4) would
not by itself allocate \(T_{iB}\).

## What the evidence supports and the first missing datum

The actual-prime scheme identity and branch formula are reviewed with scope;
the complete-different and actual-incidence audits likewise establish their
identities while leaving same-source labels and contacts unevaluated. The
finite-duality/conductor calculation fixes the dualizing embedding defect
length \(\ell(C)\), but not \(\ell(K_J)\), \(\ell(C/JC)\), either output's
\(\tau_{i,B,b}\), or the sign of the full residual. The formal cusp and
finite-cover controls are not original-plane Keller sources and cannot fill
these entries. No actual singular marked m=7 local ring or complete
component table is present in the inputs.

Consequently there is no evaluated correction to allocate, no sign or bound
for either complete \(T_{iB}\), and no numerical component allocation here.
The exact missing input is one frozen original m=7 Keller source together
with its full normalizer and common resolution: for every \(B\), record
\((v_B(x),v_B(y),a_B,\delta_B)\); for every marked branch record the
same-point \(\mathcal C_B(b)\), all individual retained/missing/vertical
coefficients and contacts, every exceptional coefficient/contact, the
singular local ring and both lengths in (4), and both outputs' full finite
and infinity divisors. The negative and positive signs of \(a_B\) must both
remain in the table. Then (1)--(4) give a direct arithmetic check of the
allocation without equating target values to resolution labels.

**Verifier/review status:** the dispatched job is runnable. No
capsule-specific verifier is registered or run, and this result has not had
independent review. Cited identities have their stated prior scoped reviews;
this packet is not a promotion.

**Hostile actual-source falsifier:** on one admitted original m=7 Keller
source, find two distinct common-resolution labels through the same marked
normalizer point with equal target Q-value. The labels, coefficients, and
contacts in (1)--(3) must remain separate; merging them by target-value
equality fails even if the aggregate target divisor agrees. Compute the full
table and completed local ring there, check (1)--(4) branchwise, and evaluate
both $T_{iB}$. A discrepancy falsifies the allocation identities or transform
convention; a nonzero $\kappa_y(J)$ disproves replacement of (4) by normalized
branch length alone.

**First missing implication:** the general marked-ideal identity must be
connected to source-derived point labels, branchwise local rings, and
evaluated contacts on one actual carrier. Without that adapter, allocation
remains blocked at source-specific incidence data.
Scope is m=7 and NORMALIZER_DIVISOR_BRIDGE; no parent status or JC2 conclusion
follows.
