# Characteristic-p obstructions in the rings A_e of row F25 for e = 3, 4

**Author-only.** Not reviewed, no proof-graph node, no restriction-library row.

## Conclusion

- The mod-2 obstruction of Wright's ring (row C22, Theorem A) is not a mechanism
  attached to primes p | e. The exponent e cancels from the Jacobian of graded
  components over Z (eq. 7). The direct analogue T1 of Wright's normal form at
  e = 3 shows no contradiction mod 3 in its top 36 weights but a contradiction
  mod 5 in its top 9 weights. The direct analogue U90 at e = 4 is contradictory
  mod 2, 5 and 7.
- H itself is not refuted. No Keller pair modulo a prime p | e was found in any
  analogous normal form. Literal H holds (all b-degrees) for 4 of the 5 types at
  e = 4 that are non-degenerate mod 2 and for 1 of the 3 types at e = 3 that are
  non-degenerate mod 3. It is open for T1 and T3 (e = 3) and for (5,4)a (e = 4).
- The e = 2 obstruction is the integer identity 2([b^2]Q - [a^2 b^2]Q) = 3 (eq. 13).
- Fibre degrees with independent a-leading forms force one of the minimal types
  (eq. 16, proved).
- Next unproved implication: every Keller pair in A_e (e = 3, 4) has independent
  a-leading forms after an automorphism of A_e (Section 7). Without it the
  type-wise exclusions below remove no counterexample.
- Win gate: no progress. The p | e mechanism does not generalize, but literal H
  is not refuted, so no bridge is decisively falsified. The exclusions are
  consumers of a missing normal-form producer. BEFORE = AFTER for the surviving
  class.

## 1. Question

Row F25 for q = x: K a field, e >= 2,

    (1)  A_e = { f in K[x,y] : f(1/t, t^e + w t^(e+1)) in K[t,w] }
             = K[y, xy, ..., x^e y, w],   w = x^(e+1) y - x.

H: for every e >= 2 the Keller system for pairs in A_e in the analogue of
Wright's normal form has no solution over a field of characteristic p | e.
First unproved cases: e = 3, p = 3 and e = 4, p = 2.

The boundary polynomial q is normalized as follows. Write
y = sum_{k=1..e} alpha_k t^k + w t^(e+1) with t = 1/x. The residue functional of
row C22 forces alpha_1 = 0 (proved there for e = 2, not checked here for e >= 3).
Under x -> x + c (`small_checks.log`)

    (2)  e = 3: (alpha_2, alpha_3) -> (alpha_2, alpha_3 + 2c alpha_2),
         e = 4: (alpha_2, alpha_3, alpha_4)
                -> (alpha_2, alpha_3 + 2c alpha_2, alpha_4 + 3c alpha_3 + 3c^2 alpha_2).

With scaling of x and y the classes over C are q in {x, x^2} for e = 3 and
q in {x, x^2, x^3, x^3 + x} for e = 4. All computations below use q = x, the ring
with Wright's generators.

## 2. Second chart and graded Keller system

Let Z = a^e b and

    (3)  h = 1 + a^e (Z-1)^(e-1),   x = a/h,   y = (b + (Z-1)^e) h^e.

This is the chart gamma^*(x,y) for gamma = exp(-D), D = w^e d/dz, z = x^e y
(gamma: z -> z - w^e). Exactly over Q, F_2, F_3 and F_5 for e = 2, 3, 4
(`structure.log`):

    (4)  dx ^ dy = h^(e-1) da ^ db,
    (5)  A_e = K[b, ab, ..., a^e b, a^(e+1) b - a]   (both inclusions).

For e = 2 this is the chart (v,r) = -(a,b) of row F25. The torus weight
wt a = 1, wt b = -e grades A_e with components

    (6)  (A_e)_m = a^m (Z-1)^m K[Z]  (m > 0),    (A_e)_m = a^m Z^ceil(-m/e) K[Z]  (m <= 0).

The fibre degree of a pair is its a-degree, and a^m Z^k has a-degree m + e k.
For P = sum_m a^m F_m(Z) and Q = sum_n a^n G_n(Z), over Z,

    (7)  J_{a,b}(a^m F, a^n G) = a^(m+n+e-1) (m F G' - n F' G).

The terms e a^(m+n+2e-1) b F' G' from d_a Z = e a^(e-1) b cancel, so e enters
(7) nowhere. With J_{x,y}(P,Q) = kappa, (4) gives J_{a,b}(P,Q) = kappa h^(e-1).
By weight s:

    (8)  (E_s)  sum_{m+n = s-e+1} (m F_m G_n' - n F_m' G_n)
                = kappa C(e-1, s/e) (Z-1)^((s/e)(e-1))   if e | s and 0 <= s <= e(e-1),  else 0.

