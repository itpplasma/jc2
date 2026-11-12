# GGV's second branch (mu3 != 0): reduced form, a corrected initial condition, and the cases n <= 4

2026-11-11. Independent [proof review](review-proof.md): REPAIR; its repairs are not
yet applied to this text. The computation review did not finish (its scripts
`review_computation_*` are kept, without a report). Scripts and logs: section 10.

## Verdict

1. **GGV's printed third initial condition is wrong (PROVED, section 3).**
   Guccione, Guccione and Valqui (arXiv:1310.8249v3, (3.9)) print
   mu3 A''(0) = -6 mu1 - 2 mu3 q1''(0). Their own formulas (3.5) and (3.6)
   give mu3 A''(0) = -6 mu1 instead, and so do the four coefficient
   equations of the Jacobian. For mu3 != 0 this condition already follows
   from (3.8) at order y^2, so q1''(0) is a free parameter.
2. **Consequence for the recorded kind-S computations (REFUTED-BRIDGE).**
   `../series-a-normalizer-20261111/kindS_weighted.py` and `kindS.sage`
   impose q1''(0) = 0 (taken from the printed condition). Their conditions
   are exactly the present ones restricted to the slice q1''(0) = 0
   (`compare_old.log`, n <= 4). The statements "every kind-S solution has
   mu1 = 0, exactly for n <= 3, modulo p for n = 4" (scope notes, section 6,
   item 3) were therefore proved only on that slice. Kind T (mu3 = 0) is
   not affected, because the extra term carries the factor mu3.
3. **Decided with q1''(0) free.**
   - n = 1, 2: no polynomial solution of kind S has mu1 != 0, hence none
     has mu0 != 0. COMPUTED, exact over Q in two independent
     formulations.
   - n = 3: the same holds modulo two primes; n = 4: modulo one prime in
     the log (two further identical runs, at other primes, gave the same
     result but are not in the log, because reruns under heavy machine load
     timed out). This is evidence only (CONJECTURE).
   - n = 5: no computation finished within two minutes.
4. **Reduced form (PROVED for all n, Theorem 1).** Kind S is one first-order
   equation (S) for two polynomials A, q of degrees 2n+2 and n+1, with four
   initial conditions. It has an exact-derivative form and a heat-flow
   form. The symmetric-part/shear decomposition of the geometric note
   carries over verbatim over C[y, 1/y]. Here, however, the symmetric part
   has a pole along y = 0, so its Theorem 2 (the symmetric map) has no
   kind-S analogue.
5. **Pattern.** For every n <= 3 the complete solution set consists of two
   degenerate families, both with mu1 = mu0 = 0: L (P = x Q) and, for
   n >= 2, C (q = mu3 + c y^3, A = -q^2/4). This is exact for n <= 2 and
   holds modulo p for n = 3; for n = 4 the locus mu1 = 0 modulo p is again
   L and C. Both families are solutions for every n
   (PROVED). There is no analogue of the kind-T relaxation (III) and of its
   bound |g'(0)| > sqrt(3)/2 (section 7). The remaining statement is
   Conjecture S: for every n the solutions are exactly L and C.
6. **Lifting criterion (PROVED, Proposition L).** Two modulo-p facts plus
   two exact local lengths over Q would turn the modular result into a
   proof. For n = 3 the conditions hold at the point of C; at the point of
   L one exact number is missing (a local ring of length 372 modulo p,
   whose length over Q could not be computed within the time limit).
7. **No all-n argument.** What is proved for every n is the reduced form, the
   two families and a first-order degeneracy along L (Proposition 3). The
   degeneracy is why weighted reduction modulo p does not lift directly.

**Win gate.** Not met by a new restriction: no new class of hypothetical
counterexamples is removed. The decisive item is a refutation. The
published initial condition (3.9) of GGV is wrong, and with it the scope of
the recorded exact kind-S exclusion for n = 3. That item shrinks what is
proved.

## BEFORE / AFTER

The class concerned consists of hypothetical counterexamples in the second
branch (mu3 != 0) of the GGV normal form (record GGV17-T812). These exist
only if the minimal degree gcd over all counterexamples is 16, and they
have degree parameter n = GGV's j, that is, deg q1 = n+1 and degrees
16(3n+1, 2n+1).

