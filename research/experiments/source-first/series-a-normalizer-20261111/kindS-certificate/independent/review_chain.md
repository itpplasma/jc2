# Independent review of the certificate chain for the second kind with c2 free

**Verdict.** No defect found. The three new certificates pass an exact check
over ZZ against conditions regenerated here from GGV (3.8), and all negative
controls fail. Substituting c2 = 0 into the c2-free conditions gives exactly
the conditions against which certificate_n4_N21 was verified, for n = 1..4.
The chain (A) c2^K in I, (B) mu1^N in I + (c2) implies mu1^(NK) in I, so mu1 = 0
and mu0 = 0 on every complex solution, with nothing further needed. For n = 4
this conclusion still waits for (A).

Source: Valqui, Guccione, Guccione, arXiv:1310.8249v3 (GGV), (3.8) on p. 7,
re-read against the equation in `verify_certificate.py`. Notation as in
[review.md](review.md): I = (f_k) in QQ[mu2, mu1, c2, a3, c3, ..., c_{n+1}],
f_k = L_k a_k for 2n + 3 <= k <= 4n + 4, L_k the lcm of the coefficient
denominators of a_k, f_k^0 = the same with c2 = 0 imposed before solving for
the a_k. Full output in [verify_chain_local.log](verify_chain_local.log).

## 1. Verifier with `--target` and `--zero`

`verify_certificate.py` now takes `--target=v` and `--zero=z1,...`. It solves
the a_k from (3.8) with c2 free, sets the zero variables to 0, clears the
denominators again and checks d v^N = sum_i h_i f_(w_i) in ZZ[remaining
unknowns], where w_i is the i-th condition weight in the certificate header.
The header must list the same variables, variable weights and condition
weights. Default runs are unchanged (regression runs at the end of the log
pass).

```
sage -python verify_certificate.py 2 /tmp/kc/certificate_n2_N10_c2_c2.txt.gz 10 --free-c2 --target=c2
sage -python verify_certificate.py 3 /tmp/kc/certificate_n3_N15_c2_c2.txt.gz 15 --free-c2 --target=c2
sage -python verify_certificate.py 2 /tmp/kc/certificate_n2_N8_c2_mu1_mod_c2.txt.gz 8 --free-c2 --zero=c2
```

