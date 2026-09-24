# Independent review: degree-two m=9 root/RH profile

**VERDICT: PASS WITH SCOPE.** The degree-two rational map and its displayed
rootwise and aggregate ledger satisfy the cited equation-level identities.
The profile is not an actual-source incidence construction.

## Freeze and evidence

The frozen candidate digest matches `result.md`:
`8fd9085d726e5b144368933e65916969594779ea54eace9bdeea623a0ac37670`.
All eight input digests in `freeze.json` match the current files: source-boundary
RH result/review, source-divisor result/review, all-root incidence result/review,
and local-rings result/review. The freeze names `result.md` as the candidate;
there is no separate `candidate.patch` in this package.

I checked the exact source-boundary RH and all-root proofs and reviews. They
establish rationality of each actual boundary-prime normalization, the complete
local divisor restriction, the pointwise full-J identity, and the per-prime RH
partitions under their stated actual-source hypotheses. They leave the actual
incidence and full local ledger unspecified. The newer reviewed
`m9-prime-admission-astra` result is an additional boundary: it excludes actual
finite incidences between distinct missing primes over different image curves,
including the marked \(M_i\) rows. Its review explicitly leaves the remaining
\(T_{i,B}\), signed boundary orders, total \(\mu\), and other m=9 incidences
unbounded. The degree-two profile has no marked (M_i) incidence and makes no
claim to realize its residual contacts in a source.

The candidate's first-gap paragraph lists whether either \(M_i\) meets a
given actual \(B\to\Gamma_3\) as unknown. Refine this by prime type: the
prime-admission boundary rules out such contact when \(B\) is a distinct
actual missing prime, since distinct missing primes over \(\Gamma_3\) and
\(\Gamma_i\) cannot meet. It does not address retained primes over
\(\Gamma_3\), whose possible \(M_i\) contact remains open. This scope update
does not affect the degree-two numerical control; the remaining source gap
includes the complete component ledger and whether an actual prime profile
realizes these equations.

## Map, fibers, contacts, and RH

For
\[
q(u)=\frac{\eta u^2+\gamma}{u^2+1},\qquad \eta\ne\gamma,
\]
the numerator and denominator have no common projective zero, so this is a
degree-two morphism \(\mathbb P^1\to\mathbb P^1\). Its derivative is
\(2u(\eta-\gamma)/(u^2+1)^2\). Thus \(u=0\) and \(u=\infty\) are the two
ramification points, each of index two, over \(\gamma\) and \(\eta\),
respectively. The denominator has two distinct roots \(u=\pm i\); since
\(\gamma\ne\eta\), these are simple poles and unramified points over target
infinity. This gives total ramification \(2=2\delta-2\).

Every root \(r\in Z_0\sqcup Z_1\) differs from \(\gamma,\eta\), so its fiber
has two distinct finite unramified points. Hence \(\nu_0=6\), \(\nu_1=8\),
and root ramification is zero. The smooth parameterization has derivative
\((2z,3z^2+1)\), which never vanishes, so \(k_i=m_i-1\) applies at all the
listed roots, including the double root. With the stated numerical assignments,
\(e_b(m_i-k_i)=1=\rho_b+1-\beta_b\) pointwise.

For \(i=0\), \(K_0=1\), \(\delta(d_0-K_0)=6=\rho_0+\nu_0-\beta_0\), and
the complete contacts total \(4+2+2=8=\delta d_0\). For \(i=1\), \(K_1=0\),
\(\delta(d_1-K_1)=8=\rho_1+\nu_1-\beta_1\), and four simple-root fibers
contribute \(2\cdot4=8=\delta d_1\). In each per-output RH partition the
root ramification is zero, the two finite critical units lie outside that
output's root set, and infinity contributes zero; thus \(0+2+0=2\). For the
disjoint union of root sets, the same complete partition is \(0+2+0=2\delta-2\),
counting each source point once. No infinity or nonroot term is omitted.

The residual values \(T_b=S_{i,B,b}\) are aggregate placeholders for the full
contact from other components. They do not specify actual components or
incidences. No \(e_b\) is identified with \(\epsilon_B\), no signed \(a_B\) is
assigned, and no prime is deleted from the generic DVR sum. The conditional
\(\mu\ge24\) remains confined to realization of the distinct marked
degree-three slots with their stated incidences; it does not transfer here.

## Scope and disposition

**FIRST BAD BRIDGE:** None in the claimed map calculation, pointwise numerical
ledger, contact sums, or RH partitions.

**SCOPE:** This is an equation-level degree-two control showing that the
pointwise full-J identity, complete contact totals, and per-prime/disjoint-union
RH bookkeeping alone do not force root ramification or triplicity.

**NON-CLAIMS:** No actual \(B\), source incidence, component-resolved \(T_b\),
\(\rho_b\), \(\beta_b\), or actual Keller source is constructed. No universal
exclusion of the remaining source profiles, m=9 exclusion, bound on remaining
all-prime contributions or \(\mu\), or JC2 conclusion follows. The separate
reviewed marked-incidence exclusion is preserved and not reproved here.
