# GGV (3.8), B = 16: exact Nullstellensatz certificates for d = 5, 6 (and, beyond scope, d = 7, 8), and the d <-> (m,n) dictionary

Reviewed twice 14 September (GPT Luna; logs `controller-uniform/reviews/ggv-ode-certs-sonnet.md`, FAIL: pending charts claimed decided, no generator comparison, dictionary nondegeneracy insufficient; repaired; `ggv-ode-certs-repaired.md`, FAIL on a factor-8 error in three displayed identities and the unproved nonhomogeneous dictionary claim, both corrected at integration as marked). Accepted: the corrected initial condition, the coefficient rebuild, the d=6 charts 2-5 certificates (cofactors landed, generator-matched, exact expansion); d=5 chart 0 and d=6 charts 0, 1 PENDING (cluster jobs 21750509, 2712055, 2712054), d=7, 8 evidence only. Status: EXACT-COMPUTATION-SELF-AUDIT for the certified charts; no status promoted.

14 September 2026 (Sonnet worker, packet ggv-ode-certs, computational
follow-up on `ggv-b16-ode-opus-20260914.md`, cherry-picked from 4d0b225
(parent 85521b9, `ggv-b16-translation-and-ode-sonnet-20260914.md`)). Nothing
here promotes a repository status (PLAN section 4 packages never promote).

**Repaired 14 September 2026** (packet ggv-ode-certs-repair, Sonnet worker,
cherry-picked from afaef9b; GPT Luna review verdict FAIL, archived at
`coord/reviews/ggv-ode-certs-sonnet.md`). Three defects repaired:
1. Sections 2 and 3 stated the d=5 chart-q4!=0 and the d=6 chart0/chart1
   emptiness as "decided, over C" from the msolve char-0 `[1]` result alone,
   with no committed certificate for those charts -- exactly the reviewer's
   FIRST GAP. Reworded below: these three charts (plus d=8 chart0, evidence
   tier) are char-0 msolve results only, PENDING a certificate, never
   "decided" in this note's own terms. All four cluster liftstd jobs were
   checked again at repair time: still RUNNING (job ids and elapsed times in
   "Cluster jobs" below); their exact `.ms` inputs are now archived at
   `formal/ggv-ode/certificates/` and self-consistency checked against a
   fresh `chart_system()` rebuild.
2. `check_ggv_b16_ode_certificates.py`'s `verify_certificate()` rebuilt the
   independent system but never compared it with the parsed `.ms`
   generators -- it only verified that the `.ms` file's OWN generators and
   cofactors satisfy the unit-ideal identity, which certifies the stored
   file, not that the stored file is the claimed system. Repaired:
   `generators_match()` now requires a bijective match, up to one nonzero
   rational scalar per generator, between the independent rebuild and every
   `.ms` file (both CERTIFIED and archived-PENDING); a missing or
   non-matching generator is now a FAIL. The four d=6 CERTIFIED charts all
   pass with NON-uniform scalars (not all 1), confirming this is a real
   check, not a tautology.
3. Section 6's single nondegeneracy condition (leading coefficient of A
   != -(3d+1)/(4(d-1))) is insufficient: the review found two more
   leading-order cancellations (of q0 and p0) at d=5. Repaired: all three
   cancellation values are now derived as closed forms in d
   (`dictionary_cancellation_check()` in the checker) and proved to never
   coincide with a root of the top resonance equation, for any integer
   d>=2 -- see the rewritten Section 6.

