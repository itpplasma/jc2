# Fresh independent review: Lemma T, Lemma F, Corollary SF, R4 f=2 mu=11 smooth-partner closure (bb7)

CARD
- VERDICT: INDEPENDENT-PASS-WITH-SCOPE for Lemma T, Lemma F and Corollary SF. Claim (4) (mu=11 closes for smooth D') is CONDITIONAL on bb6 R1-R2 (unreviewed).
- SCOPE SF: an actual plane Keller map whose ramified part is exactly C_1 u C_2, both A^1-normalised, with a shared end q, C_2 smooth
  and leading ratios at q distinct. The contact at the affine mutual points and Y are arbitrary. Reach: the (2,3)/(1,3) pair with exactly two ramified components.
- SCOPE (4): R4 f=2 at mu=11 with smooth D', given R1 (ramified part = D u D' exactly) and R2 (D = {x^2=y^3}, D' has smooth branches). Separated ends fall to SP. The disjoint case is vacuous.
- Reviewed inputs used: Theorem SE and Lemma G (bb5, Opus+Luna IPWS); Theorem SP (IPWS). Quoted inputs: AMS, Abhyankar-Moh, Kleiman, classical ZvK
  (curve proper over the base), and Jelonek's uniruledness (so every missing curve is A^1-normalised).
- NEW REVIEW CONTENT: the general Lemma I contact formula for distinct ratios (the SE review left it unreviewed) is reconstructed here by a Newton-polygon argument, including the m=0 and a=0 edges.
- ORACLE: a non-Sage numerical braid-monodromy engine, with my own curves, translate and projection. For a NON-GRAPH smooth (2,4) partner it gives B_3 x Z with the D' meridian
  literally central. The affine counts are 2n for every translate. I reran one Sage run of the author's and it matched byte for byte.
- NOT established: (B) for singular partners, including (L) and the nodal (2,4) and (3,4) partners; the completeness of the s.4 residual list; (B_k), k>=3; mu>=12. JC2, R4 f=2, R7 and row 8c all stay OPEN.
- Frozen: base 68f61227 (the directory is untracked). proof.md sha256 6c9fc393..., zvk_smooth_partner.sage sha256 cb192dfc... Nothing outside review-opus/ was written.

## 1. Reconstruction
Lemma T. Let nu: A^1 -> D' be the normalisation. If D' n D is empty in C^2, then g(s) = (x^2-y^3)(nu(s)) is a polynomial with no zeros, so it is a
constant c. Here c != 0, since otherwise D' is contained in D and so D' = D. Then D' lies in x^2 = y^3 + c. That curve is smooth affine with a smooth point at
infinity [1:0:0], so its genus is 1. A nonconstant map A^1 -> E extends to P^1 -> E, which is impossible. VALID. The argument uses only that D' is rational,
so it is specific to the cusp partner, as the author says.
Lemma F. By AMS, C_2 = {f=0} with (f,h) in Aut C^2, and the same holds after translation. On the normalisation of C_1 (one place at infinity),
u = f_w o nu_1 is nonconstant. If it were constant, C_1 would be a level of a coordinate, hence smooth and disjoint from, or equal to, C_2+w. So u has a pole at the
single place, and u|C_1 is finite, which means no vertical asymptotes in the chart (u,y') = phi_w. S = critical values of u on C~_1 together with the u-values of Sing C_1.
The condition 0 in S means that C_2+w is tangent to C_1 or passes through Sing C_1. Kleiman (a transitive group in char 0) makes this a non-dense set of w. Over C - S the
projection is a locally trivial fibration, INCLUDING over u=0. Hence the monodromy of a small loop gamma_0 around 0 is the identity: it is
null-homotopic in C - S. With a far section, pi_1 over C - S - {0} is F_N x| F(gamma_0, gamma_j). Filling back the connected fibres over the
u_j kills the s(gamma_j). So G = <g_i, c | g = beta_j(g), [c,g_i]> = H x <c>, with H = pi_1(C^2 - C_1) and c a meridian of C_2+w (it is a small loop
near a point of the line u=0 far from C_1). N_2 = <c> is central, so [N_1,N_2] = 1 whatever N_1 is. Also N_1 = H, because C_1 is irreducible. VALID.
It is the classical "generic fibre of a proper projection splits off Z" lemma, moved to a coordinate line by AMS.
Lemma I for distinct ratios. Move q to [0:1:0], with u = x/y and v = 1/y. The C_1 branch has (ord u, ord v) = (b-a, b), so its local equation has a
one-edge Newton polygon with vertices u^b and v^(b-a). Substitute the C_2 branch, with orders (n-m, n). The weights of the two vertices are b(n-m) and n(b-a).
They differ iff a/b != m/n, and then the minimum sits at one vertex, with no cancellation from the interior of the polygon or from the higher Puiseux terms.
So (C_1.C_2)_q = min(b(n-m), n(b-a)). Translation changes u by O(v) and v by O(v^2). The order of u can jump only when m=0 (C_2 is then a line of
order n=1), and in that case the minimum is attained at the vertex v^(b-a), which does not use ord u. So (A) holds for all w, and the affine count bn - contact is
positive unless a=m=0 (equal ratios). VALID. At mu=11 (the frame q=[1:0:0], D: v=u^3) the author's direct count is n, since 3(n-m) >= 3n/2 > n when m|n. I agree, and the AM step is used correctly:
a smooth D' has m|n or m=0.
Assembly. SE needs (A) (above), (B) (Lemma F, with C_1 = D singular, so the meet hypothesis holds automatically) and an actual affine mutual point
(the count 2n >= 2, or Lemma T). The ramified part must be exactly D u D', and that is bb6 R1. SE plus Lemma G then exclude the map. VALID as a consumer.
The frame corrections in s.0 are right: y=p(x) with deg p >= 1 ends at [0:1:0] or [1:p_1:0], so it has separated ends and falls to SP; x=p(y) with deg p >= 2 is (m,n)=(1,k).

## 2. Dependency closure
SF: closed on reviewed SE and Lemma G plus quoted classical inputs. (The A^1-normalisation of missing curves is Jelonek's QC, already in
docs/literature-statements.yaml.) (4): it also consumes bb6 R1 (budget pin: ramified part exactly D u D', with no unramified missing curve) and R2
(D is the cusp cubic, b'=0). Both are AUTHOR-PROOF and unreviewed, so (4) is CONDITIONAL until R1-R2 get a review. SP (the separated case) is IPWS.
Novelty: the registry has no entry for a smooth partner, for a coordinate-line (B) or for mu=11 shared ends. bb6 R5 proved only the horizontal-line instance.

## 3. Computations
(a) contact_check.py (sympy resultant after my own linear change x -> x+2y/9, four translates each). The line (m=0), the graphs (1,2), (1,3), (1,4) and the
non-graph smooth (2,4) curve y+(x+y^2)^2=0 give affine counts {2,4,6,8,8} = 2n at every translate. Control: a nodal (2,3) partner with EQUAL ratio gives 4 != 2n=6,
so the contact at q exceeds n there, as expected when the leading forms coincide.
(b) zvk_oracle.py (numpy root tracking and Hurwitz action, using engine functions from the bb5 Opus reviewer's bm_oracle.py; no Sage/sirocco). My own
projection is (x,y) -> (x-4y/23, y+7x/29). The case is D against the NON-GRAPH (2,4) partner translated by (3/7,-2/5). This is not among the author's cases, and the author tested graphs only.
7 strands, 13 discriminant points, 8 squarefree mutual x-values. GAP (check.g, check_nongraph24.log) gives abinv [0,0], and the D' meridians are all f2. The simplified relators are
[f1,f2], [f5,f2], the braid relation f5f1f5=f1f5f1, and [f1 f2^2 f1^-1, f5], which follows from the first two. So G = B_3 x Z with the D' meridian central.
LowIndex counts to index 6 are [1,3,5,9,7,28], equal to those of B_3 x Z, with 0 quotients that fail cross-commutation.
(c) A non-generic sample (a graph through the cusp, oracle_ctrl_cusp.log) is also B_3 x Z. This control does NOT discriminate. It only shows that Lemma F's
genericity is sufficient, not that it is necessary, and the theorem needs no more than that.
(d) I reran the author's `sage zvk_smooth_partner.sage graph3 direct` and it reproduces zvk_graph3_direct.log exactly. The author's logs show literal commutators
between each D letter and the D' letter, plus the braid relation (B_3 x Z) in all four runs.

## 4. Controls
The parallel parabolas satisfy Lemma F (a generic translate meets transversally once, so Z^2) and fail SF at "ratios differ" (1/2 = 1/2). Correct.
C* x C / RK: Lemma F holds, and the Keller step (Lemma G via Theorem A) needs source C^2. Correct.
Danielewski: the target is not A^2, so AMS has no plane line to rectify. Correct. Fold cusp: one component. Briancon: no mate, so no rho.
3D control: AMS and AM are plane theorems. The dimension-2 input is AMS/AM (a smooth A^1 is a coordinate), and it is load-bearing. Correct.
The argument fails exactly where a control lacks the plane (AMS), the mate (rho), or the source C^2 (Theorem A).

## 5. Minor remarks (no bridge failure)
- The card's "SE's affine point comes from Lemma T" is redundant, since the contact count already gives 2n >= 2. Lemma T is correct but not needed at mu=11.
- In s.2, a proper Zariski-closed bad set is enough for SE, whose proof takes small eps on a generic line through 0.
- The s.4 residual list (L first, then the nodal quartics) is triage, not a completeness theorem. I did not review it. The nodal (2,4) normal form checks out:
  a1 a3 != 0 gives one node, a3=0 gives a smooth coordinate curve, and a1=0 gives a cusp.

## 6. Files (review-opus/)
contact_check.py (+.log), zvk_oracle.py, check.g, run_ng.g, run_cc.g, pres_nongraph24.g, pres_ctrl_cusp.g, oracle_nongraph24.log, oracle_ctrl_cusp.log,
check_nongraph24.log, check_ctrl_cusp.log. Every run used timeout 120.
