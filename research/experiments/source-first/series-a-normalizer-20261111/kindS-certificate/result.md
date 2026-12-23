# Second kind of GGV's normal form at deg q1 = 5: exact certificate

Status: author-only, independent reconstruction pending (`independent/`).

## Question

GGV 2013 (Pro Mathematica 27, 83-98, arXiv:1310.8249v3), Theorem 2: the
minimal gcd(deg P, deg Q) over all counterexamples is 16 if and only if
(3.8), (3.9) have a polynomial solution with mu0 != 0. GGV solved
deg q1 = 2, 3, 4 and report that deg q1 = 5 did not finish (section 3.5).
Kind T (mu3 = 0) is excluded for deg q1 = n + 1 <= 8 in `../higher-n/notes.md`
(status and hypotheses there).
Kind S (mu3 != 0) was exact over Q for n <= 3 only (`../scope-notes.md`,
section 6).

## Model

Kind S, normalized mu3 = 2, q1 = 2 + c3 y^3 + ... + c_{n+1} y^{n+1},
deg A = 2n + 2. Order y^3 of (3.8) gives

    mu0 = -mu1 mu2 / 2,                                              (1)

and the conditions are a_k = 0 for 2n + 3 <= k <= 4n + 4, with a_k
weighted homogeneous of weight k for the weights mu2: 1, mu1: 2, a3: 3,
c_i: i (`../kindS_weighted.py`). With f_k = a_k cleared of denominators,

    d mu1^N = sum_k h_k f_k,   d in Z \ {0},   h_k in Z[mu2, mu1, a3, c3, ..., c_{n+1}]   (2)

gives mu1 = 0 on every complex solution, hence mu0 = 0 by (1).

## Method

At the single weight 2N, (2) is a linear system for the coefficients of
the h_k. Modulo p = 8388593 the script selects a nonsingular square
subsystem, solves it exactly by IML Dixon lifting and checks (2) as a
polynomial identity over Z (`kindS_certificate.py`).

## Results (sCluster job 4589182, `run_n4-4589182.log`)

| n | deg q1 | N | matrix | rank | d (digits) | (2) over Z | time | peak |
|---|---|---|---|---|---|---|---|---|
| 3 | 4 | 14 | 807 x 1112 | 748 | 1176 | holds | 3 s | 0.2 GiB |
| 4 | 5 | 20 | 6394 x 10018 | 6147 | | not in the ideal mod p | 53 s | 2.6 GiB |
| 4 | 5 | 21 | 7825 x 13351 | 7578 | 16884 | holds | 751 s | 11.1 GiB |

- n = 4: (2) holds with N = 21. Every solution of kind S with deg q1 = 5 has
  mu1 = mu0 = 0. The certificate (58 MB gzip,
  sha256 e66ce90a955546e59252142d302f8f231d5610d7356167c620a0fe2e570bcf91)
  is on sCluster under `~/jc2run/kindS-cert/out/` and is not in Git.
- N = 20 fails modulo p. This is evidence, not proof, that N = 21 is the
  least exponent, and the result does not use it.
- Together with kind T this covers deg q1 = 5, the first degree that GGV
  did not finish, with the status of each part. The case mu3 = mu2 = 0
  rests on the dictionary inference of `../scope-notes.md`, section 6,
  item 2.

## Open

- Independent reconstruction of the conditions from (3.8), (3.9) and of
  (2) at n = 4.
- Kind S for n >= 5. The matrix at weight 2N grows about tenfold per step
  in n.
