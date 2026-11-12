# Independent review (proof lens): GGV second branch, kind S

2026-11-11. Fresh reviewer, no author context. Reviewer scripts:
`review_proof_*.py`; their output: `review_proof_runs.log`.

## Verdict: REPAIR

The mathematical core holds. The misprint in GGV's third initial condition
(S1), the scope refutation of the old kind-S computation (S2), the exact
exclusion for n = 1, 2 (S4), the rank-1 degeneracy along L (S7) and
Proposition L (S8) all survive re-derivation. S4 and the n <= 2 solution
sets were also reproduced from GGV's four coefficient equations, without
(S), A or the shear. No invalid step was found in any PROVED argument.

Five local repairs are needed before the record is promoted:

1. **Theorem 1(e), S3.** The statement "deg A <= 2 deg q" is false for
   constant q. Family L itself is a counterexample: q = mu3 and
   A = -mu3^2/4 + mu2 y, so deg A = 1 > 0. The correct statement is
   deg A <= max(2 deg q, 1). The consequence actually used, deg q <= n+1
   with n >= 1 implies deg A <= 2n+2, is correct: for D = deg A >= 2n+3
   the term (2D-3) a_D^2 y^(2D) dominates every other term of (S).
2. **result.md, Verdict item 3 (S5).** The sentence "two further identical
   runs, at other primes, gave the same result but are not in the log"
   cites evidence that is not in the logs. It also contradicts section 5
   and `kindS_quadratic.log`, where the n = 4 runs modulo p1 and p time
   out. Delete it, or log the runs.
3. **S6 label.** Only the existence of the families L and C is PROVED. The
   solution-set statements need their own labels: COMPUTED (exact over Q)
   for n = 1, 2, and modular evidence only for n = 3 and for the
   mu1 = 0 locus at n = 4. A single PROVED label over all of this
   overstates the evidence.
4. **S10 and section 7.** What is proved is the elementary fact: no
   h in C(y) makes j(x - h) free of odd powers of x. "Kind S has no
   analogue of (III)" and "no reparametrisation by a rational function of s
   gives a relaxed square system" are interpretations and are not proved.
   The count in section 7 is also wrong: "2n+2 conditions in n+1 projective
   unknowns, overdetermined by n+1" is the count of the old slice
   (c2 = 0). With c2 free there are n+3 unknowns, so the weighted
   projective space has dimension n+2 and the system is overdetermined by
   n. For n = 1 the table in section 5 itself shows 4 conditions in 4
   unknowns.
5. **Literature wording (S1 and section 3).** The misprint appears twice
   in GGV 2013: in (3.9) and in equation (2) of their Theorem 2 (p. 2).
   Theorem 2 must therefore be cited in its corrected form. Its direction
   from minimal gcd 16 to a solution, the only one used, follows from
   GGV's own derivation once the condition is corrected. Section 3 says it
   "is not stated" whether GGV's low-degree computations used the printed
   condition. In fact GGV, section 3.5, state that they solved "(3.8)
   with the initial conditions (3.9)". What is unknown is whether their
   code carried the misprint.

The BEFORE/AFTER table and the win-gate statement do not overstate what
was shown. Proved coverage of kind S shrinks from n <= 3 to n <= 2. For
n = 3, modular evidence (now at three primes) and Proposition L leave one
exact number open, (Q3). Kind T is unaffected: its n <= 7 exclusion rests
on a reduction modulo p whose only solution is zero, and that does lift.

## Per-claim findings

