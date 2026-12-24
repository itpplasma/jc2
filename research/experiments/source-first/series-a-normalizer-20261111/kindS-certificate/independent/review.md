# Independent review of the kind-S certificate for (S4)

**Verdict.** Read as a statement about GGV's (3.8) with (3.9) as printed, under
GGV's standing hypotheses q1(0) = mu3 and q1'(0) = 0 (p. 6), setup claims 1-7
hold and the n = 3 and n = 4 certificates pass an exact check against
conditions regenerated here from the paper. For using (S4) toward B > 16, the first wrong step is q1''(0) = 0 in
claim 2. It rests only on the printed third condition of (3.9), which GGV's own
derivation does not produce. The derived condition follows from (3.8), so
q1''(0) stays free and the certificate covers only the slice q1''(0) = 0.

Source: Valqui, Guccione, Guccione, arXiv:1310.8249v3 (GGV). Notation:
q1 = sum c_i y^i, A = sum a_i y^i, E = LHS - RHS of (3.8), E_k = [y^k] E.

## Setup claims

| Claim | Verdict | Evidence |
| --- | --- | --- |
| 1. mu3 = 2 | VERIFIED, after claim 2 | (A, q1, mu3, mu2, mu1, mu0) -> (l^2 A(sy), l q1(sy), l mu3, l^2 s mu2, l^3 s^2 mu1, l^4 s^3 mu0) multiplies (3.8) by l^4 (script). A(0) = -mu3^2/4, A'(0) = mu2, q1(0) = mu3, q1'(0) = q1''(0) = 0, mu0 != 0 and deg q1 are invariant. The printed (3.9c) is not: 2 mu3 q1''(0) scales as l^2 s^2, the other terms as l^3 s^2. |
| 2. q1(0) = mu3, q1'(0) = 0, q1''(0) = 0 | VERIFIED for printed (3.9), first wrong step for Theorem 2 | q1(0) = mu3 and q1'(0) = 0 are p. 6 hypotheses (from l_{1,-1} and c_{3,1} = 2 b_{1,1} = 0), not consequences of (3.8), (3.9), see (1)-(2). q1''(0) = 0 follows from (3) and printed (3.9c). See the next section. |
| 3. A(0) = -1, a1 = mu2, a2 = -3 mu1/2, mu0 = -mu1 mu2/2, a3 free, a_k fixed for k >= 4 | VERIFIED | (3)-(5) |
| 4. deg A = 2n + 2, conditions a_k = 0 for 2n + 3 <= k <= 4n + 4 | VERIFIED | (6) |
| 5. weights mu2: 1, mu1: 2, a3: 3, c_i: i | VERIFIED | the s-scaling of claim 1. Every a_k, 4 <= k <= 4n + 4, is weighted homogeneous of weight k (script). |
| 6. f_k = L_k a_k | VERIFIED | regenerated, L_k in [verify_n3.log](verify_n3.log). The identity holds with them. |
| 7. d mu1^N in (f_k) implies mu0 = 0 | VERIFIED for n = 3 and n = 4 | mu1 = 0 on every complex zero, then mu0 = -mu1 mu2/mu3 = 0 by (4). Theorem 2 (p. 2) needs mu0 != 0. |

## Orders y^0 to y^3 and the degree of A

With A(0) = -mu3^2/4, q1(0) = c0, q1'(0) = c1:

1. E_0 = (3/8)(mu3 - c0)^2 (mu3^2 + c0^2), so without p. 6 also c0 = +-i mu3.
2. E_1 = 2 mu3^2 (mu2 - a1) at c0 = mu3, free of c1.
3. E_2 = (3/4) mu3^2 c1^2 - mu3 (mu3 a2 + 3 mu1) at a1 = mu2. At c1 = 0 this
   gives mu3 a2 = -3 mu1, and printed (3.9c), 2 (mu3 a2 + 3 mu1) + 4 mu3 c2 = 0,
   gives c2 = 0.
4. E_3 = 6 (mu3 mu0 + mu1 mu2)/mu3 at c1 = 0, mu3 a2 = -3 mu1, for all c2, a3, c3.
5. E_k = (k - 3) mu3^2 a_k + (terms in a_j, j < k) for k >= 4, free of mu0.
6. Let d = deg q1 >= 1 and alpha y^a the leading term of A. If a > 2d, the
   y^{2a} terms give 6 alpha^2 = 4 a alpha^2. If a < 2d, the left side has
   degree 4d with coefficient (3/8) c_d^4 and the right side degree < 4d. So
   a = 2d. With deg A <= 2n + 2 and deg q1 <= n + 1 both sides of (3.8) have
   degree <= 4n + 4, so orders above 4n + 4 hold automatically. The
   certificate does not impose c_{n+1} != 0 and covers 1 <= deg q1 <= n + 1.

## Printed (3.9c) against GGV's derivation

GGV (p. 7) derive (3.9) from polynomiality of q0' and p0' in (3.5), (3.6).
Write p2 = mu3 + e2 y^2 + ..., p1 = s0 + s1 y + ..., q0 = t0 + t1 y + ... The
system on p. 6 gives at low order

