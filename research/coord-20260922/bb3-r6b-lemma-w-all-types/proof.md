# R6(b) at I=1 beyond (4,6): Lemma W is the reviewed (Lambda1); chirality pinned; (4,10) closed for e<=4, open at e>=5

- CLAIM: (1) At every I=1 special-infinity source (SP composition: mu=2e, one (2,2e-1) cusp), Lemma W's congruence (*)
  w_inf = -2g(J) (mod e) is literally SI-bridge-B's (Lambda1) = Astra (3.1), so it adds no filter beyond the reviewed one.
  (2) Chirality pinned: the w8r2/bb2 ledger pair (t,l1) is in the complex orientation (not mirrored); hence (4,6), e=3 fails (*).
  (3) (4,10), I=1: e=2 has no transitive end action, e=3 fails (*) on all 39 classes, e=4 lies in the reviewed bounded census.
  So e<=4 is excluded. (4) The Luna cusp cutoff has no (4,10) analogue: exact special birational (4,10) curves carry (2,9), (2,11)
  and (2,13) cusps (a_2=17). At a_2=17, B=10, and e=5 passes (*) if rho(h)|M=1. So (4,10), I=1, e>=5 stays OPEN.
- STATUS: AUTHOR-PROOF for (1),(2) (identification plus an intrinsic orientation argument); EXACT-COMPUTATION-SCOPED for the
  class data in (2),(3) and the cusp curves in (4). (3) is an author-level composition of IPWS inputs, CONDITIONAL on a fresh review.
- BASE: 3a495f80 (clean tree; only this directory written). CELL: FA/08 R6(b), I=1, types other than (4,6) (FA/10 attack 3).
- MECHANISM: Lemma W (bb2) = Astra (3.1) peripheral identity; end transitivity (Luna (4,6) review s.80, type-independent);
  SI-bridge-B reviewed orientation world; reviewed bounded end-cover census C_20260922_SI_MPRIME2_BOUNDED_END_COVER_EXCLUSION.
- DEPENDS-ON: bb2-r6-sp-composition-review (IPWS), bb2-r6b-budget-coupling Lemma W (AP), SI-bridge-B review-luna-20260922 (IPWS),
  r6-special-infinity-max review-luna (transitivity paragraph), Rudolph/Boileau-Orevkov quasipositivity (QUOTED, not rechecked here).
- CONTROL C*xC: fails at the entrance (chi=0, no mu=2e ledger), before s.1. CONTROL Danielewski A2->Y_(l+1): no nonproper curve,
  so it has no M-sheet torsor, and s.1 does not apply. CONTROL fold cusp W: has no end, so (*) is vacuous (s.1). CONTROL Briancon: no mate.
- CONTROL 3D (control-normalization): the nonproper set is a surface. It has no knot at infinity and fails s.2 (quasipositive end).
  CONTROL RK maps: the source is not A2, and the SP entrance fails. The nine-sheet e=2 case is consistent, since (*) is vacuous mod 2.
- FIRST GAP: (4,10), a_2=17 (B=10), e=5, mu=10: the transitive S_10 end classes with a 5-cycle meridian. Check whether any
  class passes (*) and has H_1(dW_X)=0. Also check whether rho(h)|M=1 holds structurally at mu=2e (s.3, observed, not proved).

## 1. Lemma W at I=1 is the reviewed (Lambda1)

Lemma W (bb2 s.2): w_inf = -sum_x (Gbar.M)_x (mod e). At the SP-composition entrance (I=1, mu=2e, J=e-1, one (2,2e-1) cusp,
all other singularities nodes of order k_y), bb2 computed I_x = 2(e-1) and N_k = g(J)-(e-1). This gives
w_inf = -(I_x+2N_k) = -2g(J). The derivation uses only I=1, never the degree type, so it holds for every special-infinity type.
SI-bridge-B 02-result s.2 (L), (Lambda1): rho(lambda_K) = rho(mu_K)^(-2g) on the e M-sheets. Its s.5 table shows this is
Astra (3.1), rho(ell_1)|S_M = sigma^(-c_inf) with c_inf = 2g(J). The Luna review (review-luna-20260922) lists this identity as
reviewed and consumed. So (*) = (Lambda1). Lemma W is a second derivation, from finite singularity data instead of the cap
lattice, of an identity that SI-bridge-B already imposed on all (4,6) and (4,10) levels at mu<=8.
Retired implication: "Lemma W + transitivity gives a new exclusion at I=1". At I=1 it only reproduces the (Lambda1) filter.
Its new content can live only at I>=2 or at depth>=2, where sum_x (Gbar.M)_x is no longer 2g(J).

## 2. Chirality pinned

(a) Intrinsic argument. C ∩ B_R is a complex curve in a ball, transverse to S^3_R. So K_inf is quasipositive
(Rudolph; Boileau-Orevkov), and C_{2,a}(T(2,3)) with a>0 is realised positively, not as its mirror (a mirror of a nontrivial
positive braid knot has tau<0). For the positive cable, the cabling-annulus slope is +2a. So the cable-space fibre h, which
has positive abelianisation 2a, equals lambda_K mu_K^{2a}. Thus l1 = h t^{-2a} is the oriented Seifert longitude. This
reading is intrinsic to (G, t): replacing t by t^{-1} inverts h and l1 together, and the value of w is unchanged. The bb2
local cusp value w_x=2 and Lemma W are stated in the same complex orientation. Hence the ledger's w_inf is the true value.
(b) Computational cross-check against the Luna-reviewed orientation world (calib.py, independent of the ledger code).
SI-bridge-B's 4-braid Wirtinger group for C23_7 (a=7), mu=6, e=3 has exactly 5 transitive classes. The ledger also has 5.
In each class the commuting longitude Lw has Lw|M = x1^2. SI-bridge-B's calibrated (Lambda1) test is k(Lw) = 2g mod e,
since the true pair is (x1, Lw^{-1}) by s.4.2 of their packet. So w_true = -2 = 1 (mod 3), which equals the ledger's w_inf=1
on all five classes. (*) needs -(a+3) = -10 = 2 (mod 3), so all five fail, in both routes.
Verdict: the ledger is NOT mirrored. bb2's e=3 case of (4,6) is excluded by (*) and does not depend on chirality. This is
redundant with the Luna (4,6) closure. bb2's first gap (i) is discharged. Its gap (ii), transitivity, is discharged by the
Luna review paragraph (generic projection fibre at large modulus), which uses no degree-type hypothesis.