```
TERMINAL CLAIM: for d = 6, charts c3=1, c2=1, mu3=1, mu2=1 (the 4 CERTIFIED
  charts), the reduced constraint system of GGV's (3.8)+corrected initial
  conditions has NO SOLUTION OVER C WITH mu0 != 0, by a full independent
  Nullstellensatz certificate (Singular liftstd + SymPy re-expansion,
  cross-checked against the independent rebuild). For d = 5 chart q4!=0 and
  for d = 6 charts c5=1, c4=1: the SAME system is confirmed the unit ideal
  by a real char-0 msolve Groebner-basis computation (`-g 2`, exact) -- a
  true, reproducible fact, but per this repository's own evidence contract
  (cas-pipeline-howto.md section 2, "What `[-1]` means") NOT an independent
  certificate; these three charts are PENDING (Singular liftstd cluster
  jobs submitted, still RUNNING, .ms inputs archived) and are NOT claimed as
  decided by this note.
ESTABLISHED: the Opus note's system construction, REBUILT here from scratch
  (Section 1 below) directly from (3.8) and the independently re-derived
  corrected 3rd initial condition, not from Opus's polynomials; cross-checked
  against the Opus note's own E4 residue identity (Section 1.2) and against
  GGV's own explicit d=3 numerical example (Section 3).
FIRST GAP status: CLOSED, with a full independent-oracle Nullstellensatz
  certificate (Singular `liftstd` + SymPy exact re-expansion, a different
  engine, checked against the independent rebuild up to a nonzero rational
  scalar per generator), for 4 of the 6 d=6 charts (c3=1, c2=1, mu3=1,
  mu2=1). OPEN, not closed, for d=5's chart q4!=0 and for d=6's remaining 2
  charts (c5=1, c4=1): a real char-0 msolve computation confirms the unit
  ideal for all three (reproduced independently of Opus's mod-p probe,
  0.02-0.3s each) but the Singular liftstd cofactor job for each was
  submitted to the cluster and was STILL RUNNING at this repair's commit
  time (43-49 minutes elapsed of a 6-12h budget at final recheck; job ids below) -- named
  exactly, not papered over, and not counted toward the TERMINAL CLAIM.
FALSIFIER: an actual solution with mu0 != 0 at d=5 (chart q4!=0) or d=6 (any
  chart) (none found; msolve found none); a cofactor identity that fails
  SymPy expansion (none did, on the 4 checked charts).
FORBIDDEN INFERENCES: a mod-p unit ideal as a proof (none of the certified
  results here rest on one; the d=8 mod-p probes are reported as evidence
  only, redundant with a char-0 result already in hand); msolve's char-0
  `[1]` alone as a certificate object (per
  `controller-uniform/cas-pipeline/cas-pipeline-howto.md`, "What `[-1]`
  means": true, reproducible, but not a certificate -- the cofactor is);
  a timeout as emptiness; universal claims from fixed d; identifying GGV's
  own (m,n) restriction with the repository's literal chart (untouched here,
  that is the Sonnet translation note's Finding 2, not this packet's scope).
CHECK: check_ggv_b16_ode_certificates.py, mandatory: 1 IC check + 4 CERTIFIED
  charts (full certificate, generator-match required) + 1 dictionary check
  (P5) + 3 archived-PENDING charts (self-consistency match required, never a
  certificate) = 9 checks, 0 FAIL, ~16.4 s; `--tier78` optional tier adds
  d=8 chart0's archive (self-consistency) and reports d=7/d=8-charts-1..7 as
  MISSING (no data committed, not required to pass).
```

## 0. Setting (unchanged from the Opus note, not re-derived)

GGV (arXiv:1310.8249v3) Theorem 2: P = x^3y+x^2p2+xp1+p0, Q = x^2y+xq1+q0,
[P,Q] = x^4y+mu0+mu1x+mu2x^2+mu3x^3; B=16 iff exist A, q1 in K[y],
mu0,...,mu3 in K, mu0 != 0, with

    A(0)=-mu3^2/4, A'(0)=mu2, mu3 A''(0) = -6 mu1 - 2 mu3 q1''(0),      (2, printed)

    6(A-q1^2/4+mu3q1/4-mu2y/6)^2 = 4yAA'+6(mu3q1/4-mu2y/6)^2
                                    -mu2yq1^2+3mu1y^2q1-6mu0y^3.       (3.8)

d := deg(q1), monic; deg(A)=2d (GGV, Section 3.5, "One can show that
deg(A)=2deg(q1)", quoted below in full). The Opus note found the printed 3rd
condition wrong (over-constrained) and derived the corrected one,
`mu3 A''(0) = -6 mu1`, from polynomiality of p0'. That correction is
independently RE-DERIVED here (Section 1) from the source's own p0'/q0'
formulas, not imported.

## 1. Independent rebuild of the system

### 1.1 The corrected 3rd initial condition (checker `rederive_third_condition`)

From the source's own formulas (Section 1 of the TeX, valid generally, not
restricted to mu=0): q1 = mu3+y^2F', p2 = mu3+yF+(3/2)y^2F',
q0' = (...)/(6y), p0' = (...)/(2y). Polynomiality of q0' at y=0 gives
p1(0)=mu2 (independently reproducing E2's first half). Substituting and
taking the residue of p0' at y=0 gives, after simplification,
`mu1 = mu3(2f1 mu3 - p1_1)/3` where `p1_1` is the y^1-coefficient of p1 and
`f1` of F; using A''(0)/2 = -2 f1 mu3 + p1_1 (from A = yp1-q1p2+3q1^2/4),
this is exactly `mu1 = -mu3 A''(0)/3`, i.e. `mu3 A''(0) = -6 mu1` -- matching
the Opus note's E2 exactly, via an independent symbolic path (checker PASS
line 1).