| | proved | modulo p only |
|---|---|---|
| BEFORE (series-A scope notes, section 6; GGV report n <= 3 without certificates) | n <= 3 | n = 4 |
| AFTER (q1''(0) free) | n <= 2 | n = 3, 4 (n = 3: one local length over Q short of a proof) |

Kind T (mu3 = mu1 = 0, the series-A system) is unchanged: n <= 7 excluded
(reviewed for n <= 7 as recorded in row C22).

## 1. Setting

GGV 2013 (arXiv:1310.8249v3) write

    P = x^3 y + x^2 p2 + x p1 + p0,   Q = x^2 y + x q + q0      (q = their q1),

with p2, p1, p0, q, q0 polynomials in y, and require

    [P, Q] = P_x Q_y - P_y Q_x = j := x^4 y + mu3 x^3 + mu2 x^2 + mu1 x + mu0.

The normal form gives q(0) = p2(0) = mu3, and replacing P by P - p2'(0) Q
gives p2'(0) = 0. Their Theorem 2 (record GGV13-T2) states that the minimal
gcd over all counterexamples is 16 if and only if such a polynomial
solution with mu0 != 0 exists. Kind S means mu3 != 0, and the degree
parameter n means deg q <= n+1.

For computations the torus normalises mu3 = 2. The remaining scaling
y -> t y makes every condition weighted homogeneous, with weight 1 for mu2,
2 for mu1, k for a_k and k for c_k. Here a_k and c_k are the coefficients of
y^k in A and q.

## 2. Theorem 1 (reduced form). PROVED

Let mu3 != 0 and put

    A := y p1 - q p2 + (3/4) q^2,
    F(p, y) := y^3 j(-p/y) = p^4 - mu3 p^3 + mu2 y p^2 - mu1 y^2 p + mu0 y^3.

**(a)** A normal-form solution exists if and only if there are polynomials
q, A with

    (S)   2 y A A' - 3 A^2 + (A/2) F_pp(q/2, y) = 3 F(q/2, y),

and with q(0) = mu3, q'(0) = 0, A(0) = -mu3^2/4, A'(0) = mu2. Here ' is
d/dy and F_pp(p, y) = 12 p^2 - 6 mu3 p + 2 mu2 y. The value q''(0) is free.

**(b)** At order y^2, (S) gives mu3 A''(0) = -6 mu1, which is the
polynomiality condition of p0. At order y^3 it gives
mu0 mu3 + mu1 mu2 = 0, the residue relation of the scope notes. Given q,
mu and a3, (S) determines a_k for k >= 4 linearly, with coefficient
-(k-3) mu3^2/2.

**(c)** (S) equals -(1/2) times GGV's (3.8). Two equivalent forms are

    y^4 (A^2/y^3)' = 3 F - (A/2) F_pp,
    3 exp(-(A/6) d_p^2) F (p, y) = 2 A y^2 (A/y)'    at p = q/2.

The first shows the residue relation as the vanishing residue at y = 0 of
the right side divided by y^4.

**(d) Symmetric part and shear.** Put w = x + q/(2y), so that s := q/(2y)
lies in C[y, 1/y]. Then

    P = w (y w^2 + A/y) + alpha + m Q,   m = p2/y - 3q/(2y),

for some alpha in C[y, 1/y]. The bracket of the first term with Q is even
in w, and the bracket of alpha + m Q with Q is odd in w (Theorem 1 of the
geometric note, which needs no polynomiality). In the coordinates (y, w)
the even part of [P, Q] = j consists of two equations:

    U V = -j(-s),
    2 y U' - U + 3 y V = -j''(-s)/2,

with U = A/y and V = -(q0 - q^2/(4y))'. Eliminating V gives (S). The odd
part is 2 y^2 m' = 2q - mu3 together with one equation for alpha'.

**(e) Degrees.** deg A <= 2 deg q. A polynomial solution with deg q <= n+1
is the same as a_k = 0 for 2n+3 <= k <= 4n+4. These are 2n+2 weighted
homogeneous conditions, of weights 2n+3, ..., 4n+4, in the n+3 unknowns
mu2, mu1, a3, c2, ..., c_(n+1).

*Proof.*