## 3. Observation (ECS): at mu=2e the cable fibre acts trivially on the M-sheets

With h = lambda_K mu_K^{2a}, (Lambda1) is equivalent to rho(h)|M = sigma^B with B = m'a_2 - 2g(K_inf) (Astra (3.1), SI-bridge-B D=B).
For m'=2, s odd: B = a_2 + 1 - 2(s-1), so B = a_2-3 for (4,6) and B = a_2-7 for (4,10).
hm_test.py records rho(h)|M on every transitive class (hm_46.log, hm_410.log, one_s5_a7_8_4.log).
- At mu=2e: rho(h)|M = 1 on every class. This covers (4,6) e=2 (6 classes), e=3 (5) and e=4 (bb2's 19 classes, where w=2=-2a mod 4),
  and (4,10) e=3 (39 classes). (4,10) e=2, and a_2=7 at e=4, have no classes.
- At mu != 2e there are exceptional classes with rho(h)|M != 1, at most one per level in range: e.g. (4,6) mu=4, e=3
  (a_2=1,5,7,11), and mu=5..6, e=4..5. None occurs at mu=5, e=3. The kappa read-out in s.4 reuses the condition series.
If rho(h)|M=1 at mu=2e holds in general, then at I=1, (*) is equivalent to e | B. It is vacuous at the B=0 level
(a_2=3 for (4,6), a_2=7 for (4,10)). It is an open structural statement, and the next author should try it on the cable
space (e fixed sheets plus one e-cycle).

## 4. The special-infinity types, and (4,10) decided up to e=4

Types (m'r, m's) with m'>=2, gcd(r,s)=1, 2<=r<s, ordered by max degree:
(4,6); (6,8) [2(3,4)]; (6,9) [3(2,3)]; (4,10), (6,10) [2(2,5), 2(3,5)]; (8,10); (8,12), (9,12); (4,14), (6,14), (10,14); (6,15), ...
The r=1 wall is a separate cell. Only m'=2 with r=2 has a 4-braid end C_{2,a}(T(2,s)), which is the one the existing code
and the reviewed census cover. So the next type decided here is (4,10). (6,8) and (6,9) have 6-braid ends and were not reached.
(4,10), I=1 (SP composition: mu=2e, cusp (2,2e-1), e<=g(J) = (a_2+7)/2 <= 12):
- e=2 (mu=4): no transitive action with a 2-cycle meridian at any level (hm_410.log). Excluded.
- e=3 (mu=6): 39 classes at a_2 in {5,11,15,17}, all with rho(h)|M=1 and 3 not dividing B in {-2,4,8,10}. All fail (*)
  (calib_410_mu6.log). Excluded, given transitivity.
- e=4 (mu=8): inside the scope of C_20260922_SI_MPRIME2_BOUNDED_END_COVER_EXCLUSION (IPWS: all (4,10) levels, mu in {7,8}, e<=4).
  No source-consistent cover survives there. Excluded.
- e>=5: OPEN. The Luna (4,6) cusp lemma has no (4,10) analogue. cusp410.py finds exact rational special-infinity
  (kappa=3, a_2=17) birational (4,10) curves with cusps (2,9), (2,11) and (2,13) (e=5,6,7), with linear-solution nullity 5, 4, 3.
  At N=15 only a degenerate nonbirational degree-8 q remains at the sampled (A,B). Two routes confirm each: the involution
  route (conditions) and the s = t sqrt(1+At+Bt^2) route (first odd s-coefficient exactly at s^N). Birationality holds by
  gcd(p-p(3/7), q-q(3/7)) = t-3/7. At a_2=17, B=10, so e=5 passes (*) whenever rho(h)|M=1. The cell (4,10), a_2=17,
  e=5, mu=10 survives cutoff plus Lemma W: this is the first gap.
Retired implication: "a Luna-type algebraic cusp cutoff 2e-1<=7 plus the mu<=8 census closes the next type". It fails
for (4,10). Only ord_t p=2 at random (A,B) was sampled; the other orders and special (A,B) only enlarge the range.

## 5. Non-claims and files

No closure of (4,10) or of any type at e>=5; no status change; no JC2 claim. The quasipositivity citation in s.2(a) is
quoted, not re-proved. s.2(b) is the load-bearing check. Every run is under 120 s; the (8,4) run takes about 103 s.
Files: calib.py (class exponents for Lw and Lb, and commutation), hm_test.py and one.py (rho(h)|M census), cusp410.py
(exact cusp curves with a two-route check). Logs: calib_46_mu6.log, calib_410_mu6.log, hm_46.log, hm_410.log,
one_s5_a7_8_4.log, cusp410.log. SHA-256 prefixes are in hashes.txt.
