# H9 Newton-fan reconnaissance: does an H9-style detecting weight exist?

14 September 2026. Claude Opus (computational reconnaissance for the
controller, branch `h9fan-20260914`). **RECONNAISSANCE, not a proof.** No
project status is promoted. Checker `check_h9_newton_fan_recon.py`
(SymPy 1.14, 22 checks in 13 s; `--full` adds the m=5 all-edge table,
23 checks in 34 s). Abbreviations: H9 =
`r3-h9-universal-pole-lemma-gpt-6-astra-pro-20260914.md`, its review
`controller-uniform/reviews/r3-h9-universal-pole-lemma-astra-opus.md`,
U2 = `u2-universal-pole-lemma-gpt-6-astra-pro-20260914.md`, Opus =
`h2i-rcollapse-family-opus-20260914.md`, Astra =
`h2i-rcollapse-family-astra-20260914.md`, D23 =
`r3-h5-decide-23-gpt-6-astra-pro-20260914.md`.

## Working packet

TERMINAL CLAIM (of the question, not of this note): AS(c;E_-) of H9
section 6, i.e. every noncollapsed marked candidate exposes a weight
satisfying H9 (2) at which the source C is not in L(C[u]).
ESTABLISHED: H9 Theorems 1-2 at the review's scope (H1); Lemma P and
uniform d=4 r-collapse (both reviewed proofs); D23's single edge and
order-27 stratum at its AUTHOR PROOF scope.
QUESTION: at d=4, where collapse is a theorem, does the F-only source
test of H9 Theorem 1 fail at some exposed weight of every noncollapsed
candidate, and is that weight one of Lemma P's (3,2), (2,1), (3,1)?
At H5 order 27, is there any exposed weight where the test fails?
FALSIFIER of "AS is witnessed by the source test alone": a noncollapsed
candidate of the marked corner all of whose positive exposed weights pass
the test. FORBIDDEN INFERENCES: finite computation as universal proof; a
PASS of the source test as a solution; literal degree as adapted degree;
dropping a zero stratum of a face.
PREDICTIONS (before the runs): P1 the three Lemma P faces fail with
j = -1/3, 0, 1/2 (H9 section 5); P2 the top edge to (4m-1,0) fails by
integrality; P3 the face v^(3m-2)(v^2-beta) at (2,1) passes with R
constant; P4 the H5 starting weight passes with R of degree 1 (H9
section 5, U3 (5)); P5 at H5 theta = 3 the generic face fails by
integrality (r = 11 > 4) and z^2 (z-beta)^10 passes (D23 section 6);
P6 at u = 0 no weight is applicable (s <= 0). All six held.

## 1. Hypotheses and the exact operator implemented

The test is H9 Theorem 1, equations (2)-(4), with nothing added: only the
face of F and the source weight enter; G's marks (top form, gcd(m,n) = 1,
descent) are NOT used. For a positive coprime weight the substitution
and the transported source are

    d=4:  r = t^a, w = t^b v,  J_(t,v)(F,G) = a t^(a+b-1) J_(r,w)
          = -a kappa (t^(2a+b-1) + t^(a+2b-1) v):
          (T, C) = (2a+b, a kappa) for a > b, (a+2b, a kappa v) for a < b,
          (3a, a kappa (1+v)) for a = b;                                (2)
    H5 global:  u = t^alpha z, v = t^beta: T = alpha+beta, C = -kappa beta;
    H5 local at u = lambda (H9 (7)): u = lambda + t^-a, v = t^b z,
          s = 12 b - 30 a, T = b - a, C = a kappa.

For the face A(v) = F's weight-s part, Z = monic rad(A), r = deg Z,
d = deg A, the operator is

    L(R) = s Z R' + (s Z' - T Z A'/A) R,   C in L(C[v]) ?              (3)

The image test is finite and exact: for R of degree j0 the top coefficient
of L(R) is lc(R)(s(j0+r) - T d), so a polynomial solution has degree in
{deg C - r + 1} union {j = T d/s - r} (the latter only if it is a
nonnegative integer; this is H9 (4)); the system L(R) = C is solved on
polynomials of degree <= max of that set over Q(kappa, roots, ...) by
exact rank computations; FAIL is certified by cokernel functionals y
with y^T L = 0, whose values y^T C (the "witness" polynomials in the
symbolic coefficients) must all vanish for PASS. The cokernel dimension
reported is dim C[v]/L(C[v]) = r - 1 + dim ker L.

