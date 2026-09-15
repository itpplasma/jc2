# T9 helper: the smallest three-location mixed profiles at c = 0, the normalized local stage, and the 2x2 -> 3x2 moment matrix

15 September 2026, lane T9 (Claude Opus, computer-algebra helper).  Evidence
class: EXACT fixed-profile computation (msolve char-0 unit ideals on systems
written by `t9_mixed_three_location_lib.py`; SymPy exact one-parameter
families with gcd/resultant certificates) plus one structural observation
about the 14 September cascade that is verified symbolically.  **Nothing here
is a uniform theorem**; every EMPTY is a statement about the fixed system it
computes.  The terminal claim (b = mu2 = 0 for every d) stays OPEN.

```text
TERMINAL CLAIM (not claimed here): for every d >= 3, both leading roots and
  both m strata, no polynomial solution of the corrected normalized GGV system
  at c = 0, b != 0 has a mixed contact/noncontact divisor.
ESTABLISHED (used): E = (3/8)Vt - AM and E = 0 <=> 4AR = C (T9 14 Sep, 1.1-1.2,
  reviewed inputs C2 (1)-(4)); the contact trichotomy with the full principal
  part PP_alpha(-2b/(3q^2) + m/(yq) - 2q'/q) and residue 1 at simple-A roots;
  the origin data T = O(y^2) (m != 0) and T = O(y^(2k-2)) with the exact
  coefficient -k eta^2/(2b(4k-3)) (m = 0, r5 (1.1), reviewed); theta^2 = d/3;
  the r5 two-location theorems (reviewed CONDITIONAL-PASS) as the object to
  be generalised, not as inputs; the normalization q(0) = m, q'(0) = 0.
COMPUTED: (A) every three-location profile (t contacts, u = 3 - t noncontacts,
  t in {1,2}, all multiplicities, both m strata, both roots via theta^2 = d/3)
  at m != 0, d = 3, 4, 5 (38 profiles) and m = 0, d = 5, 6, 7 (59 profiles):
  the NORMALIZED local stage L (principal parts + origin + infinity + m = q(0)
  + q'(0) = 0) in two formulations (root coordinates L_norm, alpha_1 = 1
  family L_fam), its sub-stage L0 (without theta^2 = d/3), P0 (L0 +
  polynomiality of A = C/(4R)), the RELAXED stage L of the 14 Sep cascade (m
  free, no q'(0) = 0), and the full system F where not in the 14 Sep record.
  L_fam is complete (97/97 EMPTY); L0_norm/P0_norm are PENDING for 24
  profiles at d = 7, m = 0 (stopped at the 4.5 h budget, section 3.2).
  (B) for every profile the explicit moment matrix G = [[l_0 P, l_0 W], [l_1 P,
  l_1 W], [l_inf P, l_inf W]] of T = -b P + W on the one-parameter (m != 0) or
  two-parameter (m = 0) family alpha_1 = 1, q'(0) = 0, with D2 = det of the
  top block, the residue condition R, gcd(D2, R), the real admissible zeros of
  D2, their side configuration and the sign structure in the pole basis.
FIRST GAP (for a uniform proof): at three locations the 2x2 mechanism of r5
  (det G_01 != 0 on the real admissible set by TP2 + one sign change) is FALSE:
  D2 has admissible, even real, zeros for every m != 0 profile computed; the
  exclusion comes from the residue at infinity (3 theta^2 = d has no common
  zero with D2, section 4.3) and, independently, from polynomiality (P0 EMPTY
  with theta free, section 3).  Neither has a positivity structure that was
  found here; the candidate uniform statement is the kernel-vector avoidance
  of section 5, with the same-side sub-statement 5(ii) as the only part where
  the r5 mechanism visibly extends.
FALSIFIER: a profile with L_norm nonempty; an admissible common zero of D2 and
  R; a same-side real zero of D2 (would refute 5(ii)).
FORBIDDEN INFERENCES: a fixed-profile unit ideal as a uniform statement; a
  TIMEOUT as a verdict; reading the relaxed INFINITE verdicts of 14 Sep as
  "the local data are not rigid" (they are rigid once m = q(0) and q'(0) = 0
  are imposed, section 2); reality of the root locations (only derived on the
  same-side locus); dividing by m; dropping b != 0 (the all-regular-J profiles
  have D2 zeros exactly at b = 0, section 4.3).
CHECK: check_t9_mixed_three_location.py (about 45 s) and the transcripts under
  controller-uniform/cas-pipeline/t9-mixed-three/ (results.json, family.json,
  the .ms inputs with hashes; section 7).
```

## 0. Sources, hypotheses, notation