- **The four equations.** The coefficients of x^3, ..., x^0 of [P,Q] - j
  are GGV's four equations (`reduce_verify.log`, part (a)):
      (J3) 3yq' + 2p2 - q - 2yp2' = mu3,
      (J2) 3yq0' + 2p2q' - p2'q + p1 - 2yp1' = mu2,
      (J1) 2p2q0' + p1q' - p1'q - 2yp0' = mu1,
      (J0) p1q0' - p0'q = mu0.
- **Change of basis.** With x = w - s, the cubic polynomial [P,Q] - j in x
  has coefficients in the basis x^k and in the basis w^k that differ by an
  invertible triangular transformation over C[y, 1/y], whose top entry is 1.
  So (J3), (J2), (J1) are together equivalent to the w^3, w^2 and w^1
  equations. Given these, (J0) is equivalent to the w^0 equation.
- **Decomposition.** The identities in (d) are exact (part (b) of the log).
  The combination 3y (w^0 equation) - U (w^2 equation) equals -(S)/y^2.
  Since U != 0 (because A(0) != 0), the w^0 equation is equivalent to (S)
  once the w^2 equation holds.
- **Equivalence.** Hence, for Laurent polynomials, [P,Q] = j holds if and
  only if (J3), (J2), (J1) and (S) hold.
- **Polynomiality.** Take q and A to be polynomials.
  - (J3) at order y^1 reads -2 q'(0) = 0. It then determines p2 up to
    p2'(0), with p2(0) = (mu3 + q(0))/2.
  - p1 = (A + q p2 - (3/4) q^2)/y is a polynomial if and only if
    A(0) = -mu3^2/4.
  - (J2) gives q0' = N2/(3y) with N2(0) = mu2 - A'(0).
  - (J1) gives p0' = N1/(2y) with N1(0) = -(mu3 a2 + 3 mu1)/3. This
    vanishes by (S) at order y^2, since mu3 != 0.

  All these values are independent of p2'(0) and of q''(0) (part (c)). The
  order-by-order agreement of (J0) and (S) is checked independently up to
  a7 (part (e)).
- **Degrees.** If deg A = D > 2 deg q, then (S) has top term
  (2D - 3) a_D^2 y^(2D), a contradiction.

QED.

## 3. The third condition of (3.9). PROVED