Zero strata of a face. An edge with K+1 lattice points, step dj in the
v-exponent and least exponent jlow carries the face v^jlow P(v^dj),
deg P = K, P(0) != 0. If P has t distinct roots (all nonzero) then
r = dj t + [jlow > 0]. Strata that (4) already excludes for every t are
called FAIL for every root stratum; the remaining (t, multiplicity
pattern) strata are run with symbolic roots beta_i (partitions of K into
t parts), the scale of the face being irrelevant (z -> c z carries a
solution to a solution). No numerical root is used anywhere.

## 2. Part (a): the d=4 sheared chart, (m,n) = (3,4) and (5,7)

Marked corner (Opus section 1, Astra section 2): F = A^m + E with
A = -r w^3 + (a r - 1) w^2 + (b r^2 + d r + a) w + e r^3 + f r^2 + g r + h,
E in the descended remainder space (Astra's basis, transported by
u = w + r; dimension 50 at m=3, 148 at m=5, ambient monomial counts 54
and 164), J_(r,w) = -kappa (r + w). Since only F's face and the source
enter, n plays no role in the test: (3,4) and (5,7) are the cases m = 3
and m = 5 of the same computation, and everything below is stated for
both. supp F has 70 (m=3) and 186 (m=5) points, of which 36 and 105 have
i > m (r-degree above the collapsed value).

### 2.1 The generic fan (R1)

With every coefficient nonzero the upper-right Newton polygon of supp F
has exactly one positive exposed weight: the edge from the mark (m,3m) to
(4m-1,0), weight (3m, 3m-1), face -v^(3m) + alpha (K = 1), r = 3m,
j = (9m-1)/(4m-1) - 3m = -73/11 (m=3), -241/19 (m=5): FAIL for every
root stratum, cokernel 3m-1. The generic candidate is excluded at its
only weight.

### 2.2 Every possible first edge (R2)

A noncollapsed candidate (deg_r F > m) has a first edge from the mark
(m,3m) to some far vertex (i,j) with i > m; its weight is
(3m-j, i-m)/gcd and the face is v^j P(v^dj). All 36 (m=3) and 105 (m=5)
far vertices were classified; the 27 (m=3) and 71 (m=5) distinct first
weights all have a > b (constant source a kappa). The m=3 table (far
vertex, K, dj, jlow, T d/s; FAIL-U = FAIL for every root stratum):

    (9,8) (11,0) 1,9,0, 26/11 FAIL-U | (8,7) (10,1) 1,8,1, 69/29 FAIL-U
    (7,6) (9,2)  1,7,2, 12/5  FAIL-U | (6,5) (8,3)  1,6,3, 17/7  FAIL-U
    (5,4) (7,4)  1,5,4, 42/17 FAIL-U | (9,7) (10,0) 1,9,0, 5/2   FAIL-U
    (4,3) (6,5),(9,1) K=1,2 dj=4     33/13 FAIL-U
    (7,5) (8,2)  1,7,2, 57/22 FAIL-U
    (3,2) (5,6),(7,3),(9,0) K=1,2,3 dj=3   8/3 FAIL-U   [Lemma P]
    (8,5) (8,1)  1,8,1, 63/23 FAIL-U | (5,3) (6,4)  1,5,4, 39/14 FAIL-U
    (7,4) (7,2)  1,7,2, 54/19 FAIL-U | (9,5) (8,0)  1,9,0, 23/8  FAIL-U
    (2,1) (4,7),(5,5),(6,3),(7,1) K=1..4 dj=2  3   see 2.4  [Lemma P]
    (9,4) (7,0)  1,9,0, 22/7  FAIL-U | (7,3) (6,2)  1,7,2, 51/16 FAIL-U
    (5,2) (5,4)  1,5,4, 36/11 FAIL-U | (8,3) (6,1)  1,8,1, 57/17 FAIL-U
    (3,1) (4,6),(5,3),(6,0) K=1,2,3 dj=3   7/2 FAIL-U   [Lemma P]
    (7,2) (5,2)  1,7,2, 48/13 FAIL-U | (4,1) (4,5),(5,1) K=1,2 dj=4 27/7 FAIL-U
    (9,2) (5,0)  1,9,0, 4     FAIL-U | (5,1) (4,4)  1,5,4, 33/8  FAIL-U
    (6,1) (4,3)  1,6,3, 13/3  FAIL-U | (7,1) (4,2)  1,7,2, 9/2   FAIL-U
    (8,1) (4,1)  1,8,1, 51/11 FAIL-U | (9,1) (4,0)  1,9,0, 19/4  FAIL-U