7. first equation, y^2: 5 c2 - 2 e2 = 0,
8. second equation, y^0 and y^1: s0 = mu2 and 3 t1 - s1 - 2 mu3 e2 + 4 mu3 c2 = 0,
9. third equation, y^0: mu1 = 2 mu3 t1 - mu3 s1,
10. A = y p1 - q1 p2 + (3/4) q1^2: A''(0)/2 = s1 - mu3 e2 + mu3 c2/2.

Inserting (9) and (10),

11. mu3 A''(0) + 6 mu1 = 4 mu3 (3 t1 - s1 - 2 mu3 e2 + 4 mu3 c2) - 3 mu3^2 (5 c2 - 2 e2) = 0.

So the derivation gives mu3 A''(0) = -6 mu1, while printed (3.9c) adds
-2 mu3 q1''(0) = -4 mu3 c2. The script confirms (11) as membership in the ideal
of the coefficients of x^3 y^2, x^2, x^2 y and x in (1). With q1'(0) = 0 the
derived condition is E_2 = 0 from (3), so it adds nothing to (3.8). The printed
form also breaks the scaling of claim 1, which Theorem 1's setting admits:
P -> P(u x, v y)/(u^3 v), Q -> Q(u x, v y)/(u^2 v) keeps (1) with
l = 1/(u v), s = v. The p. 7 example states mu0 = 1, but its P, Q give
[P, Q] = x^4 y + 2 x^3 + 2, and (3.8) holds with mu0 = 2. This second misprint
is harmless and confirms the factor and sign of the mu0 term in (3.8).

**Repair.** Keep c2 = q1''(0)/2 as an unknown of weight 2. (3) still gives
a2 = -3 mu1/mu3 and (4) still gives mu3 mu0 + mu1 mu2 = 0 for every c2.
Regenerate f_k in Q[mu2, mu1, c2, a3, c3, ..., c_{n+1}] and recompute the
certificate. A Rabinowitsch test with c2 free puts mu1 and c2 in the radical
for n = 2 (exact over Q) and for n = 3 (mod 32003 only), so the slice c2 = 0
loses nothing there. For n = 4 it is open (the mod-32003 test did not finish
in 5 min).

## n = 3 run and negative controls

`sage -python verify_certificate.py 3 /tmp/kindS-test/certificate_n3_N14.txt.gz`,
full output in [verify_n3.log](verify_n3.log):

```
  ok    p. 9 solution (mu2 = mu1 = 0, a3 = -1, c3 = 1, others 0) is a zero of every f_k
parsed after 0.1 s: 8 multipliers, 703 terms, d has 1176 digits
  ok    sum_i h_i f_{2n+3+i} == d * mu1^14 exactly
PASS
```

All checks print `ok`. h_6 = h_7 = 0, so the conditions k = 15, 16 are not
used. Negative controls ([controls_n3.log](controls_n3.log)):

| `--control=` | Change | Result |
| --- | --- | --- |
| `perturb` | coefficient of mu2^11 mu1^4 in h_0 plus 1 | FAIL, residual 26 terms |
| `N-1` | right side d mu1^13 | FAIL, residual 2 terms |
| `flip` | sign of mu2 y q1^2 in (3.8) | FAIL at order 1 and in the identity, residual 775 terms |

## n = 4 run

`verify_certificate.py 4 certificate_n4_N21.txt.gz 21` on sCluster (job
4589198, [verify_n4-4589198.log](verify_n4-4589198.log)): all checks `ok`, the
identity holds with d mu1^21, PASS, exit 0, peak memory 216 MiB. This proves
(S4) for printed (3.9) only. A synthetic file of the same size (7426 terms,
17 000-digit coefficients, 59 MB gzip) took 5.5 s locally.

## Certificates with c2 free

`--free-c2` keeps c2 = q1''(0)/2 as an unknown of weight 2, so the unknowns
are mu2, mu1, c2, a3, c3, ..., c_{n+1} with weights 1, 2, 2, 3, 3, ..., n + 1.
The third condition of (3.9) becomes mu3 A''(0) = -6 mu1, which is (3) at
c1 = 0. The conditions are regenerated from (3.8) as before, with a2 = -3 mu1/2
and mu0 = -mu1 mu2/2, which hold for every c2 by (3) and (4).

| n | deg q1 | Conditions k | N | Terms in h | Result |
| --- | --- | --- | --- | --- | --- |
| 1 | <= 2 | 5..8 | 6 | 37 | PASS |
| 2 | <= 3 | 7..12 | 12 | 716 | PASS |
| 2, `--control=perturb` | | | 12 | | FAIL, residual 21 terms |
| 2, `--control=N-1` | | | 11 | | FAIL, residual 2 terms |

Full output in [verify_c2_local.log](verify_c2_local.log). A PASS for n
proves: every complex solution of (3.8) and the derived (3.9) with
q1(0) = mu3 != 0, q1'(0) = 0 and 1 <= deg q1 <= n + 1 has mu1 = 0 and so
mu0 = 0. For n = 3:

```
sage -python verify_certificate.py 3 certificate_n3_N19_c2.txt.gz 19 --free-c2 > verify_n3_c2.log 2>&1; echo "exit $?" >> verify_n3_c2.log
```

PASS means exit 0 and the line `PASS`. The n = 4 run above had a file of
similar size and needed 216 MiB.
