# R6(b) at I=1 (4,6): the M-sheet winding identity couples the end longitude to the finite singularity budget

- CLAIM: (Lemma W) at the smooth one-prime residue-one scope, the Seifert longitude of J acts on the e M-sheets as t^w_inf with
  w_inf = -sum_{x in M}(Gbar.M)_x mod e. At the checkpoint this is (*) w_inf = -2g(J) = -(a+3) mod e. All 19 transitive (4,6) end classes
  at mu=8, e=4 (a=5,9) have w_inf=2, not 0 mod 4 (chirality-free): the e=4 cell is excluded. At e=3 (a=7) w_inf=1, and (*) asks for 2.
- STATUS: CONDITIONAL (the exclusion of e=4 assumes a transitive end action). Lemma W is AUTHOR-PROOF. Local w_x=2 and the end data are ECS.
- BASE: df78da30 (the task started at dceb9de8, with no input change). CELL: 09 s.3 R6(b), I=1 (4,6) (attack 6), checkpoint mu=2e.
- MECHANISM: a Z/e torsor of M-sheets over the Milnor-framed push-off of C couples the finite data (Gbar.M) with the end longitude.
- DEPENDS-ON: bb1-r6-sp-producers s.2 (SP1/SP3, n_y=0, v=1); ledger w8r2 D3-D4 and its presentation; delta_fin = g(J); transitivity.
- CONTROL C*xC: fails at s.1 "E = mu-1-e" (chi=0 removes the -1; there is no n_y=0 and no N_k).
- CONTROL Danielewski A2->Y_(l+1) (review-luna): fails at s.2(a) "torsor over C°". Its nonproper set is a point, so there is no curve.
- CONTROL fold cusp W: passes s.2 local (e=2, w_x=0=2 mod 2). It has no end, so (*) is vacuous; it fails at s.2(b).
- CONTROL Briancon: no mate, so it fails at the CLAIM hypothesis. CONTROL 3D (control-normalization): the nonproper set is a surface, and s.2(a) fails.
- CONTROL RK maps: the source is not A2, so s.1 fails (chi != 1). Nine-sheet (e=2): (*) predicts 0, and the frozen l1|{0,1} = id. It passes.
- FIRST GAP: (i) the chirality of the ledger's (t,l1), which decides e=3; (ii) end transitivity, which is load-bearing, since intransitive
  orbits admit w_inf=0; (iii) e=5,6 need a structural formula for q^2|_M, because brute force is infeasible there.

## 1. Budget (B) is saturated at the checkpoint (why the coupling must be finer)

Ledger D3: E = mu-1-e = e-1. D4: E = (e-1) sum_beta (n_beta-1) - sum mu^gen, with only the cusp branch singular (I=1),
so sum(n_beta-1)=1 and E <= e-1. Equality forces mu^gen=0 at every point of M. The cusp point x then has local degree
d_x = e+(e-1) = 2e-1, and exactly one unramified X-sheet lies over the cusp p. So (B) holds with zero slack and gives no
inequality beyond bb1 s.2. The "E-budget + end" coupling needs finer data: WHERE the X-sheets meet M, not only how many.

## 2. Lemma W (M-sheet winding identity), AUTHOR-PROOF

Let h be the reduced equation of C. For small eps, S_eps = {h=eps} ∩ N(C°) is a copy of C° (C minus small balls B_y around
Sing C, cut at radius R). Its boundary consists of the h-framed push-offs of J (at radius R) and of the local links K_y.
(a) Near M° the cover Y -> A2 is z -> z^e. Over N(C°) minus C the e M-sheets form a connected e-fold cover of a circle bundle
    whose fibre (the meridian) acts as an e-cycle and is central. So every loop of S_eps acts on the M-sheets inside the centralizer
    <t> = Z/e. This is a homomorphism chi: H1(S_eps) -> Z/e. The boundary relation gives chi(J_eps) = sum_y chi(K_y,eps).
(b) J_eps is the Seifert longitude: C ∩ B_R and {h=eps} ∩ B_R are disjoint, so lk(J, J_eps) = 0. Hence chi(J_eps) = w_inf.
(c) Local value at x in M over p (a branched cover of S3_x -> S3_p near x). Pulling back lk: for a 0-framed longitude L_M of
    K_M = link of M at x, pi_*(L_M) = lambda + I mu with I = lk(L_M, pi^*K) = lk(K_M, Gbar_x) = (Gbar.M)_x. Since pi maps the
    meridian m_M to mu^e, the lift of the h-framed longitude lambda rotates the M-sheets by t^(-I). So chi(K_x) = -(Gbar.M)_x.
