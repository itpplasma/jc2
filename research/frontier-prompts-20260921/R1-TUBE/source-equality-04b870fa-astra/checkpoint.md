# Source-equality R1 checkpoint

21 September 2026. Author: GPT-6 Astra Pro. AUTHOR-PROOF; independent review pending. Universal R1 and JC2 remain OPEN.

## Exact target and owned scope

This continuation supplies an actual-source ramification-index equality theorem and its full finite normalizer in the one multiplicity-two bad-point case. It is complementary to the existing one-bad-mult2 and BP21 workers. Only source-equality-04b870fa-astra/ is written. Other authors, PLAN.md, graph, and independent reviews are untouched.

## Results

1. At the complete original-source/C126 scope for arbitrary finite analytic branches,

       mu-1 = sum_i(e_i+I_i J_i) - sum_(y,beta) L_(y,beta),
       J_i=ind(sigma_i), I_i=sum(m_beta-1), L_(y,beta)>=0.

   Here e_i is total missing sheet degree, not just moved support. The branch generator and actual orbit-to-defect adapters are proved. For a polynomial normalization I_i=deg gcd(p_i',q_i'). This sharpens BP21's conditional support bound; it does not produce an absolute degree bound.

2. If C is irreducible with N>=1 ordinary nodes and exactly one other point, a multiplicity-two unibranch singularity, equality forces mu=2e, e>=2, and exactly one global missing prime with residue degree ONE and normal index e. The target cusp is (2,(2e-1)v) for positive odd v. The half-retained equality is credited to one-bad-mult2; the index equality supplies the residue-one step without its cap premise.

3. The SAME actual finite normalizer is smooth everywhere. At the missing cusp its finite map is analytically (u,z)->(u,H_e(u^v,z)); the missing prime has germ (2,v). The global actual image is S_(2e) for even e and A_(2e) for odd e. Pic(Y)=Z[M] and K_Y=(e-1)[M]. Full permutation generators, not fingerprints, identify the local cover.

4. The global smooth-surface repair is refuted at its weaker scope by Y_k=(P1 times P1) minus graph(z=x^k), k>=2. It has open A2, one missing affine line, canonical coefficient 2k-2 and a global exact regular plane-volume extension. An explicit finite map (y,x^(2k)y+x^k) exists but has affine critical points. This is NOT a Keller source or a refutation of the actual equality theorem.

## First open implication

The global original-source compatibility is not disproved: exclude or exploit the ORIGINAL finite pair P,Q on this Y, with no affine critical point, prescribed local normalizer and all actual infinity data. Neither smoothness, the exact form, an unrelated finite map, nor the alternating/symmetric image settles it. No marked cap/corner is produced. Multiple bad points and higher multiplicity also remain in the universal R1 residual.

## Commits and synchronization

Initial main 04b870fafef02b513a6ff5a4a7407f8ec513b4d5. Fresh 5c7bb2c6c5610db9088ec23e2fb86b358fc14862 before proof write.

- 91c947bed16241ded858be2dbe95b8f45d2a7d34: proof.md.
- d84692a8b71251903c9ca1803ce21a079797151f: local-normalizer.md, based after refresh to 9edaecca1ebd81f2e84ca39807488a2fba70a0d4.
- de0d5e6db298572d3142044afac831832d4916d0: global-control.md, after main 5d564e3acbde6ae5f878d46c070e2c7e794c2da1.

Intermediate main 29535ff189a9550a8247d9b8116252155823ad10 and subsequent comparisons changed no direct mathematical input. The checker/review packet was rebuilt on 2c67a47793e7fdb6d84ce6dbcccbc35775ae2bf8 after a concurrent T123 commit, rather than moving main back to its old base. GitHub API publication only, never a claimed local git push or force update.

## Validation

Final replay: source checker 9,286 checks, global checker 149 checks; thirteen deliberate mutations detected in total. Python 3.13.5/SymPy 1.14.0. See execution.md and checks-summary.json. Universal topology/geometry are paper arguments and require independent review. No reviewer has been invoked, no proof-status promotion, no whole-repo gate or Lean run, and none of the four unrestricted inverse identities is newly proved.