Base `main` @ e9be832 (worktree `t9mix3-20260915`).  Read: AGENTS.md;
`t9-route-b-sector-cas-20260914.md` with `t9_route_b_sector_cas_lib.py` (the
fixed-d cascade L / P / F and its finding "local data never rigid,
polynomiality decides"); `r5-mixed-contact-divisor-gpt-6-astra-pro-20260914.md`
sections 1-4 with its review `controller-uniform/reviews/
r5-mixed-contact-divisor-astra-opus.md` (two-location exclusion, both strata,
CONDITIONAL-PASS at scope "exactly two distinct nonzero root locations"); the
Route B round-4 review `controller-uniform/reviews/r3-resj-uniform-astra-b-r4-
opus.md` (presentation (9) + Z = 0 of the mixed sector).  No PLAN or graph
edit (helper lane).

Hypotheses throughout: a full corrected normalized solution with c = 0,
b != 0, q monic of degree d, q(0) = m, q'(0) = 0, A of degree 2d with
A(0) = -m^2/4, A'(0) = b, [y^2]A = 0; the two leading roots enter through
theta^2 = d/3 only (Galois conjugate over Q: a char-0 unit ideal is a verdict
for both).  Notation as in the T9 note: q = y^k H J (k = 0 at m != 0, k >= 2
at m = 0), H the contact factor (ord_alpha A = 2e), J the noncontact factor
with types s (A simple zero, residue 1 of T) and r (A(beta) != 0); h, t, j,
u, s as there.  A **three-location profile** has t + u = 3 with t in {1, 2}.
T = (1 - C/(4A))/(2y) = q'/q - 2yq0'/q^2, C = q^2 - 2mq + 4by, R = 1 - 2yT,
Phi = -2b/(3q^2) + m/(yq) - 2q'/q.

The local object.  Since T is proper (T = theta/y + O(y^-2)) and its only
finite poles are at the nonzero roots of q with known principal parts, **T is
the sum of its principal parts**:

    T = sum_{contacts} PP_alpha(Phi) + sum_{simple-A} 1/(y - beta),        (1)

a rational function determined by the profile, the root locations, m and b,
and linear in b:  T = -b P + W with P = (2/3) sum_contacts PP_alpha(1/q^2),
W = m sum_contacts PP_alpha(1/(yq)) - 2 sum_contacts e/(y - alpha)
+ sum_{simple-A} 1/(y - beta).  With m := q(0) everything is explicit in the
roots.  The library computes (1) by series arithmetic at each contact
(`local_T`), checked against the definition and against the linear-system
construction of the 14 Sep library (checker section 1).

## 1. The profiles and the counts

`profiles3(d, stratum)` filters the 14 Sep enumeration to t + u = 3 and adds
the r5 budget (2.2) 2k - 1 <= 2t + u + s at m = 0.  Smallest d: 3 at m != 0
(k = 0, three simple roots), 5 at m = 0 (k = 2, three simple roots); the next
two d add one multiplicity each.  Counts (all / budget-feasible):
m != 0: d = 3: 5/4, d = 4: 11/8, d = 5: 22/16;  m = 0: d = 5: 5/4, d = 6:
16/11, d = 7: 38/21.  Infeasible profiles are run as controls.

Equation count of the normalized local stage (roots as unknowns, b = 1,
N_T of degree 2h+s-1 with unknown coefficients, theta with 3 theta^2 = d;
saturation variables excluded): unknowns 3 + (2h+s) + 1; equations
(2h+s) [principal parts and residues] + [q'(0) = 0 at k = 0] + (2 or 2k-1)
[origin] + 1 [lc N_T = theta] + 1 [3 theta^2 = d].  Excess = 1 for every
profile with k <= 2 and min(2k-2, 2h+s) - 1 for k >= 3, i.e. 2k - 3 under
the budget B2 (2h + s >= 2k - 1; when B2 fails the coefficient row degenerates
to k eta^2 Den(0) = 0 and the profile is empty at once) (checker section 3).  So the
normalized local stage is **overdetermined by exactly one equation** at three
locations in both strata (at two locations by two, which is the r5 situation
without its inequalities; at four locations, m != 0, it is square).

## 2. The normalization the 14 September cascade left out

`t_route_system(pr, 'L')` and `'P'` of `t9_route_b_sector_cas_lib.py` build
q from the root coordinates but keep **m as a free variable** (it enters only
through N_Phi = -2by + 3mq - 6yqq' and C) and impose **no q'(0) = 0**
(checker section 2: `m` is in the variable list, no generator equals the
y^1 coefficient of q).  At m = 0 both conditions are automatic (k >= 2), so
the m = 0 verdicts of the 14 Sep record are unaffected; at m != 0 the stages
L and P of that record are the RELAXED systems, necessary conditions with two
equations fewer.  This explains the 14 Sep count rule "L INFINITE for
t + u >= 3 at m != 0" (3 equations in t + u + 1 unknowns): with m = q(0) and
q'(0) = 0 the same stage has 5 equations in t + u unknowns, overdetermined
for t + u <= 4.  The relaxed EMPTY verdicts remain valid (weaker system), the
relaxed FINITE/INFINITE verdicts describe the relaxed system only, and the
sentence "the local contact data are never rigid" of the 14 Sep note holds
for the relaxed data, not for the normalized ones (section 3).

Systems used here (`system(pr, stage, normalized, with_theta)`, b = 1, roots
al_i, be_j as variables, N_T coefficients n_i, theta as a variable):

- **L_norm**: principal parts (2h linear equations in n_i), simple-A residues
  (s), q'(0) = 0 (k = 0), origin (n_0 = n_1 = 0 at k = 0; n_0 = ... =
  n_{2k-3} = 0 and 2b(4k-3) n_{2k-2} + k eta^2 Den(0) = 0 at k >= 2, with
  Den = H_D J_s), lc N_T = theta, 3 theta^2 = d; saturation: roots distinct and
  nonzero (m = q(0) != 0 follows at k = 0).
- **L0_norm**: L_norm without 3 theta^2 = d (theta free).
- **P_norm / P0_norm**: L_norm / L0_norm plus a polynomial Abar of degree
  2d - 2h - s with 4 Abar D_A = C, D_A = Den - 2y N_T (A = C/(4R) polynomial
  with the profile's zero structure, as in the 14 Sep stage P).
- **L_relaxed**: the 14 Sep stage L rebuilt in the theta formulation (m free,
  no q'(0) = 0), for comparison.
- **F**: `profile_system` of the 14 Sep library (all rows of E = 0 on the
  profile), run here only where the 14 Sep record has no entry (m != 0,
  d = 3, 4; m = 0, d <= 6 replays).
- **L_fam / L0_fam** (`family_system`): the same local stage in the
  alpha_1 = 1 normalization of section 4 (b free, N_T eliminated
  symbolically, variables s [, r3], b, theta; equations: numerators of the
  origin rows and of theta = l_inf T, 3 theta^2 = d or not; saturation of
  the exclusions and b != 0).  An independent formulation of L_norm /
  L0_norm, and much faster on the profiles where the root-coordinate
  systems time out.

The T9 identities behind L and P are the reviewed ones (C2 (1)-(4), r5 (1.1));
nothing new is assumed.  L_norm ⊇ L0_norm-with-theta, and F ⊆ P_norm ⊆
L_norm as solution sets.

## 3. Results per profile (msolve, char 0)

Verdicts: EMPTY = unit ideal; FINITE / INFINITE = dimension 0 / >= 1 of the
saturated ideal; TIMEOUT = no verdict (cap in section 7).  "F (here / 14
Sep)" gives the full-system verdict computed here (d = 3, 4 at m != 0,
d = 5, 6 at m = 0) and the one in `t9-route-b/profile_results.json`.
Seconds are wall time with 4 threads.  **PENDING** marks the root-coordinate
stages L0_norm / P0_norm of the 24 profiles at d = 7, m = 0 (k = 2 with a
triple or two multiple contacts, and all k = 3, 4) that the second pass had
not reached when the computations were stopped (4.5 h budget); for those
profiles the theta-free local stage is decided by L0_fam (pass 3, complete)
and nothing else is claimed.  "-" means not run by design (P0 only after a
nonempty L0; F only where the 14 Sep record has no entry).

Reading of the tables (details in 3.1-3.3 below):

- **L_norm is EMPTY for 84 of the 97 profiles and L_fam is EMPTY for all
  97** (both strata, feasible or not; the infeasible ones are controls).
  The 13 L_norm TIMEOUT rows (root coordinates, 300 s) are the same local
  stage as L_fam, which decides them in at most 14 s; two of them are also
  EMPTY at P_norm and one (d6 H2_J1s1s) at L_norm with a 600 s cap.
- **L0_norm (theta free) is FINITE** at m != 0 for every profile with a
  simple-A root or a multiple contact, EMPTY only for the all-regular
  simple-contact profiles (whose D2 zeros sit at b = 0): the origin data
  T(0) = T'(0) = 0 with q'(0) = 0 are consistent at three locations and cut
  the one-parameter family down to a finite set Sigma.
- **P0_norm (polynomiality with theta free) is EMPTY** wherever it finished
  (28 of the 34 m != 0 profiles with a nonempty L0, 7 of the m = 0 ones):
  the finite set Sigma is killed by A = C/(4R) being a polynomial WITHOUT the
  infinity condition, exactly as it is killed by 3 theta^2 = d WITHOUT
  polynomiality (L_norm).  Two independent exclusions of the same finite set.
- **L_relaxed** reproduces the 14 Sep verdicts (INFINITE at m != 0 wherever
  it finished; at m = 0 the relaxed and normalized systems coincide and the
  verdicts agree with the 14 Sep L column, with the theta-formulation slower
  on d6 H2_J1s1s).

### 3.1 m != 0 (d = 3, 4, 5; 38 profiles)

| profile | feas. | L_norm | L_fam | L0_norm | L0_fam | P0_norm | L_relaxed | F here / 14 Sep |
|---|---|---|---|---|---|---|---|---|
| mnz_k0_H1_J1s1s | y | E 0.02 | E 0.01 | F 0.06 | F 0.02 | E 0.06 | I 0.41 | E 0.02 / - |
| mnz_k0_H1_J1s1r | y | E 0.02 | E 0.01 | F 0.02 | F 0.02 | E 0.06 | I 0.03 | E 0.02 / - |
| mnz_k0_H1_J1r1r | n | E 0.01 | E 0.01 | E 0.01 | E 0.01 | - | E 0 | E 0.02 / - |
| mnz_k0_H11_J1s | y | E 0.11 | E 0.02 | F 0.21 | F 0.03 | E 0.11 | I 3.3 | E 0.02 / - |
| mnz_k0_H11_J1r | y | E 0.03 | E 0.02 | F 0.06 | F 0.03 | E 0.36 | I 0.66 | E 0.02 / - |
| mnz_k0_H1_J2s1s | y | E 0.02 | E 0.02 | F 0.06 | F 0.03 | E 0.11 | I 0.51 | E 0.16 / - |
| mnz_k0_H1_J2s1r | y | E 0.01 | E 0.02 | F 0.03 | F 0.03 | E 0.21 | I 0.11 | E 0.16 / - |
| mnz_k0_H1_J2r1s | y | E 0.01 | E 0.02 | F 0.03 | F 0.03 | E 0.21 | I 0.11 | E 0.21 / - |
| mnz_k0_H1_J2r1r | n | E 0.01 | E 0.01 | E 0.01 | E 0.01 | - | E 0 | E 0.21 / - |
| mnz_k0_H2_J1s1s | y | E 0.56 | E 0.02 | F 2.3 | F 0.03 | E 1.4 | T 60 | E 0.16 / - |
| mnz_k0_H2_J1s1r | y | E 0.21 | E 0.02 | F 0.46 | F 0.03 | E 4.6 | I 35 | E 0.21 / - |
| mnz_k0_H2_J1r1r | y | E 0.03 | E 0.02 | F 0.06 | F 0.02 | E 3.4 | I 3.7 | E 0.16 / - |
| mnz_k0_H11_J2s | y | E 0.36 | E 0.03 | F 1.3 | F 0.11 | E 2.9 | I 26 | E 0.16 / - |
| mnz_k0_H11_J2r | y | E 0.06 | E 0.03 | F 0.11 | F 0.11 | E 10 | I 2.6 | E 0.21 / - |
| mnz_k0_H21_J1s | n | E 3.9 | E 0.02 | F 13 | F 0.06 | E 2.9 | T 60 | E 0.16 / - |
| mnz_k0_H21_J1r | n | E 0.61 | E 0.02 | F 1.4 | F 0.06 | E 3.4 | T 60 | E 0.16 / - |
| mnz_k0_H1_J3s1s | y | E 0.02 | E 0.02 | F 0.06 | F 0.03 | E 0.77 | I 0.87 | - / E |
| mnz_k0_H1_J3s1r | y | E 0.02 | E 0.02 | F 0.06 | F 0.03 | E 2.4 | I 0.11 | - / E |
| mnz_k0_H1_J3r1s | y | E 0.02 | E 0.02 | F 0.03 | F 0.03 | E 2 | I 0.16 | - / E |
| mnz_k0_H1_J3r1r | n | E 0.01 | E 0.01 | E 0.02 | E 0.01 | - | E 0.01 | - / E |
| mnz_k0_H1_J2s2s | y | E 0.02 | E 0.02 | F 0.06 | F 0.03 | E 0.82 | I 0.66 | - / E |
| mnz_k0_H1_J2s2r | y | E 0.02 | E 0.02 | F 0.03 | F 0.06 | E 2.6 | I 0.11 | - / E |
| mnz_k0_H1_J2r2r | n | E 0.01 | E 0.02 | E 0.02 | E 0.02 | - | E 0.01 | - / E |
| mnz_k0_H2_J2s1s | y | E 1.1 | E 0.02 | F 9.8 | F 0.06 | E 83 | T 60 | - / E |
| mnz_k0_H2_J2s1r | y | E 0.31 | E 0.02 | F 3.5 | F 0.06 | T 3e+02 | T 60 | - / E |
| mnz_k0_H2_J2r1s | y | E 0.36 | E 0.02 | F 1.4 | F 0.06 | T 3e+02 | T 60 | - / E |
| mnz_k0_H2_J2r1r | y | E 0.06 | E 0.02 | F 0.22 | F 0.03 | T 3e+02 | I 12 | - / E |
| mnz_k0_H11_J3s | y | E 0.46 | E 0.06 | F 6.5 | F 0.67 | E 2.4e+02 | T 60 | - / E |
| mnz_k0_H11_J3r | y | E 0.11 | E 0.03 | F 0.41 | F 0.51 | T 3e+02 | I 31 | - / E |
| mnz_k0_H3_J1s1s | y | E 50 | E 0.02 | T 1.8e+02 | F 0.11 | T 3e+02 | T 60 | - / E |
| mnz_k0_H3_J1s1r | y | E 5.7 | E 0.03 | F 29 | F 0.11 | E 1e+02 | T 60 | - / E |
| mnz_k0_H3_J1r1r | y | E 0.56 | E 0.03 | F 1.7 | F 0.06 | E 1.7e+02 | T 60 | - / E |
| mnz_k0_H21_J2s | y | E 18 | E 0.06 | F 1.5e+02 | F 0.41 | E 1.8e+02 | T 60 | - / E |
| mnz_k0_H21_J2r | y | E 2 | E 0.03 | F 12 | F 0.36 | T 3e+02 | T 60 | - / E |
| mnz_k0_H31_J1s | n | T 3e+02; P_norm E 9.4 | E 0.03 | T 1.8e+02 | F 0.16 | E 1.2e+02 | T 60 | - / E |
| mnz_k0_H31_J1r | n | E 22 | E 0.03 | F 59 | F 0.16 | E 1.6e+02 | T 60 | - / E |
| mnz_k0_H22_J1s | n | T 3e+02; P_norm E 12 | E 0.03 | T 1.8e+02 | F 0.16 | E 1.9e+02 | T 60 | - / E |
| mnz_k0_H22_J1r | n | E 12 | E 0.03 | F 81 | F 0.16 | E 2.9e+02 | T 60 | - / E |

### 3.2 m = 0 (d = 5, 6, 7; 59 profiles)

| profile | feas. | L_norm | L_fam | L0_norm | L0_fam | P0_norm | L_relaxed | F here / 14 Sep |
|---|---|---|---|---|---|---|---|---|
| m0_k2_H1_J1s1s | y | E 0.16 | E 0.11 | F 1.2 | F 0.31 | E 9.7 | E 0.16 | E 0.03 / E |
| m0_k2_H1_J1s1r | y | E 0.03 | E 0.03 | F 0.11 | F 0.06 | E 2.9 | E 0.03 | E 0.03 / E |
| m0_k2_H1_J1r1r | n | E 0.01 | E 0.01 | E 0.01 | E 0.01 | - | E 0 | E 0.03 / E |
| m0_k2_H11_J1s | y | E 11 | E 0.97 | F 1.5e+02 | F 68 | E 79 | E 20 | E 0.06 / E |
| m0_k2_H11_J1r | y | E 2.9 | E 0.26 | F 4 | F 5.8 | E 1e+02 | E 2.8 | E 0.06 / E |
| m0_k2_H1_J2s1s | y | E 0.52 | E 0.06 | F 3.6 | F 0.92 | E 1.5e+02 | E 0.47 | E 0.37 / E |
| m0_k2_H1_J2s1r | y | E 0.06 | E 0.03 | F 0.16 | F 0.11 | E 33 | E 0.06 | E 0.32 / E |
| m0_k2_H1_J2r1s | y | E 0.06 | E 0.02 | F 0.57 | F 0.16 | E 76 | E 0.06 | E 0.32 / E |
| m0_k2_H1_J2r1r | n | E 0.01 | E 0.01 | E 0.02 | E 0.01 | - | E 0.02 | E 0.36 / E |
| m0_k2_H2_J1s1s | y | T 3e+02; 600 s: E 4.4e+02; P_norm T 6e+02 | E 0.31 | T 1.8e+02 | F 5.8 | T 3e+02 | T 60 | E 0.21 / E |
| m0_k2_H2_J1s1r | y | E 34 | E 0.31 | T 1.8e+02 | F 0.46 | T 3e+02 | E 32 | E 0.16 / E |
| m0_k2_H2_J1r1r | y | E 1.3 | E 0.03 | F 5.1 | F 0.06 | T 3e+02 | E 1.4 | E 0.16 / E |
| m0_k2_H11_J2s | y | E 39 | E 1.3 | T 1.8e+02 | T 3e+02 | T 3e+02 | E 38 | E 0.16 / E |
| m0_k2_H11_J2r | y | E 3.5 | E 0.37 | F 88 | T 3e+02 | T 3e+02 | E 3.5 | E 0.16 / E |
| m0_k2_H21_J1s | y | T 3e+02; P_norm T 6e+02 | E 2 | T 1.8e+02 | T 3e+02 | T 3e+02 | T 60 | E 0.26 / E |
| m0_k2_H21_J1r | y | E 2.4e+02 | E 2.3 | T 1.8e+02 | F 75 | T 3e+02 | T 60 | E 0.21 / E |
| m0_k3_H1_J1s1s | n | E 0.01 | E 0.06 | E 0.02 | E 0.21 | - | E 0.01 | E 0.03 / E |
| m0_k3_H1_J1s1r | n | E 0.01 | E 0.03 | E 0.01 | E 0.03 | - | E 0.01 | E 0.03 / E |
| m0_k3_H1_J1r1r | n | E 0.01 | E 0.01 | E 0.01 | E 0.02 | - | E 0.01 | E 0.02 / E |
| m0_k3_H11_J1s | y | E 0.11 | E 1.8 | E 0.46 | E 26 | - | E 0.11 | E 0.03 / E |
| m0_k3_H11_J1r | n | E 0.01 | E 0.77 | E 0.02 | E 1.1 | - | E 0.01 | E 0.03 / E |
| m0_k2_H1_J3s1s | y | E 0.26 | E 0.16 | F 12 | F 4.2 | T 3e+02 | E 0.26 | - / E |
| m0_k2_H1_J3s1r | y | E 0.03 | E 0.03 | F 0.47 | F 0.31 | T 3e+02 | E 0.03 | - / E |
| m0_k2_H1_J3r1s | y | E 0.06 | E 0.06 | F 1.2 | F 0.16 | T 3e+02 | E 0.06 | - / E |
| m0_k2_H1_J3r1r | n | E 0.01 | E 0.01 | E 0.02 | E 0.02 | - | E 0.01 | - / E |
| m0_k2_H1_J2s2s | y | E 0.31 | E 0.21 | F 5.8 | F 1.6 | T 3e+02 | E 0.31 | - / E |
| m0_k2_H1_J2s2r | y | E 0.03 | E 0.06 | F 0.97 | F 0.67 | T 3e+02 | E 0.03 | - / E |
| m0_k2_H1_J2r2r | n | E 0.01 | E 0.02 | E 0.02 | E 0.01 | - | E 0.01 | - / E |
| m0_k2_H2_J2s1s | y | T 3e+02; P_norm T 6e+02 | E 0.61 | T 1.8e+02 | F 79 | T 3e+02 | T 60 | - / E |
| m0_k2_H2_J2s1r | y | E 99 | E 0.21 | T 1.8e+02 | F 42 | T 3e+02 | T 60 | - / E |
| m0_k2_H2_J2r1s | y | E 1.1e+02 | E 0.21 | T 1.8e+02 | F 48 | T 3e+02 | T 60 | - / E |
| m0_k2_H2_J2r1r | y | E 2.8 | E 0.06 | F 15 | F 0.26 | T 3e+02 | E 2.6 | - / E |
| m0_k2_H11_J3s | y | E 2e+02 | E 14 | T 1.8e+02 | T 3e+02 | T 3e+02 | T 60 | - / E |
| m0_k2_H11_J3r | y | E 12 | E 0.56 | F 1.6e+02 | T 3e+02 | T 3e+02 | E 13 | - / E |
| m0_k2_H3_J1s1s | y | T 3e+02; P_norm T 6e+02 | E 1.7 | T 1.8e+02 | T 3e+02 | T 3e+02 | T 60 | - / E |
| m0_k2_H3_J1s1r | y | T 3e+02; P_norm T 6e+02 | E 0.86 | PENDING | F 49 | PENDING | T 60 | - / E |
| m0_k2_H3_J1r1r | y | E 88 | E 0.16 | PENDING | F 7.2 | PENDING | T 60 | - / E |
| m0_k2_H21_J2s | y | T 3e+02; P_norm T 6e+02 | E 7.5 | PENDING | T 3e+02 | PENDING | T 60 | - / E |
| m0_k2_H21_J2r | y | T 3e+02; P_norm T 6e+02 | E 2.5 | PENDING | T 3e+02 | PENDING | T 60 | - / E |
| m0_k2_H31_J1s | n | T 3e+02; P_norm T 6e+02 | E 4.3 | PENDING | T 3e+02 | PENDING | T 60 | - / - |
| m0_k2_H31_J1r | n | T 3e+02; P_norm T 6e+02 | E 3 | PENDING | T 3e+02 | PENDING | T 60 | - / - |
| m0_k2_H22_J1s | n | T 3e+02; P_norm T 6e+02 | E 6 | PENDING | T 3e+02 | PENDING | T 60 | - / - |
| m0_k2_H22_J1r | n | T 3e+02; P_norm T 6e+02 | E 5.5 | PENDING | T 3e+02 | PENDING | T 60 | - / - |
| m0_k3_H1_J2s1s | n | E 0.02 | E 0.06 | PENDING | E 0.47 | PENDING | E 0.01 | - / - |
| m0_k3_H1_J2s1r | n | E 0.01 | E 0.03 | PENDING | E 0.06 | PENDING | E 0.01 | - / - |
| m0_k3_H1_J2r1s | n | E 0.01 | E 0.03 | PENDING | E 0.06 | PENDING | E 0 | - / - |
| m0_k3_H1_J2r1r | n | E 0.01 | E 0.02 | PENDING | E 0.01 | PENDING | E 0 | - / - |
| m0_k3_H2_J1s1s | y | E 2.2 | E 0.31 | PENDING | E 1.8 | PENDING | E 1.9 | - / - |
| m0_k3_H2_J1s1r | y | E 0.06 | E 0.31 | PENDING | E 0.11 | PENDING | E 0.11 | - / - |
| m0_k3_H2_J1r1r | n | E 0.01 | E 0.02 | PENDING | E 0.02 | PENDING | E 0.01 | - / - |
| m0_k3_H11_J2s | y | E 0.11 | E 6 | PENDING | E 72 | PENDING | E 0.11 | - / - |
| m0_k3_H11_J2r | n | E 0.01 | E 0.26 | PENDING | E 78 | PENDING | E 0.01 | - / - |
| m0_k3_H21_J1s | y | E 26 | E 3.4 | PENDING | E 68 | PENDING | E 25 | - / - |
| m0_k3_H21_J1r | y | E 0.61 | E 3.5 | PENDING | E 17 | PENDING | E 0.56 | - / - |
| m0_k4_H1_J1s1s | n | E 0.01 | E 0.06 | PENDING | E 0.16 | PENDING | E 0.01 | - / - |
| m0_k4_H1_J1s1r | n | E 0.01 | E 0.03 | PENDING | E 0.03 | PENDING | E 0.01 | - / - |
| m0_k4_H1_J1r1r | n | E 0.01 | E 0.01 | PENDING | E 0.01 | PENDING | E 0.01 | - / - |
| m0_k4_H11_J1s | n | E 0.01 | E 2.7 | PENDING | E 32 | PENDING | E 0.01 | - / - |
| m0_k4_H11_J1r | n | E 0.01 | E 0.82 | PENDING | E 4.2 | PENDING | E 0.01 | - / - |

### 3.3 Reading

- The 14 Sep note's negative finding ("the local data are never rigid,
  polynomiality decides") was an artefact of the relaxed systems at m != 0:
  once m = q(0) and q'(0) = 0 are imposed, the local data at three
  locations are rigid in both strata (L0 FINITE, L EMPTY).  At m = 0 the two
  systems coincide, and the relaxed L verdicts of the 14 Sep record (EMPTY
  for t + u < 2k) are reproduced: the "count rule" of that note reads, for
  three locations, "EMPTY because 3 < 4 = 2k", which is the excess of
  section 1.
- The local exclusion is NOT the r5 mechanism: L0 is FINITE, not EMPTY
  (except for the all-regular-J profiles at m != 0, where the finite set
  sits at b = 0, and for the m = 0 profiles with a regular J only, where
  D2 is a nonzero constant).  The finite set Sigma is killed by the
  infinity condition 3 theta^2 = d (L_norm, L_fam) and, independently, by
  polynomiality with theta free (P0_norm), in every case where the
  computation finished.
- The TIMEOUT rows of L_norm at d = 6, 7 (root coordinates, cap 300 s) are
  all decided EMPTY by L_fam (the same local stage in the alpha_1 = 1
  formulation, seconds), and by the 14 Sep F record where it has the
  profile; the budget-infeasible controls (B3 or B2/B22 violated) are EMPTY
  as they must be.  F was not run here at d = 7 (m = 0) and d = 5 (m != 0);
  the 14 Sep record has F EMPTY for every feasible profile there and for
  the infeasible ones at d = 5, m != 0.
- PENDING (section 3.2): L0_norm / P0_norm for 24 profiles at d = 7, m = 0;
  their L0_fam column is complete (EMPTY for k >= 3, FINITE or TIMEOUT at
  k = 2), so "L0 finite, killed by theta" holds for them only through
  L_fam / L0_fam, and "P0 EMPTY" is not claimed for them.

## 4. The two-location inequality as a moment-matrix statement, and its three-location analogue

### 4.1 The 2x2 statement (r5, both strata) in matrix form

Write l_0 f = f(0), l_1 f = f'(0), l_inf f = lim_{y->inf} y f(y) (the sum of
the finite residues), and T = -b P + W as in (1).  At m != 0 the origin
conditions T(0) = T'(0) = 0 say that b is a common solution of two linear
equations, i.e. that the **moment matrix**

    G_01 = [[l_0 P, l_0 W], [l_1 P, l_1 W]]                               (2)

is singular, and the r5 theorem (section 4 there, one contact alpha of
multiplicity e at 1, one noncontact at beta = -f/e) is exactly

    det G_01 = P0 (Q1 + 2e - delta r^2) - P1 (Q0 + 2e + delta r) < 0,

proved by the Cauchy-Binet expansion of the determinant over the pole basis
phi_j = (1 - y)^(-j): with P = sum c_j phi_j, W = sum d~_j phi_j + delta psi,
l_0 phi_j = 1, l_1 phi_j = j, the determinant is sum_{i<j} (j - i)(c_j d~_i -
c_i d~_j), the "covariance identity" of r5, and the sign comes from c_j > 0,
d~_j > 0, c_j/d~_j increasing (TP2 of the 2 x N coefficient matrix [c; d~])
and j - i > 0 (TP2 of the 2 x N functional matrix [l_0 phi; l_1 phi]).
Equivalently (variation diminishing): the functional matrix is strictly TP2 in
the order of increasing l_1/l_0 = j, so a kernel vector must have at least
two sign changes, while v_j = d~_j - b c_j has at most one for every b.  At
m = 0 (r5 section 3) the same two rows appear (T = O(y^2) is the k = 2 origin
condition) but the proof used the Z' integral and a Jacobi eigenvalue bound
instead; the 2x2 block is singular on the r5 locus only if that locus is
nonempty, which it is not.

### 4.2 Three locations: the 3 x 2 matrix G and the kernel vector

With three locations the same two rows exist and the residue row is added:

    G(rho) = [[l_0 P, l_0 W], [l_1 P, l_1 W], [l_inf P, l_inf W]],        (3)

with rho the root locations.  The normalized local stage is precisely

    q'(0) = 0,   G(rho) (-b, 1)^T = (0, 0, theta)^T,   3 theta^2 = d,        (4)

plus, at m = 0 with k >= 2, the rows n = 2, ..., 2k-3 (all zero) and the
quadratic row 2b(4k-3) l_{2k-2}(T) + k eta^2 = 0.  Scaling alpha_1 = 1 and
solving q'(0) = 0 for the third root leaves one free location s (m != 0) or
two (m = 0, where q'(0) = 0 is automatic).  Define D2(s) = numerator of
det G_01 (exclusion factors s = 0, coincident roots, root at infinity
removed), b(s) = l_0 W / l_0 P, theta(s) = l_inf W - b(s) l_inf P, and
R(s) = numerator of 3 theta(s)^2 - d.  Then (4) has an admissible solution
iff D2 and R have a common admissible zero.  The **3x3 form**: the matrix
N(s) = [[l_0 P, l_0 W, 0], [l_1 P, l_1 W, 0], [l_inf P, l_inf W, 1]] has the
kernel vector (-b, 1, -theta) exactly on D2 = 0, and the profile survives the
local stage iff that kernel vector's third coordinate hits +-sqrt(d/3).
Its determinant is det G_01: the 3x3 object carries no positivity of its
own, and the residue functional l_inf is not a moment functional (it
vanishes on every pole of order >= 2), so the 3 x N functional matrix
[l_0; l_1; l_inf] is not TP3 (its minors with two higher poles vanish and
those with the simple poles have mixed signs).  There is therefore no
Cauchy-Binet expansion of (4) of the r5 kind; what can be tested is (i)
whether D2 keeps a sign on the real admissible locus (the 2x2 statement),
and (ii) whether the kernel vector avoids theta^2 = d/3 (the honest
three-location statement).

### 4.3 The explicit matrices and the zero sets (m != 0)

For every m != 0 profile `family.json` records the rows (l_0 P, l_0 W),
(l_1 P, l_1 W), (l_inf P, l_inf W) as rational functions of s, the
polynomials D2 and R, gcd(D2, R), and every zero of D2 with the root
locations, theta^2 and b there.  The d = 3 cases in full (alpha_1 = 1,
beta_1 = s, beta_2 = -s/(s+1) from q'(0) = 0, m = s^2/(s+1); exclusions
s in {0, -1, 1, -1/2, -2}):

| profile | l_0 P, l_0 W | l_1 P, l_1 W | l_inf P, l_inf W |
|---|---|---|---|
| H1_J1s1s | 2(s+1)^2(4s^2-5s-5)/(3(s-1)^3(2s+1)^3), (7s^2-3s-3)/((s-1)(2s+1)) | 4(s+1)^2(s^2-s-1)/((s-1)^3(2s+1)^3), (s^2-s-1)(3s^2-2s-2)/(s^2(s-1)(2s+1)) | 4(s+1)^2(s^2-2s-2)/(3(s-1)^3(2s+1)^3), -s^2/((s-1)(2s+1)) |
| H1_J1s1r | same P | same P; W: (5s^3-4s^2-s+1)/(s(s-1)(2s+1)), (5s^4-2s^3-4s^2+s+1)/(s^2(s-1)(2s+1)) | same P; W: -(3s^2-s-1)/((s-1)(2s+1)) |
| H1_J1r1r | same P; W: (5s^2-2s-2)/((s-1)(2s+1)) | same P; W: (5s^2-2s-2)/((s-1)(2s+1)) | same P; W: -(5s^2-2s-2)/((s-1)(2s+1)) |

(H11_J1s, H11_J1r: alpha_2 = s, beta = -s/(s+1); the rows are palindromic
under s -> 1/s, degrees 6-8; in `family.json`.)  The determinants and
residue conditions:

| profile | D2 (stripped) | R = num(3 theta^2 - d) (stripped) | gcd | real zeros of D2 (s; sides) | theta^2 there |
|---|---|---|---|---|---|
| H1_J1s1s | (s^2-s-1)(3s^2+2s+2) | (s^2-7s-7)(9s^2-17s-17) | 1 | (1±sqrt5)/2 (mixed) | 49, 49; complex pair: 4 |
| H1_J1s1r | 5s^4-8s^3+8s^2+s-5 | (5s^3-6s-4)(3s^3-10s^2-4s+4) | 1 | -0.616, 0.916 (mixed) | 47.4, 7.1e-5 |
| H1_J1r1r | 5s^2-2s-2 | (s^2+3s+3)(9s^2-7s-7) | 1 | -0.463, 0.863 (mixed) | 0, 0 (b = 0) |
| H11_J1s | 15s^8+148s^7+...+15 | degree 12 | 1 | -3.21, -1.57, -0.64, -0.31 (mixed) | 21.3, 243, 243, 21.3 |
| H11_J1r | 5s^8+55s^7+...+5 | degree 12 | 1 | -4.13, -1.57, -0.64, -0.24 (mixed) | 15.7, 230, 230, 15.7 |

Exact values on the components (checker section 6): on s^2 - s - 1 = 0 the
local data of H1_J1s1s force theta = 7 and b = -6; on 3s^2 + 2s + 2 = 0 they
force theta = 2 and b = 49/6.  So T(0) = T'(0) = 0 with q'(0) = 0 IS
solvable at three locations (the golden-ratio configuration alpha = 1,
beta_1 = 1.618, beta_2 = -0.618 with b = -6 is a genuine solution of the
local stage without the infinity condition), and it is excluded only because
the residue at infinity comes out as 7 or 2 while d = 3 needs theta^2 = 1.
On the all-regular profile H1_J1r1r the zeros of D2 are exactly the b = 0
points (theta = 0 there): the sector hypothesis b != 0 is what excludes
them, consistent with the b = 0 control of r5.

Over all 38 m != 0 profiles (d = 3, 4, 5): gcd(D2, R) is a constant in every
case (1, 2 or 4), so the one-parameter family has no admissible solution of
(4) -- the SymPy counterpart of the msolve verdicts of section 3; D2 has real
admissible zeros in 35 of the 38 profiles (none in d4 H2_J1r1r, d5 H1_J2r2r,
d5 H2_J2r1r, all with a regular J only), and **none of the real zeros is
same-side** (all contacts of one sign, all noncontacts of the other): every
real zero has a noncontact on the contacts' side or, for t = 2, a contact on
the noncontact's side (`n_same_side_zeros = 0` for all 38).  theta^2 at the
real zeros ranges from 7e-5 to 1.1e4 and never equals d/3 (that is gcd = 1);
no sign or size pattern relative to d/3 was found (values below and above
d/3 occur in the same profile, e.g. H31_J1r: 0.165 and 1.1e4).

### 4.4 Positivity on the same-side locus (the r5 mechanism at three locations)

Sampling the pole-basis coefficients at same-side real configurations
(`pole_basis`; alpha_1 = 1, b = 0 so that c and w are read off separately):

- (t, u) = (1, 2), one contact, both noncontacts negative: c_j > 0 for
  j <= 2e, w_j > 0 for j <= e and w_j = 0 for j > e, and w_j/c_j strictly
  decreasing on 1 <= j <= e, at every sampled s (H1_J1s1s, H1_J1s1r,
  H2_J1s1s, H1_J2s1s, H3_J1s1s, H2_J2s1s; s in {-0.4, ..., -9}).  The r5
  monotone-ratio lemma and the covariance sign therefore extend verbatim to
  the same-side (1,2) configurations: D2 != 0 there, which is what the zero
  sets show.  This is the ONLY part of the three-location problem where the
  2x2 mechanism survives, and it is a real-locus statement.
- (t, u) = (2, 1), two positive contacts: the per-contact positivity fails
  at some same-side s (the factor (y - alpha_2) with alpha_2 > 0 alternates
  the Taylor signs at alpha_1) and the merged ratio sequence in the l_1/l_0
  order is not monotone (H11_J1s at s = 0.3: ratios 0.48, 0.60 interleaved
  with zeros), so the variation-diminishing argument gives nothing; yet D2
  has no same-side zero in any (2,1) profile (the real zeros all have
  alpha_2 < 0).  Unexplained; recorded as evidence only.
- Mixed and complex configurations: no positivity applies; D2 vanishes there
  and the residue condition decides.

## 5. The candidate uniform statement (evidence only; the object for a frontier lane)

**Conjecture (three-location kernel avoidance).**  For c = 0, b != 0, every
d >= 3, both m strata and both leading roots, and every profile with exactly
three distinct nonzero root locations rho = (alpha_1, [alpha_2 | beta_1],
[beta_1 | beta_2]) with q'(0) = 0: the matrix G(rho) of (3) has
rank 2 whenever its top block is singular, and on the singular locus
Sigma = {D2 = 0} the third coordinate theta(rho) = l_inf W - b(rho) l_inf P of
the kernel vector (-b, 1, -theta) never satisfies 3 theta^2 = d (at m = 0
with k >= 3 the block of the first 2k-2 rows already has rank 2 on the
admissible set, and at k = 2 the quadratic row must be added to D2).

Evidence: every normalized local system is EMPTY (msolve: L_fam for 97 of
97 profiles at the three smallest d per stratum, L_norm for the 84 that
finished in root coordinates, section 3), and gcd(D2, R) is constant for all
38 m != 0 profiles (section 4.3).  What the
data say about the mechanism:

(i) The 2x2 mechanism of r5 does NOT extend: Sigma is nonempty and contains
real admissible points for 35 of 38 m != 0 profiles; the exclusion is the
value of the residue at infinity on Sigma, which is an algebraic function of
the configuration with no sign relative to d/3 (section 4.3).  A proof must
therefore relate theta on Sigma to the degree d in another way; the natural
candidates are the equation theta = -2d - 1 - sum_{noncontacts} Res(Phi) + s
(sum of all finite residues of Phi is -2d, Res_0 Phi = 1), which puts d into
the local data at the noncontacts, or the polynomiality of A (P0 EMPTY with
theta free, section 3), which excludes Sigma without the residue condition
at all.  Both are available uniformly; neither was reduced to an inequality.

(ii) Same-side sub-statement (the only positivity that survives): for
(t, u) = (1, 2) with both noncontacts real on the side opposite to the
contact, c_j > 0, w_j > 0 (j <= e) and w_j/c_j decreasing hold at every
sampled configuration (section 4.4), so the r5 proof of det G_01 < 0 goes
through verbatim there; conjecturally a lemma "for one contact and any
number of opposite-side real noncontacts, T(0) = T'(0) = 0 is impossible".
For (t, u) = (2, 1) the positivity fails on the same-side locus but D2 still
has no same-side zero in the data; no mechanism is proposed.

(iii) The 3x3 total-positivity analogue fails structurally (4.2): the residue
functional is not a moment functional, so there is no TP3 functional matrix
and no Cauchy-Binet expansion of the three-row system.  If a frontier lane
wants a positivity route, it has to replace l_inf by a moment-type functional
carrying d, e.g. through the polynomiality of A (which at the P stage is a
divisibility D_A | C, a rank condition on a Sylvester matrix, not a sign).

(iv) Counting: the normalized local stage is overdetermined by one equation
at three locations in both strata (section 1), by 2k-3 at m = 0 with k >= 3;
at four locations (m != 0) it is square and at five underdetermined, so the
kernel-avoidance form is specific to three locations; the general mixed
sector needs polynomiality (the 14 Sep note's 3.5) or the presentation (9)
+ Z = 0 of the round-4 review.

## 6. What is NOT shown

- No uniform statement.  Every EMPTY is a char-0 msolve unit ideal for one
  fixed profile system at one d (no cofactor certificate); every gcd = const
  is for one explicit polynomial pair; the same-side positivity is sampled at
  a few real points per profile, not proved.
- L_norm (root coordinates) timed out at 300 s for 13 profiles: the
  budget-infeasible d = 5, m != 0 profiles H31_J1s and H22_J1s (P_norm
  EMPTY in seconds), d6 m0 H2_J1s1s (EMPTY in 441 s with 8 threads, the
  `L_norm_600` entry; the 14 Sep record has its a-formulation EMPTY in 187 s),
  d6 m0 H21_J1s and nine d7 m0 k = 2 profiles with a multiple contact
  (P_norm TIMEOUT 600 s as well).  Every one of them is EMPTY in the
  alpha_1 = 1 formulation L_fam (at most 14 s), which is the same local
  stage with N_T eliminated and b free; the two formulations were checked
  to agree on the 84 profiles where both finished.  So the local-stage
  verdict rests on L_fam for those 13, on both formulations elsewhere.
- P0_norm (polynomiality with theta free) timed out at 300 s on 6 of the
  22 d = 5, m != 0 profiles and on the heavy m = 0 profiles (section 3.2);
  "polynomiality alone kills Sigma" is therefore established only where
  P0_norm finished.
- The m = 0 stratum was not analysed on the same-side locus (the r5 m = 0
  mechanism is the Z' integral, not the pole-basis positivity; at three
  locations Z' has deg L in {1, 2, 3} free coefficients and the moment
  conditions Z(beta_j) = 0 were not turned into a Gram statement here).
- Stage P is not proved equivalent to E = 0; F is EMPTY for every profile
  in the 14 Sep record and for the d = 3, 4 (m != 0) and d = 5, 6 (m = 0)
  profiles run here, which is the actual fixed-profile decision.
- Nothing here touches bc != 0, four or more locations, or the all-contact /
  all-noncontact divisors.

## 7. Transcripts, checker, prediction record

Directory `controller-uniform/cas-pipeline/t9-mixed-three/`:
`results.json` (per profile: k, H, J, budget flags, t, u, s, and for each
stage run -- L_norm, P_norm, L_relaxed, F, L0_norm, P0_norm, L_fam, L0_fam,
L_norm_600 -- the verdict, seconds, nvars, ngens and the sha256 of the
msolve input), `rerun_d6_H2_J1s1s.json`, the msolve inputs
`<tag>_{Ln,L0n,P0n,Pn,Lr,F,famL,famL0,Ln600}.ms` with their `.msout.txt`
(an empty output file is a timeout) for the d = 3 (m != 0) and d = 5 (m = 0)
profiles and the L_fam / P_norm / 600 s transcripts of the 13 L_norm
timeouts (the other inputs, about 950 files, are not committed; every one
is regenerable from the library and hash-recorded), `family.json` (per
profile: the rows of G, D2, R or the minors/Q/R at m = 0, gcd, zeros with
configuration, theta^2, b, sign changes).  All inputs are regenerable byte
for byte by `t9_mixed_three_location_lib.system` / `family`; the drivers are
`t9_mixed_three_location_run.py` (pass 1: L_norm, P_norm on L_norm
timeouts, L_relaxed, F), `t9_mixed_three_location_run2.py` (pass 2: L0_norm,
P0_norm; stopped after 73 of 97 profiles, section 3.2),
`t9_mixed_three_location_run3.py` (pass 3: L_fam, L0_fam, complete) and
`t9_mixed_three_location_family.py` (complete); the three JSON outputs were
merged into `results.json`.  Local caps: 300 s
(L_norm, L0_norm), 600 s (P_norm, P0_norm), 60 s (L_relaxed), 120 s (F);
nothing was sent to a cluster; no mod-p fallback was used.

`check_t9_mixed_three_location.py` (about 45 s; SymPy 1.14, msolve 0.10.1):
(1) for six profiles (three per stratum) with random rational roots and b,
the local T of (1) is checked against its definition (T - Phi regular to the
contact order, residue 1 / 0 at simple-A / regular roots, proper, m = q(0)),
the residue identity (2.4) of r5 is recomputed with SymPy residues, and at
m != 0 the N_T agrees with the 14 Sep linear-system construction once m :=
q(0) is substituted; (2) the 14 Sep stage L at m != 0 has m free and no
q'(0) = 0, the normalized system has neither defect; (3) the equation
excess of section 1 for all 97 profiles and the profile count; (4)
`results.json` audit (L_norm EMPTY or TIMEOUT-with-P_norm-EMPTY only; F and
P0 never nonempty; L0 never INFINITE; agreement with the 14 Sep record on F
and on the relaxed L where both finished; relaxed L never EMPTY at d = 3, 4
for profiles with a simple-A root); (5) nine small systems (L_norm, L0_norm,
P0_norm) regenerated, hash-compared with the record and replayed by msolve
where the recorded time is under 3 s; (6) the d = 3 families recomputed:
D2 and R agree with `family.json`, gcd = 1, q'(0) = 0 on the family, the
exact values theta = 7, b = -6 on s^2 - s - 1 and theta = 2, b = 49/6 on
3s^2 + 2s + 2, no same-side real zero and a constant gcd in every m != 0
profile of `family.json`, and the existence of real zeros.  The oracles
independent of this note are the definition of T (principal parts of Phi,
typed from the reviewed contact lemma), SymPy's residues, and msolve as the
engine for the emptiness verdicts.

Predictions made before the runs: (i) with m = q(0) and q'(0) = 0 imposed,
every three-location local system is EMPTY (count: overdetermined by one) --
matched in every finished case; (ii) the relaxed systems reproduce the 14
Sep INFINITE verdicts at m != 0 -- matched where finished; (iii) D2 = 0 has
admissible solutions, so the origin data alone do not exclude three
locations -- matched, and the existence of REAL admissible zeros with
integer residues (theta = 7, 2 at d = 3) was not predicted; (iv) the r5
positivity extends to same-side (1,2) configurations -- matched at the
sampled points; for (2,1) it was expected to extend too and does not,
while D2 still has no same-side zero there (not predicted, unexplained);
(v) polynomiality alone (P0, theta free) was expected to be EMPTY as in the
14 Sep relaxed cascade -- see section 3 for the outcome.  No computation was
rerun with changed hypotheses after a failed prediction.
