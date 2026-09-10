# JC2 — sole live dashboard

## Immutable terminal target

Original unrestricted JC2 over C, with all four polynomial inverse identities in [docs/target.md](docs/target.md), or an exact genuine plane Keller counterexample. The missing positive input remains r_d in radical(I_d) for EVERY d, where I_d contains ALL original coefficients of det DF-1. A formal inverse, a completed recurrence, or a restricted chart certificate is not the terminal theorem.

The preceding dashboard is preserved VERBATIM in [the historical snapshot](docs/history/PLAN-before-pole-local-coverage-20260910.md), using its unchanged Git blob 16d78c27b55ee55649461190f49d1a73687ef661. All prior files, scopes, reviews, provenance, controls, and frozen experiment references remain available. This shorter live dashboard incorporates the pole-local follow-through; it does not reclassify prior author proofs as independently reviewed.

## Current mathematical position — 10 September 2026

### The remaining theorem is the residual sector itself — 10 September 2026

[The reformulation note](research/resonance-regularity-reformulation-20260910/reformulation.md)
proves that full regularity of the chart-Y normalization at z=0 is equivalent
to every monomial x^i y^l of P and Q satisfying beta*i>=alpha*l (Theorem A),
and that this already contradicts [P,Q]=c at x=0 (Corollary A'). Together
with the reviewed relative-finiteness bridge of the noncoprime resonance
algebra, the "regular" alternative of the boxed producer is EMPTY, and the
producer is equivalent, modulo the reductions already recorded here, to

    (SECTOR) no P,Q with rectangle supports, monic corners, aligned leading
             y rows, [P,Q]=c!=0, and p,q not dividing each other.

(SECTOR) is the plane Jacobian conjecture in its classical residual form
(Abhyankar-Moh, Heitmann, Lee-Li Conjecture D). It is the target, not a
lemma inside a proof of the target. In the signed-weight packet's centered
chart this is the statement that its equation (11) can never be satisfied
by an actual Keller pair, so proving (11) means proving (SECTOR).

The same note gives the symmetric two-chart Magnus identity (Theorem B): under
both row alignments there is one finite combination S of fractional powers
P^(l/p), 1-p<=l<=q, whose positive-quadrant part is Q, whose remainder lies
in the corner quadrant {i<=1-alpha p, l<=1-beta p}, and whose corner
coefficient is c/(p(alpha-beta)); the chart-X and chart-Y Magnus constants
agree. The converse (Theorem B') needs no chart. (SECTOR) is thereby the
support condition (STRIP) on one finite linear combination of fractional
powers of P, with no differential equation left. This is a restatement, not
a producer.

Sector accounting from the reviewed coprime vertical-degree theorem: with
a=min, b=max of the two-line exponents, the case min(a,b)=1, gcd(p,q)=1 is
excluded; what remains is (S1) min(a,b)>=2 or (S2) min(a,b)=1 with
gcd(p,q)>=2. Published bounds any uniform theorem must exceed: maximal
degree >=108 (Moh 100; Guccione-Guccione-Horruitiner-Valqui arXiv:2204.14178),
gcd of degrees >=16 and not twice a prime (Heitmann 1990; Guccione-Guccione-Valqui
arXiv:1401.1784), prime gcd and (prime)(prime)-degree automorphism theorems
(Appelgate-Onishi, Nagata, Nakai-Baba). The repository's own sector
exclusions (coprime vertical degrees, quadratic variable, degree (6,9)) are
strictly weaker than these. The three-variable counterexample used as the
dimension control leaves the plane case open (Tao, 21 July 2026).

Evidence: `check.py` in that directory, 145 exact assertions in two fresh
processes with identical stdout, SymPy 1.14.0; hashes in `evidence.json`.
The independent audit in `audit.md` passed Theorems A, A', B, B' and
failed the first version's claim that the bridge was unnecessary; the note
was repaired as prescribed and not re-audited. No new exclusion, no degree-lowering transformation, no
counterexample, and no unrestricted JC2 result.


The active route is still direct JC2, not completion of unrestricted HC4 first. Retain the two-line reduction, the rectangle theorem, the all-parameter Magnus system, the coprime finite-algebra result, the relative finite algebra for noncoprime degrees, and all original support and mixed equations. The quadratic-variable theorem and degree-(6,9) exclusion remain scoped results, not an all-degree proof.

### PROVED HERE, author proof / independent review pending

The new [pole-local packet](research/pole-local-resonance-20260910/README.md) extends boundary alignment on the nonintegral-ratio side to arbitrary component powers p,q. No gcd(p,q)=1 is needed on that side. If both primitive multiplicities a,b exceed one, both boundary rows align; when one is one, only the other side is asserted. The integer-slope countercontrol is preserved.

After a suitable source exchange and translation, every actual primitive unbalanced two-line pair covered by the existing reductions therefore has leading y rows x^(alpha*p), x^(alpha*q), with 0<alpha<beta, gcd(alpha,beta)=1, beta>=2 and y-degrees beta*p,beta*q. This closes the separate arbitrary-powers normalization-coverage obligation of the previous dashboard, within that two-line reduction.

The [exact adapter](research/pole-local-resonance-20260910/boundary-and-ramification.md) uses x=z^beta, h=z^alpha, t=h*y+k. The correct normalized bracket is c*beta*z^(beta-alpha-1). Deck symmetry forces nu_i=0 unless beta divides i; every surviving Magnus parameter remains. This is derived character selection, not arbitrary zero-parameter specialization.

The first normalized tail is exactly c/[p*(beta-alpha)] z^(beta-alpha), with no invariant integration constant. The complete original-variable pole recurrence retains all mixed rows and resonances; its first forced coefficient has NONZERO divisor p*(beta-alpha). Do not claim that this scalar row immediately contradicts a pole.

### REFUTED inference / exact control

The [ramified-cover control](research/pole-local-resonance-20260910/cover-control.md) has polynomial cover coefficients, both polynomial constant rows, a full constant Jacobian for the extended base derivation, and normalization poles. It fails descent to the original polynomial ring. Even its top coefficients can descend while a lower constant row does not. Therefore nonzero scalar Jacobian plus polynomiality on an auxiliary cover is NOT a pole-removal theorem. This control is not a polynomial Keller counterexample.

### OPEN: the genuine all-degree producer

For g=beta*gcd(p,q), the full compatibility algebra remains finite over the resonance parameters k,d_2,...,d_(g-1), not over the coefficient base itself. Their positive-dimensional initial support is real, not a failed origin-only search.

If all those parameters were regular at z=0, the existing relative finiteness and normality would make every normalization coefficient regular. Then P(0,y),Q(0,y) would both be constant in y, contradicting the ORIGINAL nonzero Jacobian. The new adapter proves this suffix without incorrectly treating the ramified Jacobian factor as a unit.

What remains unproved is that all ORIGINAL polynomial coefficients, all cyclic descent characters, and all coupled Jacobian equations force this regularity, or instead supply an admissible polynomial degree reduction. This is still substantial mathematical work, not a missing merge or formalization step.

Continue the pole-local attack only with the original descent and support constraints retained. Do not replace them by regularity on the cover, retain only the scalar row, delete mixed terms, specialize surviving Magnus constants to zero, or count further fixed-degree exclusions as unrestricted progress. The original radical certificate is unchanged as an alternative terminal producer.

## Evidence boundary

The new checker passed 1253 exact assertions in two fresh processes with identical output; its executed Git blob is 6da4e20a7f0aba37115ce86841e13046d41e8101. [Evidence and replay instructions](research/pole-local-resonance-20260910/README.md) distinguish all-parameter paper identities from bounded tests. No independent reviewer, Lean verification, or new cluster result is claimed in this packet. Existing prior reviews retain only their recorded scopes.

The separately committed [full coupled recurrence packet](research/full-recurrence-20260910/README.md) and its sparse-chart certificate remain available. Neither it nor the present packet proves unrestricted JC2. Do not weaken the immutable target.
