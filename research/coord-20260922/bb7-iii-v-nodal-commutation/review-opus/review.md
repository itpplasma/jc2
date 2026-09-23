# Fresh independent review: Theorem V and Lemma NC (R7 III* stratum (V)), bb7-iii-v-nodal-commutation

| Card | |
|---|---|
| Verdict | **INDEPENDENT-PASS-WITH-SCOPE** for Theorem V and Lemma NC (strong form) as stated. |
| Scope | An actual plane Keller map whose ramified part is exactly C u D, C={y^2=x^3}, D=C+(0,d), d!=0 (all of (V)); every mu, excess and Y. |
| Inputs used | (*) of SP s.1 (F), from Theorem A (IPWS, registry l.201; SP review-opus IPWS); S6 (as used by SP/bb6, IPWS); (V) = {a=b=c=0} of the bb5/bb6 normal form (IPWS). No QC, no Lemma G, no budget. |
| Reconstruction | Re-derived pi and the three node pairs in the **x-projection** (no Z/3 cover, no Reidemeister-Schreier), then Lemma NC from it by hand (s.1-2). |
| Computation | Own GAP oracle on a different code path (s.3): Q = P6 = RS kernel profile; strong NC holds on Q, V_c1, V_c2; mu<=9 replay 419/317/0. |
| Controls | Fails exactly at (*) (Theorem A) for C*xC and RK, at the hypothesis for fold cusp/Danielewski/Briancon/3D (s.4). |
| Defects | Cosmetic only: "deg h=3 makes them transverse" is not a reason (transversality holds: slopes +-3x^2/d); rho(N_C)=H_C is asserted before normality (it follows from the commutation). |
| No-go (L) | Quoted from bb6 VL8 (reviewed) and consistent; not re-run here, not load-bearing. |
| Base | HEAD 68f61227; proof.md sha256 308a94827666, P6.g 82406e2f89d3 (matches author). Only review-opus/ written. |
| Consequence | FA/14 R7(i) "(V) at mu>=9" is excluded at IPWS scope. (L), nodal III*, other shared ends stay OPEN; JC2 OPEN. |

## 1. Independent presentation (x-projection)
Take d>0 (the scaling (x,y)->(l^2x,l^3y) fixes C and sends D_d to D_(l^3 d)). The y-polynomial of C u D is monic of degree 4 with
roots -w, w, d-w, d+w, w = x^(3/2). Coincidences: w=-w or d-w=d+w only at x=0 (both cusps, braid s1^3 s3^3); w=d-w at
x^3=d^2/4, three nodes n_k at y=d/2 (x_k != 0, smooth on both curves, slopes +-3x_k^2/d, transverse). -w=d+w gives the same fibres.
Base x0>0 small, g1,g2 around -w,w (C), g3,g4 around d-w,d+w (D); they generate pi (no vertical asymptotes).
Path to n_0: the real segment; strands 2,3 collide, local pair (g2,g3). Path to n_1 (n_2): arc of angle +2pi/3 (-2pi/3) at |x|=x0,
along which w turns by +pi (-pi), so both pairs make the same half-twist, braid h^(+1) (h^(-1)), h = s1 s3; then the ray, where the
positions are again real and strands 2,3 collide. The local pairs along one path each are therefore
(g2,g3), (h g2, h g3), (h^-1 g2, h^-1 g3) = (g2,g3), (g1, g3 g4 g3^-1), (g2^-1 g1 g2, g4)   [Hurwitz s_i: g_i -> g_i g_(i+1) g_i^-1].
The other Hurwitz convention or the other rotation sense only exchanges n_1 and n_2, so the set of pairs is convention-free.
ZvK: Q = < g1..g4 | g1g2g1=g2g1g2, g3g4g3=g4g3g4, [g2,g3], [g1,g3g4g3^-1], [g2^-1g1g2,g4] > (review-opus/Q.g).

