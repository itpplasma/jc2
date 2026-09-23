# Review: bb2-r5ii-hm2-survivors (budget/Sigma on the hM=2 one-singular-corner survivors)

## Card
- VERDICT: FAIL at the first bad bridge (proof.md s.2 and s.4, "removes exactly 239"). The filter reads mu at one representative pair (r,s), but mu is not a function of the survivor tuple.
- BAD BRIDGE 1 (decisive): mu = rs(e1+e2-t+sum 1/A)/L0 depends on (r,s). enum_hm2 keeps rs[0], the smallest admissible pair, which is also the pair with the smallest mu. 1444 of the 1587 classes have more than one admissible (r,s). 191 of the 239 "killed" classes pass mu>=2max(e1,e2) at another admissible pair.
- Example (checked by hand): (t=0, a1=5, a2=2, g=8, L0=7, e1=11, e2=3). At (2,5), mu=20<22 and the class is killed. At (3,4), mu=24>=22 and it passes.
- BAD BRIDGE 2 (derivation; conclusion still true): "controlled by whichever e_j is locally larger" is not an argument. Both missing primes lie over the one irreducible C (registry: hM = missing primes over C). Sigma's M = sum f_i m_i = e1+e2 (d = mu-e1-e2, as in bb1 s.2). So a point with b_z>=2 gives mu >= 2(e1+e2), which is stronger. 2max(e1,e2) follows from it.
- REPAIRED STATEMENT (ECS, window of enum_hm2): Sigma + NODE_FREE give mu >= n_z + 2(e1+e2). Of the 11994 (class,(r,s)) pairs with integral mu, 11668 survive. At the class level, 1519 of 1587 survive and 68 classes fail at every admissible (r,s). The author's 2max bound, applied correctly over all pairs, leaves 1539 classes (48 excluded).
- SCOPE of the repair: CONDITIONAL on H2/Lemma S (IPWS of a COND implication: row 8c, B3, the Seifert pull-back QC, w8r3 s.2). It also rests on Sigma (AP, a restatement of the IPWS budget (B)), on NODE_FREE (IPWS) applying with Y singular at hM=2 (inherited from w9r2 s.3, AP), and on the enum_hm2 window.
- The 1348 author survivors are genuine survivors of the 2max test, since each passes it at rs[0]. Only the exclusion direction fails.
- CONTROLS: the plane enters only through Sigma's d-1 (chi(C^2)=1). The C*xC control reads d and fails there. For the 3D control and RK there is no curve adjunction and no S^3. The Briancon control has no mate. These are unchanged from bb1/w9r2 and I accept them.
- NOVELTY: registry grep ("hM=2", "1587", "max(e1") finds no prior hM=2 Sigma reduction. The flagship tuple (t=0,a1=1,a2=4,g=2,L0=5,e1=9,e2=1) has the single pair (2,3), with mu=12 < 20. It is excluded, conditional on the inputs above.
- FLAG: no-progress for the claim as stated. The repair above can replace it once a fresh review has checked it.

## 1. Frozen inputs
Base dceb9de8, with the files untracked in the worktree. sha256 prefixes: proof.md 3f35d7ce554728e9, reduce_a.py eaa6a03f2ecc4ddd,
reduce_b.py 267823af29478b95, survivors_a.json bc4bafd89b0da59c, enum_hm2.py ce7ca7e0ee02b57e. Reviewer
scripts: oracle.py d4f82a233b1d9ec6 and pairs_check.py 37f0e2a6a76a5452, logs beside them. Both exit 0 and run in seconds.

## 2. Reconstruction of the Sigma step
Sigma (gluing-two-branch s.2) is for an irreducible S_F with missing curves Z_i over it:
mu = n_z + Delta_z + b_z M, Delta_z >= 0, M = sum f_i m_i = mu - d. At hM=2 with f_1=f_2=1 (Theorem R),
M = e1+e2. This agrees with bb1 s.2's d = mu-e1-e2 and with the base relation. The normalization of C is A^1
(each M_j is A^1 and maps birationally onto C), so NODE_FREE's boundary (complete, irreducible, reduced, A1-normalized,
all finite points unibranch) is met or C has a finite z with b_z>=2. So mu >= 2(e1+e2), i.e. d >= e1+e2.
The per-branch lower bound deg_x >= m_i at a point x of Z_i over z needs only a normal Y and a finite map. It survives
the quotient point z_s. The author's text treats the two curves as if they could sit over different branches of
different curves. That is not the hM=2 setup, and it gives the wrong (weaker) inequality.

## 3. Computation
Oracle (oracle.py) works in integers only. It clears (4.4'') to L0 = D a1 a2 t - a1 a2 sum(D/A) + D(a1+a2), and it enumerates
all admissible (r,s) per class. It reproduces the 1587 classes (max L0 = 963), and its "2max at smallest (r,s)" set
equals survivors_a.json exactly (1348). So the author's arithmetic is right for the pair the author picked.
pairs_check.py is a second path: Fractions, L0 outer, a2 solved from (4.4'') given a1. It gives 11994 pairs and 1587 classes.
Under 2max, 11743 pairs and 1539 classes survive. Under 2(e1+e2), 11668 pairs and 1519 classes survive. The two paths agree on every count I compared.
The author's two paths A and B are not independent at the decisive point: both take rs[0] and the same mu formula.
Their MATCH certifies the arithmetic but not the choice of (r,s).

## 4. Dependency closure
New input: the transfer of Sigma to hM=2. Its correct form (M = e1+e2) is immediate from Sigma's own statement, and I passed it
above. Inherited inputs: H2 (IPWS restatement; its content is COND on row 8c, the gate), B3 (COND), Sigma (AP),
NODE_FREE (IPWS; its use with singular Y is AP from w9r2). Nothing in the repaired cut is unconditional.
Not applied, as the author states: the oriented lens matching, which needs the B2 twist tied to K_cap,1 at hM=2. That gap stands.

## 5. Required fix
Replace "1587 -> 1348, 239 killed" with the per-(r,s) statement in the card, using mu >= 2(e1+e2). Store survivors as
(class,(r,s)) pairs, and make every later filter (lens, cable handle) act on pairs, not on rs[0].