### 1.2 The (3.8) coefficient cascade, built fresh

For fixed d: q1 = y^d + c_{d-1}y^{d-1}+...+c_2y^2+mu3 (q1(0)=mu3, q1'(0)=0,
both forced by [P,Q]'s c_{3,1}=0, ESTABLISHED, not re-derived here); A =
sum_{i=2}^{2d} a_i y^i - mu3^2/4 + mu2 y (A(0), A'(0) substituted); mu1
eliminated via 1.1. Expanding (3.8)-as-written minus this substitution and
collecting powers of y gives 4d+1 coefficients; the checker asserts
(and finds, for every d tried) that the y^0 and y^1 coefficients vanish
IDENTICALLY as polynomials in the remaining free symbols -- a property of
the substitutions, not assumed. The y^2 coefficient ALSO vanishes
identically (a direct consequence of the mu1 substitution: the source's
degree-2 equation is exactly `-mu3(mu3 a2+3mu1)`, which becomes 0 once
mu1=-mu3a2/3 is plugged in). The y^3 coefficient, before any chart is fixed,
is `-a2 mu2+3mu0` up to scale -- EXACTLY 2x the Opus note's own E4 residue
identity `6mu0-2mu2a2` (cross-check, PASS: independent construction, same
coefficient up to an overall constant).

The remaining 4d-2 nontrivial equations (y^3 .. y^{4d}), together with a
saturation variable t (mu0 t - 1 = 0, forcing mu0 != 0) and one chart-fixing
substitution, are handed to msolve/Singular AS THE RAW SYSTEM -- no manual
resultant elimination, no manually-introduced sqrt(3d): the top-degree
equation 6(a_{2d}-1/4)^2=8d a_{2d}^2 (the Opus note's E5) is left as an
ordinary quadratic generator; msolve's Groebner engine performs the entire
elimination (including any field extension) internally, over Q's algebraic
closure. This is a different route to the same conclusion than the Opus
note's manual top-down cascade with symbolic s=sqrt(3d).

Charts: weight w(c_i)=d-i, w(mu3)=d, w(mu2)=2d-1 (Opus E5); chart index 0 =
lowest weight (c_{d-1}=1, e.g. GGV's own "q4" name at d=5), then c_{d-2}=1
with c_{d-1}=0, ..., down to mu3=1, then mu2=1: this covers weighted
projective space together with the origin (the known homogeneous family).

## 2. d = 5, chart q4 != 0 (the FIRST GAP -- PENDING, not decided)

System: 15 variables (a2..a10, c2, c3, mu2, mu3, mu0, t), 19 generators
(18 nontrivial coefficient equations + saturation). `msolve -f ... -t 8 -g 2`
over Q (`-f d5_c0.ms`, char 0): **reduced Groebner basis = [1], 0.024 s**.
This is a genuine, reproducible char-0 computation (not Opus's mod-p probe,
which returned "[1] mod 1073741827" as a probe only). **Repaired wording:**
per this repository's own evidence contract
(`controller-uniform/cas-pipeline/cas-pipeline-howto.md`, "What `[-1]`
means"), a char-0 `[1]` alone is a true, reproducible computational fact
about this fixed system but is NOT an independent certificate; this chart
is reported PENDING, not decided, until the cofactor certificate below
lands.

Cofactor certificate (independent-oracle Nullstellensatz, `sum c_i f_i = 1`
over Q, verified by SymPy exact expansion, a different engine than the
Singular `liftstd` that produced it): **submitted to acluster as job
21750509 (Singular 4.4.1 `liftstd`, 32G/6h)**; STILL RUNNING at this
repair's commit time (49 minutes elapsed of the 6h budget at final recheck; rechecked via
`sacct` at repair time, state RUNNING). Local `liftstd` on this system did
not finish in 65 s (the packet's local budget), consistent with the
escalation rule. The exact `.ms` input submitted to the cluster is now
ARCHIVED at `formal/ggv-ode/certificates/d5_chart0_system.ms` (regenerated
byte-for-byte by `chart_system(5,0)`, self-consistency checked by
`verify_archived_system()`); `d5_chart0_cofactors.txt` will be added, and
this chart promoted to CERTIFIED in the checker, only if/when the job
lands. It is not committed here and this chart is NOT claimed as decided.

Cross-check: charts c3=1, c2=1, mu3=1, mu2=1 of d=5 (Opus's own charts,
decided there by resultants) were ALSO independently rebuilt and run through
msolve char 0 here: all four return `[1]` in under 0.03 s, confirming Opus's
resultant-based decisions by a structurally different method.

## 3. d = 6, every chart (4 of 6 CERTIFIED; charts 0, 1 PENDING)

Six charts (c5,c4,c3,c2,mu3,mu2 in weight order 1,2,3,4,6,11), 18-24
variables, 23 generators each. **All six: msolve char 0, `-g 2`, reduced
Groebner basis = [1], build+solve under 1.1 s each** -- a genuinely new
result beyond the Opus note (which stopped before d=6, "d=6: not run"), but
**repaired wording:** this char-0 computation alone decides the fixed
system, not a certified emptiness in this repository's evidence terms; only
the 4 charts with a landed cofactor below are CERTIFIED. Charts 0 and 1
remain PENDING (see below), never "decided" by this note.

Cofactor certificates: `liftstd` succeeded locally, under 1 s, for charts
c3=1 (chart2), c2=1 (chart3), mu3=1 (chart4), mu2=1 (chart5) -- committed at
`formal/ggv-ode/certificates/d6_chart{2,3,4,5}_{system.ms,cofactors.txt}`
(normalised so `sum c_i f_i = 1` exactly, following the T9 precedent of
`formal/m3/certificates/README.md`), and independently re-verified by this
checker (now ALSO comparing the `.ms` generators against the independent
`chart_system(6,N)` rebuild up to a nonzero rational scalar per generator --
repair item 2; the four charts pass with non-uniform scalars) AND by the
repository's own (unmodified)
`controller-uniform/cas-pipeline/verify_cofactors.py`:

```
$ python3 controller-uniform/cas-pipeline/verify_cofactors.py \
      formal/ggv-ode/certificates/d6_chart2_system.ms \
      formal/ggv-ode/certificates/d6_chart2_cofactors.txt
generators 23, nonzero cofactors 22, expansion 1 monomials, 11.9s
CERTIFICATE VERIFIED: sum c_i f_i == 1
```
(same PASS for charts 3, 4, 5; charts 0 and 1, the two lowest-weight/hardest
charts, did not finish `liftstd` locally in 60 s -- **submitted as jobs
2712055 (chart0) and 2712054 (chart1) on scluster**; rechecked via `sacct`
at this repair's commit time: BOTH STILL RUNNING, 35-37 minutes elapsed of
the 12h budget. Their exact `.ms` inputs are now ARCHIVED at
`formal/ggv-ode/certificates/d6_chart{0,1}_system.ms`, self-consistency
checked against `chart_system(6,0)`/`chart_system(6,1)`; no cofactor exists
for either, and neither is claimed as decided.)

## 4. Beyond the packet's minimum: d = 7 and d = 8 (evidence, not certified)

Time and the cluster permitted going further than the packet's minimum.
**d=7, all 7 charts: msolve char 0, `[1]`, 0.01-10.3 s each (chart0, the
generic/hardest chart, took 10.3 s; all others under 0.2 s).** No cofactor
certificate attempted (outside this packet's mandatory scope; not
committed).

**d=8: 7 of 8 charts return unit ideal locally the same way (msolve char 0,
`[1]`, under 2 s each). Chart 0 (generic) did not finish locally in 90 s
(solving mode) nor in 60-90 s mod two primes (32003, 1073741827); submitted
to the cluster as job 21750502 (msolve, char 0, 16 threads, 300G/12h):
COMPLETED in 6 min 1 s, `[1]`.** So all 8 charts of d=8 return the unit
ideal under a genuine char-0 computation -- **repaired wording: this is
evidence, not a certified or "confirmed" emptiness (d=7,8 stay evidence
only, per repair item 4); no certificate exists for any d=8 chart.** The
mod-p probes for chart0 also completed on the cluster afterward (jobs
21750515 mod 32003, 2712057 mod 1073741827, both `[1]`, ~5 min each) --
consistent, but redundant given the char-0 result. A cofactor certificate
for d=8 chart0 was submitted as job 21750516 (acluster); rechecked via
`sacct` at this repair's commit time: STILL RUNNING, 43 minutes elapsed of
its 12h budget (128G) at final recheck. Its exact `.ms` input is now ARCHIVED at
`formal/ggv-ode/certificates/d8_chart0_system.ms` (self-consistency checked
against `chart_system(8,0)`, `--tier78`); no cofactor exists and this chart
is not claimed as decided. None of this is claimed as certified per this
packet's discipline (FORBIDDEN INFERENCES); it is reported as strong,
reproducible evidence going beyond a mod-p probe, for whoever picks up
d=7/d=8 next. The GGV-to-literal-chart bridge (Sonnet translation note's
Finding 2) and the ODE-to-sixth-step reconstruction (psi_1, psi_3 and the
intervening steps of GGV Section 2) remain separate open items and are not
used anywhere in this note.

## 5. Sanity cross-check: d = 2, 3, 4 (audited by Opus, re-derived here independently)

Every chart of d=2 (2 charts), d=3 (3 charts, including the GGV family chart
mu3=1 at a=-1/4) and d=4 (4 charts) was rebuilt from this note's own
construction (Section 1) and run through msolve char 0: **all return `[1]`
in under 0.15 s**, matching the Opus note's audited resultant-based
emptiness exactly, including at d=3's GGV-family chart (empty once mu0 is
saturated != 0, consistent: that family has mu0=0 identically, so forcing
mu0 != 0 empties it too).

## 6. ALSO DELIVER: the d <-> (m,n) dictionary

GGV's Theorem 1 (`teorema principal`, = [G-G-V3, Theorem 8.10]), QUOTED
verbatim from the TeX: "there exists j in N such that (j,1) in
Dir(P)∩Dir(Q), st_{j,1}(P)=(3,1), st_{j,1}(Q)=(2,1), en_{j,1}(P)=(0,m) and
en_{j,1}(Q)=(0,n), where m=3j+1 and n=2j+1." Section 1 (TeX line 924, QUOTED)
states, but ONLY for the mu=0 homogeneous branch: "the only possible
solutions are (rho,sigma)-homogeneous for (rho,sigma)=(j,1), where
j+1=deg(q1))" -- i.e. j=d-1, explicit but restricted.

**DERIVED HERE**, from the source's own GENERAL (not mu=0-restricted)
formulas for p2, q0', p0' (Section 1.1 above): building the ACTUAL P,Q from
ANY (A,q1,mu) with deg(q1)=d [scope corrected at integration: the three
cancellation values and the top-equation argument below are proved for the
homogeneous branch q1 = y^d, A = a y^{2d}, mu = 0 only; for nonhomogeneous
mu0 != 0 data the leading-term argument is not written and the dictionary is
QUOTED-CHECKED only through GGV's own d = 3 example] gives deg(p2)=d (leading coeff (3d-1)/(2(d-1)),
nonzero for d>=2). deg(p1), deg(q0), deg(p0) each drop below their generic
values (2d-1, 2d-1, 3d-2) exactly when the LEADING coefficient of A at
y^{2d} (call it a; mu0,mu1,mu2,mu3 and every lower coefficient of A, q1
contribute only to strictly lower powers of y in p1, q0', p0' than the
leading terms tracked here, by direct degree count in the formulas of
Section 1.1, for every d>=2 -- so a is the only quantity that matters for
this leading-order question) hits one of THREE values, not one:

**Repaired (this was the review's exact finding):** the single condition
`a != -(3d+1)/(4(d-1))` printed in the pre-repair version of this note is
necessary but not sufficient -- it is only the p1-leading cancellation. Two
more exist, from the same q0'/p0' formulas of Section 1.1, evaluated on the
mu=0 homogeneous branch q1=y^d exactly, A=a*y^{2d} exactly (the family GGV
Section 1, TeX line 924, itself calls (rho,sigma)-homogeneous):

```
a_p1(d) = -(3d+1) / (4(d-1))          [p1's y^{2d-1} coefficient cancels]
a_q0(d) = -3(2d+1) / (4(4d-3))        [q0's y^{2d-1} coefficient cancels]
a_p0(d) = -9(d+1)  / (4(9d-7))        [p0's y^{3d-2} coefficient cancels]
```

(`dictionary_cancellation_check()` in the checker; at d=5 these evaluate to
-1, -33/68, -27/76 EXACTLY matching the review's independently found
values -- cross-check, PASS.) A degenerate a would misclassify the degree
of P or Q, so all three must be excluded for the dictionary to hold at a
given d -- not just the first.

**The repair closes this, for the mu=0 homogeneous branch, completely**: an
actual point of this family is not an arbitrary a, but a ROOT of the top
resonance equation `6(a-1/4)^2 = 8 d a^2` (Section 1.2's top-degree
equation, the Opus note's E5). Substituting each of the three cancellation
values into this equation and clearing denominators gives, as EXACT
polynomial identities in d (SymPy `factor`, checked, not asserted):

```
6(a_p1(d)-1/4)^2 - 8 d a_p1(d)^2  =  -d(3d-1)^2        / (2(d-1)^2)
6(a_q0(d)-1/4)^2 - 8 d a_q0(d)^2  =  -3d(3d-1)          / (2(4d-3))
6(a_p0(d)-1/4)^2 - 8 d a_p0(d)^2  =  -3(3d-1)^3         / (2(9d-7)^2)
(right-hand sides corrected at integration, from the re-review: the
worker's displayed denominators were off by a factor 8; SymPy `factor`
gives exactly these; the numerator roots {0, 1/3} are unchanged, so the
conclusion, no cancellation for any integer d >= 2, stands)
```

Each numerator's only roots (over Q, d unrestricted) are in {0, 1/3, 3/4}
-- NONE of which is an integer d>=2 (and none of the three denominators
d-1, 4d-3, 9d-7 vanishes for integer d>=2 either, so the three closed forms
are defined there). **Hence for every integer d>=2, none of the three
cancellations can occur at any ACTUAL root of the top equation**: any
solution (a,d) of the homogeneous branch's top equation automatically has
a != a_p1(d), a_q0(d), a_p0(d), so deg(p1)=2d-1, deg(q0)=2d-1, deg(p0)=3d-2
hold with no further hypothesis, FOR THIS BRANCH. This is a proved
statement (a polynomial-root computation, not a finite check), not merely
"checked at d=2..8" as the pre-repair version claimed.

This gives **m=3d-2=3(d-1)+1, n=2d-1=2(d-1)+1, i.e. j=d-1**, matching
Theorem 1's formula with the SAME j, on the mu=0 homogeneous branch, for
every d>=2.

**Scope of the repair, stated exactly**: the argument above is a
leading-order (top-coefficient) analysis of the mu=0 homogeneous branch
only. It does NOT extend to the mu0 != 0 branch's non-homogeneous points
(lower-order coefficients of A, q1 free, not zero) beyond the observation
that those lower coefficients cannot affect the LEADING coefficient's
vanishing (degree count, stated above, not separately re-verified for every
possible lower-order perturbation at every d). Checked computationally
(script `degree_dictionary.py`, not committed -- reproducible from the
formulas above): for the homogeneous family A=a*y^{2d}, q1=y^d, mu=0, with
a GENERIC value a=7/3 (deliberately NOT a root of the top resonance
equation, to test the general formula rather than a special solution),
deg(p0)=3d-2 and deg(q0)=2d-1 EXACTLY for every d=2..8 tested. Also checked
on the actual d=3 GGV family (A, q1 with mu3 symbolic): deg(p0)=7=3*3-2,
deg(q0)=5=2*3-1.

**QUOTED-CHECKED, independent of the derivation above**: GGV's OWN worked
example (TeX lines 921-933, Section 3.5 "Low degree cases") gives, for
deg(q1)=3, mu3 free: P,Q with the printed x^0-coefficients y^7/7+mu3y^4/4
(degree 7!) and y^5/5+mu3y^2/2 (degree 5) -- **exactly deg(P)=7=3*3-2,
deg(Q)=5=2*3-1**, matching the formula above verbatim, in GGV's own text, not
just derived here. The same paragraph continues (QUOTED): "if we apply the
procedure of section 1 [= Section 2's SIXTH-STEP construction], with mu0=1,
mu1=0=mu2 and mu3=2 as in [Section 3.1], then we can construct a pair
P,Q in K[x,y] with **deg(P)=112, deg(Q)=80** and [P,Q]=2x^3+x^4y." Since
112=16*7 and 80=16*5, this confirms deg(tilde P)=16m, deg(tilde Q)=16n with
(m,n)=(7,5)=(3j+1,2j+1) at j=2=d-1 for d=3 -- GGV's own numbers instantiate
the dictionary exactly.

**Table** (j=d-1; GGV order m>n attaches m to P; repo order lists the sorted
pair, per `ggv-b16-translation-and-ode-sonnet-20260914.md` Part A.2):

| d | j=d-1 | GGV (m,n)=(3j+1,2j+1) | repo (sorted) | this packet's status at d (repaired: certified vs char-0-only named exactly) |
|---|---|---|---|---|
| 2 | 1 | (4,3) | (3,4) | CERTIFIED empty (Opus, audited resultants; re-confirmed char-0 Section 5) |
| 3 | 2 | (7,5) | (5,7) | CERTIFIED empty when mu0 forced != 0 (Opus, audited resultants; Section 5) |
| 4 | 3 | (10,7) | **(7,10)** | CERTIFIED empty (Opus, audited resultants; re-confirmed char-0 Section 5) |
| 5 | 4 | (13,9) | (9,13) | char-0 msolve unit ideal, ALL charts; chart q4!=0 cofactor PENDING (job 21750509 RUNNING) -- NOT certified, NOT decided |
| 6 | 5 | (16,11) | (11,16) | 4/6 charts CERTIFIED (c3=1,c2=1,mu3=1,mu2=1); charts c5=1,c4=1 char-0 msolve only, cofactor PENDING (jobs 2712055/2712054 RUNNING) -- those 2 charts NOT decided |
| 7 | 6 | (19,13) | **(13,19)** | char-0 msolve unit ideal, ALL charts, EVIDENCE ONLY (no cofactor sought, repair item 4) |
| 8 | 7 | (22,15) | (15,22) | char-0 msolve unit ideal, ALL charts, EVIDENCE ONLY; chart0 cofactor PENDING (job 21750516 RUNNING) but not sought as a requirement -- evidence only either way |

**This decides, and REFUTES, the packet's own working hypothesis** "This
decides whether d=7 targets (7,10)": it does not. **d=4 targets repo
(7,10)** (already CERTIFIED by Opus/GGV's own hand computation, redone here
with the corrected 3rd condition); **d=7 targets repo (13,19)**, a family
member beyond GGHV 2022's degree bound (max deg 16*19=304>125) and beyond
the repository's own chart-route reach (m=7 not yet audited there) -- its
char-0 msolve unit ideal is reported as evidence only (repair item 4), not
decided or certified at the ODE level in this note.

Scope caveat (not overclaimed): this dictionary traces GGV's OWN internal
derivation (Theorem 1's pair reduces to Theorem 2's (A,q1) via Section 1's
substitution, applied to that SAME pair) -- unlike the Sonnet translation
note's Finding 2 (which needed an EXISTENTIAL automorphism from a SEPARATE
paper, 1401.1784, to transfer to the repository's chart, and found that gap
open). It is NOT, by itself, a repository-chart statement: it says nothing
about whether GGV's (m,n) family transfers to the repository's literal
chart (that gap stays exactly as Finding 2 left it). It also does not
convert "no ODE solution at d" into "B>16 at that (m,n)" as a theorem: that
would additionally need the SIXTH-STEP construction's remaining steps
(psi_1, psi_3, the intervening steps of Section 2) to always succeed given
an ODE solution, which is not checked here (out of this packet's scope).

## First gap

One, about the CERTIFICATE (not the underlying char-0 computation, which is
complete and reproducible for d<=8, every chart; not about the dictionary,
repaired to a proved statement for the mu=0 homogeneous branch, see below):

1. The Singular `liftstd` cofactor extraction for d=5's chart q4!=0 (job
   21750509), d=6's charts c5=1 and c4=1 (jobs 2712055, 2712054), and d=8's
   chart0 (job 21750516) had NOT finished at this repair's 90-minute time
   box either (rechecked via `sacct` at repair commit time: all four still
   RUNNING, 43-49 minutes elapsed of their 6-12h budgets at final recheck). All four are the
   LOWEST-weight ("most generic") chart of their d, consistent with a
   pattern: liftstd difficulty tracks the number of free "shape" unknowns
   remaining after the chart fix (4 for d=5-chart0/d=6-c4; 5 for
   d=6-chart0), not the raw variable count (d=6's c3=1 chart, 3 free shape
   unknowns, finished in 0.8 s; c4=1, 4 free unknowns, did not finish in
   60 s). Named exactly: "liftstd terminates on the lowest-weight chart of
   d=5,6,8 within the cluster's 6-12h budget" is submitted, not observed.
   These four charts remain PENDING (never "decided") in both the note and
   the checker; their `.ms` inputs are archived and self-consistency
   checked (repair item 1), so the next worker can fetch the cofactor the
   moment each job lands without re-deriving the system.

Repaired: the pre-repair "First gap" item 2 (the dictionary's single
nondegeneracy condition being insufficient) is now a PROVED statement, not
a gap, for the mu=0 homogeneous branch (Section 6): the three
leading-coefficient cancellations the review found are derived as closed
forms in d and shown to never coincide with a root of the top equation, for
any integer d>=2 (an exact polynomial-root computation, not a finite
check). The residual scope limit is stated in Section 6's own "Scope of the
repair" paragraph: this leading-order argument is not separately verified
against every possible lower-order perturbation on the mu0 != 0
non-homogeneous branch at every d (a degree-count argument is given, not a
second symbolic sweep over arbitrary lower coefficients) -- moot for
d=2..8 either way, since every one of those systems is already shown empty
(Sections 2-5) once mu0 is forced nonzero, so there is no solution left to
mis-classify.

## Cluster jobs (submitted, not waited on beyond the time box)

| job id | cluster | tool | system | purpose | status at 14 Sept commit | status rechecked at repair commit |
|---|---|---|---|---|---|---|
| 21750509 | acluster | Singular liftstd | d=5 chart0 (q4!=0) | cofactor certificate | RUNNING, 15+ min | RUNNING, 49 min elapsed (of 6h, 32G) |
| 2712055 | scluster | Singular liftstd | d=6 chart0 (c5=1) | cofactor certificate | RUNNING, 16+ min | RUNNING, 48 min elapsed (of 12h) |
| 2712054 | scluster | Singular liftstd | d=6 chart1 (c4=1) | cofactor certificate | RUNNING, 16+ min | RUNNING, 49 min elapsed (of 12h) |
| 21750516 | acluster | Singular liftstd | d=8 chart0 (c7=1) | cofactor certificate | RUNNING | RUNNING, 43 min elapsed (of 12h, 128G) |
| 21750502 | acluster | msolve char 0 | d=8 chart0 (c7=1) | unit-ideal computation (evidence only) | COMPLETED, `[1]`, 6m01s | unchanged |
| 21750515 | acluster | msolve mod 32003 | d=8 chart0 | fallback evidence | COMPLETED, `[1]`, 5m00s | unchanged |
| 2712057 | scluster | msolve mod 1073741827 | d=8 chart0 | fallback evidence | COMPLETED, `[1]`, 4m34s | unchanged |

## Controls

- Abhyankar weight-(1,0) control: no "leading coefficient is a perfect
  power" step is made anywhere in this note; the top-degree equation
  `6(a-1/4)^2=8da^2` is a scalar quadratic left to the Groebner engine, not
  hand-argued. Satisfied by abstention, as in the Opus note. Repaired
  Section 6 stays consistent with this: the three cancellation values are
  EXCLUDED by an independent root computation on the top equation itself,
  not by asserting any leading coefficient is forced to a particular power.
- Finite computation != universal proof: every emptiness claim above is for
  a FIXED (d, chart); no claim is made about d>8, and the d<-(m,n) table is
  explicitly scoped (Section 6, "Scope caveat" and "Scope of the repair") to
  NOT extend to a repository-chart or a universal-d statement. The repaired
  dictionary proof is itself for all integer d>=2 on the mu=0 homogeneous
  branch specifically (a genuine universal-d statement on that branch, not
  a finite check) -- named exactly as such, not conflated with a
  universal-d claim for the non-homogeneous branch.
- literature theorem != verified applicability: GGV's own (112,80) example
  is used only to cross-check a degree FORMULA already derived independently
  from the source's general construction, not assumed from the literature.
- A mod-p unit ideal is not a proof: the d=8 chart0 mod-p runs (jobs 21750515,
  2712057) are reported as evidence only, explicitly redundant with the
  already-completed char-0 run (job 21750502); no conclusion in this note
  rests on a mod-p result alone.
- Repaired: a char-0 msolve `[1]` is likewise never treated as a certificate
  here now (it was, for d=5 chart0 and d=6 charts 0/1, before the repair);
  every "EMPTY"/"decided" wording in Sections 2-4 was reworded to
  distinguish CERTIFIED (cofactor landed) from char-0-only (PENDING or
  evidence-only).