| claim | verdict | reason |
|---|---|---|
| S1 | PASS | Reproduced from GGV's printed (3.5)-(3.6) with F symbolic (`review_proof_ggv36.py`). Their (3.5) numerator is 2 N2 and their (3.6) numerator is N1, so the printed formulas are consistent with the four equations. The p0-polynomiality condition equals -(mu3 A''(0) + 6 mu1)/6. The printed form differs from it by 4 mu3 F'(0) = 2 mu3 q1''(0). (S) at order y^2 is mu3(mu3 a2 + 3 mu1)/2 and contains no c2 (`review_proof_lowS.py`). Wording repair 5. |
| S2 | PASS | `compare_old.py` reproduced (n <= 4). The headers of `kindS.sage` and `kindS_weighted.py` impose q''(0) = 0, and scope-notes section 6 item 3 claims exact n <= 3. The printed (3.9) together with (3.8) at order y^2 forces mu3 q1''(0) = 0, which is exactly the slice. What is refuted is the inference, not the conclusion: for n <= 2 the conclusion survives (S4). |
| S3 | REPAIR | (a)-(d) re-derived: the triangular change of basis x = w - s is unipotent; the combination 3y(w^0) - U(w^2) = -(S)/y^2; the polynomiality steps; the heat form; the exact-derivative form; (S) = -(1/2)(3.8) against the PDF. Coefficient of a_k at order k: -(k-3) mu3^2/2. Order y^3: a2 mu2 - 3 mu0, free of a3 and c. Theorem 1(e), "deg A <= 2 deg q", is false for q constant (repair 1); the bound actually used, deg A <= 2n+2, is correct. |
| S4 | PASS | Reproduced exactly over Q in a third formulation built directly from (J3)-(J0), with q'(0), q''(0) and mu0 free and no use of (S): mu1^6 in I (n = 1) and mu1^12 in I (n = 2). A membership found by reduction is a certificate regardless of the degree bound. The full Jacobian ansatz with the GGV (j,1) degree bounds gives the unit ideal for n = 1 over Q. The author's `kindS_member.py` was rerun: 6 and 12. |
| S5 | REPAIR | The CONJECTURE label is right. Independent modular evidence agrees: n = 3 chart unit modulo 1000003 (four-equation form, msolve), mu1^19 in I modulo 32003, full ansatz n = 2 unit modulo 32003. n = 4 was not reproduced (timeout at 105 s). Repair 2: an unlogged claim in result.md, Verdict item 3. |
| S6 | REPAIR | Families verified (explicit pairs; with A = -q^2/4 and mu2 = mu1 = mu0 = 0, (S) is q^3(y q' - 3(q - mu3))/4). Solution sets reproduced over Q from the four equations: n = 1 is L only (full Jacobian ansatz); n = 2 is L and C (minimal primes of I + (mu1) together with mu1^12 in I; the second prime has p1 = 2c y^2 + c^2 y^5, q = 2 + c y^3, as in C). Label repair 3. |
| S7 | PASS | dS/dq vanishes on L; dA = -(3 dmu1/mu3) y^2 is an exact particular solution with the right initial data. The homogeneous solution y^3 (c - d y)^(-3/2) has every coefficient nonzero when mu2 != 0, so the Jacobian has rank exactly 1. Local length 68 at n = 2 over Q reproduced. |
| S8 | PASS | Every step re-derived. B = Z_p[[u]]/(f) is p-adically separated (Krull intersection), so Matsumura 8.4 gives B finite over Z_p with <= m_p generators. R = B[1/p] maps onto T = Q_p[u]/(f, m^(M+1)) (T is local, so e maps to 0). Hence dim (1-e)R >= d(P) >= m_p >= r and e = 0. The weight-3 chart needs only a cube root of a unit, which exists in a finite extension. Upper bound "length at z0 over Q <= 372" follows. |
| S9 | PASS | Accurate OPEN status. Assumption 1 at p = 536870909: chart mu1 = 1 is unit (Singular and msolve) and the minimal primes of I_p + (mu1) are L and C. Assumption 2: step A dimension 0, local lengths 372 and 4. At zeta d = 4 over Q (M = 4). Only (Q3) is missing. |
| S10 | REPAIR | The computation is correct: the cubic coefficient vanishes only for h = mu3/(4y), which leaves (mu3^3 - 4 mu2 mu3 y + 8 mu1 y^2)/(8y^2) != 0. The broader "no analogue" claims are interpretation, and the overdetermination count is off by one (repair 4). |
| S11 | PASS | Correctly labelled CONJECTURE. It is consistent with all data, including GGV section 3.5: their deg q1 = 3 solution is family C; L, with deg q1 = 0, is excluded there by their monic normalisation. |

## Remarks that do not change verdicts

- In `kindS_conditions.py`, `assert e1 == 2 * (k - 3) * 2 - 0 or True` is
  vacuous. The comment's "4(k-3)" also disagrees with the true coefficient
  -(k-3) mu3^2/2 = -2(k-3). The results are unaffected: the conditions agree
  with the old independent script on c2 = 0 and with the reviewer's
  four-equation formulation, which gives the same membership exponents.
- `run_logs.sh` defaults `SCR` to `/tmp`.
- A cheaper route to (Q3) exists, though not a proof by itself: any
  m-primary ideal J gives a lower bound dim Q[u]/(I + J) on the length.
  A weighted truncation (the ws weights 6, 2, 2, 3, 4) may finish where
  m^13 did not. Modular values give only upper bounds over Q.

## Not reproduced

- n = 4 modulo any prime: timed out at 105 s in the four-equation form.
- n = 2 over Q in the full Jacobian ansatz: timed out at 110 s. The n = 2
  exact result was reproduced instead in the four-equation form.
- The local length 372 (n = 3, modulo p) was not rerun.