Every entry except the (2,1) ray fails for every root stratum by (4)
alone (T d/s - r is never a nonnegative integer for any admissible r);
the cokernel is r - 1 there. At m=5 the same holds: 98 of the 105 far
vertices fail for every stratum; the seven exceptions are again exactly
the (2,1) ray (m+K, 3m-2K), K = 1..7.

### 2.3 The Lemma P faces (R3)

At the three cone weights with the face M^m of the cone-reduced
candidate (Opus section 4, Astra section 3, H9 section 5):

    weight  D  s=mD  T  M           r  j=Td/s-r  verdict  coker ker  witness
    (3,2)   9  9m    8  -v^3+e      3  -1/3      FAIL     2     0    (degree)
    (2,1)   5  5m    5  -v^3+b v    3   0        FAIL     3     1    2 kappa
    (3,1)   6  6m    7  -v^3+f      3   1/2      FAIL     2     0    (degree)

At (2,1) the constants are the kernel of L (L(1) = 0), so the constant
source 2 kappa is the nonzero cokernel class, for every m; this is the
reviewed "constants map to zero". The other root strata of these three
edges (t = 2, 3 for K = m, and the shorter faces K < m) fail by (4)
(T d/s = 8/3, 3, 7/2 against r = 3t or 1 + 2t). So along the
cone-reduced walk e != 0 -> (3,2), then e = 0, b != 0 -> (2,1), then
e = b = 0, f != 0 -> (3,1), the F-only test fails at exactly Lemma P's
weights, and at no other stratum of those faces does it pass.

### 2.4 The (2,1)-ray blind spot and its reachability (R2, R4)

The exceptions of 2.2 are the far vertices (m+K, 3m-2K), 1 <= K <=
floor(3m/2), all on the ray of weight (2,1), where T = D = 5 gives
T d/s = 3 and the stratum t = 1 (face v^(3m-2K)(v^2 - beta)^K, r = 3,
j = 0) is admissible. Closed form, verified for every K at m = 3, 5:

    L(1) = (10 m - 10 K) beta.

Hence the test PASSES with R = 2 kappa / ((10m-10K) beta) for every
K != m (cokernel 2, kernel 0) and FAILS only at K = m, the Lemma P face
(-v^3 + b v)^m itself (beta = b). The strata t >= 2 of these faces fail
by (4).

Are the K != m faces reachable in the marked corner? Exact linear algebra
over Q on the descended remainder space, with the A^m coefficients
symbolic, gives (Groebner bases in lex order e > b > f > a > d > g > h):

    every monomial with i > m cancelled by E           <=>  [e, b, f]
    every monomial with i > m off the (2,1) ray cancelled  <=>  [e, (m-1) a b - f]

and under the second condition the E-directions that cancel the off-ray
part still map ONTO the ray coefficients k >= 2 (rank 3 of 4 at m=3,
6 of 7 at m=5; the k = 1 coefficient m(-1)^(m-1) b is not in supp E and
is fixed by A). The first line is Corollary 3.2's "collapse iff
b = e = f = 0" read off the descent structure alone. The second line says:
for e = 0, f = (m-1) a b, b != 0, and the ray coefficients chosen as
(-1)^m v^(3m-2K)(v^2 - m b/K)^K with the points k > K cancelled, there is
a marked candidate F = A^m + E, deg_r F = m + K, whose ONLY positive
exposed weight is (2,1) (its far vertex is the rightmost support point),
and at that weight the source test passes (P3, R2). For K = 1 the face is
(-1)^m v^(3m-2)(v^2 - m b) with R = 2 kappa/((10m-10) m b).

