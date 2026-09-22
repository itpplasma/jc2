# Review: r1-r4-tube-chain-n3 (fresh independent reviewer, Opus, 23 Sep 2026)

- Verdict: **INDEPENDENT-PASS-WITH-SCOPE** for Theorem A on the Zariski-open stratum U_{s,tau} (all 13 types in T). It **FAILS as stated** on the full class when k+=0 or k-=0.
- Scoped theorem: take C=(t^3-3t,q(t)) with only ordinary nodes as multibranch points, type (k+,k-) in T, and q(1)!=q(-2), q(-1)!=q(2). Then some tube connectors give H_0=F_3, so G=<K_+,K_-,m> (whiskered in one tube). With C/284 Thm 4.1, C is not S_F of a Keller map with mu>1. The side condition holds automatically when k+,k->=1.
- First bad bridge: section 1(b) and Lemma 3 claim that "U_{s,tau} is exactly the class". This fails for k=0. An ordinary node can pass through the SMOOTH vertical tangency, with the branch t=+-1 vertical and t=-+2 transverse.
- Explicit example (exact, rev_vtnode.log): q=3t^4-17/3t^3+3t^2-t has type (1,0) and 2 transverse nodes, at x=18 and x=2 (pair t=-1,t=2). It is in the stated class but not in U. The author's own census rejects it: third-point-ok False, misread as k_-=1. So the code encodes U, not the class.
- Affected types: (1,0),(2,0),(3,0), their mirrors, and (0,0) on that stratum. For (0,0) the zero-excess exclusion may already cover it; I did not check this. The types (1,1),(2,1),(1,2),(2,2),(3,1),(1,3) are unaffected.
- Exact checks, reproduced by a different code path: Puiseux odd exponents, node variety over QQbar, transversality, (R) over exact real algebraic numbers, and minimality via symbolic Puiseux conditions. All 8 models, their mirrors, B4, L5 and M01 are CLASS True with (R) True, and all minimality rows agree.
- Numerical oracle (my own code path): Artin/Hurwitz substitution on real-order swap events, loops re-based on the carried strand's stem, union-find Stallings folding. H_0=F_3 on every real model. The e=3 dirty control is NOT F_3 on all 5 noded models.
- Lemma 4 evidence: the same whiskers give H_0=F_3 after stabilizing q_tau+eps h to degrees 5, 7, 8, 8 at eps=1e-3 and 1e-2. C7 and C8 replay the author's complete runs (C7 j0=1 F_3, C8 j0=0 F_3, the other j0 incomplete) on both base fibres.
- Dependencies: only C/284 Thm 4.1/(4.2), which is IPWS via C/285 (C31, C126, C201-202 reviewed there), plus the standard ZvK surjection (f is monic in y). Lemmas 1-4 are now independently reconstructed.
- Frozen inputs: base 6575d292, untracked dir. sha256 prefixes: proof.md 83abc3713ee2c989, census 85b25509, run_census 92b3de3a, models 88e775d8, models_head 19b4d827, minimality e5e273f7, oracle_gen 49a147fd, dump_curves 8c7b0013.

## 1. Reconstruction of the decisive steps

