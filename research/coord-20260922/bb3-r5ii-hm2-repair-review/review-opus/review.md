# Fresh review: bb3-r5ii-hm2-repair-review (repaired hM=2 Sigma filter, 1519 survivors)

## Card
- VERDICT: INDEPENDENT-PASS-WITH-SCOPE (EXACT-COMPUTATION-SCOPED to the enum_hm2 window; the inputs stay CONDITIONAL).
- VERIFIED: 1587 base classes, 11994 (class,(r,s)) pairs, all with integral mu. Under mu>=2(e1+e2), 11668 pairs and 1519 classes survive and 68 classes fail. The survivor SETS agree too (symmetric difference 0).
- SMALLEST: mu=20. Exactly two pairs reach it: (t,a1,a2,g,L0,e1,e2,r,s)=(0,5,4,4,9,7,2,4,5) and (0,7,2,4,9,5,4,4,5). Both were checked by hand.
- ALSO: under 2max(e1,e2), 11743 pairs and 1539 classes survive. The flagship (0,1,4,2,5,9,1) has the single pair (2,3) with mu=12<20, so it is excluded.
- NEW ORACLE: at t=0 the test does not depend on e: a class survives iff L0 has a coprime pair with (r-2)(s-2)>=4. This agrees on 443/443 t=0 classes.
- SCOPE: the claim is arithmetic only. The Sigma transfer M=e1+e2 passes as a conditional step. It needs H2/Lemma S (COND, row 8c), B3 (COND), Sigma (AP), NODE_FREE at singular Y (AP), Theorem R f_i=1 and the a_j<=40, g<=12, cones<=13 window.
- DEFECTS (non-decisive): (1) build_classes is a near-verbatim copy of enum_hm2.py, including the vacuous `(1-D*a2)%1`. It is independent only at the pair-scoring step. (2) Section 3 says pairs_check.py and oracle.py were not accessible, but both are committed in bb2-r5ii-hm2-survivors/review-opus/. That is a provenance misstatement.
- CONTROLS: none is load-bearing for a count. The 68 exclusions depend on NODE_FREE (plane) and on (4.4'') (S^3, |H_1|=1). C*xC fails at S^3, the 3D control has no curve adjunction and Briancon has no mate. These are unchanged.
- FIRST GAP (unchanged): the oriented lens matching and the cable-handle obstruction on the 1519 (11668 pairs). No cell closes.
- FLAG: progress (review of the checkpoint arithmetic). No graph status change is implied.

## 1. Frozen inputs
Base 3a495f80. The reviewed files are untracked. sha256 prefixes: verify.py 63288329534dcbb2, review.md 86a1b65fc17110e7,
verify_result.json 2d808c4f91292777. Rerunning verify.py (a copy redirected to scratch) gives byte-identical JSON content and exits 0.

## 2. Mathematical step (reconstructed)
gluing-two-branch s.2 defines Sigma for irreducible S_F=C: mu = n_z + Delta_z + b_z M, with Delta_z>=0 and M = sum f_i m_i = mu - d.
At hM=2 both missing primes lie over the one irreducible C (R5, not R7), with f_i=1 (Theorem R) and m_i=e_i. So M=e1+e2,
which agrees with bb1 s.2's d = mu-e1-e2. NODE_FREE gives a finite z with b_z>=2, so mu >= n_z + 2(e1+e2) >= 2(e1+e2).
Setting n_z=0 gives the weakest bound, so the test is necessary and the direction is right. mu = rs(e1+e2-t+sum 1/A)/L0
depends on (r,s), which the class does not fix. Excluding a class therefore needs every admissible pair to fail, and verify.py does exactly this.
On all 1587 classes, mu increases in r, so a class survives iff its largest admissible pair survives.
2max(e1,e2) < 2(e1+e2) because e_j>=1, so the repaired bound is the stronger one. That is consistent with 1519 < 1539.

## 3. Independent oracle (review-opus/oracle2.py, oracle2.log; exit 0, 4.8 s under timeout 120; sha256 prefix 31705f5ebca22214)
The code path differs from verify.py, enum_hm2.py and pairs_check.py:
- integers only (no Fractions);
- the outer loop is (t, cones), then L0 up to 1200 (a priori bound: t=1 gives L0 <= a(2A-1)+A <= 1013, and the observed max is 963);
- a2 runs over divisors of L0-1;
- a1 is SOLVED from (4.4'') with denominators cleared: a1(a2 N + D) = L0 - D a2, where N = tD - sum D/A;
- g is SOLVED as L0^{-1} mod a1 by a modular inverse rather than searched;
- mu is an integer-divisibility test.
It reproduces every headline count, and it matches verify.py as sets of base and surviving classes.

## 4. Hand check of the minimum
(0,(),5,4,4,9,7,2):
- L0 = a1+a2 = 9, e1 = (36-1)/5 = 7 and e2 = 8/4 = 2;
- 4 | 1-5 and 5 | 1-16;
- B3 holds: 4 <= 6;
- the pairs are (2,7) with mu=14 < 18, and (4,5) with mu=20 >= 18, so it survives.
The mirror (0,(),7,2,4,9,5,4) has e1 = 35/7 = 5 and e2 = 4, with 2 | -6, 7 | -7 and 4 <= 4, and gives mu=20 at (4,5).
Why nothing smaller exists: at t=0 the test reads rs >= 2L0. That fails for every L0 <= 8 ((2,3), (2,5), (3,4), (3,5)).
L0=9 first admits (4,5), and there mu = 20(e1+e2)/9 with 9 | e1+e2.
The t>=1 cells have minimum mu >= 20 on the oracle.
Per t, [fail, survive] = t0 [46,397], t1 [22,627], t2 [0,495].

## 5. Dependency closure and novelty
New inputs: none beyond the Sigma transfer, which passes conditionally in s.2. Every upstream input is COND or AP as listed in the card.
docs/results-registry.md line 12 and coverage refresh 10 already cite the mu=20 pair. This review adds the fresh
independent confirmation, the set-level agreement and the e-free t=0 criterion. It closes no cell of R5(ii) hM=2.