(d) A transverse (or order-k tangent) node y, b1 ∪ b2, has fibre {x1,x2} with local degree e each (n_y=0). The branch meets M
    only at x2 = M-point over b2. Gbar at x2 is {z^e = c w^k}, so (Gbar.M)_x2 = k. Directly: the pushed loop along b2 is
    lambda_2 b^-k, lambda_2 acts trivially on the x2-sheets, and the contribution is -k at each of x1 and x2.
Summing gives w_inf = -sum_x (Gbar.M)_x (mod e): Lemma W. At the checkpoint the cusp gives I_x, and N_k := sum_y k_y =
delta_fin - delta_cusp = g(J) - (e-1). So w_inf = -(I_x + 2 N_k).
Local cusp value. Model germ phi = (w, int_0^z (s^2+w)^(e-1) ds): critical curve M = {w=-z^2}, index e, degree 2e-1,
discriminant (u,v) = (-s^2, c s^(2e-1)), a (2,2e-1) cusp, mu^gen = 0. It realizes the checkpoint germ. Its Gbar at x is
e-1 smooth branches (s zeta_i, -s^2) with contact 2 with M, so I_x = 2(e-1) and chi(K_x) = 2 (mod e).
Oracle 1 (local_cusp.py): every transitive action of <a,b | (ab)^(e-1)a = b(ab)^(e-1)> on 2e-1 points with a of type
e 1^(e-1) has lambda = (ab)^n a^-2n acting as a^2 on supp(a). Counts: e=2: 2 choices of b, e=3: 6, e=4: 24, all w_x=2.
So w_x = 2 holds for EVERY admissible local cusp action, not only the model. Oracle 2 (model_wx.py): numerical root
tracking in the model germ along the actual Milnor-framed push-off gives w_x = 2 for e=3,4 in the complex orientation.
Hence I_x = -2 (mod e), and I_x + 2N_k = 2(e-1) + 2g(J) - 2(e-1) = 2 g(J) = a+3:
  (*)  w_inf = -(a+3) (mod e).

## 3. Checkpoint: the I=1 (4,6) class, mu=2e

Cells. delta_fin = g(J) >= delta_cusp + 1 = e gives a=1 impossible for e>=3, a=5: e<=4, a=7: e<=5, a=9: e<=6.
End classes at mu=2e (ledger code, enum_mu2e.py; GAP LowIndexSubgroupsFpGroup oracle, oracle_gap*.g, identical counts):
| e | a=1 | a=5 | a=7 | a=9 |
| 3 (mu=6) | 0 | 0 | 5 | 0 |
| 4 (mu=8) | 0 | 7 | 0 | 12 |
w_inf of every class (winf.py; l1 = h t^(-2a) is the null-homologous peripheral element, since q -> a, h -> 2a in H1):
- e=3, a=7: all five classes have w_inf = 1. (*) needs -(10) = 2 (mod 3). Mirroring (t,l1) -> (t,l1^-1) turns 1 into 2.
- e=4, a=5 (N_k=1) and a=9 (N_k=3): all 19 classes have w_inf = 2. (*) needs -(8) = -(12) = 0 (mod 4). Every quantity
  involved is +-2 or 0 mod 4, so the mismatch is chirality-free. CONDITIONAL EXCLUSION: under transitivity, no actual
  Keller source exists in the I=1 (4,6) cell with e=4 (mu=8).
- e=3: excluded if the ledger's (t,l1) has the complex orientation, allowed if it is mirrored. Undecided here.
Overlap: SI-bridge-B (COND) already excludes the transitive (4,6) covers with mu<=8 by the cap-filled source-sphere test.
This is an independent mechanism. It uses only finite singularity data and the end longitude, never the cap or filling.

## 4. Where it can go

(*) holds at every e. It is a single congruence on the end action and needs no enumeration of the curve. For e=5,6
(a in {7,9}), a structural computation of h|_M = q^2|_M in the cable piece would decide the cells without S_10/S_12
brute force. The general form w_inf = -sum_x (Gbar.M)_x applies at I>=2 and at depth>=2 wherever the local intersection
numbers are fixed by the local germ classification (w11r3 LC). It is the candidate SI replacement for the M8
integrality the task asked for: an integrality statement on the end action, fed by finite data.

## 5. Non-claims and files

No unconditional exclusion, no R6(b) closure, no graph status change, no JC2. The chirality and transitivity inputs are
open. Lemma W needs a fresh independent review; (b) and (c) are the decisive steps.
Files (sha256 prefixes): local_cusp.py 6aeeb6b5 (+.log cb3d320e), model_wx.py (+.log), enum_mu2e.py 3e91993f,
winf.py 0d3b3c71 (+.log 33f18c64), winf_orbits.py 0e07e88d (+.log dabe7e94), oracle_gap.g a1b8d289, oracle_gap3.g 6a5bfaa0,
oracle_run_mu8.g 4612521b (+ oracle_gap_mu6.log 56062bc1, oracle_gap_mu8.log 98d134d4). Every run finishes in under 60 s.
