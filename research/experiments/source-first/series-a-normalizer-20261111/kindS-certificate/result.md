# Second kind of GGV's normal form: exact certificates, and a missing unknown

Status: the n = 4 certificate passes an independent check
(`independent/review.md`), but only on the slice q1''(0) = 0. With
q1''(0) free, n <= 3 is exact and independently checked, n = 4 is open.

## Question

GGV 2013 (Pro Mathematica 27, 83-98, arXiv:1310.8249v3), Theorem 2: the
minimal gcd(deg P, deg Q) over all counterexamples is 16 if and only if
(3.8), (3.9) have a polynomial solution with mu0 != 0. GGV solved
deg q1 = 2, 3, 4 and report that deg q1 = 5 did not finish (section 3.5).
Kind T (mu3 = 0) is excluded for deg q1 = n + 1 <= 8 in `../higher-n/notes.md`
(status and hypotheses there). This note treats kind S (mu3 != 0).

## Model

Normalize mu3 = 2 and write q1 = 2 + c2 y^2 + c3 y^3 + ... + c_{n+1} y^{n+1},
deg A = 2n + 2. Orders y^2 and y^3 of (3.8) give, for every c2,

    a2 = -3 mu1 / 2,   mu0 = -mu1 mu2 / 2,                              (1)

and the conditions are a_k = 0 for 2n + 3 <= k <= 4n + 4, weighted
homogeneous of weight k for mu2: 1, mu1: 2, c2: 2, a3: 3, c_i: i. With f_k
= a_k cleared of denominators,

    d mu1^N = sum_k h_k f_k,   d in Z \ {0},   h_k integral               (2)

gives mu1 = mu0 = 0 on every complex solution.

## The unknown c2

GGV's printed (3.9) reads mu3 A''(0) = -6 mu1 - 2 mu3 q1''(0). With (1) it
forces c2 = 0, and the first certificates used that. GGV derive (3.9) from
polynomiality of q0' and p0' in (3.5), (3.6), p. 7. With
q1 = mu3 + y^2 F', p2 = mu3 + y F + (3/2) y^2 F', F = f1 y + ...,
p1 = s0 + s1 y + ... (GGV p. 6), so that c2 = f1:

    q0' polynomial  <=>  s0 = mu2,                                        (3)
    q0'(0) = (s1 + mu3 f1)/3,                                             (4)
    p0' polynomial  <=>  -mu1 - mu3 s1 + 2 mu3 q0'(0) = 0
                    <=>  mu1 = -mu3 s1/3 + 2 mu3^2 f1/3,                  (5)
    A''(0)/2 = s1 - 2 mu3 f1     (from A = y p1 - q1 p2 + (3/4) q1^2),    (6)
    mu3 A''(0) = 2 mu3 s1 - 4 mu3^2 f1 = -6 mu1     by (5), (6).          (7)

So the derived condition has no q1''(0) term, and it repeats order y^2 of
(3.8). The printed term also breaks the scaling
(A, q1, mu3) -> (l^2 A, l q1, l mu3) under which (3.8) is covariant
(`independent/review.md`). The reviewer found (7) independently, and the
author checked (3)-(7) by hand. Hence c2 is a free unknown, and every kind-S
computation with c2 = 0, here and in `../scope-notes.md`, section 6, covers
only that slice. Whether GGV's own deg q1 <= 4 computations used the
printed form is not stated.

## Results

| n | deg q1 | c2 | N | matrix | d (digits) | (2) over Z | source |
|---|---|---|---|---|---|---|---|
| 3 | 4 | 0 | 14 | 807 x 1112 | 1176 | holds | job 4589182 |
| 4 | 5 | 0 | 21 | 7825 x 13351 | 16884 | holds, independently checked | jobs 4589182, 4589198 |
| 1 | 2 | free | 6 | 57 x 47 | 12 | holds, independently checked | `c2_local.log` |
| 2 | 3 | free | 12 | 865 x 1122 | 533 | holds, independently checked | `c2_local.log` |
| 3 | 4 | free | 19 | 11098 x 18392 | 15167 | holds, independently checked | jobs 4589200, 4589205 |

- c2 = 0, n = 4: 13 min and 11 GiB with IML Dixon lifting. The certificate
  (58 MB gzip, sha256
  e66ce90a955546e59252142d302f8f231d5610d7356167c620a0fe2e570bcf91) is on
  sCluster under `~/jc2run/kindS-cert/out/`. `independent/verify_certificate.py`
  regenerates the conditions from (3.8) as transcribed by the reviewer and
  confirms (2) exactly (`independent/verify_n4-4589198.log`). With
  `--free-c2` it does the same for c2 free (`independent/verify_c2_local.log`,
  `independent/verify_n3c2-4589205.log`).
- With c2 free the least exponent found modulo p is N = 6, 12, 19 for
  n = 1, 2, 3, against 4, 8, 14 for c2 = 0. N = 11 (n = 2) and
  N = 16, 17, 18 (n = 3) fail modulo p. n = 3 took 19 min and 20 GiB
  (`run_c2-4589200.log`, certificate sha256
  0a854c60572cb0230da9fa0c88c005cb6688313ea42a50ecac545e474be46928 on
  sCluster).
- With c2 free, n = 4: modulo p = 2147483629, Singular's std up to
  weight 60 (18 min, 0.7 GiB) puts mu1^27 in the ideal and not mu1^26, and
  reproduces N = 19 for n = 3 (`run_c2_modp-4589207.log`, evidence only).
  The Macaulay matrix at N = 27 has about 130000 rows, beyond the dense
  method used here. Exact runs over Q with Singular (std with degree bound
  54, and modStd, which verifies its result for weighted homogeneous input)
  are jobs 4589212 and 4589213. modStd on 32 cores exceeded the 225 GiB
  budget after 23 min and was stopped by the guard, with no verdict.

## Open

- Kind S with c2 free for n = 4 over Q (job 4589212).
