# Independent review: N=8,9,10 residual-cover supplement

24 September 2026. Fresh review of the exact frozen supplement only. The source entrance is treated as conditional; this review does not promote it, alter the proof graph, or establish a Keller realization.

## Freeze and scope

**WITH-SCOPE.** All six output hashes in `n8-n10-supplement-freeze.json` match: supplement, table script/output, aggregate checker/output, and add-only patch. The pinned prior germ result/patch/freeze, source entrance result/review/freeze, and cyclic-chart proof/review hashes also match. The add-only patch has five new-file sections and no deletions or modifications. `git apply --check` cannot be used in this checkout because those exact new files already exist; the patch digest matches and its sections are all `new file mode` additions. Both enumeration programs were run and exactly reproduced their frozen outputs.

The source entrance remains conditional as stated by the frozen source-screen review. The prior germ review supports the seven branch Milnor values and the N=7 exclusion under its local hypotheses. The cyclic-chart review supports the identity used here under its stated finite quotient/chart premises. No conclusion below removes other source sheets, the four index-one primes, or any other summand in the global Euler-defect ledger.

## Verdict

**PASS WITH SCOPE for the N=8,9,10 supplement.** I found no unsupported bridge in its local argument. Under the pinned entrance and local data, N=8 and N=9 contradict `K_E >= mult(E)=9`; N=10 contradicts the stronger tangent-sensitive lower bounds. The argument leaves N=11 open and makes no global Keller-realization claim.

## Independent reconstruction

The deck scalar has order four, so smooth-cover Taylor terms occur in degrees divisible by four. Since `J_F` has exact order six, the degree-four initial forms are nonzero and their binary Jacobian equals the degree-six term `lambda*u^6`. Writing their gcd as `A` of degree `k` and the coprime residual forms as degree `d=4-k` gives `A^2 J(p,q)=lambda*u^6`; hence `A` is a power of `u` and the rational map `[p:q]` ramifies only at that point. For `d>=2`, total ramification `2d-2` exceeds the maximum `d-1` at one point. `d=0` makes the Jacobian zero. Thus `d=1,k=3`, and a generic target linear combination has quartic jet `u^3 ell`.

For a multiplicity-four target branch, `in_4(h)` is the fourth power of its tangent linear form. Therefore `h o F` has order 16 and leading form proportional to `u^12 ell_beta^4`. From `h o F=u^7 e` with reduced residual divisor, `mult(E)=9` and `in_9(e)` is proportional to `u^5 ell_beta^4`. For each component, a generic target line has intersection `4 k_j` with its image pullback, since its intersection with beta is four and the component maps with degree `k_j`. Its source-order lower bound is at least `4m_j`; hence `k_j>=m_j`. Also the generic divisor degree gives `K_E=4N-28=4(N-7)`. Since component multiplicities sum to nine, N=8 (`K_E=4`) and N=9 (`K_E=8`) are impossible.

The contact identity follows directly by taking `f=h o F=u^7e`, `H=X o F` and applying the chain rule: after dividing by `u^6` and restricting to D, the left side has order `ord_c(e|D)+ord_c(H_c|D)`. The degree-four boundary map gives `ord_c(H|D)=16`, hence `ord_c(H_c|D)=15`. A generic polar of beta has normalization order `mu_beta+3`; its pullback along that degree-four map has order `4(mu_beta+3)`. Equating orders yields `Q=I(D,E)=4mu_beta-3`.

When ell_beta is not proportional to u, the degree-nine cone splits into D-direction multiplicity five and the distinct direction multiplicity four. The latter group contributes D-contact exactly four, so the D-tangent group has contact `4mu_beta-7`. In the aligned case all multiplicity nine is D-tangent and contact is `4mu_beta-3`.

For a D-tangent branch with normalization orders `ord(c)=m`, `ord(u)=q>m`, the quartic jet contributes order at least `min(3q+m, q+7m)`. Terms of degree at least eight involving u have order at least `q+7m`; pure-c terms have order at least `16m` because restriction to D follows beta through the degree-four boundary map. Thus `4k_j` is at least `L(m,q)` and `k_j>=ceil(L/4)`. This also preserves the distinction between branch `mu_beta` and cyclic-chart `mu(H)=97-4N` (65, 61, 57, 53 for N=8,9,10,11).

## Finite enumeration audit

For the off-aligned D group, orbit sizes divide four. The branch multiplicities in size-one orbits must be odd; size-two orbit multiplicities are odd; size-four orbits fit total multiplicity five only with branch multiplicity one. Enumerating multisets of weighted sizes totaling five yields exactly the seven listed patterns. The orbit lift gives q congruent to m mod 4 for size one, odd q for size two, and no added congruence for size four. The other direction has total multiplicity four and contributes at least four to degree, so the table's minimum D-group cost 12 implies `K_E>=16` off-aligned.

In the aligned case, dropping orbit/congruence constraints only enlarges the feasible set. The 30 rows are all integer partitions of nine. For each fixed partition, the recurrence ranges every integer q>m up to the queried total contact; therefore the finite state space is exhaustive for that scope. I checked the partition generator, each contact allocation range, the stated cost, and the output against the table recurrence; the minima are 12 off-aligned and 13 aligned for each of the seven mu_beta values. The aggregate recursive/iterative script is consistency-only, as the author says; the partition table plus the explicit recurrence is the finite certificate.

Consequently N=10, with `K_E=12`, is impossible: aligned requires at least 13 and off-aligned at least 16. N=11 has `K_E=16`, so neither lower bound excludes it. `Delta_loc=N-7` is only this marked local excess and remains one summand in the global bound; it is not that full budget.

## First gap and retained suffix

No first bad bridge is found within this supplement's conditional local scope. The first remaining task is the exact N=11 local finite-germ problem with the stated quotient, single index-seven prime, residue degree one, degree 44, complete unramified residual divisor, and `mu(H)=53`. Whether such a germ exists is undecided. The conditional source entrance, all other primes/sheets, the rest of the Euler-defect ledger, and global framework realization remain open and unchanged.
