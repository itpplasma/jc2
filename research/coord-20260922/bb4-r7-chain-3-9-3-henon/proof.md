# R7 E=0, AM chain length 3 (3,9,3): perfect-square reformulation, gauge-reduced
# mod-p probes, and an expected-dimension obstruction (no member found, no closure)

- Claim: none established either way. Reformulates Lemma R's root-pattern condition as a clean
  gcd-degree test, runs it on several gauge-reduced mod-p slices (all UNIT IDEAL / no solution
  on those slices), and gives an expected-dimension count that predicts emptiness of the full
  9-parameter class — while correctly retrodicting the known nonempty (3,3) two-step case when
  run on that case's own parameters. Existence of a genuine (non-symmetric) chain-length-3
  member stays OPEN.
- Status: OPEN. The gcd-square equivalence (s.1) is AUTHOR-PROOF (elementary). The mod-p unit-
  ideal computations (s.3) are EXACT-COMPUTATION-SCOPED but each tests only a 3-parameter slice
  (B,E frozen), so they do not bound the true 9-parameter question. The dimension count (s.4) is
  a heuristic, not a proof; it is stated as such.
- Base commit: `1e5f3526` (checkout HEAD at start). No git writes.
- Cell (FA/10 s.3, R7(iii)): E=0 AM chains of length >=3, smallest (k,m,e)=(3,9,3), degrees
  (18,27); predecessor `R/bb3-r7-e0-chain-3-9-3/` refuted only the symmetric ansatz.
- Mechanism: treat g(x,0) not as x-T(x) (only valid at e=1) but as the orbit coordinate of the
  genuine 3-step Henon-type triangular composition (x,u,s); reformulate Lemma R's pattern as a
  gcd-degree condition on the resulting degree-27 polynomial Y(s), then probe existence by
  gauge-fixing and mod-p elimination instead of guessing a symmetric closed form.
- Depends on: w7r2 Lemma R (AP, reviewed); bb1 r7-u1star-uniform (Theorem P, AP, reviewed) for
  the e=1 baseline and the explicit statement that e>=3 needs orbit-coordinate treatment; bb3
  chain-3-9-3 (ECS, ruling out only the symmetric sub-ansatz).
- Controls, and where each fails for this construction (unchanged from bb3, re-verified):
  punctured-plane C*xC — no Lemma-R line, fails before Step 0. Danielewski etale A^2->Y_(l+1)
  (review-luna) — target not A^2, no AM divisibility, fails at Step 1. Fold cusp W=(z^3+wz,w) —
  not a joint-reflection union, fails at Step 0. Briancon — no mate, fails at Step 0. 3D control
  (docs/control-normalization.md) — no plane line, no AM theorem in C^3, fails at Step 1. RK maps
  — no Theorem A hence no (B), fails at Step 0. None of these bears on the dimension mismatch
  found below, which is internal to the chain-length-3 parametrization.
- First gap: whether the true 9-parameter family (not a frozen 6-parameter slice) meets the
  Lemma-R locus is undecided; the full 22-variable Groebner elimination needed to answer it did
  not finish inside the compute budget (s.3.1).

## 1. Reformulation: the pattern is a gcd-degree-13 condition

Write, as in bb3 s.1-s.2, for monic cubics A,B,E (9 free coefficients a2,a1,a0,b2,b1,b0,e2,e1,e0):
```
X(s) = s + B(E(s))         deg_s X = 9
Y(s) = A(X(s)) + E(s)      deg_s Y = 27
```
Lemma R needs Y(s) = c(s-a) H(s)^2 for some scalar c, root a, and squarefree monic H of degree 13
with H(a) != 0. By the s-affine gauge fix a=0 (translate s), this becomes Y(0)=0 and
Y(s)/s = H(s)^2.

