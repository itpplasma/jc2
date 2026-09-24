# Source-capacity audit for the m=9 prime sum

## Claim and scope

I find no source-valid upper bound for the complete degree
\[
  \mu=\sum_{w\mid v_3}\epsilon_w\delta_w
\]
in the frozen m=9 equations. The equations give exact local and per-prime
accounting, and the split two-prime admission remains conditional with
contribution at least 24. They supply no global capacity inequality for the
right side of this DVR formula. This is an obstruction report, not a source
counterexample or a construction of a Keller map.

## What the complete equations control

For every actual boundary prime \(B\) over \(\Gamma_3\), the frozen ledger
keeps all roots, all local terms, and gives
\[
 e_b(m_i(\alpha)-k_i(\alpha))=\rho_b+1-\beta_b,
 \qquad
 e_bm_i(\alpha)=S_{i,B,b}
 =\sum_{D\ni b}c_{i,D}I_b(C_B,D).
\]
The second sum includes retained-source, missing, and exceptional divisor
components with their full coefficients. Summing over a full root fiber gives
\(\sum_{b\mapsto\alpha}e_b=\delta_B\); the all-root RH identity assigns
every ramification point to a selected root, another finite value, or infinity.
For the m=9 frame, \(d_0=d_1=4\), so the complete contact on each such prime
is \(\sum_b S_{i,B,b}=4\delta_B\). This is an exact contact total, not a
bound on \(\epsilon_B\delta_B\).

At a simple-root incidence with either named coefficient-three component
\(M_i\), the reviewed source equations force \(e_b=3\), \(\beta_b=T_b=0\)
and spend two RH units. Separately, the source-boundary adapter gives
\(\epsilon_B=r_B+1\ge4\) for that prime. If the two distinct degree-three
slots are actual primes, the DVR formula therefore gives their conditional
cost \(3\epsilon_{B_0}+3\epsilon_{B_1}\ge24\). It does not constrain the
remaining summands from above.

## Missing global constraint

The root/Jacobian/contact/RH equations are per-prime. They do not relate the
indices \(\epsilon_B\) of different primes, cap the coefficients \(r_B\)
across the complete original-source blowup history, bound the number or
residue degrees of unmarked primes, or account for the retained affine primes
that also occur in the DVR sum. The complete contact total and RH budget depend
on \(\delta_B\), while the degree sum weights that residue degree by
\(\epsilon_B\). Nonnegative omitted DVR summands cannot be discarded to make
an upper bound. Retained, missing, and exceptional terms are already retained
inside each local divisor sum; their actual component-resolved values are
unknown, and no cross-prime cancellation or reassignment is valid.

The formal parameter check makes the gap explicit. If one holds the reviewed
two degree-three curve ledgers fixed, the displayed per-prime equations do not
contain \(\epsilon_B\); the adapter adds only \(\epsilon_B=r_B+1\ge4\) at
the marked primes. As arithmetic bookkeeping, setting both indices to an
integer \(N\ge4\) would make their DVR contribution \(6N\), with every
curve-ledger contact and RH equation unchanged. This is **not** an actual
source realization: it does not provide one common field extension, the fixed
source's complete blowup history and boundary divisors, or a complete list of
actual valuations. In particular, it does not show that a fixed m=9 Keller
source permits variable \(r_B\). It only identifies that the frozen
per-prime equations themselves contain no upper-capacity datum for those
indices.

A valid ceiling needs a source-wide invariant or theorem that bounds the
complete weighted valuation sum, for example a bound from the unchanged
source's global projective fiber/intersection data together with its complete
boundary and affine-prime decomposition. Concretely, the needed input is a
complete list of all \(w\mid v_3\), their \((\epsilon_w,\delta_w)\), and a
source-level inequality controlling
\(\sum_w\epsilon_w\delta_w\) (or an independently proved bound on \(\mu\)
from that same source). The listed identities and controls provide neither.

## Disposition

No new bounded-right-side inequality follows from the frozen source equations.
No actual source-valid \(\mu<24\) ceiling, exclusion of the conditional
split profile, or m=9/JC2 conclusion is established.