GGV write q1 = mu3 + y^2 F' (their F, with F(0) = 0) and give, on pp. 6-7,

    q0' = [-2p1 + 2mu2 + 2mu3 F + 4y p1' - ...]/(6y),
    p0' = [y p1 (2F' + yF'') - mu1 - p1' (mu3 + y^2 F') + (2mu3 + y(2F + 3yF')) q0']/(2y).

The steps are as follows.

1. From (3.5), q0'(0) = (p1'(0) + mu3 F'(0))/3.
2. The numerator of (3.6) at y = 0 is
   -mu1 - mu3 p1'(0) + 2 mu3 q0'(0) = -mu1 - (mu3/3) p1'(0) + (2/3) mu3^2 F'(0).
3. Their expression of A gives A''(0)/2 = p1'(0) - 2 mu3 F'(0).
4. Hence the numerator equals -mu1 - mu3 A''(0)/6. The polynomiality of p0
   is therefore exactly mu3 A''(0) = -6 mu1.

The printed condition differs from this by 2 mu3 q1''(0) = 4 mu3 F'(0), so
the two agree only on the slice q1''(0) = 0. The same result follows
independently from the four equations (`reduce_verify.log`, part (c): the
condition contains no q''(0)).

GGV 2013, section 3.5, describe their computations for deg q1 = 2, 3, 4
only as using "all mu_i and all coefficients as unknowns". Whether those
computations used the printed condition is not stated.

## 4. Solutions with mu1 = 0, and degeneracy along them

**Proposition 2 (PROVED, `reduce_verify.log` part (f)).**

- (L) For every n >= 1 and every mu2: q = mu3, A = -mu3^2/4 + mu2 y,
  mu1 = 0. This is P = x Q with Q = x^2 y + mu3 x + mu2 and
  j = x^2 (x^2 y + mu3 x + mu2).
- (C) For every n >= 2: mu2 = mu1 = mu0 = 0, q = mu3 + c y^3, A = -q^2/4.
  With mu2 = mu1 = mu0 = 0 and A = -q^2/4, (S) reads
  q^3 (y q' - 3(q - mu3))/4 = 0. For mu3 = 2 an explicit pair is

      Q = x^2 y + x(2 + c y^3) + c y^2 + c^2 y^5/5,
      P = x^3 y + x^2(2 + 2c y^3) + x(2c y^2 + c^2 y^5) + c^2 y^4/2 + c^3 y^7/7,

  with [P, Q] = x^3 (x y + 2).

Both families have mu0 = 0, so neither is relevant for a Keller pair. In
the normalisation mu3 = 2 they are the weighted lines
L = {mu1 = a3 = c_i = 0} and C = {mu1 = mu2 = 0, c_i = 0 (i != 3), a3 = -c3},
through the points z0 = (mu2 = 1, all else 0) and
zeta = (c3 = 1, a3 = -1, all else 0).

**Proposition 3 (PROVED, part (g)).** Linearise (S) at a point of L with
mu2 != 0.

- The derivative with respect to q vanishes identically.
- dA = -(3 dmu1/mu3) y^2 solves the linearised equation exactly.
- The linear operator is
  L(alpha) = -(mu3^2/2) y alpha' + 2 mu2 y^2 alpha' + (3/2) mu3^2 alpha - 3 mu2 y alpha.
  Its homogeneous solution y^3 (mu3^2/2 - 2 mu2 y)^(-3/2) is not a
  polynomial.

So for every n the Jacobian matrix of the 2n+2 conditions at z0 has
rank 1, with only a3 entering linearly. The solution scheme is far from
reduced at z0. Its local length there is 12 and 68 for n = 1 and 2 (exact
over Q) and 372 for n = 3 (modulo p) (`kindS_lift.log`, step Z).

## 5. Decided cases

Unknowns are mu2, mu1, a3, c2, ..., c_(n+1), with q1''(0) = 2 c2 free.
"Chart" means mu1 = 1. In weighted-homogeneous terms, the chart ideal is the
unit ideal if and only if mu1^N lies in the ideal I of the conditions for
some N, that is, if and only if there is no solution with mu1 != 0.

| n | conditions / unknowns | computation | status |
|---|---|---|---|
| 1 | 4 / 4 | mu1^6 in I (Singular std, Q); chart: unit ideal over Q in the expanded and in the quadratic form | COMPUTED (exact over Q) |
| 2 | 6 / 5 | mu1^12 in I (Q); chart unit over Q, both forms; solution set L and C (minimal primes over Q) | COMPUTED (exact over Q) |
| 3 | 8 / 6 | mu1^19 in I mod p1; chart unit mod p1 (Singular, msolve, quadratic form) and mod p (Singular, msolve); minimal primes of I + (mu1) mod p are L and C | CONJECTURE (modulo p only); no exact run finished in 110 s |
| 4 | 10 / 7 | chart unit mod p2 (quadratic form, msolve, 55 s with 24 threads); minimal primes of I + (mu1) mod p are L and C; the runs mod p1 and p timed out under machine load (load average 50 to 118 on 32 cores) | CONJECTURE (modulo p only) |
| 5 | 12 / 8 | quadratic form mod p, msolve with 28 threads: no result in 115 s | OPEN |

The primes are p = 536870909, p1 = 1073741827 and p2 = 2147483629.

- **Two formulations.** The "quadratic form" keeps a3, ..., a_(2n+2) as
  unknowns (`kindS_quadratic.py`) and uses the coefficients of y^4 to
  y^(4n+4) of (S). It is equivalent to the expanded form (`kindS_conditions.py`),
  in which the a_k are eliminated linearly, with units 2(k-3).
- **Exactness over Q.** The runs over Q (Singular std, rational arithmetic)
  are exact.
- **Modulo-p results.** A unit ideal modulo p does not imply a unit ideal
  over Q. A solution over Q-bar with mu1 != 0 could reduce modulo p onto L
  or C (section 6).

On the old slice q1''(0) = 0, n = 4 took seconds modulo p
(`../series-a-normalizer-20261111/kindS_weighted.log`). With c2 free, the
expanded form did not finish for n = 4 within 110 s (`kindS_msolve.log`),
and only the quadratic form gets through.

## 6. Proposition L (lifting criterion). PROVED

Fix n >= 2 and a prime p that does not divide the denominators of the
conditions. Let I be generated by the integral conditions f_k, and I_p by
their reductions. Assume:

1. Over F_p-bar, every solution of I_p lies on L or C.
2. In the chart mu2 = 1 the point z0 is isolated modulo p, with local length
   m_p(z0). In the chart c3 = 1 the point zeta is isolated modulo p, with
   local length m_p(zeta).
3. Over Q, for some M, d(z0) := dim Q[u]/(I_(mu2=1) + m^(M+1)) >= m_p(z0)
   at z0 and d(zeta) >= m_p(zeta) at zeta. Here m is the maximal ideal of
   the point and u are the chart coordinates centred there.

Then every solution over Q-bar lies on L or C. In particular it has
mu1 = mu0 = 0.

*Proof.* Let z be a solution over a finite extension K of Q_p, z != 0.

- **Normalisation.** After a weighted rescaling (in a ramified extension if
  needed), z is integral and the minimum of v(z_i)/w_i is 0.
- **Reduction.** The reduction of z is a nonzero zero of I_p, so it lies on
  L or C by assumption 1. If it lies on L, mu2(z) is a unit. If it lies on
  C, c3(z) is a unit.
- **Chart.** Rescale by a unit so that this coordinate equals 1. Then z lies
  in the residue disc of z0 (chart mu2 = 1) or of zeta (chart c3 = 1); zeta
  is fixed by the residual mu_3. Call that point P and let m_p := m_p(P).
- **The ring B.** Let B = Z_p[[u]]/(f_k) in that chart, centred at P. Then
  B/pB = F_p[[u]]/(f_k mod p) has length m_p by assumption 2. So the maximal
  ideal of B/pB is nilpotent, B is p-adically complete, and by Nakayama B is
  a finite Z_p-module. In particular R := B tensor Q_p has dimension
  r <= m_p over Q_p.
- **Points.** Every solution over Q_p-bar in the residue disc defines a
  homomorphism from R to Q_p-bar, and different solutions define different
  maximal ideals. P itself, with u = 0, is one of them. Let e be the
  idempotent of R that is 0 at P and 1 at all other maximal ideals.
- **Lower bound at P.** R maps onto T := Q_p[u]/(f_k, m^(M+1)), a local
  algebra. The image of e is an idempotent of T with residue e(P) = 0, hence
  0. So R/eR maps onto T, and dim R/eR >= dim T = d(P) >= m_p by
  assumption 3. Dimension of a quotient by an ideal of Q-polynomials does
  not change under Q -> Q_p.
- **Conclusion.** Hence dim eR = r - dim R/eR <= m_p - m_p = 0, so e = 0
  and P is the only solution in the residue disc; the rescaled z is one of
  them. Thus z equals z0 or zeta up to the
  rescaling, and mu1(z) = 0.

Every solution over Q-bar embeds into some such K. QED

**Status** at p = 536870909 (`kindS_lift.log`, `kindS_mu1zero.log`,
`kindS_chart.log`, `kindS_msolve.log`):

- **n = 2.** All three assumptions hold: m_p(z0) = 68 equals the exact local
  length over Q; m_p(zeta) = 2 and d(zeta) = 2 at M = 4. This is a
  consistency check, since n = 2 is exact anyway.
- **n = 3, assumption 1.** It holds: the chart mu1 = 1 is the unit ideal
  modulo p (Singular and msolve, `kindS_chart.log`, `kindS_msolve.log`), so
  mu1 vanishes on every solution modulo p, and the minimal primes of
  I_p + (mu1) are those of L and C.
- **n = 3 at zeta.** m_p(zeta) = 4, and over Q d(zeta) = 4 at M = 4.
- **n = 3 at z0.** m_p(z0) = 372 (Mora's local standard basis with weights
  6, 2, 2, 3, 4 on a3, mu1, c2, c3, c4: 4 s). Over Q neither the local
  standard basis nor d(z0) for M = 12 finished in 110 s.

So n = 3 is reduced to one exact statement (OPEN):

    (Q3) the local ring at z0 of the n = 3 kind-S scheme over Q
         (chart mu2 = 1) has length 372.

By the proof above its length is at most 372, so (Q3) is equivalent to a
lower bound.

## 7. Pattern; why kind S has no analogue of (III)

**Observed for n <= 3 (exact for n <= 2, modulo p for n = 3).** The whole
solution set is L (n = 1), respectively L together with C (n = 2, 3). For
n = 4, modulo p2 no solution has mu1 != 0, and modulo p the locus mu1 = 0
is L together with C. The
local lengths at z0 are 12, 68 and 372; at zeta they are 2 and 4.

**Conjecture S (CONJECTURE).** For every n >= 2 the solutions over Q-bar of the kind-S
conditions (q1''(0) free) are exactly L and C. With Conjecture C of the
geometric note (or any proof of the series-A statement), this would make
the minimal gcd larger than 16.

**No relaxation of kind-T type (PROVED, elementary).** In kind T, j is even
in x. The even equations therefore see s = q/(2y) only through
g = y s^2, and relaxing g gives the square system (III), with finitely many
nontrivial solutions on which g'(0) can be measured. In kind S, j(x - h) is
odd-free for no h in C(y):

- the cubic term vanishes only for h = mu3/(4y);
- this shift leaves the linear coefficient
  (mu3^3 - 4 mu2 mu3 y + 8 mu1 y^2)/(8 y^2), which is not zero.

So the even equations of section 2(d) involve s itself, and no
reparametrisation by a rational function of s gives a relaxed square
system. The kind-S problem is overdetermined by n+1 (2n+2 conditions in
n+1 projective unknowns). The evidence therefore takes the form "only the
two degenerate families", not a numerical bound.

## 8. What is proved for all n, and where it stops

**Proved for every n.**

- Theorem 1: the reduced form and its equivalent forms.
- The correction of (3.9).
- Proposition 2: the families L and C.
- Proposition 3: the rank-1 degeneracy along L.
- Proposition L: the lifting criterion.

**Not proved for any n >= 3.** Conjecture S.

Proposition 3 is the reason a weighted reduction modulo p does not settle
any n by itself. Unlike in the kind-T check of `../all-n-geometric/`
(whose only solution modulo p was zero), here the solution scheme modulo p
contains the lines L and C with large multiplicity, and a characteristic-0
solution could hide there.

**Remaining statement.** Conjecture S, or at least: no solution of (S) with
the initial data of Theorem 1(a) has mu1 != 0.

## 9. Limits

- n = 3 and 4 are modular evidence only. For n = 3, Proposition L lacks the
  single exact number (Q3).
- The msolve results are Groebner bases modulo p without a certificate.
  Singular's std modulo p and over Q is exact arithmetic.
- GGV 2013, Theorem 2, and the normal form (q(0) = p2(0) = mu3, from the
  leading forms in GGV 2017, Proposition 8.11) are used as stated in the
  sources. In particular the normal form is not re-derived.
- Whether GGV's own reported computations used the misprinted condition is
  unknown.
- Records outside this folder still state the old scope and have not been
  edited: the scope notes, section 6, item 3, and the "n <= 3" wording that
  depends on it.

## 10. Files

| file | content |
|---|---|
| `reduce_verify.py`, `.log` | Theorem 1, the corrected third condition, Propositions 2 and 3 (sympy, exact) |
| `kindS_conditions.py`, `.log` | the 2n+2 weighted-homogeneous conditions with q1''(0) free (module; the log lists the sizes) |
| `compare_old.py`, `.log` | the old conditions are the present ones on the slice c2 = 0 |
| `kindS_member.py`, `.log` | smallest N with mu1^N in I (Singular, weighted std): n = 1, 2 over Q; n = 3 modulo p1; n = 3 over Q timed out |
| `kindS_chart.py`, `.log` | chart mu1 = 1, Singular: unit over Q for n = 1, 2; modulo p1 and p for n = 3; over Q n = 3 timed out |
| `kindS_msolve.py`, `.log` | chart mu1 = 1, msolve modulo p: n <= 3 unit; n = 4 timed out in this form |
| `kindS_quadratic.py`, `.log` | quadratic form, msolve modulo p: n = 2, 3 unit; n = 4 unit modulo p2, timed out modulo p1 and p under machine load; n = 5 timed out |
| `kindS_quadratic_Q.py`, `.log` | quadratic form over Q (Singular): unit for n = 1, 2; n = 3 timed out |
| `kindS_mu1zero.py`, `.log` | minimal primes of I + (mu1) and I + (mu2): L, C (n = 1, 2 over Q; n = 3, 4 modulo p) |
| `kindS_lift.py`, `.log` | inputs of Proposition L: steps A, C, Z (local length) and the truncated lower bounds Tz, Tzeta |
| `run_logs.sh` | regenerates the logs; every single run is bounded by its own timeout below two minutes |