### 2.5 Later edges (R5)

For completeness every candidate edge (near vertex with i >= m, far
vertex to the right and below) was classified: 372 edges and 213
root-pattern systems at m=3 (67 PASS, 146 root-dependent FAIL), 3290
edges and 1376 systems at m=5 (287 PASS, 1089 FAIL; `--full`). Of the 64
later PASS systems at m=3, 62 are bottom edges reaching j = 0, and 51 of
those have r = 1 (a single root: L is then surjective, cokernel 0); the
only two with jlow > 0 are (4,3)->(6,2) at (1,2) and (5,3)->(8,2) at
(1,3), weights with a < b and the nonconstant source a kappa v. So a
candidate escaping the first-edge test can also carry passing later
edges; the F-only fan is far from injective on later edges.

### 2.6 Answer (a)

There is no single detecting weight. For the cone-reduced candidates
(E strictly below the A-cone, so that the r-part above m is A^m's) the
detecting weight is the candidate's own first edge and it is exactly
Lemma P's (3,2), (2,1), (3,1) in the recorded cascade e, b, f, with the
recorded values -1/3, 0, 1/2 and the constant-kernel failure at (2,1).
Every other first edge of the ambient support fails for every root
stratum. But the F-only test has a blind spot: the marked corner
contains noncollapsed candidates (e = 0, f = (m-1) a b, b != 0, E
cancelling everything above r^m except the (2,1) ray, ray face
v^(3m-2K)(v^2 - m b/K)^K, K != m) whose only positive exposed weight is
(2,1) and whose source test PASSES there. So at d=4 AS(c;E_-) is TRUE
only vacuously (Lemma P shows these candidates are not solutions) and
is NOT witnessed by the local source test alone. What excludes them in
the reviewed proofs is the cut lemma (Opus Theorem 2.3): the face of G at
(2,1) must satisfy K^m = c H^n, so with gcd(m,n) = 1 the face H of F is
an m-th power; v^(3m-2K)(v^2 - beta)^K with K != m is not. That step uses
G's top form and gcd(m,n) = 1, which H9 Theorem 1 does not use. Any
universal AS must therefore couple the source test with G's marks (or a
second edge or the opposite endpoint), exactly as the review's escalation
hint says; the pure Theorem 1 test is not the right intermediate statement.

## 3. Part (b): H5 (m,n) = (2,3), d = 6, on the order-27 stratum

Marked corner (H5 (1)-(4) as quoted by D23 section 1): chart u = x y^2,
v = 1/y, J_(u,v) = -kappa, F = sum_(j=-6)^12 f_j(u) v^j with the ranges
-6 <= j <= 12, max(0, ceil(j/2)) <= a <= 12 + 2j for u^a v^j, f_12 = B^6,
B = u (u-lambda)^5, f_-6 = e^6, the second face on the line a = 2j + 12,
and D23 (14): f_11 = u^6 (u-lambda)^27 (A u + B0), A lambda + B0 != 0.

### 3.1 Global fan (R7)

The polygon of the marked support has four edges: (36,12)->(6,12) with
weight (0,1), the second face (0,-6)->(36,12) with weight (1,-2),
(6,12)->(0,0) with (-2,1), and (0,0)->(0,-6) with (-1,0). Only (0,1) has
s > 0 and T > 0 (s = 12, T = 1): it is the starting weight of H9 section
5, A = B^6, Z = u (u-lambda), r = 2, j = 1, and the test PASSES with
R = -kappa (2u - 3 lambda)/(18 lambda^2) (U3 (5)'s remainder times
B^6/Z; cokernel 1, kernel 0). The second face has T = -1, the two
left edges have s = 0: Theorem 1 does not apply to them (no claim).

### 3.2 Local fan at u = 0 (R7)

