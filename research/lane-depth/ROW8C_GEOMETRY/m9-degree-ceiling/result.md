# m=9 source degree ceiling: scoped no-go for current estimates

24 September 2026. **NARROWED; no source refutation.** The reviewed
prime-admission result forbids the exact finite marked crossings of two
distinct actual missing primes. The recorded \(\mu\ge24\) calculation is
therefore only a conditional ledger cost, not an active antecedent for that
actual-missing-prime profile. This package tests remaining no-crossing or
other actual profiles. The listed equations and tested intersection
identities supply no bounded right side; they do not establish a
source-realized family with unbounded \(\mu\).

## Exact scope and inputs

Fix one unchanged m=9 Keller source, its complete finite normalizer over the
actual component \(\Gamma_3\), and the reviewed full source completion. Sum
over every actual prime \(B\mid\Gamma_3\), including unmarked primes. For
each such prime, retain \((\epsilon_B,\delta_B)\), the complete normalized
root fibers, and every retained-source, missing, exceptional, and residual
intersection term in the local divisors. The source-pinned equations and
reviews are listed in `source-pins.json`.

The exact identities used here are:

* The generic DVR degree formula is
  \(\mu=\sum_{B\mid\Gamma_3}\epsilon_B\delta_B\), with every prime
  included and each summand nonnegative.
* The source-Jacobian identity at a selected root is
  \(e_b(m_i-k_i)=\rho_b+1-\beta_b\). The complete contact sum is
  \(S_{i,B,b}=e_bm_i=\sum_D c_{i,D}I_b(B,D)\), including all components.
* On a smooth rational boundary prime, the complete finite-root ramification
  sum is bounded by \(2\delta_B-2\). The all-root sums retain finite
  nonroot and infinity ramification.
* The generic divisor coefficient satisfies
  \(\epsilon_B=r_B+1\), where \(r_B=\nobreak\operatorname{ord}_B(dx\wedge dy)\).
  For an actual prime meeting either named \(M_i\), the reviewed blowup
  history gives \(r_B\ge3\), hence \(\epsilon_B\ge4\).

These statements are independently reviewed with the scopes in the pinned
files. If the two distinct degree-three slots were realized by actual primes
with the specified marked incidences, their two DVR summands would be at
least \(3\cdot4\) each, so \(\mu\ge24\). The reviewed separation
result rules out that finite-crossing antecedent when both primes are
distinct and actually missing. It does not rule out retained-prime contacts,
abstract curve slots, or other no-crossing actual profiles. Thus 24 is not
an actual-source lower bound for the remaining profiles.

## Why the listed equations do not yield a ceiling

The pointwise Jacobian, complete contact, and RH equations are per-prime.
Their degree terms scale with \(\delta_B\); in particular
\(\sum_{b\mapsto Z_i}S_{i,B,b}=\delta_B d_i\), while RH has right side
\(2\delta_B-2\). Neither identity gives a bound on \(\delta_B\), on
\(r_B\), on the number of primes, or on the sum over the complete prime
list. The full Jacobian comparison relates \(\epsilon_B\) to \(r_B\) but
does not bound either one above. The residual variables \(\rho,\beta,T\)
and all divisor components remain in the identities; none supplies a
source-wide upper estimate when summed over the primes.

At the equation-ledger level, the reviewed two degree-three rational maps
already satisfy every displayed pointwise, full-contact, and per-slot RH
equation with both marked rows retained. They are explicitly not actual
finite-normalizer primes. Even the conditional divisor coefficient relation
only sets \(\epsilon_j=r_j+1\ge4\) on those rows. For any integer
\(N\ge4\), assigning \(r_0=r_1=N-1\) leaves the displayed curve equations
unchanged and assigns the two formal DVR summands total \(6N\). The same
equations impose no cap on additional unmarked prime summands. This falsifies
an algebraic inference from those equations alone. It is **not** an actual
source-compatible family, Keller-map construction, or refutation of a
stronger theorem using additional source geometry. The separate
source-capacity audit is preserved at `source-capacity/result.md`.

