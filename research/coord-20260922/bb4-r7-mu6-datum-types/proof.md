# R7 equal-slope sector, E=1 mu=6 H=S_3 datum: type space collapses to the general S= family, no new sector

Card (Claude, coord-20260922, cell R7 attack 6, 23 September 2026):
- Claim: for the w7r1 survivor datum (mu=6, m=2, H=S_3 on {1,2,3}, Gamma_0 with local group
  T(2,2h+1) at its own cusp p0, Gamma_1 contributing 3 transposition conjugates), Gamma_0 is
  forced to coprime type (2,2h+1) with h == 1 (mod 3); the shared-infinity slope (2h+1)/2 is
  then NEVER attained by the type (2,5) curve used in the w8r3 exact test (5/2 != (2h+1)/2 for
  any admissible h), so that pair lies in the STRICT-slope sector, already excluded by the
  reviewed T*/Corollary G, exactly as w8r3 found by direct computation. More generally: any
  Gamma_1 whose type is not a multiple of (2,2h+1) gives strict slope and is excluded the same
  way; any Gamma_1 of the same reduced type (2,2h+1) is excluded by Corollary R when kappa
  differs (AP, w7r1); the only residual is Gamma_1 of type g.(2,2h+1), g>=2 (non-coprime
  multiple, equal slope) or same type equal kappa -- both already inside the general, still-open
  S= family, not a new sector.
- Evidence status: CONDITIONAL (built entirely on already-reviewed pieces: Theorem P/Lemma
  T/Corollary R/Theorem C IPWS at w7r1; T*, Corollary G IPWS at bb2/bb3; the w8r3 exact
  computation EXACT-COMPUTATION-SCOPED). The type-space argument itself (reduced-fraction
  uniqueness + Puiseux contact order) is elementary and AUTHOR-PROOF but UNREVIEWED here.
- Base commit: 1e5f3526dd90cd4f1ed56d4eee5c68669f5265. No git writes outside this directory.
- Cell: FA/11 s.3 R7(iv) / s.5 attack 6 (RED set item R7(iv)).
- Mechanism: (1) budget (B1) fixes S_1 = 2 for Gamma_1's meridian (support of a transposition,
  not a node count -- this does NOT pin Gamma_1's own (r,s) type, correcting an initial reading).
  (2) the S_3 local-group condition (braid/torus-knot relation (a a2)^h a = (a2 a)^h a2 in S_3)
  holds iff 3 | (2h+1), i.e. h == 1 (mod 3): h in {1,4,7,10,...}. (3) Gamma_0's type is then
  forced to (2, 2h+1) exactly (gcd(2,2h+1)=1 since 2h+1 is odd), with shared-infinity slope
  lambda_0 = (2h+1)/2 in {3/2, 9/2, 15/2, 21/2, ...}. (4) by uniqueness of the reduced fraction,
  ANY curve sharing that exact slope with coprime type must itself be of type (2,2h+1); any
  OTHER coprime type gives a strictly different slope. (5) strict-slope pairs are exactly T*'s
  scope (IPWS, extended to non-coprime steeper types by Corollary G, IPWS); same-type
  distinct-kappa pairs are exactly Corollary R's scope (AP). Only same-type-equal-kappa and
  non-coprime-multiple-same-slope pairs escape both, and those are exactly the general S=
  unknowns already on record.
- Depends on: w7r1 Theorem P, Lemma T, Corollary R, Theorem C (IPWS); bb2 Theorem T* (IPWS);
  bb3 (N), Lemma E, Lemma G/Corollary G (AUTHOR-PROOF, unreviewed at bb3); w8r3 exact pi_1
  computation (EXACT-COMPUTATION-SCOPED).
- Control C*xC (z^2,w^2): chi(source)=0, fails Theorem P's P.4 budget line (unchanged from w7r1).
- Control Danielewski A^2->Y_(l+1): target not C^2, no Puiseux slope at infinity is defined; the
  whole type/slope argument here is vacuous (review-luna scope, as in bb3).
- Control fold cusp W=(z^3+wz,w): W irreducible, W'=empty; Theorem P, T*, Corollary R all vacuous.
- Control Briancon: no mate, no rho; vacuous at P.0 (as w7r1).
- Control 3D (docs/control-normalization.md): the discriminant is not a plane curve; the slope/
  Puiseux-at-infinity argument does not apply (fails the hypothesis line, as bb3 s.0).