ord_0 f_j >= max(0, ceil(j/2)) with equality forced only at j = 12
(order 6), so the first-edge slope at 0 is at most 1/2 and
s = 12 b - 6 a <= 0 for every candidate edge: no applicable weight
(consistent with H9 Theorem 2, B0 = 1 there).

### 3.3 Local fan at u = lambda on the order-27 stratum (R8)

Local support in (v-exponent j, delta-order k): (12,30) fixed, (11,27)
fixed by the stratum, k >= max(0, 4j - 18) for j <= 10 by H9's cut (10)
(Theorem 2, F-only). The first edge from (12,30) has slope theta with
3 <= theta <= 4 ((11,27) is present; B0 = 4). The F-only fan therefore
consists of the 46 far vertices (j,k), 2 <= j <= 10, max(0,4j-18) <= k <=
3j-6, plus (11,27); D23's G-mark argument (square faces, homothety)
selects (2,0) among them and is not used here. Results (72 root-pattern
systems in total):

    theta      far vertices        K   lattice   verdict
    3<th<4     30 vertices         1-4 dj>=2     FAIL for every root stratum
               (e.g. (10,23) 7/2, (6,8) 11/3, (3,0) 10/3)     (integrality)
    4          (j,4j-18), j=5..10  12-j dj=1    t>=2 FAIL (4); t=1 face
               z^j (z-beta)^(12-j): PASS j=5,7,8,9,10 (coker 1), FAIL j=6
               (witness kappa); every t=1 face has z^11 coefficient
               -K beta != 0, i.e. order 26: incompatible with the stratum
    3          (j,3j-6), j=2..11   12-j dj=1    t>=4 FAIL (4) [r>4];
               t=1 z^j (z-beta)^(12-j): PASS j=2,4,5,7,8,10,11, FAIL
               (witness 72 kappa) j=3,6,9; t=2,3 root-dependent (3.4)

The theta = 4 line reproduces H9 Theorem 3's decision (e0 = 6 excluded,
8 and 10 soluble) and adds the non-square faces e0 = 5,7,9 that the
F-only test cannot see; they are excluded by the square condition (G's
marks) and, on this stratum, by the z^11 mark. The theta = 3 single-orbit
list reproduces the review's side observation (e0 = 2,4,8,10 soluble)
plus the non-square e0 = 5,7,11.

### 3.4 The D23 edge (12,30)->(2,0), theta = 3, all root strata (R9)