This is the one-variable analogue of the system (I), (II) of row C22. Over F_p
it is the reduction of an integer system. The prime p meets e only through the
integers m, n, M, N, C(e-1, k) and the exponents ceil(-m/e) of (6).

**Non-degenerate normal forms.** Let M, N be the top weights of P, Q. The pair
is non-degenerate if the weight M + N + e - 1 part of J_{a,b}(P,Q) does not
cancel. That weight is then the top weight e(e-1) of h^(e-1), so M + N = (e-1)^2 and

    (9)  M F_M G_N' - N F_M' G_N = kappa (Z-1)^((e-1)^2).

With F_M = (Z-1)^M f and G_N = (Z-1)^N g this is M f g' - N f' g = kappa. The
solutions of least degree are

    (10)  type a: F_M = (Z-1)^M,       G_N = (Z-1)^N (Z+c),  kappa = M,
                  fibre degrees (m_P, m_Q) = ((e+1)M, (e+1)N + e),
          type b: F_M = (Z-1)^M (Z+c), G_N = -(Z-1)^N,       kappa = N,
                  fibre degrees ((e+1)M + e, (e+1)N).

The modulus c is removed by Q -> Q + const (N = 0), by P -> P - c Q^(M/N)
(N | M) or by Q -> Q - cP (M = N). It is a genuine modulus only for (7,2)a and
(5,4)a at e = 4. Wright's normal form is the unique type for e = 2, namely
(1,0)a with fibre degrees (3,2). Its direct analogue is ((e-1)^2, 0)a with
G_0 = Z and m_Q = e. A type with p | kappa degenerates mod p.

| e | type (M,N) | name | fibre degrees | kappa | degenerate mod |
|---|---|---|---|---|---|
| 2 | (1,0)a | W2 | (3,2) | 1 | none |
| 3 | (4,0)a | T1 | (16,3) | 4 | 2 |
| 3 | (3,1)a | T2a | (12,7) | 3 | 3 |
| 3 | (3,1)b | T2b | (15,4) | 1 | none |
| 3 | (2,2)a | T3 | (8,11) | 2 | 2 |
| 4 | (9,0)a | U90 | (45,4) | 9 | 3 |
| 4 | (8,1)a, (7,2)b, (6,3)a, (5,4)b | | (40,9), (39,10), (30,19), (29,20) | 8, 2, 6, 4 | 2 |
| 4 | (8,1)b | U81b | (44,5) | 1 | none |
| 4 | (7,2)a | U72a | (35,14) | 7 | 7 |
| 4 | (6,3)b | U63b | (34,15) | 3 | 3 |
| 4 | (5,4)a | U54a | (25,24) | 5 | 5 |

Types with M < N are these with P and Q exchanged.

## 3. Top-local test

The equations E_s with s >= M + N + e - 1 - K involve only F_m, G_n with
m >= M - K and n >= N - K. By (6) and the fibre degrees these have Z-degree at
most (m_P - m)/e and (m_Q - n)/e, whatever the b-degrees. If these equations
have no common zero over the algebraic closure of F_p, then

    (11)  no pair over any field of characteristic p has the given type
          and fibre degrees, for any b-degrees.

Two implementations decide this. `wsys.py` solves (8) downwards with exact linear
elimination and passes the remaining constraints to msolve. `indep_top.sage`
expands J_{a,b}(P,Q) - kappa h^(e-1) directly in K[a,b], with every coefficient an
unknown, membership in A_e by substitution, no use of (6) to (8) and no
elimination. Every unit ideal in the table below is confirmed by `indep_top.sage`.
Both are exact Groebner computations (msolve over F_p, Singular over Q).

## 4. The e = 2 obstruction

Write f_{m,k}, g_{n,k} for the coefficients of a^m Z^k = a^(m+2k) b^k in P, Q,
normalized as F_1 = Z - 1, G_0 = Z, kappa = 1. Over Z the low rows of (8) are
(`e2_mechanism.log`)

    (12)  E_1, Z^0:   g_{-1,1} = 0,
          E_0, Z^0:   g_{-2,1} = -1,
          E_0, Z^1:   f_{-1,1} = 3 g_{-2,1} - 2 g_{-2,2} + f_{0,1} g_{-1,1},
          E_-2, Z^1:  2 g_{-4,2} = f_{-1,1} g_{-2,1} - f_{-2,1} g_{-1,1}.

Substitution gives

    (13)  2 (g_{-4,2} - g_{-2,2}) = 3,   that is   2 ([b^2]Q - [a^2 b^2]Q) = 3.

