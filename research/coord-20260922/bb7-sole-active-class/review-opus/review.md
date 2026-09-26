# Fresh independent review: bb7 sole-active class ((V), Lemma MG, Cor. SA)

## Card
- VERDICT: INDEPENDENT-PASS-WITH-SCOPE for (V), Lemma MG and Cor. SA (SA1-SA4) at the F2 Section-1 package scope.
- (V): all three bb6 supports S1-S3 are excluded, for any rho, any mu and any inactive companions. Ground: W is contractible (Thm 3 / IB), or ONE_FIBRE applies.
- MG: r(s-c) >= mu-1 and s <= m_W <= mu/2, so r >= 3. Reconstructed independently: Step 1 is standard ZvK surjectivity, Step 2 counts orbits, Step 3 is F2 (L) plus Input 4.
- SA2 (transposition gives mu <= r+1), SA3 (r=3: mu=5 impossible, mu=6 pinned to one 3-cycle, m_W=3, image A_6) and SA4 are correct.
- Not a class closure. R7(v) stays OPEN. The first gap is correctly stated: r>=3, mu=6, A_6.
- Plane input: Step 3 only (Theorem A, (L)/(HS3), Lin-Zaidenberg in Thm 3/IB). Step 1 is NOT plane-specific (see s.4).
- Oracle: my own Python brute force (review-opus/oracle.py, oracle.log), with no GAP and no presentations. It agrees on every checked claim.
- Scope inherited: F2 Input 1 says "smooth affine lines". The steps used need only Theorem A's disjoint lines with bijective normalization (s.3).
- Base 68f61227. Inputs sha256/16: proof a5747c8adffdf0e1, filters 193efece9c1a6efa, mg_check 79d159acbec23bb1, mu6 e9d16c3da6ca1cc6.
- Non-claims: I did not replay the zvk2/zvk3 pi_1=Z verdicts, which are illustrative and carry no load. Novelty is not certified.