(a) Frame. f is monic of degree 3 in y, so ZvK gives F_3 -> G onto for a generic vertical line. The shear (x, y-cx^{s/3}) preserves the fibres, the types and G. gcd(3,s)=1 makes t birational ([C(t):C(p,q)] divides gcd(3,s)). delta_aff=(3-1)(s-1)/2=s-1, so N=s-1-k+-k-. Correct.
(b) Unibranch singular points need p'=0, so t=+-1. Two nodes in one fibre would need 4 strands. The only node in a fibre x=+-2 is the pair {+-1,-+2}. When k>=1 this is a two-branch point with a singular branch, which the hypothesis excludes. **When k=0 the two branches are smooth and transverse (p'(-+2)=9), so the point is an ordinary node** (see the card). The Disc multiplicity at that fibre is then 3, so this curve has 1+N distinct Disc roots, not 2+N. U is contained in the class, but the converse fails exactly here.
(c) Lemma 1 holds. D_+ and D_- each contain b0 near j0, and their intersection is one disk. Van Kampen gives F_2 *_Z F_2 = F_3, and the union is a disk carrying all 3 punctures. Changing the tube offset angle multiplies by powers of m, which lies in both disk groups.
(d) Lemma 2 holds. For x in (-2,2) the roots are t1<-1<t2<1<t3 and all strands are real. (R) means exactly that strand 2 never meets 1 or 3: a node with parameter t2 in (-1,1) forces the partner to be real. The 1-3 collisions are transverse (ordinary, non-vertical), so y1-y3 changes sign. The end orders are y2<y1<y3 near x=2 and y2<y3<y1 near x=-2, which forces an odd number of swaps. Every swap is a half twist sigma_2^{+-1} of positions 2,3 (strand 2 stays at P1), so an alternating choice of detours gives e=+-1. The disk geometry D_+ = nbhd([P1,P2-eta] ∪ half circle ∪ [P2+eta,P3]) is correct. The whiskers ride beside t2 in (-1,1), which is smooth and non-vertical, so they are tube paths.
(e) Lemma 3 holds. A_{s,tau} is affine linear. U is open: degree s and exact type are open conditions, and "distinct Disc roots = 2+N" is the maximal count because Disc has degree 2s (lead ~ lead(q)^6) and every root at x!=+-2 has multiplicity >=2. U is also dense, so it is connected. Transport works by isotopy extension in x, with compactness supplying uniform gaps. At the target curve the disk can be slid radially into C's own Milnor ball, so K_c is the true local group.
(f) Lemma 4 holds, and the key point is real: t_i(x) does not depend on q, so the strands move uniformly on compact W. Disc_eps roots tend to Disc_m roots or to infinity. By Hurwitz no extra root approaches +-2, because the multiplicity 2k+1 is kept. The line q_m + C h meets Z in finitely many points.
(g) Consumer. The whisker endpoints lie on small vertical (transverse) circles around smooth points z_i in B_i. These circles are fibres of one tube P over C^o, with varying radius as C/284 section 2 allows. m is the normal circle at b0, so rho(m) fixes R pointwise (C/284 section 3). By (4.1) the local groups share a retained fixed sheet s*, so rho(G) fixes s*, which forces mu=1. For a smooth vertical tangency the disk group maps into <m>, because the circle transports inside P. In the (0,0) case on U: G=<m>, (4.2) gives d=1, and a cyclic transitive group with a fixed point forces mu=1.

## 2. Applicability and controls

- Plane input: only C/284 (4.2), chi(A^2)=1 with an étale retained structure from C31. Hypotheses checked: C=S_F irreducible, normalization A^1, only ordinary nodes plus k>=1 unibranch points. The out-of-U curves also satisfy C/284; what fails there is generation, not the consumer.
- The proof fixes p=t^3-3t. A cubic coordinate with a single triple ramification (p~t^3) is not covered. The card is accurate here, but the summary phrase "every degree-3-coordinate curve" overstates it.
- Fold-cusp (z^3+wz, w): generation holds (B_3 = local cusp group), and the map is ramified, not étale. It therefore fails at the C/284/C31 retained-étale hypothesis, i.e. at (4.1). The author's stated reason "chi(source)=0" is imprecise, but the failing line is placed correctly: after generation, at the Keller consumer.
- Dirty-connector control: e=3 gives a proper subgroup in my oracle, so the connector choice is load-bearing, as the author says.
- 3D control: this is plane-curve ZvK generation plus the plane Euler identity, so it does not transfer to the C3 map. The failure there is correctly at step (a).
- PP, RK, Briancon, Henon: the placement in the card is consistent. I did not rerun these.

## 3. Required repair and next steps

1. Restate Theorem A and section 1(b) with the hypothesis q(+1)!=q(-2), q(-1)!=q(2) (automatic when k+,k->=1). Alternatively, prove the VT-node stratum separately. There the fibre x=+-2 carries a node group Z^2 through all three strands, and C/284 gives no common tube-frame fixed sheet for node groups directly.
2. The first gap for all types remains as the author states: types outside T, and a uniform real (R)-model.
3. The oracle words are floating-point evidence. The theorem itself does not use them: Lemma 2 is a proof, and all model data are exact.

Files (all in review-opus/): rev_exact.sage, rev_models.sage/.log, rev_vtnode.sage, rev_vtnode_census.sage, rev_vtnode.log, rev_kernel.sage, kernel.out, rev_oracle.py, rev_run.py/.log, rev_complex.py/.log.
