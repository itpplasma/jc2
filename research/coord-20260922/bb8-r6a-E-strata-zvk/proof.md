# R6(a') I=2 (4,6) mu=9 on E: exact primary decomposition of the degenerate strata

    CLAIM      Within the special (4,6) two-cusp family C_(s,m,k) (bb6-r6a-i2-46-instance s.1),
               the bad locus E subset C^3_(s,m,k) is exactly a union of 13 irreducible reduced
               hypersurfaces, each of dimension 2, each defined over Q, and each geometrically
               (absolutely) irreducible over Qbar (two independent oracle routes agree, s.2).
               Of these, 4 are the already-flagged x-projection/mult-3 artefacts (s, m, s^2-4m,
               2s^2+m); the other 9 are genuine curve-degeneracy strata, geometrically identified
               here (s.3) but NOT YET decided for pi_1. No component has been run through Lemma
               LC or ZvK in this packet; that is the first gap.
    STATUS     EXACT-COMPUTATION-SCOPED (primary decomposition + geometric irreducibility only);
               author only, unreviewed. The pi_1 decision itself (the task's actual goal) is OPEN.
    BASE       dd735ccc (clean tree; writes only this directory)
    CELL       FA/15 s.2-3 R6(a'), degenerate strata E of bb6-r6a-i2-46-instance
    MECHANISM  Exact Sage resultant/discriminant recomputation of E (reproducing bb6's disc.sage/
               bad.sage/check_E.sage from scratch, since E_factors.sobj was not committed), then
               two independent absolute-irreducibility oracles: (i) reduction mod 4 primes
               (1009,2003,5003,10007) with multivariate factorization over F_p, degree pattern
               unchanged in every case; (ii) Singular absFactorize (absfact.lib) over Qbar,
               exact algorithm, agreeing on all 13: each returns a single absolute factor of
               multiplicity 1. No Lemma LC / ZvK step was reached.
    DEPENDS    bb6-r6a-i2-46-instance/proof.md s.1-2 (family, F, disc_y F factorisation); Lemma
               LC (bb5-r6c-class-statement s.1, NOT yet applied here); F6 (bb7-r6c-galois-orbits,
               NOT yet applied here, would need a curve inside a component, not the ambient plane)
    CONTROLS   Not reached; see NON-CLAIMS
    FIRST GAP  For each of the 9 non-artefact components: (a) find a rational curve or generic
               line inside it to run Lemma LC's x-discriminant argument, or a certified ZvK point;
               (b) if pi_1 is found nonabelian anywhere, run the mu=9 S_9-monodromy filter (F1-F3)
               named in the task. Neither step was started; see s.4.

## 0. Scope note

This packet reproduces and extends bb6's E (bb6 committed disc.sage/bad.sage/check_E.sage but
not the intermediate .sobj files, so step 1 below regenerates F, D, E from scratch; the
resulting 13-factor list matches bb6's check_E.out termwise after normalisation, see s.1).
It stops at the FIRST CHECKPOINT the task specifies (exact primary decomposition, dimension,
field of definition, generic singularity type) and does not reach the actual decision step.
Registry grep for "E-strata", "degenerate strata", "(4,6)...mu=9" in docs/results-registry.md
returned no hits: this checkpoint is not previously recorded.

## 1. Exact primary decomposition (scripts step1..step6, logs in `logs/`)

Recomputing F = Res_t(p-x,q-y), D = disc_y F = u.lin.quad^3.f4^2 (u=-16/531441; lin=x+s^4+2s^2m
is linear in x; quad is the x-quadratic on the two cusp values; f4 is the x-quartic on the four
finite-node values) exactly reproduces bb6 s.2's degrees (deg_x: 1,2,4; exponents 1,3,2).
E is then the union of: {lc = leading coeff of f4 = 6s^3+6sm-k} (added by hand, as in bb6's
check_E.sage) union {disc_x(quad)} union {res_x(lin,quad)} union {disc_x(f4), res_x(lin,f4),
res_x(quad,f4)} (`step3_bad.sage`, `step4_list.sage`). Deduplicating up to scalar over the five
resultant/discriminant computations plus lc gives exactly 13 distinct irreducible-over-Q
polynomials (`step5b_fix.sage`, `E13_final.sobj`), matching bb6's check_E.out count and every
individual polynomial (verified by direct comparison of coefficients, `step8b.sage`):

| id | poly (normalized) | deg(s,m,k) | totdeg | identity |
|---|---|---|---|---|
| 0 | s | (1,0,0) | 1 | x-proj artefact (equal cusp x-values) |
| 5 | m | (0,1,0) | 1 | x-proj artefact (fold value = cusp value) |
| 1 | s^2-4m | (2,1,0) | 2 | mult-3 one-branch locus, OUTSIDE the I=2 cell |
| 6 | 2s^2+m | (2,1,0) | 2 | x-proj artefact (vertical cusp tangent) |
| 12 | 6s^3+6sm-k (=lc) | (3,1,1) | 3 | f4 drops degree: node runs to infinity, k=6s(s^2+m) |
| 7 | 54s^3-30sm-k (~) | (3,1,1) | 3 | res(lin,f4): fold value hits a finite node (tacnode-type) |
| 8 | 6s^3-6sm-k (~) | (3,1,1) | 3 | res(lin,f4): fold value hits a finite node (2nd branch) |
| 2 | disc_x(f4) deg5 | (4,2,2) | 5 | two finite nodes collide (worse node degeneracy) |
| 3,10 | res(quad,f4) & disc(f4) deg6 (two distinct polys, same shape) | (6,3,2) | 6 | a node collides with a cusp x-value |
| 9,11 | res(lin,f4) & res(quad,f4) deg8 (two distinct polys) | (8,4,2) | 8 | fold/cusp-node coincidence, higher stratum |
| 4 | disc(f4) = res(quad,f4) (same poly, deg12, exp3/exp2) | (12,4,4) | 12 | the "generic" node-collision discriminant |

All 13 are hypersurfaces in C^3, hence each has dimension 2 (pure codimension 1); the family
itself is 3-dimensional (C^3_(s,m,k), s.1 of bb6). All 13 are defined over Q (no field extension
needed to write down their equations).

## 2. Geometric irreducibility: two independent oracles agree

`step6_absirr_final.sage`: each of the 13 polynomials, reduced mod p for p in {1009,2003,5003,
10007}, factors with EXACTLY ONE irreducible factor of full total degree at every prime tested
(no splitting, no degree pattern change) — the standard density heuristic for absolute
irreducibility (Chebotarev: a genuine Galois-conjugate splitting into d pieces would show up as
a degree-d-divisible splitting pattern at almost every prime; none appears in 4 independent
primes).

`step7c.sage`: Singular's `absFactorize` (absfact.lib), an exact algorithm (not a heuristic),
run on all 13 polynomials over Qbar: each returns exactly one non-constant absolute factor of
multiplicity 1 (`n_abs_factors=2` counting the leading constant, `mult=1,1`). This independently
confirms geometric (absolute) irreducibility for every component, agreeing exactly with the
mod-p oracle. Both logs are in `logs/step6.log`, `logs/step7c.log`.

CONCLUSION of the checkpoint: E (restricted to the family) is a reduced union of 13 Q-rational,
geometrically irreducible surfaces in C^3; no component splits over any extension of Q, so there
is no Galois-orbit structure among components for F6 to act on at the surface level (F6 as
stated needs a 1-parameter family; it would apply to a curve cut inside one of these surfaces,
not to the surfaces themselves — see FIRST GAP).

## 3. Generic singularity type: not yet computed exactly

Each of the 9 non-artefact components (ids 2,3,4,7,8,9,10,11,12) is, generically, a SMOOTH point
of the ambient hypersurface (an irreducible hypersurface over a field of characteristic 0 is
generically reduced and smooth away from its singular locus, itself of strictly lower
dimension) — this is a formal consequence of s.1-2, not an independent computation, and is NOT
the "singularity type of the plane curve C_(s,m,k) at that stratum point," which the task
actually wants (e.g., "tacnode," "worse node") and which requires evaluating the family's
branches at a sample point of each component. That evaluation was NOT done in this packet.

## 4. What was NOT reached (first gap, honestly)

Per component, deciding pi_1 needs either (LC route) exhibiting a Zariski-open curve inside the
component and applying Lemma LC to the family's x-discriminant restricted to that curve, or
(ZvK route) a certified braid-monodromy computation at one sample point plus a constancy
argument along the component. NEITHER was attempted here: no sample point of any of the 9
components was substituted into p,q, no ZvK (own or sirocco) was run, and no S_9 monodromy
enumeration (F1-F3) was attempted. This packet is strictly the FIRST CHECKPOINT the task
requests (primary decomposition + dimension + field + geometric-irreducibility oracle
agreement), not a decision. A follow-up packet should pick the smallest/simplest component
(candidates: id 12, k=6s(s^2+m), which is rational and 2-dimensional over (s,m) with no further
constraint, so the cheapest to sample) and run the LC/ZvK route on it first.

## NON-CLAIMS

- No pi_1 computation was performed for any point of E in this packet.
- No claim that the 13-component list is complete for E outside this family, or that the
  degenerate-strata classification (artefact vs genuine) given in s.1 is anything beyond
  a reading of which resultant/discriminant factor each component came from; it is not a proof
  that e.g. id 2 is exactly "two nodes collide" without checking a sample point (plausible from
  the resultant construction, not verified numerically here).
- No claim about I>=3, other (a,b) degree types, or cable ends (out of scope, per bb6 s.5).
- The mod-p / absFactorize agreement is evidence of absolute irreducibility, not a hand proof;
  it is the same standard of evidence (EXACT-COMPUTATION-SCOPED, dual oracle) used elsewhere in
  this repo (e.g. bb6's own ZvK dual-route reports).