s = 6, T = 2, C = kappa, d = 12, face z^2 P(z), deg P = 10. By (4) the
admissible strata have r = 1 + t <= 4, i.e. t <= 3 distinct nonzero
roots; with the multiplicity pattern of P (partition of 10) and the roots
beta_1, beta_2, beta_3 symbolic, dehomogenized by beta_1 = 1:

    pattern    verdict  coker  PASS locus (all roots distinct, nonzero)
    (10)       PASS     1      all beta (D23 section 6's example is beta = 1)
    (9,1)      FAIL     2      5 b2^2 - 12 b2 + 9 = 0   (nonreal ratio)
    (8,2)      FAIL     2      2 b2^2 - 5 b2 + 5 = 0    (nonreal ratio)
    (7,3)      FAIL     2      empty (witness 16 beta_1^2 kappa)
    (6,4)      FAIL     2      b2 = 3
    (5,5)      FAIL     2      b2^2 - 4 b2 + 1 = 0
    (8,1,1)    FAIL     3      8 b2^2 - 20 b2 + 15 = 0, b3 = 5/2 - b2
    (7,2,1)    FAIL     3      3 b2^2 - 8 b2 + 8 = 0,  b3 = 2 - b2/2
    (6,3,1)    FAIL     3      empty
    (6,2,2)    FAIL     3      b2^2 - 3 b2 + 3 = 0,    b3 = 3 - b2
    (5,4,1)    FAIL     3      b2 = 4, b3 = 3
    (5,3,2)    FAIL     3      empty
    (4,4,2)    FAIL     3      empty (witness 4 beta_1 beta_2 kappa)
    (4,3,3)    FAIL     3      empty (witness 2 beta_1 kappa)
    t >= 4     FAIL     >= 4   empty by (4)

"FAIL" is the generic verdict of the stratum; the PASS locus is the exact
common zero set of the witness polynomials, given by its minimal
polynomial in the root ratio (no numerical root). The z^11 coefficient
of every face is -sum m_i beta_i, and the stratum needs it nonzero
(= lambda^6 (A lambda + B0)/lambda^6); on the listed loci it is nonzero.
Among the square faces that D23's argument leaves (all parts even):
(10) passes for every beta, (8,2), (6,4), (6,2,2) pass on the listed
loci, (4,4,2) never.

### 3.5 Answer (b)

On the order-27 stratum the F-only fan has, beyond the always-soluble
starting weight, exactly one applicable exposed weight, theta = 3
((a,b) = (1,3), s = 6, T = 2), the D23 edge. The test FAILS there for
the generic face (five or more distinct roots, by (4)) and on the
recorded strata, but it PASSES on the single-orbit face z^2 (z-beta)^10
and on proper subloci of the t = 2, 3 strata. The face of a putative
solution is unknown, so no exposed weight fails for every candidate: at
H5 order 27 the source test is root-dependent and not detecting. This
is the review's escalation hint in exact form: a decision at order 27
needs the eighteen rows, the five periods or the opposite endpoint,
not a stronger local cut.

## 4. What this does not show

- Nothing about solutions: a PASS of (3) is the existence of a
  polynomial R for one weight, not a marked pair; the d=4 blind-spot
  candidates are excluded by Lemma P (both reviewed proofs), and the
  H5 order-27 strata remain OPEN as in D23.
- The d=4 classification is over the ambient marked support with
  symbolic face coefficients; the descent constraints were used only in
  2.4 (reachability), and the tests of 2.2 and 2.5 do not ask whether
  a given face is reachable. Later edges (2.5) were classified as
  edges, not as walks; no candidate-by-candidate enumeration of full
  Newton polygons was done, and the chains "first edge passes, later
  edge fails" were not resolved.
- "FAIL for every root stratum" is the exact statement that no admissible
  degree exists for any t; "FAIL" on a stratum with symbolic roots is the
  generic verdict together with the PASS locus computed from the
  witnesses; loci where the rank of L itself drops were not enumerated
  separately (the kernel dimension is reported, and it is 0 or 1).
- The H5 local fan at lambda uses the stratum k >= max(0, 4j-18) (H9 cut
  (10), conditional on H5's support hypothesis, review (H2)) and the
  order-27 mark; the faces with theta > 3 are compared with the z^11
  mark but D23's square condition and single-edge theorem are not
  re-proved or used. The H5 global fan's three inapplicable edges
  (T <= 0 or s = 0) are reported, not tested: the opposite endpoint E_-
  is outside Theorem 1, as H9 section 6 says.
- The test at d=4 is n-independent; (3,4) and (5,7) are m = 3, 5. No
  universal-m statement is made beyond the displayed closed form
  L(1) = (10m-10K) beta, verified at m = 3, 5 only.
- No status is promoted; AS(c;E_-) stays OPEN, now with the exact reason
  that its F-only form is not witnessable even at d=4.

## 5. Computation record

`python3 check_h9_newton_fan_recon.py`: 22 PASS in 13 s (R1-R4, R5 at
m=3, R7-R9); `--full` adds R5 at m=5 (23 PASS, 34 s). Every quantity in
sections 2-3 is recomputed from the definitions (the root form and
remainder basis of the Astra note, the hull, (2)-(4)) and compared with
the recorded values. Recorded counts: supp F 70/186, far vertices 36/105
with 32/98 failing for every stratum, first weights 27/71, candidate
edges 372/3290 with 213/1376 systems (67/287 PASS, 146/1089 FAIL),
descent cokernels 3 and 2 with Groebner bases [e,b,f] and
[e,(m-1)ab-f], ray ranks 3/4 and 6/7; H5: 4 global edges, slope 1/2 at
u=0, 46 far vertices and 72 systems at lambda, the theta = 3 and 4
single-orbit lists, and the fourteen (2,0) strata with their loci. All
runs well under ten minutes; no numerical root, no Groebner basis
except the two descent ideals and the dehomogenized locus ideals.