## 1. (V) the bb6 survivors
(a) Checked against bb6 proof.md rows 76-78. In S_5, a=(1,2,3) and b=(1,3,4) fix 5. In S_3, a=b=(1,2) fixes 3. Both actions are
intransitive, so neither is a sheet action. (d) W={y^2=x^m}, m=3 or 5, is the image of t->(t^2,t^m), which is injective.
So W is homeomorphic to C, hence contractible. W is the sole ramified image, so B=W. Thm 3 (R30_Y2_RAMIFIED_ONLY_CYCLE_MONODROMY,
Luna IPWS, review 165) requires a non-simply-connected component of B, and gets a contradiction. Its s.1 explicitly separates B
from D, so inactive companions (lines sharing W's end, any contact) do not enter. (c) p(t)=t^2 is a collapsed fibre, and
registry l.375 (C_20260923_ONE_FIBRE_ACTIVE_CORE, IPWS) covers arbitrary inactive components. (b) is a finite corroboration. Its
content is MG at r=2. Each of (c) and (d) suffices alone. PASS.

## 2. Lemma MG, reconstructed
Setting. Keller implies pi is etale on X. Y is normal and T is smooth, so by purity pi is etale over T\W. The monodromy rho of
pi_1(C^2\W) is transitive of degree mu. Theorem A (IPWS) makes the missing primes disjoint A1 curves. A finite image of A1 has
normalization A1, so W^nu=A1 through Theorem A alone. The author's citation of G0 (AUTH, R19 OPEN) is not needed.
Step 1. I checked: Res_t(p(t)-x, q(t)-y) = lc(p)^{deg q} prod_i (q(t_i)-y). It is monic in y of degree r=deg p, and reduced
because eta is birational. So x|W is proper and there are no vertical asymptotes. Over a disc D containing A and a base loop
system, pick K > max|y| on W. The lifts z->(z,K) bound the discs D x {K}, which miss W. The sequence
pi_1(fibre) -> pi_1(E) -> pi_1(C\A) -> 1 plus the codim-1 deletion (a surjection) show that the r fibre meridians generate
pi_1(C^2\W). Each is a meridian at a smooth transverse point. W_reg is connected, so all are conjugate to the generic meridian.
If x is constant on W (r=0), W is a line, which is contractible and excluded. PASS.
Step 2. Build a union-find graph with l-1 edges per l-cycle. Then #orbits >= mu - sum ind(g_i) = mu - r(s-c). Cycle type of
sigma: f_j cycles of length e_j per ramified prime over W. So s=w_W, c=sum f_j and ind=s-c. PASS.
Step 3. Theorem 3 / F2 Input 4 gives a finite v with r_W(v)>=2. I re-derived (HS3) from finite flatness. Normal surface over
a smooth surface gives CM, hence flat. X-points have length 1. A boundary point on Z_j has length e_j k_j(t)+b_j(t), and its
germ maps to ONE branch of W because Z_j is unibranch. The Z_j are disjoint, so no length is counted twice. This gives
0 <= mu - r_W(v) m_W - ... , and so w_W <= m_W <= mu/2. This is F2 Theorem 1's own proof (IPWS). Remark: the naive local version
fails. For (u,v)->(u^2,v^2) with both axes missing, one germ carries both branches. Theorem A's disjointness is what excludes this.
Conclusion. Cycles have length >= 2, so c >= 1. For r <= 2: mu-1 <= 2(s-c) <= mu-2c <= mu-2, a contradiction. PASS.

## 3. Corollary SA and dependency closure
SA2: s=2 and c=1 give r >= mu-1. For r=3, mu <= 4. mu=2,3 are closed (registry l.193) and mu=4 by Domrina (QC l.194). PASS.
SA3 (r=3). mu=5: s<=2 gives s-c=1 and 3<4. Impossible. mu=6: 3(s-c)>=5 and s<=3 force s=3, c=1, so one prime with e=3,
f=1. Then m_W=3. (HS3) at a collision forces r_W(v)=2, B_v=0, no other D' through v and #F^-1(v)=0. By (HS2), the
companions plus B equal 2. By hand: a 3-cycle cannot preserve a block system on 6 points, so the group is primitive. Jordan's
theorem then gives A_6. The oracle computes order 360 on all 576 transitive triples. PASS.
SA4: pi_1 = Z makes G cyclic transitive, so the meridian image is a mu-cycle and s=mu>mu/2. PASS.
Closure. Theorem A (IPWS l.201). F2 Thm 1 and (L) (Luna IPWS, conditional on reviewed essential-jets Inputs 1-4). Thm 3 (IPWS,
review 165). ONE_FIBRE (IPWS). Domrina (QC). Step 1 is standard topology, reconstructed here. IB and (HS3) in
docs/uniform-small-support-monodromy.md are still AP, but they are redundant with F2 (L) and Thm 3. Scope note: F2/Thm 3 Input 1
states "smooth affine lines". I read the Thm 3 proof and the (L) derivation. Both use only disjointness and a bijective
normalization (k_q=f at the single vertex preimage). So the scope is Theorem A's scope.

## 4. Controls
- Fold cusp (z^3+wz,w), mu=3, r=2, s=2. Step 2 passes (2>=2). It fails s<=mu/2 because the ramification is in the source,
  there are no missing primes, and IB/(L) do not apply. The argument fails exactly at the plane/boundary step. Consistent.
- 3D control (docs/control-normalization.md, degree 3). The author says it fails Step 1 ("no plane-curve ZvK"). That is
  imprecise. Zariski-Lefschetz generation by the meridians of a generic line also holds for hypersurface complements in
  C^3, so Steps 1-2 carry over. The real failure is Step 3: a fibre point has length 3=mu, which violates NT/(HS4), the boundary
  is not a set of disjoint A1 curves, and there is no Lin-Zaidenberg. With mu=3, the analogue s<=1.5 is impossible, so the 3D
  control must break Step 3. This only corrects the attribution. The decisive property of dimension two is Step 3.
- C* x C, RK, Danielewski and Briancon each lose Theorem A, the finite budget or the mate, and so fail Step 3 or the hypothesis. Consistent.

## 5. Computations (independent oracle, different code path)
review-opus/oracle.py is pure Python: tuples, union-find orbits and closure (timeout 120, exit 0). It found:
(i) Pairs of conjugate (a,b) in S_mu with aba=bab or ababa=babab, transitive, mu<=7: 0 have s<=mu/2 (both groups).
(ii) r=2, mu<=7 and r=3, mu<=6: no violation of r*ind>=mu-1. The only windows with 2<=s<=mu/2 are r=3 mu=4 (transposition,
16 tuples) and r=3 mu=6 (3-cycle, 576 tuples). This matches mg_check.g. For r=2 there is no window.
(iii) Every transitive <three 3-cycles> on 6 points has order 360.
I also replayed filters.g and mu6.g in GAP and reproduced the author's counts (HS=0 throughout, [360,true,false]).

## 6. Recommendations (non-blocking)
- Replace the G0 citation with Theorem A. Rephrase the 3D-control line so that it names Step 3 (NT, disjoint A1 boundary,
  Lin-Zaidenberg), not Step 1.
- Mark FA/14's "smallest R7(v) = bb6 supports" as stale. The honest first open datum is r>=3, mu=6, A_6.
