# T9 helper: exact computation on the two open Route B sectors at fixed small d

14 September 2026, lane T9 (Claude Opus, computer-algebra helper). Evidence
class: EXACT fixed-d computation (msolve char 0 unit ideals, Singular
decompositions, SymPy identities) plus a few symbolic-in-d identities that are
re-derived here. **Nothing here is a uniform theorem**; every fixed-d verdict is a
statement about the fixed system it computes and nothing more. The terminal
claim (b = mu2 = 0 for every d) stays OPEN.

```text
TERMINAL CLAIM (not claimed here): for every d>=3 and both leading roots, every
  polynomial solution of the corrected normalized GGV system has b=0.
ESTABLISHED (used): the corrected equation E (r3-resj-uniform-astra, (1));
  E = (3/8)Vt - A M with M = 4yA'-6A+L (Lemma 1's factorisation); at c=0 the
  identity 4AR = C for every solution (C2, reviewed) and the contact trichotomy
  with principal part (3) (C2, reviewed); the separated sector is empty (C1,
  reviewed).  All of these are re-verified from E in the checker.
COMPUTED: (A) c=0, b!=0: every multiplicity profile of q at d=5,6,7 (both
  m strata) and the feasible profiles at d=8, m=0, run through three nested
  necessary systems (local L, local+polynomial P, full F) with msolve; the
  unstratified full c=0 systems at d=5..8 (m=0) and d=5..7 (m!=0).
  (B) bc!=0: unstratified full systems d=3..8 (m=0) and d=3..7 (m!=0), d=8
  m!=0 on the cluster; the algebra of Lemma 2 in closed form and the content
  of its identity (6).
FIRST GAP (for a uniform proof): the T-route (local data + polynomiality of
  A = C/(4R)) is overdetermined by count only for d < 3k+2h+s+1; from d=10 on
  there are budget-feasible profiles where it is square or underdetermined, so
  the mechanism that kills the d<=8 profiles cannot be extrapolated (3.5).
FALSIFIER: a profile with a nonempty saturated stage-P or stage-F ideal.
FORBIDDEN INFERENCES: a fixed-d unit ideal as a uniform proof; a mod-p or
  timed-out run as a verdict; dropping the distinctness/nonzero saturation
  (the unsaturated local ideals have only degenerate components, section 3.4);
  reading the contact principal part as sufficient; dividing by m.
CHECK: check_t9_route_b_sector_cas.py (52 checks, ~7 s) and the transcripts
  under controller-uniform/cas-pipeline/t9-route-b/ (hashes in section 6).
```

## 0. Sources and what was checked before use

Base `main` @ c9b3a90. Read: `r3-resj-uniform-astra-20260914.md` sections
1--4, `-c1-`, `-c2-`, their Opus reviews (`controller-uniform/reviews/
r3-resj-uniform-astra-b-opus.md`, `-b-c2-opus.md`), and the worker's newest
unreviewed round-4 section (branch `worker/r3-resj-uniform-astra-b-20260914`,
commit 32c0af2: Lemma 4.1 exact contact order, Lemma 4.2 mixed-contact budget,
Theorem 4.3 all-contact exclusion). The round-4 formulas are used only where
re-derived below (the budget inequalities B1, B2 and the order 4e-1); its
Theorem 4.3 is not used, only compared with the fixed-d data (3.3).

Notation (c = 0 throughout section 3): q monic of degree d, q(0)=m, q'(0)=0;
A of degree 2d, A(0)=-m^2/4, A'(0)=b, [y^2]A=c; L=3q^2-3mq+2by;
Vt(y,Q)=Q^4-2mQ^3+4byQ^2+(8mc/3)y^2Q+(16bc/3)y^3; M=4yA'-6A+L;
C=q^2-2mq+4by; T=q'/q-2yq0'/q^2 with q0' from the reconstruction (7);
R=1-2yT; f_d(a)=(6-8d)a^2-3a+3/8; theta=1/2-1/(8a), theta^2=d/3.

## 1. Identities re-derived from E (checker sections 1--5)

1. E = (3/8) Vt(y,q(y)) - A M identically in (q,A,m,b,c); rows y^0..y^3 of E
   vanish identically after the corrected IC; the top row is f_d(a).  E is
   weighted homogeneous (y:1, q:d, A:2d, m:d, b:2d-1, c:2d-2), so b != 0 is
   normalised to b = 1 in every system below.
2. At c = 0, for ARBITRARY (q, A) obeying the IC (not only solutions):
   q^2 (4AR - C) = -(8/3) E, and the kernel constant [y]p2 drops out.  Hence
   **E = 0 iff 4AR = C**: the reviewed identity (1) of C2 is an equivalence,
   not only a consequence.  Consequently T_true = T_prof + E/(3yq^2A), where
   T_prof := (1 - C/(4A))/(2y).
