# GGV (3.8), B = 16: exact Nullstellensatz certificates for d = 5, 6 (and, beyond scope, d = 7, 8), and the d <-> (m,n) dictionary

14 September 2026 (Sonnet worker, packet ggv-ode-certs, computational
follow-up on `ggv-b16-ode-opus-20260914.md`, cherry-picked from 4d0b225
(parent 85521b9, `ggv-b16-translation-and-ode-sonnet-20260914.md`)). Nothing
here promotes a repository status (PLAN section 4 packages never promote).

```
TERMINAL CLAIM: for d = 5 (chart q4 != 0) and for d = 6 (every chart), the
  reduced constraint system of GGV's (3.8)+corrected initial conditions has
  no solution over C with mu0 != 0.
ESTABLISHED: the Opus note's system construction, REBUILT here from scratch
  (Section 1 below) directly from (3.8) and the independently re-derived
  corrected 3rd initial condition, not from Opus's polynomials; cross-checked
  against the Opus note's own E4 residue identity (Section 1.2) and against
  GGV's own explicit d=3 numerical example (Section 3).
FIRST GAP status: CLOSED for d=5 chart q4!=0 and for d=6 (all 6 charts) as a
  real char-0 Groebner-basis computation (msolve 0.10.1, `-g 2`, exact,
  0.02-0.3 s each, reproduced independently of Opus's mod-p probe); CLOSED
  with a full independent-oracle Nullstellensatz certificate (Singular
  `liftstd` + SymPy exact re-expansion, a different engine) for 4 of the 6
  d=6 charts; the certificate for d=5's chart and for d=6's remaining 2
  charts was submitted to the cluster and had NOT finished at commit time
  (job ids below) -- named exactly, not papered over.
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
CHECK: check_ggv_b16_ode_certificates.py, mandatory tier 4 checks + 1 IC
  check, 0 FAIL, ~15 s; informational tier reports the 3 pending certificates
  by name (never fails); `--tier78` optional tier (not required to pass).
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

## 2. d = 5, chart q4 != 0 (the FIRST GAP)

System: 15 variables (a2..a10, c2, c3, mu2, mu3, mu0, t), 19 generators
(18 nontrivial coefficient equations + saturation). `msolve -f ... -t 8 -g 2`
over Q (`-f d5_c0.ms`, char 0): **reduced Groebner basis = [1], 0.024 s**.
This is a genuine, reproducible char-0 computation (not Opus's mod-p probe,
which returned "[1] mod 1073741827" as a probe only) -- it decides, over C,
that the chart is empty.

Cofactor certificate (independent-oracle Nullstellensatz, `sum c_i f_i = 1`
over Q, verified by SymPy exact expansion, a different engine than the
Singular `liftstd` that produced it): **submitted to acluster as job
21750509 (Singular 4.4.1 `liftstd`, 32G/6h), running 15+ minutes at the time
box, not finished.** Local `liftstd` on this system did not finish in 65 s
(the packet's local budget), consistent with the escalation rule.
`formal/ggv-ode/certificates/d5_chart0_{system.ms,cofactors.txt}` will be the
certificate if/when that job lands; not committed here (named as PENDING,
not silently dropped -- see "First gap" below).

Cross-check: charts c3=1, c2=1, mu3=1, mu2=1 of d=5 (Opus's own charts,
decided there by resultants) were ALSO independently rebuilt and run through
msolve char 0 here: all four return `[1]` in under 0.03 s, confirming Opus's
resultant-based decisions by a structurally different method.

## 3. d = 6, every chart

Six charts (c5,c4,c3,c2,mu3,mu2 in weight order 1,2,3,4,6,11), 18-24
variables, 23 generators each. **All six: msolve char 0, `-g 2`, reduced
Groebner basis = [1], build+solve under 1.1 s each** -- d=6 is fully decided,
a genuinely new result (Opus's note stopped before d=6, "d=6: not run").

Cofactor certificates: `liftstd` succeeded locally, under 1 s, for charts
c3=1 (chart2), c2=1 (chart3), mu3=1 (chart4), mu2=1 (chart5) -- committed at
`formal/ggv-ode/certificates/d6_chart{2,3,4,5}_{system.ms,cofactors.txt}`
(normalised so `sum c_i f_i = 1` exactly, following the T9 precedent of
`formal/m3/certificates/README.md`), and independently re-verified by this
checker AND by the repository's own (unmodified)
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
2712055 (chart0) and 2712054 (chart1) on scluster**, running 16+ minutes at
the time box, not finished.)

## 4. Beyond the packet's minimum: d = 7 and d = 8 (evidence, not certified)

Time and the cluster permitted going further than the packet's minimum.
**d=7, all 7 charts: msolve char 0, `[1]`, 0.01-10.3 s each (chart0, the
generic/hardest chart, took 10.3 s; all others under 0.2 s).** No cofactor
certificate attempted (outside this packet's mandatory scope; not
committed).

**d=8: 7 of 8 charts decided locally the same way (msolve char 0, `[1]`,
under 2 s each). Chart 0 (generic) did not finish locally in 90 s (solving
mode) nor in 60-90 s mod two primes (32003, 1073741827); submitted to the
cluster as job 21750502 (msolve, char 0, 16 threads, 300G/12h): COMPLETED in
6 min 1 s, `[1]`.** So **all 8 charts of d=8 are now confirmed empty over C
by a genuine char-0 computation.** The mod-p probes for chart0 also
completed on the cluster afterward (jobs 21750515 mod 32003, 2712057 mod
1073741827, both `[1]`, ~5 min each) -- consistent, but redundant given the
char-0 result. A cofactor certificate for d=8 chart0 was submitted as job
21750516 (acluster), not finished at the time box. None of this is claimed
as certified per this packet's discipline (FORBIDDEN INFERENCES); it is
reported as strong, reproducible evidence going beyond a mod-p probe, for
whoever picks up d=7/d=8 next.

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
ANY (A,q1,mu) with deg(q1)=d gives deg(p2)=d (leading coeff (3d-1)/(2(d-1)),
nonzero for d>=2), and, PROVIDED the leading coefficient of A at y^{2d}
(call it a) does not equal -(3d+1)/(4(d-1)) [the value that would cancel
p1's leading term], deg(p1)=2d-1, deg(q0)=2d-1, **deg(p0)=3d-2**. Since
deg(P)=deg(p0)=m and deg(Q)=deg(q0)=n for d>=2 (the p0/q0 terms dominate),
this gives **m=3d-2=3(d-1)+1, n=2d-1=2(d-1)+1, i.e. j=d-1**, matching
Theorem 1's formula with the SAME j -- extending the source's own
mu=0-restricted statement to the general case, modulo the stated
non-degeneracy.

Checked computationally (script `degree_dictionary.py`, not committed --
reproducible from the formulas above): for the homogeneous family
A=a*y^{2d}, q1=y^d, mu=0, with a GENERIC value a=7/3 (deliberately NOT a
root of the top resonance equation, to test the general formula rather than
a special solution), deg(p0)=3d-2 and deg(q0)=2d-1 EXACTLY for every
d=2..8 tested. Also checked on the actual d=3 GGV family (A, q1 with mu3
symbolic): deg(p0)=7=3*3-2, deg(q0)=5=2*3-1.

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

| d | j=d-1 | GGV (m,n)=(3j+1,2j+1) | repo (sorted) | this packet's status at d |
|---|---|---|---|---|
| 2 | 1 | (4,3) | (3,4) | EMPTY (Opus, audited; re-confirmed Section 5) |
| 3 | 2 | (7,5) | (5,7) | EMPTY when mu0 forced != 0 (Opus, audited; Section 5) |
| 4 | 3 | (10,7) | **(7,10)** | EMPTY (Opus, audited; re-confirmed Section 5) |
| 5 | 4 | (13,9) | (9,13) | EMPTY, all charts (this note, Section 2; 1 chart's cofactor PENDING) |
| 6 | 5 | (16,11) | (11,16) | EMPTY, all charts (this note, Section 3; 2 charts' cofactors PENDING) |
| 7 | 6 | (19,13) | **(13,19)** | EMPTY, all charts, char 0 (this note, Section 4; no cofactor) |
| 8 | 7 | (22,15) | (15,22) | EMPTY, all charts, char 0 (this note, Section 4; 1 chart's cofactor PENDING) |

**This decides, and REFUTES, the packet's own working hypothesis** "This
decides whether d=7 targets (7,10)": it does not. **d=4 targets repo
(7,10)** (already closed by Opus/GGV's own hand computation, redone here
with the corrected 3rd condition); **d=7 targets repo (13,19)**, a family
member beyond GGHV 2022's degree bound (max deg 16*19=304>125) and beyond
the repository's own chart-route reach (m=7 not yet audited there) -- now
decided empty at the ODE level, char 0, in this note.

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

Two, both about the CERTIFICATE (not the underlying char-0 computation,
which is complete and reproducible for d<=8, every chart):

1. The Singular `liftstd` cofactor extraction for d=5's chart q4!=0 (job
   21750509), d=6's charts c5=1 and c4=1 (jobs 2712055, 2712054), and d=8's
   chart0 (job 21750516) had not finished at the 90-minute time box. All
   four are the LOWEST-weight ("most generic") chart of their d, consistent
   with a pattern: liftstd difficulty tracks the number of free
   "shape" unknowns remaining after the chart fix (4 for d=5-chart0/d=6-c4;
   5 for d=6-chart0), not the raw variable count (d=6's c3=1 chart, 3 free
   shape unknowns, finished in 0.8 s; c4=1, 4 free unknowns, did not finish
   in 60 s). Named exactly: "liftstd terminates on the lowest-weight chart
   of d=5,6,8 within the cluster's 6-12h budget" is submitted, not observed.
2. The d <-> (m,n) dictionary's general-case (non-mu=0) extension
   (Section 6) rests on two leading-coefficient non-degeneracy conditions,
   checked computationally at d=2..8 for one generic value of the top
   coefficient and for the d=3 GGV family, not proved for every conceivable
   top-coefficient value at every d. Since every d=2..8 system is already
   shown empty (Sections 2-5), this gap is moot for those d (there is no
   solution to mis-classify), but it is not a general-d theorem.

## Cluster jobs (submitted, not waited on beyond the time box)

| job id | cluster | tool | system | purpose | status at commit |
|---|---|---|---|---|---|
| 21750509 | acluster | Singular liftstd | d=5 chart0 (q4!=0) | cofactor certificate | see note above |
| 2712055 | scluster | Singular liftstd | d=6 chart0 (c5=1) | cofactor certificate | see note above |
| 2712054 | scluster | Singular liftstd | d=6 chart1 (c4=1) | cofactor certificate | see note above |
| 21750516 | acluster | Singular liftstd | d=8 chart0 (c7=1) | cofactor certificate | see note above |
| 21750502 | acluster | msolve char 0 | d=8 chart0 (c7=1) | emptiness decision | COMPLETED, `[1]`, 6m01s |
| 21750515 | acluster | msolve mod 32003 | d=8 chart0 | fallback evidence | COMPLETED, `[1]`, 5m00s |
| 2712057 | scluster | msolve mod 1073741827 | d=8 chart0 | fallback evidence | COMPLETED, `[1]`, 4m34s |

## Controls

- Abhyankar weight-(1,0) control: no "leading coefficient is a perfect
  power" step is made anywhere in this note; the top-degree equation
  `6(a-1/4)^2=8da^2` is a scalar quadratic left to the Groebner engine, not
  hand-argued. Satisfied by abstention, as in the Opus note.
- Finite computation != universal proof: every emptiness claim above is for
  a FIXED (d, chart); no claim is made about d>8, and the d<-(m,n) table is
  explicitly scoped (Section 6, "Scope caveat") to NOT extend to a
  repository-chart or a universal-d statement.
- literature theorem != verified applicability: GGV's own (112,80) example
  is used only to cross-check a degree FORMULA already derived independently
  from the source's general construction, not assumed from the literature.
- A mod-p unit ideal is not a proof: the d=8 chart0 mod-p runs (jobs 21750515,
  2712057) are reported as evidence only, explicitly redundant with the
  already-completed char-0 run (job 21750502); no conclusion in this note
  rests on a mod-p result alone.