The closest hostile controls sharpen the boundary of this conclusion. The
degree-three split ledger passes all displayed curve equations but does not
realize primes. The source-tree control permits private marked branches; the
later actual-prime separation forbids the specified finite crossing for
distinct actual missing primes. Neither result classifies retained or
exceptional profiles. The source-boundary adapter gives the conditional
coefficient cost \(\epsilon_B\delta_B\ge12\) for an actual missing prime
with a named incidence, but no upper estimate. The target-only rational-map
control likewise cannot be promoted to a source.

The distinct projective end-degree check gives a source-level identity on a
generic smooth elliptic member \(E_c=(H=c)\) of the target pencil. If
\(s_c=|D\cap E_c|\) for the complete nonproper set, and the normalized
components of its finite étale source cover have total genus \(G_c\),
component count \(n_c\), and all removed ends \(r_c\), then
\(\mu(1+s_c)=2G_c+r_c-2n_c\). All four generic points
\(E_c\cap\Gamma_3\) contribute
\(4\sum_{w\mid v_3}(\epsilon_w-1)\delta_w\) to the compactified curve
ramification. If both distinct marked degree-three primes are actual, this
conditional contribution is at least
\(4\cdot2\cdot3\cdot(4-1)=72\) if both incidences occur on actual
primes satisfying the coefficient bound. For two distinct actual missing
primes, the required finite crossings are forbidden; retained-prime contacts
remain a separate unresolved profile. In either case this ramification term
is only a lower cost. The other components of \(D\), all source genera, and
all boundary and infinity ends remain uncontrolled. The projective projection formula gives
\(A^2=\mu\) and \(A\cdot\phi^*\bar\Gamma_3=3\mu\), which restates the
same degree sum without a bounded right side. Componentwise Riemann–Hurwitz
on that actual pencil restriction sums exactly to the same genus/end
identity; it does not bound the other horizontal components or infinity
fiber (`elliptic-fibre/result.md`). The ample-divisor test gives only
\(\mu=A^2\le(A\cdot H)^2/H^2\) for an ample source divisor \(H\), and
\(A\cdot H\) is uncontrolled by the pinned data (`relative-ample/result.md`).
The complete finite-root sheet identity further shows that, for each
actual missing \(B\mid\Gamma_3\), separation forces its four finite
contacts per residue sheet to come from retained or exceptional divisors:
\(4\delta_B=T^{\rm ret}_{i,B}+T^{\rm exc}_{i,B}\). For retained primes,
the possible \(M_i\)-contact remains in the full sum. No independent bound
on the complete weighted contact capacity is known; see
`sheet-budget/result.md`.

## First gap and required extra invariant

No actual-source upper inequality for
\(\sum_{B\mid\Gamma_3}(r_B+1)\delta_B\) has been derived. A valid
\(\mu<24\) ceiling for the remaining profiles needs an independent,
source-wide capacity theorem for the complete generic-DVR decomposition.
Equivalently, one must bound the full weighted finite-root contact capacity
in `sheet-budget/result.md`, including retained primes and every exceptional
correction, or prove a uniform bound for \(A\cdot H\) against a specified
ample class. Such a bound must come from the same polynomial source and
completion; it cannot be replaced by curve RH or target degree.

**MODE / RESULT:** FALSIFY / the listed equations and tested intersection
identities do not imply a bounded \(\mu\) at equation level. This is not an
actual-source unbounded family or a source refutation.

**FIRST GAP:** an actual-source, source-wide bound on the complete weighted
contact/Jacobian capacity for every prime over \(\Gamma_3\), including
retained and missing primes and exceptional corrections. The exact
finite-crossing antecedent for two distinct actual missing primes is
excluded and cannot supply that bound.

**HISTORICAL CONDITIONAL ONLY:** imposing both specified finite marked
incidences on two distinct actual missing primes costs \(\mu\ge24\), but
reviewed separation excludes that antecedent. No \(\mu\ge24\) claim is
made for remaining profiles.

**NON-CLAIMS:** no source realization of the curve ledger, no actual-source
unbounded family, no \(\mu<24\) estimate, no m=9 exclusion, and no JC2
conclusion.
