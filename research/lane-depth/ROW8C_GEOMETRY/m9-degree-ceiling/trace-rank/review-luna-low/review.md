# Independent Luna Low review: trace rank and residue conductors

24 September 2026. **PASS, scoped no-go for the rank/conductor route.** The
DVR/Artinian lemma and its application to the reviewed (m=9) contact ledger
are correct within the stated actual finite-normalizer and no-crossing scope.
They establish no source-valid uniform bound on μ. This is not a no-go for
other source-valid bounds or a claim that none exists.

## Audit

Let (R) be the stated excellent DVR and (L/K_0) the actual finite
separable function-field extension of degree μ. Its integral closure
(S) is finite over (R) (finiteness follows here from excellence),
torsion-free, and has rank μ; over a DVR it is free. The finite algebra
(S/\pi S) is Artinian. Its local factors are indexed by all primes
(B\mid\Gamma_3), including retained and missing primes. In the (B)-factor,
((\pi)=(u_B^{\epsilon_B})), so the filtration by powers of (u_B) has
(ε_B) quotients isomorphic to (k_B), each of (k)-dimension
(δ_B). Thus
\[
\dim_k(S/\pi S)=\sum_B\epsilon_B\delta_B=\operatorname{rank}_R S=\mu.
\]
No prime can be omitted from this equality.

For multiplication by an element (a) of an Artinian local factor, each
filtration quotient acts by multiplication by the residue of (a) in
(k_B). Its (k)-linear trace is therefore
(ε_B\operatorname{Tr}_{k_B/k}(\bar a)); nilpotents contribute no
additional trace. Characteristic zero ensures the residue extensions are
separable. The reduced dimension and nilpotent length split/repackage the same
length identity; neither bounds μ without an independent bound on those
terms.

The conductor of a curve model in its normalization is supported at closed
points, so it does not alter the generic residue extension or its degree
(δ_B), and it is not an additional summand in the generic DVR length
formula. At finite selected roots, local branch/conductor behavior can affect
the actual polar/contact data. The reviewed all-root identities retain the
actual (k_i(\alpha)), ρ, β, and every pullback component, so no separate
conductor term is justified or needed in (2)–(4). This does not assert a
formula for a singular-branch conductor correction.

The (m=9) specialization agrees with the reviewed complete-sheet identity:
for (d_i=4), the full divisor restriction sums to (4\delta_B); splitting
the coefficient-three (M_i) contribution gives exactly
\[
4\delta_B=3I_{i,B}+T^{\rm ret}_{i,B}+T^{\rm miss}_{i,B}+T^{\rm exc}_{i,B}.
\]
Multiplying by ε_B and summing every actual (B) gives (3) and the full
(4\mu) identity. For an actually missing (B), the reviewed separation
applies only to distinct actual missing primes over affine target points; it
sets (I_{i,B}=T^{\rm miss}_{i,B}=0), yielding (4). It leaves
(T^{\rm ret}_{i,B}) and (T^{\rm exc}_{i,B}) intact. For retained (B),
all four displayed classes remain. No exceptional or retained contact is
silently bounded or discarded.

The signed values (a_B=\operatorname{ord}_B(xy)) are not weights in these
rank/contact equalities. The candidate correctly leaves them as separate,
possibly zero or negative data and makes no cancellation, positivity
conversion, or estimate from them. Any use of (a_B) in another source
identity would require its own justified bridge and bound.

The control (s=u^N) is valid only as an algebraic DVR example: it has one
residue factor with ((\epsilon,\delta)=(N,1)) and length (N). It shows
that the generic DVR equality alone has no uniform length cap. It supplies no
actual Keller source, source-valid unbounded family, or counterexample to a
source-specific bound.

## Verdict and logical scope

- **First bad bridge:** none found in the stated lemma or the scoped
  (m=9) application.
- **Conditional suffix:** assuming the actual finite normalizer, the full
  prime list, the reviewed all-root contact identity, and the stated
  distinct-missing-prime separation, equations (1)–(4) follow. If an
  independently proved, source-valid uniform upper bound on the complete
  weighted contact capacity (or on μ itself) were added, it could yield a
  ceiling. No such bound is present here.
- **Nonclaims:** no source-valid unbounded family; no numerical upper bound
  or lower bound for μ; no exclusion of retained or exceptional contacts;
  no reuse of the excluded two-missing-prime crossing or conditional
  μ≥24 profile; no (m=9) exclusion or JC2 conclusion. The result does
  not establish that no source-valid bound exists.
- **Reopening condition:** produce an actual-source identity with an
  independently bounded right side that controls the complete sum, including
  every retained, missing, and exceptional contact, every
  ((\epsilon_B,\delta_B)), and any relevant signed (a_B), or provide an
  independent uniform bound on μ. A target-only or abstract DVR control is
  insufficient.

## Frozen hashes

The candidate hash matches the assigned digest:

`f5bd15e9db2c03416515c34f598f983bb56717352c109a2ffdbff1d36c676e00`

All 16 input-file hashes listed in `freeze.json` were recomputed and match.
The frozen base and candidate were left unchanged.