| Certificate (sha256 prefix, equal to the authors' log) | Claim | Terms in h | d digits | Result |
| --- | --- | --- | --- | --- |
| certificate_n2_N10_c2_c2 (c7ca0949) | d c2^10 in I, n = 2 | 332 | 206 | PASS |
| certificate_n3_N15_c2_c2 (50e9a7a4) | d c2^15 in I, n = 3 | 3338 | 4477 | PASS, 2.2 s, 340 MB |
| certificate_n2_N8_c2_mu1_mod_c2 (de07a176) | d mu1^8 in I + (c2), n = 2 | 60 | 63 | PASS |

The identity holds with my f_k, so the authors' f_k equal mine and every
c_k = 1. Each h_i is weighted homogeneous of weight N weight(v) - w_i.

Negative controls, each run on all three files:

| `--control=` | Change | Residual terms (n2 c2^10, n2 mod c2, n3 c2^15) | Result |
| --- | --- | --- | --- |
| `perturb` | first coefficient of h_0 plus 1 | 21, 10, 55 | FAIL |
| `N-1` | right side d v^(N-1) | 2, 2, 2 | FAIL |
| `flip` | sign of mu2 y q1^2 in (3.8) | 430, 73, 3963 | FAIL, also at orders 0..3 |

Cross-checks: the (B) file for n = 2 also passes against the c2 = 0 conditions
without `--free-c2`, and the older c2 = 0 certificates certificate_n2_N8 and
certificate_n3_N14 pass with `--free-c2 --zero=c2`. So certificate_n3_N14 is
(B) for n = 3, and with c2^15 in I it gives a chain for n = 3 as well.

## 2. c2-free conditions at c2 = 0

```
sage -python check_slice.py 1 2 3 4
```

For every n = 1..4 and every 2n + 3 <= k <= 4n + 4:

1. a_k^free(c2 = 0) = a_k^0 as polynomials over QQ,
2. L_k^free = L_k^0, so f_k^free(c2 = 0) = f_k^0 as integer polynomials,
3. no condition vanishes at c2 = 0, so the condition indices do not shift.

For n = 4 the L_k and term counts of f_k^0 (59, 79, ..., 440 for
k = 11..20) coincide with those in [verify_n4-4589198.log](verify_n4-4589198.log),
the run that verified certificate_n4_N21. Hence certificate_n4_N21 is (B) for
n = 4: d' mu1^21 = sum h'_k f_k^free(c2 = 0). This is expected, because
setting c2 = 0 is a ring homomorphism and the recursion for a_k divides only
by the constant 4(k - 3). That file is on sCluster only and was not rerun in
the new mode here. [verify_n4_chain.sbatch](verify_n4_chain.sbatch) reruns it
with `--free-c2 --zero=c2` and checks (A) once `run_chain4.sbatch` has produced
it (`sbatch --export=ALL,K=<K>[,ZERO=<z>] verify_n4_chain.sbatch` from
~/jc2run/kindS-cert after copying the current verifier there). It has not been
submitted.

## 3. Logic of the chain

Let P be a complex zero of I and P' the point P without its c2 coordinate.

1. (A): d c2(P)^K = sum h_k(P) f_k(P) = 0 and d != 0, so c2(P) = 0.
2. Item 2: f_k^0(P') = f_k(P with c2 = 0) = f_k(P) = 0.
3. (B): d' mu1(P)^N = sum h'_k(P') f_k^0(P') = 0 and d' != 0, so mu1(P) = 0.
4. Order y^3 of (3.8): mu3 mu0 + mu1 mu2 = 0 with mu3 = 2, so mu0(P) = 0.

As ideals: f_k - f_k^0 lies in (c2), so d' mu1^N = i + c2 g with i in I.
Then d'^K mu1^(NK) = sum_j binom(K, j) i^(K-j) (c2 g)^j, where every term with
j < K lies in I and the term j = K is (c2^K) g^K in I by (A). So mu1^(NK) lies
in I and mu1 lies in the radical of I. The pointwise argument needs no
Nullstellensatz and holds over every field containing QQ.

Nothing else is needed:

| Point | Status |
| --- | --- |
| Scaling to mu3 = 2 | As in [review.md](review.md) claim 1. With c2 free every condition is invariant and mu0 scales by l^4, so mu3 = 2 represents all mu3 != 0. |
| Normalization | q1(0) = mu3 and q1'(0) = 0 are GGV's p. 6 hypotheses, as before. c2 is not normalized. |
| Denominators | L_k, d and d' are nonzero integers, so (f_k) = (a_k) over QQ. The authors' f_k equal mine (c_k = 1). |
| Dropped conditions | None from the system that defines I. Orders 4..2n+2 are solved for a_4..a_{2n+2}, orders above 4n + 4 hold by degree, orders 0..3 fix a_0, a_1, a_2 and mu0. Conditions not used (polynomiality of p0, q0, the Jacobian itself) only enlarge V(I). |
| Same n in both links | Yes for n = 2, 3, 4. |
| Scope | Solutions with 1 <= deg q1 <= n + 1, separately for each n. |

If `run_chain4.sbatch` is run with `ZERO` set, for example c2^K in I + (c5),
the chain needs one more link c5^M in I. In general v_1^(N_1) in I and
v_j^(N_j) in I + (v_1, ..., v_{j-1}) put every v_j in the radical of I by the
same argument. The verifier checks such links with `--zero=c5` etc.

## 4. Limits

- (A) for n = 4 has not been checked because it does not exist yet. Until it
  passes, the n = 4 result with c2 free is open.
- The conditions come from `verify_certificate.py`, which expands (3.8) as a
  whole polynomial and shares no code with `kindS_weighted.py`. Item 2
  compares two routes through that same code.
- `N-1` shows only that the identity is specific to N, not that N is minimal.
- The chains give mu1^80 in I for n = 2 and mu1^210 in I for n = 3. Both
  agree with the direct certificates mu1^12 and mu1^19 in
  [review.md](review.md) and its job log.