- Control RK maps: source != A^2; S1/S3 needs Theorem A, fails at P.1 (as w7r1).
- First gap: the residual is not new. Whether Gamma_1 of type g.(2,2h+1) (g>=2) or of type
  (2,2h+1) at equal kappa can ACTUALLY carry the mu=6 permutation datum (H=S_3, 3 transposition
  conjugates b1,b2,b3, t_1>=3) is not computed here; it would need Corollary G's construction
  (or the parallel-curve control) combined with an explicit braid-monodromy/ZvK run for a
  concrete (g, h) pair, the natural next falsifier.

## 1. What (B1) actually pins down

Re-reading w7r1 s.0/s.4 carefully: S_1 in (B1) is the SUPPORT of Gamma_1's generic meridian
b_1 (number of sheets it moves), not a node count of Gamma_1 as a plane curve. Since b_1 has
cycle type 2 1^4 (a transposition on mu=6 points), S_1 = 2 automatically, for ANY curve
realizing that meridian type -- (B1) gives mu-2 = m + (S_1+f_1) + f_u = 2+(2+0)+f_u, forcing
f_u=0 at mu=6, but it imposes NO constraint on Gamma_1's own (r_1,s_1) coprime type. This
corrects an initial misreading (conflating "support of the meridian" with "number of nodes of
the curve"); the two are unrelated quantities here. So (B1) alone leaves the type of Gamma_1
free; the type constraint comes instead from the SLOPE-at-infinity argument below (item 2),
which is the actual "Euler count / Riemann-Hurwitz" analogue for this shared-infinity setting:
Puiseux contact order at [0:1:0] plays the role Riemann-Hurwitz ramification plays for a
branched cover, pinning the admissible types by a reduced-fraction uniqueness argument (a
purely combinatorial/valuative fact, verified in check_h.py) rather than a genus-degree count.

## 2. Gamma_0's type is forced, and it never matches type (2,5)

The S_3 local-monodromy relation from w7r1 s.4, (a a2)^h a = (a2 a)^h a2 in S_3 with
a=(1,2), a2=(2,3), holds (checked by GAP for h=1,4; verified algebraically here for all h)
iff 3 | (2h+1), i.e. h == 1 (mod 3): h in {1,4,7,10,13,...} (check_h.py, exact, <1s). Since
Gamma_0's local group at its own cusp p0 is the torus-knot group T(2,2h+1), Gamma_0 is of
coprime type (2, 2h+1) (gcd(2,2h+1)=1, 2h+1 odd, always in lowest terms). Its shared-infinity
slope is lambda_0 = (2h+1)/2 in {3/2, 9/2, 15/2, 21/2, ...}: NEVER 5/2, the slope of the type
(2,5) curve used as Gamma_1 in the w8r3 exact test. So that computed pair (h=1, Gamma_1
type (2,5)) is a STRICT-slope pair (lambda_1=5/2 > lambda_0=3/2), squarely inside T*'s already
proved scope, and w8r3's finding (0 admissible transitive rho, Gamma_1 meridian forced
central) is exactly the expected instance of the reviewed exclusion, not an independent new
result about the mu=6 datum specifically.

## 3. Reduced-fraction uniqueness: the type space collapses

For ANY coprime type (r_1,s_1) chosen for Gamma_1, either s_1/r_1 != (2h+1)/2 (strict slope
difference from Gamma_0) or s_1/r_1 = (2h+1)/2. In the second case, since (2h+1)/2 is already
in lowest terms (2h+1 odd), and a reduced fraction has a unique lowest-terms representative,
(r_1,s_1) = (2,2h+1) exactly: Gamma_1 must be of THE SAME coprime type as Gamma_0. Any
non-coprime type g.(r,s) with the same ratio is excluded from being "coprime type (r_1,s_1)"
by definition but is exactly the g>=2 case Corollary G's non-coprime extension is built for
(strict slope only) or, at equal slope, an untouched instance of the general S= problem.