By (6), fibre degrees (3,2) allow top weights at most (1,0), and kappa != 0
needs M + N >= 1. So (13) holds for every normalized Keller pair in A_2 with
fibre degrees (3,2). It has no solution in characteristic 2, and over a number
field [b^2]Q - [a^2 b^2]Q of the normalized pair has negative valuation at every
prime above 2. This is the characteristic-2 statement of row
C22 in three lines and without the hypothesis 2 deg_r P != 3 deg_r Q. The 2 is
the derivative of Z^2, the lowest admissible power in G_-4 by (6). Over F_3 and
F_5 the same normal form has solutions with b-degrees at most 4 (`verify_point.log`,
checked directly: J_{a,b}(P,Q) = h and P, Q in A_2).

## 5. Falsifier table

K is the number of top weights in (11). "excluded at K" means unit ideal at K,
hence no solution for any b-degree. "consistent to K" means no contradiction
through K weights, with larger windows undecided within 300 s. "(I)" marks
confirmation by `indep_top.sage`.

| e | type | p = 2 | p = 3 | p = 5 | p = 7 | p = 11, 13 | Q |
|---|---|---|---|---|---|---|---|
| 2 | W2 | excluded at 4 (I) | consistent to 12, solution exists | consistent to 12, solution exists | consistent to 20 | 11: consistent to 22 | consistent at 8 |
| 3 | T1 | degenerate | **consistent to 36** | **excluded at 9 (I)** | consistent to 20 | 11: to 16, 13: to 20 | consistent at 9 |
| 3 | T2b | consistent to 60, no constraint | excluded at 6 (I) | consistent to 12 | consistent to 12 | 11: to 12 | consistent at 8 |
| 3 | T3 | degenerate | consistent to 10 | consistent to 5 | consistent to 5 | | |
| 4 | U90 | excluded at 28 (I) | degenerate | excluded at 4 (I) | excluded at 20 (I) | | |
| 4 | U81b | excluded at 4 (I) | consistent to 44 | consistent to 28 | consistent to 12 | 11: to 14 | consistent at 6 |
| 4 | U72a | excluded at 12 for all c (I) | c = 0: consistent to 8 | c = 0: consistent to 7 | degenerate | | |
| 4 | U63b | excluded at 8 (I) | degenerate | consistent to 8 | consistent to 8 | | consistent at 8 |
| 4 | U54a | c = 0, 1: consistent to 9 | c = 0: consistent to 7 | degenerate | c = 0: consistent to 7 | | |

Finite boxes for T1 (`batch_T1_mod3.log`, `batch_T1_contrast.log`): no solution
mod 3 for all b-degree pairs (D_P, D_Q) with D_P in {4, 8, ..., 24} and
D_Q <= 5. Mod 7 none either in every completed box, so boxes do not single out
p = 3. Mod 3 the T1 constraints at K = 7 reduce to t_2 = 0 and
t_3^2 + t_3 + 1 = (t_3 - 1)^2 = 0, a double root (`show_top.log`).

Intrinsic search in the original chart, any type, total degree <= D
(`intrinsic_search.log`): e = 2, p = 2, D <= 6 has no Keller pair. e = 2, p = 3,
D = 5 has Keller pairs, such as (y, w) of (15).

## 6. Facts about p | e and p | e + 1 (proved)

    (14)  If p | e, no f in A_e (x) F_p has d_x f in F_p^*. So y has no Keller mate in A_e (x) F_p.

*Proof.* If d_x f = c then f = c x + g(x^p, y). The monomial x^(pi) y^j becomes
t^(ej - pi) (1 + wt)^j, a sum of t^N w^m with N - m = ej - pi = 0 mod p. The
monomial c x = c t^(-1) has N - m = -1. So the coefficient of t^(-1) in f is c,
and f in K[t,w] forces c = 0.

For p not dividing e, mates of y exist in low degree for e = 2 (p = 3, 5, 7),
e = 3 (p = 2, 5, 7) and e = 4 (p = 3, 5) (`small_checks.log`, degree <= 3e + 6).
Over Q none exists, by the argument of (14) with g in K[y].

    (15)  If p | e + 1, then J_{x,y}(y, w) = 1 - (e+1) x^e y = 1 in A_e (x) F_p.

The map (y, w) is not injective, since x^(e+1) - x = 1 has e + 1 distinct roots
over the closure of F_p (`small_checks.log` for (e,p) = (2,3), (3,2), (4,5)).

Statement (14) is the only property found that singles out p | e. It concerns
pairs containing y, which are not of the types in Section 2.

## 7. Verdict on H and what remains

H as a mechanism tied to p | e fails. The primes with a top-local
contradiction are 2 (W2), 5 (T1), 3 (T2b), 2, 5 and 7 (U90) and 2 (U81b, U72a,
U63b). At e = 3 the prime 3 obstructs T2b but not T1 within 36 weights, while 5
obstructs T1 within 9. At e = 4 the prime 2 obstructs four of five types, which
agrees with H, but the direct analogue U90 is obstructed by 5 and 7 as well. By
(8) a prime acts only through the integer coefficients of the recursion, as the
2 in (13) does.

