# Independent proof audit: N=11 marked multiplicity-four germ

**VERDICT: PASS.** Under the pinned conditional entrance and exact
local hypotheses, the N=11 marked germ is impossible for all seven permitted
branch values. No unsupported bridge remains inside this local sector. The
complete-diagram entrance and its realization by an actual Keller source
remain conditional and are not established here.

## Freeze and evidence

The declared base commit `8c323cc2c1ef730da32a274d1510796bc0b1d03d` exists.
The result, candidate patch, certificate script, contact table, and all 20
listed dependency hashes match `freeze.json`. The candidate patch is the
declared add-only patch for `result.md`; that file is absent at the base, as
expected. The entrance result/review and N=7/N=8–10 packets match their
separately pinned hashes. The entrance review verdict is
INDEPENDENT-PASS-WITH-SCOPE and explicitly leaves actual framework and
tubular-neighborhood realization open.

The requested certificate ran under a 120-second timeout and exited
successfully. I independently generated the orbit partitions and used a
separate bottom-up integer-allocation DP. It found 7 off-aligned patterns
with minimum 13 for each of the seven values
\(\mu_\beta=16,18,20,22,24,28,30\), and 30 aligned patterns with minimum
17 for each value. All pattern/value allocations were feasible. This is an
independent arithmetic check of the finite recurrence; the proof of the
analytic valuation and orbit reductions remains mathematical input, not a
consequence of the enumeration.

## Local implication audit

For a tangent component with \(\operatorname{ord}_t(c)=m\) and
\(\operatorname{ord}_t(u)=q>m\), the quartic jet has terms
\(a u^4+b u^3c\), with \(b\ne0\). If \(q<3m\), then
\[
3q+m<4q,\qquad 3q+m<q+7m,\qquad 3q+m<16m.
\]
The first inequality uses \(q>m\); the second is equivalent to \(q<3m\);
the third follows from \(q<3m\). Every higher-degree term involving (u)
has value at least \(q+7m\), and the pure-(c) restriction has order at
least \(16m\). Thus \(b u^3c\) is the unique initial term and
\(\operatorname{ord}(X\circ F)=3q+m\). Since (C\to\beta\) has
normalization degree \(k_C\), a generic line has pullback order
\(4k_C\). Therefore (4\mid(3q+m)\) in this range. There is no
rounding-based inference here.

The scalar order-four action has branch orbits of sizes 1, 2, or 4. For a
size-one orbit, the stabilizer acts on the normalization parameter by a
primitive fourth root; equivariance of both coordinate functions forces
(m\) odd and \(q\equiv m\pmod4\). For a size-two orbit, its order-two
stabilizer acts by (-1), forcing (m,q) odd. A size-four orbit has no
stabilizer congruence. These arguments depend on the scalar action and
orders, so they also apply when all tangent directions are aligned with
\(D\). Adding the exact divisibility condition only removes impossible
allocations.

For each atom, the cost is
\[
s\left\lceil\frac{\min(3q+m,q+7m,16m)}4\right\rceil.
\]
The recurrence ranges over every legal integer (q>m) with the specified
total contact. Its range is finite because each atom consumes (s q) of the
fixed contact total. The independent enumeration confirms its stated minima
and witnesses:

- Off-aligned: the (D)-tangent multiplicity is 5, contact is
  \(4\mu_\beta-7\), and the minimum cost is 13. The other tangent group has
  multiplicity 4 and hence degree cost at least 4, so \(K_E\ge17\).
- Aligned: the total multiplicity is 9, contact is
  \(4\mu_\beta-3\), and the minimum cost is 17, so \(K_E\ge17\).

The witness allocations have costs (3+4+6=13) and (3+4+10=17),
respectively, and satisfy the scalar congruences and the extra divisibility
test when (q<3m). They witness sharpness of the relaxed allocation minima;
they are not claimed to be map germs.

Finally, the pinned degree data force
\[
K_E=\deg(F)-7\deg(D\to\beta)=44-7\cdot4=16.
\]
This contradicts both tangent-case lower bounds. In particular the distinction
between the local \(\Delta_{\rm loc}=4\), \(\mu_\beta\), and the cyclic-chart
\(\mu(H)=53\) is maintained; none is substituted for another.

## Required disposition

- **REVIEWED SCOPE:** The exact N=11 finite-germ obstruction for the seven
  listed branch Milnor values, conditional on the frozen complete-diagram
  entrance and local quotient, Jacobian, divisor, and degree data.
- **FIRST BAD BRIDGE:** None inside that conditional local sector.
- **EVIDENCE:** Frozen hashes and base verified; exact certificate completed
  within timeout; independent partition/allocation computation reproduces all
  7 and 30 pattern minima; analytic unique-initial-term and degree arguments
  checked above.
- **REPLACEMENT ARGUMENT:** None needed.
- **CONDITIONAL SUFFIX THAT SURVIVES:** Both tangent cases force
  \(K_E\ge17\), contradicting the divisor-forced \(K_E=16\), for every
  allowed \(\mu_\beta\).
- **UNNECESSARY DEPENDENCIES:** The N=7 and N=8–10 exclusions are not needed
  for this N=11 contradiction; they are needed only for the broader statement
  that no marked value in 7 through 11 remains.
- **NON-CLAIMS:** No existence or realization of the complete Borisov diagram,
  no actual Keller-map construction or exclusion outside this marked local
  sector, and no unrestricted JC2 conclusion. The recurrence witnesses are
  not finite-map germs.
- **REOPENING CONDITION:** A change to a pinned local hypothesis or a new
  local construction/lemma that evades the unique-initial-term divisibility,
  scalar orbit restrictions, or the checked contact lower bounds; source-level
  promotion separately requires resolving the complete-diagram realization.