## 2. Lemma NC reconstructed on Q
C-triple (g2, g1, z=g2^-1 g1 g2): z = g2^-1 g1 g2; g1 = g2 z g2^-1; g2 = g1^-1 z g1 (the last uses only g1g2g1=g2g1g2).
D-triple (g3, u=g3 g4 g3^-1, g4): u = g3 g4 g3^-1; g4 = g3^-1 u g3; g3 = g4 u g4^-1 (since u = g4^-1 g3 g4 by the braid relation).
So each member is a conjugate of another by the third, and each support lies in the union of the other two (author s.3(i), checked:
w fixes S_j\S_k and maps S_j n S_k into S_k). Every moved point lies in >=2 of 3 supports on each side; indexing by nodes, two
2-subsets of a 3-set meet, giving a node whose C- and D-local meridians both move p, against (*). Note the pigeonhole needs no
particular bijection: it only needs one C- and one D-local meridian per node along a common path, which s.1 supplies.
Then S = u supp(C-triple) is invariant under <g1,g2> and fixed pointwise by <g3,g4>, so under all of rho(pi); transitivity and
K0 (rho(m_C)!=1, rho(m_D)!=1 by definition of ramified components; the triples are conjugates of m_C, m_D) give S=Omega and
T=empty, a contradiction. This is the author's argument, confirmed with a presentation derived independently of P6.
Applicability: (*) is SP s.1 (F), valid at any affine point of C_1 n C_2 with Milnor-ball meridians on one path, for an actual Keller
map from C^2 (Theorem A: each point of X-bar over the node lies on one missing unibranch curve). The node pairs of s.1 are
fibre loops in a small disk next to the collision, transported along one path, hence lie in L_p.

## 3. Computations (GAP 4, each under timeout 120; files in review-opus/)
- oracle.g -> oracle.log: Q, the author's P6, and the Reidemeister-Schreier kernel of <g1..g4,c | g^c=beta_0(g), [g2,g3], c^3>
  -> Z/3 (computed by GAP, RS.g; checks s.2's cover step) all have abelianisation Z^2 and index profile 1..8
  [1,3,7,19,9,87,26,144], equal to bb6 V_c1/V_c2 as the author reported.
- nc.g -> nc.log (index <= 7, 151 classes): (*) at the three mutual nodes holds in 46 classes of Q, and in 46 of V_c1 and V_c2
  with bb6's own Sage LOC pairs; in all of them one of H_C, H_D is trivial (strong Lemma NC, 0 exceptions on each). The multiset
  of per-node [|supp a n supp b|, cycle type a, cycle type b] equals that of V_c1 and V_c2 (a finer statistic than nodestats.g);
  a rotated (wrong) pairing changes the multiset, so the test discriminates. The (*) count is 46 also for the wrong pairing,
  as expected since the pigeonhole is bijection-independent.
- q9.g -> q9.log (own filter on Q, mu<=9, 17 s): 419 classes, 317 with K0, 0 with K0 and (*); replays run_p6_9.log exactly.
- Author logs prof.log, nodestats(_neg).log, run_p6(_9).log are consistent with these runs. Finite runs corroborate s.1; they are not
  the proof. The proof is the hand derivation of s.1-2.

## 4. Controls
- C*xC, RK: the source is not A^2, Theorem A and hence (*) fail; the group-theoretic part of Lemma NC is untouched, so the only
  Keller input, (*), is exactly where they escape. Correct.
- Fold cusp W: irreducible branch curve, no D, no mutual node, no pigeonhole. Danielewski: no plane branch curve. Briancon: no mate,
  no rho. 3D: no plane nodal pair. The theorem fails at its hypotheses for each, as the author states.
- Sanity: a generic branched cover also satisfies (*) at nodes; Lemma NC then says no connected cover of C^2 is branched along
  exactly C u D with disjoint node sheets. That is a pure group statement about pi and is consistent with every finite check.
- (L): 2 mutual nodes give no 3-cycle pigeonhole; the bb6 mu=6 K1-survivors show (*) alone does not force commutation there.

## 5. Non-claims
Not reviewed: (L), nodal III*, (2,3)/(1,3), k>=3 shared ends. The no-go for (L) is quoted, not re-derived.