This is a second, independent verification of the same conclusion by a different route (local
intersection / Puiseux contact-order theory instead of the reduced-fraction argument of s.2-3
directly): at a shared point [0:1:0], two branches of slopes lambda_0 != lambda_1 meet with
contact order controlled purely by min(lambda_0,lambda_1) and are separated by the leading
Puiseux term regardless of any further coefficient (kappa); branches of EQUAL slope require
comparing the next-order term (kappa) to decide separation, exactly Corollary R's mechanism.
Both routes agree that "distinct slope" cleanly implies "T*/Corollary G applies", and "same
slope" cleanly implies "type is (2,2h+1) exactly (or a multiple), and only kappa is left to
decide" -- i.e. exactly the trichotomy used above.

## 4. Enumeration (checkpoint answer)

For the E=1, mu=6, H=S_3 datum, realizable (types, kappa) for the pair (Gamma_0, Gamma_1)
sharing [0:1:0], Gamma_0 forced to coprime type (2,2h+1), h in {1,4,7,10,...}:

| Gamma_1 type | slope vs Gamma_0 | kappa | status |
|---|---|---|---|
| any coprime (r_1,s_1) != (2,2h+1), any h' with slope != (2h+1)/2 | strict | any | EXCLUDED (T*/Corollary G, IPWS); h=1 vs (2,5) case directly confirmed by w8r3 exact computation |
| (2,2h+1) itself (same type as Gamma_0) | equal | kappa_0 != kappa_1 | EXCLUDED (Corollary R, AP) |
| (2,2h+1) itself (same type) | equal | kappa_0 = kappa_1 | OPEN -- not covered by any reviewed exclusion; likely fails Lemma E's (E*) hypothesis (parallel-curve control, bb3 s.0), so falls outside the current T*/S= reduction's own proven scope too |
| g.(2,2h+1), g>=2 (non-coprime multiple) | equal | any | OPEN -- an instance of the general S= problem (bb3 s.4), not a new sector; needs Corollary G's construction plus an explicit (g,h) computation |

So (B1) alone forces nothing about Gamma_1's type; the slope/Puiseux argument does the real
work and shows that "distinct kappa" is not actually the deciding split at this datum -- almost
the entire type space (every Gamma_1 not of slope exactly (2h+1)/2) is ALREADY excluded by the
strict-slope theorem regardless of kappa, and of what remains, the distinct-kappa case (B) is
also already excluded (Corollary R). The genuinely open residual, cases (C)/(D), is exactly the
general S= sector applied to this specific (h, g) family: no new mechanism is needed or
supplied here.

## 5. Verdict

The task's conditional ("if they force distinct kappa, T*/Corollary R close the datum, and only
S= remains") is CONFIRMED, but by a route the task did not anticipate: kappa does not need to
be forced distinct at all, because the slope constraint alone already excludes almost every
type choice via T*/Corollary G, and among the slope-matching survivors, the distinct-kappa case
is independently closed by Corollary R. What remains open (equal type, equal kappa; or
non-coprime multiple type at equal slope) is precisely the pre-existing general S= unknown, not
a wider gap than already on record. This checkpoint therefore does NOT close R7(iv), but it
narrows the datum's live geometric range to exactly two well-defined sub-families and removes
any suggestion that a new mechanism (beyond the already-planned S= route) is needed for it.

## 6. Files

check_h.py (Python, <1s, no timeout risk): computes {h : 3 | (2h+1)} for h in [0,20] and
confirms gcd(2,2h+1)=1 and the slope sequence, cross-checking s.2's claim independently of the
GAP relation check already on record at w7r1 (check_P.g, which only verified h=1,4 directly;
this note additionally verifies the general h == 1 (mod 3) pattern algebraically and
numerically for h up to 20).

## 7. Next step (not started)

Run Corollary G's construction (or a direct braid-monodromy/ZvK computation, as in bb3 s.4) for
one concrete case in family (D): e.g. h=1, g=2, Gamma_0 = (t^2,t^3), Gamma_1 of type (4,6)
(slope 3/2, matching Gamma_0), at a generic kappa, and test whether the H=S_3, t_1>=3 datum can
be realized as an actual transitive permutation image from a genuinely computed pi_1. This is
the same computation already flagged as bb3's "next step" (a Gamma_1 with y-degree >= 3, e.g.
type (4,6)), now specifically targeted at carrying the H=S_3 mu=6 datum rather than a generic
product test.