Literal H:

- e = 4, p = 2: proved via (11) for U90, U81b, U63b and U72a (every c), open for
  U54a. The four types with even kappa are outside the question.
- e = 3, p = 3: proved for T2b, open for T1 and T3. T1 mod 3 has no contradiction
  in 36 weights and no solution in the finite boxes.

Open beyond these types:

1. normal forms with non-minimal top components in (9), and the degenerate case
   M + N > (e-1)^2 with dependent leading forms,
2. the classes q != x of (2),
3. a p-adic lifting step analogous to (U2) of
   [new-routes](../series-a-normalizer-20261111/new-routes-20261223/result.md),
   which alone turns non-integrality at p into a contradiction,
4. the reduction of a general counterexample to row F25 with e >= 3.

**Fibre degrees decide the type (proved, over C).** Comparing a-degrees in
J_{a,b}(P,Q) = kappa h^(e-1),

    (16)  m_P + m_Q >= e^2 (e-1) + 1,

with equality iff the a-leading forms of P and Q have nonzero Jacobian, that is,
are algebraically independent. Assume equality. By (6), M <= m_P/(e+1) and N <= m_Q/(e+1), so
M + N <= (e-1)^2 + 1 - 1/(e+1), hence M + N <= (e-1)^2. The top weight e(e-1) of
h^(e-1) needs M + N >= (e-1)^2. So M + N = (e-1)^2 and the pair is
non-degenerate. The a-degrees of the top components then give
(e+1)(e-1)^2 + e (deg f + deg g) <= e^2 (e-1) + 1, that is deg f + deg g <= 1,
and kappa != 0 leaves exactly the types (10). For e = 2 equality is the
hypothesis "cubic and quadratic along the fibres" of row C22.

**Next unproved implication.** Every Keller pair in A_e (e = 3, 4, q = x)
attains equality in (16) after an automorphism of A_e. Without it the exclusions
in Section 5 restrict nothing. For e = 2 this input comes from the series A
boundary data of row C22.

Runs not done (estimates from measured growth on this Mac):

- `sage deep1.sage T1 3 4 0 '(Z-1)^4' Z 16 3 3 44 3600` decides T1 mod 3 at K = 44.
  K = 36 took 109 s, K = 40 exceeded 300 s, so K = 44 needs one hour or more,
  with no indication of a contradiction.
- `sage indep_top.sage U54ac 4 5 4 '(Z-1)^5' '(Z-1)^4*(Z+c)' 25 24 2 8` with a
  longer msolve limit decides (5,4)a mod 2 at K = 8 for every c. It timed out at
  280 s.

Searched before claiming: `docs/restriction-library.md` (rows F1, F25, C1, C2,
C9, C12, C17, C22, C24, C25, B20, B21), both proof graphs and the idea reservoir.
None records a characteristic-p obstruction for e >= 3.

## 8. Files

| File | Content |
|---|---|
| `structure.sage`, `structure.log` | basis of A_e, LND D, chart (3), volume (4), ring equality (5), weight formula (7) |
| `small_checks.sage`, `small_checks.log` | translation (2), (15), mates of y for (14) |
| `wsys.py` | graded solver for (8), elimination, msolve and Singular deciders |
| `run_control.sage`, `run_control.log` | e = 2 control in finite boxes |
| `verify_point.sage`, `verify_point.log` | explicit Keller pairs mod 3 and mod 5 in W2 |
| `e2_mechanism.sage`, `e2_mechanism.log` | equations (12) over Z |
| `toplocal1.sage`, `run_toplocal.sh`, `run_contrast2.sh`, `run_scan.sh`, `cases_*.txt` | top-local test (11) per case |
| `toplocal.log`, `contrast2.log`, `scan.log` | top-local results mod p |
| `toplocal_qq.sage`, `run_qq.sh`, `toplocal_qq.log` | top-local results over Q |
| `deep1.sage`, `deep_T1_p3_K*.log` | T1 mod 3 at K = 32, 36, 40 |
| `indep_top.sage`, `run_indep.sh`, `run_indep_c.sh` | independent oracle |
| `indep_top.log`, `indep_c.log`, `indep_U90.log`, `indep_T1.log` | oracle results |
| `batch.sage`, `batch_T1_mod3.log`, `batch_T1_contrast.log` | T1 finite boxes |
| `show_top.sage`, `show_top2.sage`, `show_top*.log` | explicit top components and constraints |
| `intrinsic_search.sage`, `intrinsic_search.log` | type-free search in the original chart |