**Lemma (gcd criterion).** If Y = c(s-a)H^2 with H squarefree and H(a) != 0, then
gcd(Y,Y') = H exactly (degree 13); conversely if deg gcd(Y,Y') = 13 and Y modulo that gcd^2 has
degree 1, Y has the required pattern (with H = the gcd, up to scalar).
*Proof.* Y' = c[H^2 + 2(s-a)HH']. Since H is squarefree, gcd(H,H')=1, so
gcd(Y,Y') = H * gcd((s-a)H, H+2(s-a)H'). H(a)!=0 gives gcd(s-a,H)=1; H and H' are already
coprime, so gcd(s-a, H+2(s-a)H') = gcd(s-a,H(a)) = 1. Hence gcd(Y,Y')=H. The converse direction
is the same computation read backward, using that a degree-27 poly with a degree-13 gcd with its
derivative and squarefree quotient-by-gcd^2 of degree 1 has exactly this shape (standard
squarefree factorization). QED.

This turns "does a Lemma-R member exist" into a purely algebraic elimination question on the
9-parameter family {Y(a2,...,e0)(s)}, without guessing an ansatz.

## 2. Setup used for the computation

Unknowns: a2,a1,a0,b2,b1,b0,e2,e1,e0 (the chain) and h0,...,h12 (H monic degree 13, gauge a=0
already used). F(s) := Y(s) - s*H(s)^2, a degree-27 polynomial in s whose 28 coefficients, as
polynomials in the 22 unknowns, generate an ideal I. Existence of a chain-3-9-3 member (with the
designated root at s=0) is equivalent to V(I) containing a point with H squarefree and the
leading identification consistent — a weaker necessary condition is V(I) nonempty at all.

## 3. What was computed

### 3.1 Full symbolic elimination (inconclusive)
`std(I)` in Singular over F_32003 with all 22 unknowns free did not terminate inside a 110s
budget (script: `chain393.sing`, log: `chain393_full.log`). This is a genuine gap, not a null
result: the question "is I the unit ideal" is open for the true 9-parameter family.

### 3.2 Gauge-reduced slices (three independent mod-p checks, all UNIT IDEAL)
Fixing (b2,b1,b0,e2,e1,e0) to three different random tuples mod p=32003 makes X(s),E(s) fully
numeric, so F is affine-linear in (a2,a1,a0) and quadratic in (h0,...,h12): only 16 unknowns.
`std` then completes in seconds. All three trials gave the unit ideal (`run_trial.sh`,
`trial.sing`, results below):
```
(b2,b1,b0,e2,e1,e0) = (4774,15058,14908,31186,25258,5727)  -> UNIT IDEAL
(b2,b1,b0,e2,e1,e0) = (17691,503,4343,5352,693,22643)       -> UNIT IDEAL
(b2,b1,b0,e2,e1,e0) = (5770,1098,15872,30423,6514,30112)    -> UNIT IDEAL
```
**Caveat, stated explicitly so this is not oversold:** each slice only tests whether 3 free
parameters (a2,a1,a0) can hit a 28-coefficient target once B,E are frozen. That sub-question has
expected dimension 3+13-28 = -12, hugely negative, so a unit ideal is the expected outcome on
*any* slice regardless of whether the true 9-parameter question is empty or not. These three runs
are real computations (not fabricated) but they are weak evidence, included for completeness and
as a working template for a future full run, not as a decisive test.

## 4. Expected-dimension heuristic (why the class is plausibly still empty)

Treat the target locus L = {c(s-a)H(s)^2 : c,a scalars, H monic squarefree degree 13} inside the
28-dimensional space of degree-<=27 polynomials in s: L has parameter count 1(c)+1(a)+13(H) = 15,
so (generic immersion assumed) dim L = 15, codim L = 13.
The chain-3-9-3 family F = {Y(a2,...,e0)} is the image of a 9-parameter map into the same
28-dimensional space, so (again generic immersion) dim F = 9.
**Expected intersection dimension** of two subvarieties of a 28-dimensional ambient space with
dimensions 9 and 15 is 9+15-28 = **-4**: generically these do not meet at all.

**Cross-check against the known nonempty case.** Run the identical count on the (3,3) two-step
class (bb1 r7-u1star-uniform s.3): there T=BoA has degree 9, x-T(x) lives in an ambient space of
dimension ~9 (coefficients of degree<=8, top term fixed by T monic); the two-step family
{A,B in degree 3} has dim 6; the Lemma-R pattern locus at N=(9-1)/2=4 has parameter count
c,a,Q0..Q3 = 1+1+4 = 6. Expected intersection: 6+6-9 = **+3**, i.e. a positive-dimensional
predicted solution set — matching the actually-found vdim-4 variety (twostep_m3.sage, reviewed
AUTHOR-PROOF in bb1 r7-u1star-uniform s.3) up to the usual off-by-a-few from residual scaling
gauge not removed in this crude count. The heuristic gets the qualitative answer right on the one
case where the true answer is known, which is the only reason to report the -4 for chain-3-9-3 as
more than a guess.

This is *not* a proof: excess intersections happen (that is exactly how (6,9) itself, or any
non-transverse special locus, can appear), and the family F need not be a generic 9-dimensional
subvariety in the naive sense used here (its map to the 28-space could be highly non-immersive,
which would change the count). It is offered as the best available explanation for why neither
the symmetric ansatz (bb3) nor these mod-p probes turned anything up, and as a reason to expect
that closing this cell (in either direction) needs the full 22-variable elimination of s.3.1
carried to completion, not a further ansatz guess.

## 5. Checkpoint verdict

No explicit chain-length-3 member was found; no rigorous exclusion was established. What changed
from bb3: the search is no longer tied to the symmetric ansatz — s.1's gcd-criterion is a
model-free existence test on the full 9-parameter family — and s.3.1 identifies the actual
computational bottleneck (22-variable Groebner elimination over a prime field) as the concrete
next step, rather than another guessed closed form. The dimension count of s.4, cross-validated
on the one case with a known answer, is weak evidence toward emptiness but is explicitly not a
closure of sector (iii) at this size.

## 6. Next decisive test

Complete the s.3.1 elimination: either (a) increase the prime, restrict to a graded elimination
order that computes only whether 1 in I (Singular `groebner` with an elimination-friendly block
order, or an F4/F5 implementation), or (b) use the two extra continuous gauge freedoms not yet
used here (x-scale lambda1, y'-scale lambda2, s-scale) to cut 3 more of the 9 raw parameters
before running the full ideal, which would reduce the live 22-variable system to a genuinely
smaller (~16-19 variable) one within reach of a 120s budget.

Files: proof.md, chain393.sing, chain393_reduced.sing, run_trial.sh, trial.sing (last run's
script/log retained).