3. Contact principal part: solving E = 0 order by order at a nonzero root of
   multiplicity e with ord A >= 2 (random rational q, m, b; e = 1, 2, 3, both
   m strata) forces [(y-alpha)^(2e)]A = 3q_e^2/4 and every negative Laurent
   coefficient of T equals that of Phi := -2b/(3q^2) + m/(yq) - 2q'/q.
   The local solution is unique (each row is linear in its new coefficient).
4. Marked origin, m = 0, ord_0 q = k >= 2: U = A/y = b + O(y^(2k-1)) and
   [y^(2k-1)]U = -3 h0^2/(4(4k-3)), h0 = (q/y^k)(0) (rows of E, k = 2, 3, 4).
   With 2, this gives T = O(y^(2k-2)) and [y^(2k-2)]T = -h0^2 k/(2b(4k-3)).
   For m != 0 the IC alone give T = O(y^2) and the y^3 coefficient of A is a
   free local parameter (the origin recurrence has new-coefficient factor
   (n-3)m^2, resonant at n = 3).
5. Sector (B): Vt(tG(t), G(t)) = 0 and Vt_Q(tG, G) = G^2 (tG)' identically in
   (t, m, b, c).  Therefore Lemma 2's identity (6),
   3G^2 H' = 8A'(f)(4fA'(f)+3G^2-3mG+2bf) mod a_*, is the chain rule
   d/dy[Vt(y,q(y))] = (8/3)(A'M + AM') evaluated on the curve and reduced
   modulo a_* | H, a_* | A(f): **it carries no information beyond a_* | H and
   a_* | A(f)**.  Moreover a_* is explicit: a_*(t) = Res_y(D, tq - y)/Res_y(D, q)
   is the characteristic polynomial of y/q on C[y]/(D) (checked for nonreduced
   D at d = 3).  So Lemma 2 is a repackaging of E = 0, not an extra constraint.

## 2. Budget inequalities (re-derived; necessary conditions, both roots)

For c = 0, b != 0, write q = y^k H J with H the contact factor (roots alpha with
ord_alpha A = 2e_alpha), J the noncontact factor (roots with A simple zero,
type s, or A nonzero, type r); h = deg H, t = #distinct contacts, j = deg J,
u = #distinct J roots, s = #simple-A roots.  By the trichotomy every nonzero
root is of exactly one type, so the profiles partition the solution set.

- (B1, m=0) h - t <= j.  F := (A - 3q^2/4)/y is a polynomial of degree 2d-1
  (leading coefficient a - 3/4 != 0 since f_d(3/4) != 0); F' = O(y^(2k-2)) at 0
  by 1.4; at a contact ord Delta = 4e - 1 exactly (Delta = 3q^3(q-3yq')/(4by) +
  O((y-alpha)^(4e)) and q - 3yq' has order e-1 with coefficient -3 alpha e q_e),
  so ord F' = 4e-2.  Summing orders against deg F' = 2d-2 gives B1.
- (B2, m=0) 2h + s >= 2k - 1.  T has denominator of degree exactly 2h+s (pole
  orders 2e at contacts, 1 at simple-A roots, nowhere else by 1.2 and the
  trichotomy), numerator of degree 2h+s-1 (theta != 0), divisible by y^(2k-2).
- (B3, m!=0) 3h <= 2d: ord Delta = 3e exactly at a contact (coefficient
  3m q_e^3/(4b alpha)), Delta(0) = -m^2, deg Delta = 2d.
- (B4, m!=0) 2h + s >= 3: numerator of T divisible by y^2.
- t >= 1 by C1 (reviewed).

B1/B2 are the worker's (9); B3 sharpens its "at most floor(2d/3)" remark to an
exact-order statement.  Profile counts (all / budget-feasible): d=5: 17/8 (m=0),
72/50 (m!=0); d=6: 48/25, 156/124; d=7: 120/67, 319/236; d=8: 276/164, 625/503.

## 3. Sector (A): c = 0, b != 0, at d = 5, 6, 7, 8

### 3.1 The three nested necessary systems per profile

All systems are polynomial, over Q, with f_d(a) = 0 as a generator (the two
leading roots are Galois conjugate over Q, so a char-0 unit ideal is a verdict
for BOTH roots; nothing below separates them), b = 1, m = 0 or m free with the
saturation m != 0, roots as coordinates (alpha_i contacts, beta_j noncontacts)
with the saturation "distinct and nonzero" (one inverse variable per factor).

- **L (local)**: unknown numerator N_T of degree 2h+s-1 of T = N_T/(H_D J_s),
  H_D = prod (y-alpha)^(2e), J_s = prod_{simple-A} (y-beta); T - Phi regular at
  every contact (2h linear equations), residue 1 at every simple-A root (s),
  the origin data of 1.4 (2k-1 equations at m=0; N_T = O(y^2) at m!=0), and
  lc(N_T) = theta.  These are exactly the reviewed local conditions (C2 (2),
  (3), (4)) plus the extra origin coefficient of 1.4.
- **P (local + polynomial A)**: L plus a polynomial Abar of degree 2d-2h-s with
  leading coefficient a and 4 Abar D_A = C, D_A := H_D J_s - 2y N_T; this is
  A = C/(4R) being a polynomial with the profile's zero structure
  (A = H_D J_s Abar).  Equivalently Abar | C, i.e. the roots of A outside the
  contact and simple-A roots are roots of C = q^2 - 2mq + 4by.
- **F (full)**: all rows of E = 0 with q = y^k prod (y-alpha)^e prod (y-beta)^f
  (coefficients c_i linked to the roots), A^{(i)}(alpha) = 0 for i < 2e at
  contacts, A(beta) = 0, A'(beta) = -b/2 at simple-A roots, A(beta) != 0 at
  regular roots.  F is the complete system restricted to the profile; L and P
  are consequences of F (1.2--1.4), so L ⊇ P ⊇ F as solution sets.

Unstratified full systems (no profile; the union of all profiles and of the
b = 0-free normalisation): variables c_2..c_{d-1}, a_3..a_{2d-1}, a, [m, w].

| system | nvars | gens | msolve char 0 | seconds |
|---|---|---|---|---|
| c0 m=0 d=5 | 11 | 18 | EMPTY | 0.03 |
| c0 m=0 d=6 | 14 | 22 | EMPTY | 0.06 |
| c0 m=0 d=7 | 17 | 26 | EMPTY | 2.2 |
| c0 m=0 d=8 | 20 | 30 | EMPTY | 22.0 |
| c0 m!=0 d=5 | 13 | 19 | EMPTY | 0.21 |
| c0 m!=0 d=6 | 16 | 23 | EMPTY | 6.4 |
| c0 m!=0 d=7 | 19 | 27 | EMPTY | 306 |
| c0 m!=0 d=8 | 22 | 31 | local TIMEOUT 600 s; **acluster 21750577: EMPTY (`[-1]:`, char 0, 16 threads, 8h08m39s)**; 21750578 mod p: EMPTY (4h00m01s) | - |

So at d = 5, 6, 7 the c = 0 sector is empty at both roots and both m strata as
a char-0 msolve unit ideal (exact for the files, no cofactor certificate; the
same evidence tier as the d = 7, 8 charts of `ggv-b16-ode-certificates-sonnet`),
and now also at d = 8 for both m strata (m != 0 confirmed char-0 by acluster
job 21750577, `[-1]:`, sha256 `b9c8b8a9...`, fetched with `slurm/fetch.sh`
into `cluster_acluster_21750577.msout.txt`).

### 3.2 Per-profile results

Per profile the cascade ran F (msolve char 0, cap 300 s at d <= 7, 120 s at
d = 8), then L (cap 60 s / 30 s), then P if L was not empty.  No mod-p fallback
was used for the profile systems; a TIMEOUT is recorded as such, never as a
verdict.  The complete record (tag, k, H, J, budget flags, verdict and seconds
per stage, sha256 of the stage-F msolve input) is
`controller-uniform/cas-pipeline/t9-route-b/profile_results.json`; the summary
table is generated from it in section 6 (counts per d, stratum, stage).

Verdict pattern in every finished case (d = 5, 6 both strata, d = 7 both
strata where finished, d = 8 m = 0 where finished):

- **F is EMPTY for every profile that finished**, feasible or not (the
  budget-infeasible profiles are controls: they must be empty, and are).
- **L** (where it finished) is EMPTY exactly when the local system is
  overdetermined by count:
  at m = 0 it has 2k equations in t+u root unknowns and is EMPTY for
  t+u < 2k, FINITE (nonempty, saturated) for t+u = 2k (d6 H1_J1s1s1r,
  H1_J1s1r1r); at m != 0 it has 3 equations in t+u+1 unknowns and is FINITE
  for t+u = 2 (d5 H1_J4s, H2_J3r, H2_J3s), INFINITE for t+u >= 3.  So the
  local data (contact principal parts, simple-A residues, origin, infinity)
  is not rigid: it constrains exactly as many parameters as it has equations.
  This count rule (EMPTY / FINITE / INFINITE according to t+u <, =, > 2k at
  m = 0 and t+u = 2 / >= 3 at m != 0) has no exception among the finished L
  verdicts in the record (checker 8f).
- **P** (polynomiality of A = C/(4R)) is EMPTY in every case where it
  finished (13 at d = 5, m != 0, 3 at d = 6, m = 0, 1 at d = 7, m != 0; plus the symmetric-coefficient replays of 3.4b); no finished case
  needed F beyond P; P timed out under its 30-60 s cap in the other
  L-nonempty cases (the two direct 900 s runs of 3.5 also timed out).  P is
  the stage that carries the profile-specific resultants; L alone decides
  only by dimension count.
- Coverage at the snapshot: d = 5 m = 0 17 of 17 (F finished for 17); d = 5 m != 0 61 of 72 (F finished for 61); d = 6 m = 0 48 of 48 (F finished for 48); d = 6 m != 0 0 of 156 (F finished for 0); d = 7 m = 0 50 of 120 (F finished for 50); d = 7 m != 0 28 of 319 (F finished for 1); d = 8 m = 0 34 of 276 (F finished for 13) (feasible profiles only at d = 7 m != 0 and d = 8).  Where F timed out the fixed-d decision is the
  unstratified system of 3.1, not the cascade.

### 3.3 The unreviewed round-4 claims against the fixed-d data

All-contact profiles (J = 1) are budget-feasible only when every contact is
simple (B1 with j = 0 forces h = t) and 2h >= 2k-1: at m = 0 these are
k2_H111 (d = 5), k2_H1111 (d = 6), k2_H11111 (d = 7), k2_H111111 (d = 8) and
the k = 3 ones from d = 7 on; every one that was run is EMPTY at F and at L
(the non-feasible all-contact profiles are EMPTY at L by B1/B2).  At m != 0
J = 1 violates B3 (3h = 3d > 2d) and is EMPTY at L.  This is consistent with
the worker's Theorem 4.3 at the d that were run; no uniform statement is
checked.  Every profile violating B2 or B4 is EMPTY at stage L (these are
literally "deg N_T >= 2k-2" resp. ">= 2"); B1-infeasible profiles that were
run are EMPTY at L as well (all have t+u < 2k).  B3 is NOT encoded in L
(L knows only the principal parts of T, not the order of Delta = A - 3q^2/4
at a contact): d5 m != 0 H4_J1r (3h = 12 > 10) has L FINITE and is killed
at P (H4_J1s: P EMPTY; H22_*, H31_*: L and P timed out, F EMPTY).  So B3 is
a genuine consequence of polynomiality, consistent with its derivation.

### 3.4 What the local ideals look like without the saturation (Singular)

For the stage-L conditions with N_T eliminated (SymPy, rational in the roots;
numerators taken), the ideal I in (roots, a) with f_d, WITHOUT the
distinctness/nonzero saturation, was decomposed with Singular (`minAssGTZ`)
for every feasible d = 5, m = 0 profile and the d = 6, m = 0 profiles with at
most three distinct nonzero roots.  Every minimal associated prime is
degenerate: it contains either two root variables (two roots at 0) or a pair
of root differences making all roots equal, e.g. d5 H11_J1s: six components
{al2=0, al1=be1}, {al2=0, al1=0}, {al2=be1, al1=0}, {al1=al2=be1}, {be1=0,
al2=0}, {be1=0, al1=0}; d5 H111_J: {al_i = al_j = 0}; d6 H1_J2s1s: {be2=al1=0},
{be1=be2=al1}, {be1=al1=0}.  The saturated ideal is (1) in all these cases.
Reading: the degenerate components are artefacts of clearing the denominators
3 alpha^4 prod (alpha - beta)^(2e+...) of the principal parts, not solutions;
this is why the saturation is load-bearing and why an unsaturated resultant
chain (which was tried first) reports only these spurious factors.  For
m != 0 (d5 H1_J4s) the saturated local ideal is NOT (1): it has a genuine
one-dimensional component (a curve in (al1, be1, m) with 80-digit
coefficients), killed only at stage P.

### 3.4b Symmetric-coefficient formulation (cross-check)

`t_route_system_sym` rewrites L and P with one monic class polynomial per
(multiplicity, type) class instead of root coordinates (conditions become
remainders modulo the class polynomials, distinctness becomes resultants and
discriminants != 0).  On d5 H1_J2s, H2_J1s, H11_J1s, H111_J (L EMPTY), d5
m != 0 H1_J4s and H2_J3r (L FINITE, P EMPTY), d6 H1_J1s1r1r (L FINITE,
P EMPTY) and H11_J2s (L EMPTY) it reproduces the root-coordinate verdicts;
this is the "reduction to the remaining symmetric coefficients" of the
packet, used here as an independent formulation, not as the bulk engine.

### 3.5 Counting, and why the d <= 8 mechanism does not extrapolate

Stage P in the Abar formulation has, at m = 0, t+u+2d unknowns (roots, N_T,
Abar) and 2h+s+2k+2d+1 equations; with t <= h and u <= d-k-h it is
overdetermined for every profile iff d < 3k+2h+s+1.  At m != 0 it has
t+u+2d+1 unknowns (m free) and 2h+s+2d+4 equations, overdetermined iff
t+u < 2h+s+3; with t+u <= d this holds for every profile iff d < 2h+s+3.
Every budget-feasible profile at d <= 8, m = 0, is overdetermined (k >= 2,
h >= 1 give 3k+2h+s+1 >= 9).  At m != 0 the margin is thin already at small
d: the profile "one simple contact, one simple-A root, the other d-2 roots
simple and regular" (H1_J1s1r^(d-2), feasible by B3/B4) is overdetermined by
6-d, i.e. square at d = 6 and underdetermined from d = 7 on.  At m = 0 the
first square case is d = 10 (k = 2, one simple contact, one simple-A root,
six regular roots: built, 65 variables and generators, msolve char 0 did not
finish in 900 s), underdetermined from d = 11 (built, 77 variables).  The two
square m != 0 profiles at d = 6 (H1_J1s1r1r1r1r, H1_J1s1s1r1r1r) were run
directly: **F is EMPTY (50 s, 34 s) but P did not finish in 900 s**, so
whether P alone kills a square case is undecided.

So the candidate uniform statement supported by the data is NOT "the local
conditions are inconsistent" (they are consistent whenever t+u >= 2k, 3.2),
but the following.

**Conjecture (P-rigidity, evidence only).** For c = 0, b != 0, every d >= 3,
both m strata and both roots: for every multiplicity profile, the system
"contact principal parts + simple-A residues + marked-origin data + infinity
+ A = C/(4R) polynomial" has no solution with distinct nonzero roots.
Evidence: every finished stage-P run (d = 5, 6, 7 as recorded) and every
stage-F run.  Counter-evidence to a *counting* proof: section 3.5 -- for
d >= 10 (m = 0) the system is square or underdetermined, so if the conjecture
holds there it holds for a structural reason invisible at d <= 8.  A uniform
proof must therefore use E = 0 beyond the local data and polynomiality, e.g.
the equation M = (3/2) q^2 R (the identity behind 1.2) at the regular
noncontact roots, where the local expansion of A is free to order 2f.

## 4. Sector (B): bc != 0

### 4.1 Fixed-d controls and decisions (unstratified full systems, b = 1,
c != 0 and m saturated; both roots: the exported systems carry the full quadratic f_d(a) as a generator, so they decide both roots even at d = 3 r^2 where the roots are distinct rationals and not Galois conjugate [controller correction, 15 Sep, after review r6-bc-nonzero-astra-opus.md Lemma 1])

| system | nvars | gens | msolve char 0 | seconds |
|---|---|---|---|---|
| bc m=0 d=3 | 7 | 11 | EMPTY | 0.03 |
| bc m=0 d=4 | 10 | 15 | EMPTY | 0.03 |
| bc m=0 d=5 | 13 | 19 | EMPTY | 0.11 |
| bc m=0 d=6 | 16 | 23 | EMPTY | 3.4 |
| bc m=0 d=7 | 19 | 27 | EMPTY | 180 |
| bc m=0 d=8 | 22 | 31 | local TIMEOUT 600 s; **scluster 2720218: EMPTY (`[-1]:`, char 0, 16 threads)**; 2720219 mod p: EMPTY | 1804 |
| bc m!=0 d=3 | 8 | 11 | EMPTY | 0.01 |
| bc m!=0 d=4 | 11 | 15 | EMPTY | 0.03 |
| bc m!=0 d=5 | 14 | 19 | EMPTY | 0.61 |
| bc m!=0 d=6 | 17 | 23 | EMPTY | 11.3 |
| bc m!=0 d=7 | 20 | 27 | EMPTY | 363 |
| bc m!=0 d=8 | 23 | 31 | local TIMEOUT 600 s; **acluster 21750580: EMPTY (`[-1]:`, char 0, 16 threads, 7h39m28s)**; 21750581 mod p: EMPTY (6h24m09s) | - |

d <= 6 agree with the known decisions (controls); d = 7 (both strata) and d = 8
(both strata: m = 0 on scluster, transcript `cluster_scluster_2720218.*`;
m != 0 on acluster job 21750580, `[-1]:`, sha256 `e6af8fe6...`, fetched with
`slurm/fetch.sh` into `cluster_acluster_21750580.msout.txt`) are char-0 unit
ideals in this formulation (the certificates note had it chart by chart with
the older mu0 != 0 saturation, which by mu0 = bc/3 is the same sector).

### 4.2 The finite algebra of Lemma 2, in closed form

With D = A (m != 0) or A/y (m = 0), N = deg D:

- a_*(t) = Res_y(D(y), t q(y) - y) / Res_y(D(y), q(y)), the characteristic
  polynomial of multiplication by y/q on C[y]/(D); monic of degree N also for
  nonreduced D (checker 5c).  Both "presentations" of the algebra are the same
  ring; the discriminant of a_* and of D differ by the square of the determinant
  of the basis change (y^i) -> (t^j), and both vanish exactly when D is
  nonreduced; the multiplicity lengths (the partition of N by the root
  multiplicities of D) are the same in both.  No degree or length invariant of
  the algebra alone can distinguish a solution from a non-solution, because the
  algebra is determined by (D, q) and every (D, q) has one.
- H(t) = q(f(t)) - G(t) has degree 4d with leading coefficient (-16bc/3)^d;
  H(0) = -m and H(tau) = m at the roots tau of G, so gcd(a_*, tG) = 1 is
  automatic for m != 0 and is a genuine condition only at m = 0.
- On a solution, Vt(y, q(y)) = (8/3) A M is the intersection divisor of the
  graph Q = q(y) with the rational quartic Gamma: Vt = 0 (t -> (tG, G) is its
  parametrisation, with an ordinary triple point at (0,0) from the three roots
  of G); the 4d intersection points split into the 2d roots of A and the 2d
  roots of M = 4yA' - 6A + L, and H = (-16bc/3)^d a_* M_* with M_* the
  analogous characteristic polynomial for C[y]/(M).  Since Vt(alpha, 0) =
  (16bc/3) alpha^3 != 0, neither A nor M vanishes at a nonzero root of q
  (this is [L] section 4's gcd statement in this language), and at m = 0 the
  orders at 0 are (A, M) = (1, 2).
- (6) is the chain rule (1.5): Vt_Q(f, G) = G^2 f' and d/dy Vt(y, q(y)) =
  (8/3)(A'M + AM'), hence 3G^2 H' = 8 A'(f) M(f) modulo a_*.  Its resultant
  with a_* is identically zero on every (D, q) with a_* | H and a_* | D(f); it
  cannot exclude anything.

### 4.3 The remainder H mod a_* on the high-row locus (d = 3)

To see whether the t-presentation exposes a structure that the rows hide, at
d = 3 and a = -1/4 the high rows y^11..y^7 were solved for a_5..a_1 (so b and c
become functions of c_2, m): b = -3c_2^2(6c_2^3+125m)/3125, c = 3c_2(c_2^3-75m)/250.
Then a_* (degree 6, monic, a_*(0) = 30517578125 m/(8 c_2^3 (115344 c_2^12 + ...
+ 6591796875 m^4))) and the remainder r(t) = H mod a_* (degree 5) were
computed exactly.  The six coefficients of r have degree 84 to 93 in c_2 with
40-digit integer coefficients and no monomial or otherwise transparent
structure, while the same locus is decided by the three low rows
y^6: -3c_2^3(59c_2^3+1375m)/15625, y^5: -6c_2^4(34c_2^3+775m)/15625,
y^4: -3c_2^2(147c_2^6+1000c_2^3 m-46875m^2)/781250 (forcing c_2 = 0, hence
b = 0).  The subresultant/remainder route is therefore a worse presentation
of the same conditions at d = 3; it was not pursued at d >= 4.

**Result for (B):** no degree or length contradiction that depends only on d
was found, and the three objects the packet named (a_*, the discriminant in
both presentations, identity (6)) are shown to be determined by (A, q) with no
constraint beyond E = 0.  The fixed-d emptiness at d = 3..8 (m = 0) and d = 3..7 (m != 0; d = 8
pending on acluster) rests on msolve alone.

## 5. What is NOT shown

- No uniform statement.  Every EMPTY above is a char-0 msolve unit ideal for
  one fixed system (no cofactor certificate was sought); TIMEOUT rows decide
  nothing; the cluster jobs are pending and their results must be read from
  the ledger, not assumed.
- The profile cascade at d = 7 (m != 0) and d = 8 is partial: only the
  profiles listed in `profile_results.json` were run; the unstratified full
  systems, not the cascade, are the fixed-d decisions.
- Stage P is not proved equivalent to E = 0; "no finished case needed F beyond
  P" is an observation.  Section 3.5 shows that for d >= 10 (m = 0) or d >= 7
  (m != 0) there are feasible profiles where P is not overdetermined.
- The budget inequalities are necessary conditions re-derived here at author
  level; they use the reviewed contact principal part and the origin recurrence,
  and they do not exclude any feasible profile by themselves.
- The worker's round-4 Theorem 4.3 (all-contact exclusion for every d) was not
  reviewed; the data are consistent with it at d = 5, 6.

## 6. Transcripts, hashes, cluster jobs

Directory `controller-uniform/cas-pipeline/t9-route-b/` (all inputs are msolve
files written by `t9_route_b_sector_cas_lib.py`, regenerable byte for byte;
the checker regenerates the small ones and compares the hashes).

Unstratified full systems (`full_<sector>_<m>_d<d>.ms`, `.msout.txt`; `.p1073741827.*` for the mod-p fallback):

| tag | nvars | gens | char 0 (s) | mod p | sha256 of the char-0 input |
|---|---|---|---|---|---|
| full_bc_m0_d3 | 7 | 11 | EMPTY (0.03) | - | `040cc5e8e9e244c5...` |
| full_bc_m0_d4 | 10 | 15 | EMPTY (0.03) | - | `d151420ce8d0e985...` |
| full_bc_m0_d5 | 13 | 19 | EMPTY (0.11) | - | `37ecdba5883d7501...` |
| full_bc_m0_d6 | 16 | 23 | EMPTY (3.42) | - | `8465c6a655ddc123...` |
| full_bc_m0_d7 | 19 | 27 | EMPTY (179.7) | - | `414b010b56c3275d...` |
| full_bc_m0_d8 | 22 | 31 | TIMEOUT (600.65) | TIMEOUT | `da570c78777ec265...` |
| full_bc_mnz_d3 | 8 | 11 | EMPTY (0.01) | - | `9aac60b09fba8e84...` |
| full_bc_mnz_d4 | 11 | 15 | EMPTY (0.03) | - | `5f92b15a4bed6953...` |
| full_bc_mnz_d5 | 14 | 19 | EMPTY (0.61) | - | `682d89e6921395cc...` |
| full_bc_mnz_d6 | 17 | 23 | EMPTY (11.34) | - | `ee040f057a8cdd1f...` |
| full_bc_mnz_d7 | 20 | 27 | EMPTY (363.25) | - | `dbfbcaf76bf40a1d...` |
| full_bc_mnz_d8 | 23 | 31 | TIMEOUT (600.95) | TIMEOUT | `e6af8fe6f0ba1d4d...` |
| full_c0_m0_d5 | 11 | 18 | EMPTY (0.03) | - | `8b2bf39a953c1746...` |
| full_c0_m0_d6 | 14 | 22 | EMPTY (0.06) | - | `65a335a5961e5838...` |
| full_c0_m0_d7 | 17 | 26 | EMPTY (2.22) | - | `af7b36e587f323d5...` |
| full_c0_m0_d8 | 20 | 30 | EMPTY (21.96) | - | `49023cb9966051b3...` |
| full_c0_mnz_d5 | 13 | 19 | EMPTY (0.21) | - | `55c0b7cc17fc0a01...` |
| full_c0_mnz_d6 | 16 | 23 | EMPTY (6.44) | - | `9560e6a943985c57...` |
| full_c0_mnz_d7 | 19 | 27 | EMPTY (306.27) | - | `7154014a76bd2fd8...` |
| full_c0_mnz_d8 | 22 | 31 | TIMEOUT (600.21) | TIMEOUT | `b9c8b8a95de4d8df...` |

Cluster inputs (copies of the d = 8 files): `t9rb_full_c0_mnz_d8.ms` (sha256
b9c8b8a95de4d8df595ce8152fcd6cd1d3a164b6cc2d237921b9ed7497657ba2) -> acluster
21750577 (char 0), `t9rb_full_c0_mnz_d8_p1073741827.ms` (b1158adf7a12a565f19b
4aa83d3f096d1de0e6970a5993892acab6dcf8aad69d) -> acluster 21750578;
`t9rb_full_bc_m0_d8.ms` (da570c78777ec2651d1880678a24e5b65cf2353f062a26411bd0
42e3801925fa) -> scluster 2720218, `t9rb_full_bc_m0_d8_p1073741827.ms`
(f83d2233dc8d95e07dc0d7555845a5e00248427fadf8b0a5c531056afc4f594a) -> scluster
2720219 (both COMPLETED: `[-1]:`, transcripts `cluster_scluster_27202{18,19}.*`,
the slurm log records the input sha256 and 30 min 4 s / 32 min 15 s wall time);
`t9rb_full_bc_mnz_d8.ms` (e6af8fe6f0ba1d4da3a4be416e890e298c7dada40c89dea91c50eb
d695cd4f3e) -> acluster 21750580, `t9rb_full_bc_mnz_d8_p1073741827.ms`
(d05935be57f551280163c054d1536ab3f4ef2b6346fef239707ae019860d023e) -> acluster
21750581; all 16 threads, 12 h, 200 G, msolve default options.  All four
acluster jobs COMPLETED and were fetched with `slurm/fetch.sh` on 15
September 2026: 21750577 (char 0, c0 mnz d8) EMPTY `[-1]:`, 8h08m39s;
21750578 (mod p) EMPTY, 4h00m01s; 21750580 (char 0, bc mnz d8) EMPTY
`[-1]:`, 7h39m28s; 21750581 (mod p) EMPTY, 6h24m09s (elapsed times from
`sacct`; local copies `cluster_acluster_2175057{7,8,0,1}.msout.txt/.slurm.txt` in
this directory). Together with the scluster jobs above, both sectors are
now char-0 msolve unit ideals at every d <= 8, both m strata.

Per-profile cascade (`profile_results.json`: tag, k, H, J, budget flags, F/L/P
verdicts with seconds, sha256 of the stage-F input; the stage-F inputs are
regenerable by `profile_system()`); summary:

| d | m | budget | profiles run | F EMPTY | F TIMEOUT | L EMPTY | L FINITE | L INFINITE | L TIMEOUT | P EMPTY | P TIMEOUT |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 5 | 0 | feasible | 8 | 8 | 0 | 8 | 0 | 0 | 0 | 0 | 0 |
| 5 | 0 | infeasible | 9 | 9 | 0 | 9 | 0 | 0 | 0 | 0 | 0 |
| 5 | !=0 | feasible | 50 | 50 | 0 | 0 | 4 | 10 | 36 | 11 | 39 |
| 5 | !=0 | infeasible | 11 | 11 | 0 | 5 | 1 | 0 | 5 | 2 | 4 |
| 6 | 0 | feasible | 25 | 25 | 0 | 14 | 2 | 0 | 9 | 3 | 8 |
| 6 | 0 | infeasible | 23 | 23 | 0 | 22 | 0 | 0 | 1 | 0 | 1 |
| 7 | 0 | feasible | 45 | 45 | 0 | 12 | 2 | 0 | 31 | 0 | 33 |
| 7 | 0 | infeasible | 5 | 5 | 0 | 5 | 0 | 0 | 0 | 0 | 0 |
| 7 | !=0 | feasible | 28 | 1 | 27 | 0 | 1 | 9 | 18 | 1 | 27 |
| 8 | 0 | feasible | 33 | 12 | 21 | 9 | 2 | 0 | 22 | 0 | 24 |
| 8 | 0 | infeasible | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |

`singular_local_ideal_decomposition_d5_m0.txt` (and `_d6_m0`, `_d5_mnz`, partial):
Singular 4.4.1 `sat` and `minAssGTZ` of the unsaturated stage-L ideals (3.4).
The direct square-count tests (3.5) are `square_F_*.ms`, `square_P_*.ms` with
their `.msout.txt` (empty output file = timed out); the d = 10, 11 count
inputs (0.8 MB and 2.5 MB, timed out) are not committed and are regenerated
by `t_route_system(profile, 'P')` for the profiles named in 3.5.
The per-profile stage-F/L/P inputs (about 400 files) are not committed
either; `profile_results.json` keeps the stage-F input hashes and the
checker regenerates and replays one of them.

## 6b. d = 9 runs

The four full unstratified systems at d = 9 (sector c0 and bc, both m strata;
built by the same `full_system(9, sector, m_stratum)` as d <= 8, with the
mod-`1073741827` copy for the fallback run) were exported and submitted to
the clusters, char 0 and the fallback prime each, 32 threads, 24 h, 300 G,
via `slurm/submit_msolve.sh`. A 10-minute local sanity check of
`full_c0_m0_d9.ms` (`msolve -t 4`, `timeout 600`) did not finish, as
expected at this size; it confirms the file is well-formed msolve input
(F4 rounds were progressing, no parse error) and nothing more.

| tag | nvars | gens | sha256 (char 0) | cluster | job id | sha256 (mod p) | cluster | job id |
|---|---|---|---|---|---|---|---|---|
| full_c0_m0_d9 | 23 | 34 | `c7af281f...44a6844ab7ea` | acluster | 21750748 | `1a6ac69b...427fe73941` | scluster | 2751482 |
| full_c0_mnz_d9 | 25 | 35 | `ca37f829...ec7e0536cf0ee` | acluster | 21750749 | `a7b9eed9...39e458cff1a8b50` | scluster | 2751492 |
| full_bc_m0_d9 | 25 | 35 | `512332e6...ff9b4f99de32e78` | acluster | 21750750 | `5bac79d0...13bf1d12e398e32c2` | scluster | 2751512 |
| full_bc_mnz_d9 | 26 | 35 | `3434d4ce...5feae6723c82925f` | acluster | 21750751 | `23aa371a...878a0966385258b481` | scluster | 2751523 |

All eight jobs were PENDING/RUNNING at submission time (15 September 2026);
their results are to be fetched with `slurm/fetch.sh` and read with
`check_msolve_result.py`, and are NOT reported here. Input files
`t9rb_full_{c0,bc}_{m0,mnz}_d9[.p1073741827].ms` are committed in
`controller-uniform/cas-pipeline/t9-route-b/`; the checker (section 7,
check 9) rebuilds all eight files with `full_system(9, ...)` and compares
sha256 against the values above, independent of the cluster run.

## 7. Checker and prediction record

`check_t9_route_b_sector_cas.py` (SymPy 1.14, msolve 0.10.1 if on PATH; about
7 s): (1) E = (3/8)Vt - AM, vanishing low rows, top row f_d, weighted
homogeneity at d = 3, 4 symbolically; (2) q^2(4AR - C) = -(8/3)E for random
non-solutions at d = 3, 4, both m strata, kernel-free; (3) the contact
principal part and A_2e = 3q_e^2/4 from the local series of E at e = 1, 2,
both m strata, random data; (4) the origin coefficient -3h0^2/(4(4k-3)) at
k = 2, 3; (5) the chain-rule identities behind Lemma 2's (6) and the
characteristic-polynomial formula for a_* on a nonreduced D; (6) the profile
counts and the fact that a B2-infeasible profile's local system degenerates;
(7) regeneration of the nine small full systems with hash comparison and
msolve char-0 replay (EMPTY); (8) the per-profile record contains no verdict
other than EMPTY/TIMEOUT at stages F and P, and one profile (d5 H11_J1s) is
regenerated, hash-compared and replayed.  The oracle independent of the
notes is E itself (typed from the parent note), and msolve is the engine
independent of SymPy for the emptiness verdicts.

Predictions made before the runs: (i) every unstratified c = 0 system at
d <= 8 is a unit ideal (matched where finished; d = 8, m != 0 pending);
(ii) budget-infeasible profiles are empty at stage L (matched, all);
(iii) stage L alone kills profiles with t+u < 2k at m = 0 (matched) and was
expected to kill more -- it does not: for t+u >= 2k the local system is
consistent (FINITE), which was not predicted and is the main negative finding;
(iv) the d = 3 remainder H mod a_* was expected to show a low-degree
structure; it does not.  No computation was rerun after a failed prediction
with changed hypotheses; the counting analysis of 3.5 was written after (iii).
