# Gen_3: tube cusp disks generate for every degree-3 coordinate curve of the listed cusp types

Card (Opus frontier author, 23 Sep 2026, base 6575d292; writes only this directory)
- Claim: take C = {(t^3-3t, q(t))} with ordinary nodes as its only multibranch points, so t=+1 is A_{2k+} (k+=0: smooth vertical tangency) and t=-1 is A_{2k-}. Suppose (k+,k-) lies in the model list T (section 5, all pairs with k+-<=1 plus 9 higher pairs). Then some tube-connector choice gives H_0 = <m, b_+1, b_-1> = F_3 in the free fibre group. Hence G = pi_1(C^2\C) is generated (Gen_3), and with C/284 Thm 4.1 no such C is S_F of a Keller map with mu>1, at any mu.
- Status: Theorem A and Lemmas 1-4 are AUTHOR-PROOF (not reviewed). Model census and (R) are EXACT-COMPUTATION-SCOPED (Sage, exact over Q). The new-curve checks are numerical path tracking (evidence) with exact Stallings folding.
- Depends on: C/284 Thm 4.1 + (4.2) (IPWS via C/285; C126, C31); Zariski-van Kampen for a proper projection; R1 02-result Lemma B genus count (delta_aff = s-1, gcd(3,s)=1); R1 Theorem T (method only, re-proved here for n=3).
- Novelty: R1 section 7 names the stabilization q -> q+eps*h as "not attempted" and leaves ONE-PER-TYPE open. Neither repo-atlas nor frontier-index has it. This packet also makes B4 exact, with no path tracking (Lemma 2).
- Where the plane enters: only at C/284 (4.2), 1 = mu N + d chi(C°) + N(2d-mu) + sum n_i, using chi(A^2)=1. This gives a retained sheet fixed by every tube-whiskered K_i. Generation is pure plane-curve topology.
- Controls (failing line): fold-cusp W=(z^3+wz,w): generation holds (Thm S type) but it fails (4.2), since chi(source)=0. PP pair z^m+w^2+w^3, w: S smooth, G=<m>; fails (4.2) (d=0, no retained fixed sheet). RK factory: source Omega is not A^2, so it fails (4.2). C3 control: no plane curve and no F_3 fibre group of a line, so it fails at step (a) of section 1. Briancon: no mate, hence no rho, so it fails before (4.2). Henon: mu=1, S_F empty (vacuous).
- Hostile (R1 A1 dirty basis): Lemma 2 exhibits dirty whiskers on the same real models (detour sum e=+-3 gives |det|=3). The proof picks ONE connector class (e=+-1) and transports it. It never claims that every basis is clean.
- First gap: cusp types (k+,k-) outside T. What is needed is a real model with (R) for every (k+,k-). Random search found one at the minimal degree for every type tried: 8 base types in models.log, and 3 more in an unsaved run that is not claimed.

## 1. Reductions and the fibre-level criterion

(a) Frame. p = t^3-3t has critical values x=-2 (t=+1) and x=+2 (t=-1). f = Res_t(p-x, y-q) is monic of degree 3 in y, so the x-projection is proper. For a generic x0, ZvK gives F_3 = pi_1(L_{x0}\C, b0) -> G ONTO.
If 3 | deg q, then (x,y) -> (x, y - c x^{deg q/3}) preserves x, all vertical fibres and the braid monodromy, and it lowers deg q. So WLOG s = deg q is coprime to 3. Then t is birational, and delta_aff = s-1.
(b) Class = generic stratum. Unibranch singular points need p'=q'=0, so they lie at t=+-1 only. A germ (sigma^2, phi) is A_{2k}, where 2k+1 is the first odd exponent. With 3 strands, one vertical fibre carries at most one collision pair unless it has a triple point. A node in the fibre x=-+2 forces q(+-1)=q(-+2), i.e. a third branch through the cusp. Under the class hypotheses there are therefore N = s-1-k+-k- ordinary nodes with distinct x-values, all different from +-2. This is the maximum number, 2+N, of distinct roots of Disc_y f. The "generic stratum" of the task is therefore the WHOLE class.
(c) Cusp disks. For x1 near c=+-2 the two strands merging at (c, q(+-1)) lie in a small ball B, and the third strand lies outside it. D_c := B ∩ L_{x1}. It lies inside a Milnor ball, so F(D_c) = pi_1(D_c\2pts, b) <= K_c. When k=0, K_c = <m> (Lemma U).
A tube whisker lets b0 ride beside the carried strand j0. Transporting D_c back to x0 gives a disk D_c^gamma with j0 and b0 inside it. Then F(D_c^gamma) = <m, b_c>, and H_0 = <F(D_+^gamma+), F(D_-^gamma-)>.

**Lemma 1 (disk union).** Suppose D_+, D_- each contain j0 and b0 and can be isotoped so that D_+ ∩ D_- is a disk containing only j0. Then H_0 = F_3.
Proof: by van Kampen, pi_1(D_+∪D_- \ pts, b0) = <F(D_+), F(D_-)>. The union is a disk containing all 3 punctures, so its inclusion into L_{x0}\C is a pi_1-isomorphism. QED.
In the Farey model (R1 3.2) the hypothesis says |det(v_+, v_-)| = 1.

## 2. Real models: an exact cleanliness criterion

**Lemma 2 (real criterion).** Let q be real of exact type (k+,k-), with ordinary nodes, satisfying
(R): the real roots of Rt(t) = Res_u(Dp,Dq)/p'^2 avoid (-1,1), i.e. there is no node pair with a parameter in (-1,1).
Then C is clean for a tube-connector choice made of real segments with small node detours.
Proof. For real x in (-2,2), p = x has real roots t1 < -1 < t2 < 1 < t3, so the strands y_i = q(t_i) are real. As x -> 2, t1,t2 -> -1; as x -> -2, t2,t3 -> +1.
By (R), strand 2 (the carried strand j0) never meets y1 or y3 on (-2,2). The only collisions are 1-3 collisions at real ordinary nodes, where y1-y3 has a simple zero and so changes sign.
- If strand 2 lies between the others, then no 1-3 collision can occur, and the order is constant.
- Otherwise strand 2 stays extreme, say lowest. Near x=2 the order is y2<y1<y3; near x=-2 it is y2<y3<y1. So there is an odd number of 1-3 swaps.
Take x0 in (x_max, 2), beyond the last collision. There D_- = nbhd[y2,y1] (adjacent points; in a disk with 2 punctures, the nbhd of any arc joining them is isotopic to the disk). At x=-2+eps, D_+ = nbhd[y2,y3].
Follow the real segment back to x0, passing each collision by a small half-circle. Each passage applies a half twist sigma_2^{+-1} (the side chosen fixes the sign) of the two points not carrying strand 2. So D_+ at x0 is sigma_2^e(nbhd[P1,P2]), where P1<P2<P3 are the ordered positions, P1 = strand 2, and e is odd. Alternate the sides so that e = +-1.
Then D_+ is the nbhd of [P1,P2-eta] ∪ (a half circle around P2) ∪ [P2+eta,P3]. Its intersection with D_- = nbhd[P1,P2] is a nbhd of [P1,P2-eta], a disk containing only P1. When strand 2 is in the middle, D_+ = nbhd[P2,P3] and D_- = nbhd[P1,P2] already meet in one disk. Lemma 1 applies in both cases.
All whiskers ride beside strand 2, which is smooth and non-vertical on (-1,1), so they are tube paths. QED
Dirty choices exist: e = +-3 gives |det| = 3 (Farey: det(v, P_w^e v) = -e det(v,w)). So only connector freedom is used.
Examples. B4 = (p, t^4-2t^2): one 1-3 node at x=0, strand 2 lowest, e=1. This makes the r3 result for B4 exact, with no numerical words. M01 = (p,(t+1)^2): strand 2 is in the middle. M00 = (p,t): the strands are the t-roots themselves.

## 3. Transport and stabilization

Let A_{s,tau} = {q : deg q <= s, odd jet at t=+1 vanishing below order 2k+ + 1, and at t=-1 below order 2k- + 1}. This is an affine LINEAR space, because the odd part q(c+w) - q(c+iota(w)) is linear in q. Here iota is the deck involution of p near c.
Let U_{s,tau} ⊂ A_{s,tau} be the set with deg q = s, exact type tau, and 2+N distinct roots of Disc_y f. By 1(b) it is exactly the class, it is Zariski-open, and when nonempty it is connected.

**Lemma 3 (transport, n=3 version of R1 Thm T).** Along a path q_lambda in U_{s,tau}:
- Disc_y f has constant degree 2s (lead ~ lead(q)^6), constant number of roots and constant multiplicities.
- The node values move continuously, stay distinct and never reach +-2.
- Isotopy extension therefore carries x0, the whiskers, and the local disks D_c (q(+-1) != q(-+2) throughout) continuously.
- The pair (F(D_+^gamma), F(D_-^gamma)) <= F_3 is constant under the canonical identification. In particular "H_0 = F_3 for some connectors" is constant on U_{s,tau}. QED

**Lemma 4 (stabilization).** Let q_m in A_{s,tau} have exact type tau and whiskers W with H_0 = F_3, and suppose U_{s,tau} is nonempty. Then U_{s,tau} contains a clean member.
Proof. Put Z = A_{s,tau} \ U_{s,tau} (proper closed). The set of h in the direction space V_{s,tau} with q_m + C h ⊂ Z is an intersection of closed sets, and it is proper because Z != A. Pick h outside it; then q_eps = q_m + eps h is in U for all but finitely many eps.
The strands are y_i = q_eps(t_i(x)) = y_i^m(x) + eps h(t_i(x)), and the roots t_i(x) do not depend on q. So on the compact W they are uniformly eps-close.
The roots of Disc_y f_eps converge to roots of Disc_y f_m, or escape to infinity (Hurwitz), so W still avoids the discriminant.
Near c the merging pair satisfies y_a - y_b = sigma^{2k+1} g_eps(sigma), with g_0 != 0 on |sigma| <= r and hence g_eps != 0 for small eps. The pair also stays in B.
Therefore the fibre words, and with them H_0, are unchanged for small eps != 0 avoiding the finite set. QED

**Theorem A.** Let tau = (k+,k-) be in T (section 5). Then every C in the class with types tau satisfies H_0 = F_3 for some tube connectors. Hence G = <K_+, K_-, m> (Gen_3). With C/284 Thm 4.1, C is not the complete nonproper divisor of any Keller map with mu > 1.
Proof. By 1(a) we may assume gcd(3,s)=1 and C ∈ U_{s,tau}. Section 5 gives a real model q_tau with (R), of degree s_tau <= s. Every degree below s_tau admits no degree-s member of A_{s,tau} (so U is empty there). Lemma 2 makes q_tau clean. Lemma 4 gives a clean member of U_{s,tau}, and Lemma 3 transports cleanliness to C. ZvK then gives G = image of F_3 = <F(D_+), F(D_-)> <= <K_+, K_-> (whiskered). For a smooth c, F(D_c) maps into <m>.
Exclusion. Let s* be the retained sheet fixed by rho(K_i) for the singular unibranch i and by rho(m) (C/284 (4.1); rho m fixes R pointwise, C/284 section 3). Then rho(G) fixes s*, which contradicts transitivity when mu > 1. When k+ = k- = 0 there are no singular unibranch points, G = <m> is abelian, and the meridian with a fixed sheet is trivial (zero-excess Lemma 3). QED
Scope with R1: this contains R1's closed types (3,4),(3,5),(3,7) and extends to every s. It also covers the non-generic strata R1 left open: those with A4 or A6 at +-1, and smooth vertical tangencies. The condition "several singular points in one fibre" cannot occur for n=3 (1(b)).

## 4. Independent checks (new curves, not B4/L5)

- Exact census (census.sage, run_census.sage): C7 = int (t^2-1)(2+i - t + (3-2i)t^2 + t^3 + (1+i)t^4) dt, s=7: A2 at both +-1, and 4 ordinary nodes with distinct x-values (Disc root multiplicities 3,3,2,2,2,2). C8 (s=8, A=[1,2i,-3,1-i,2,1]): A2 at +-1 and 5 nodes, same pattern. Both lie in the class.
- Oracle (oracle_gen.py = r3 review-opus/oracle.py generalised; the node x-values come from the exact Disc roots). Straight whiskers, eps 1e-3, x0 = 0.7-1.1i and -0.5+1.3i:
  - every COMPLETE run gives H_0 = F_3: C7 2/2 (j0=1), C8 2/2 (j0=0), M01 1/1;
  - the other j0 miss one cusp pair on a straight path (incomplete, not counterexamples);
  - logs: oracle_C7_*.log, oracle_C8_*.log;
  - numerical path tracking is EVIDENCE; the Stallings step is exact.
- Consistency: the real-criterion prediction for B4 (e=1, clean) agrees with the r3 reviewer's independent oracle (H = F_3, 5/5 runs).

## 5. Model list T (models.sage, models.log; exact census and (R), Sage over Q)

Minimal-degree real models with the class hypotheses and (R):

| tau | s_tau | model |
|---|---|---|
| (0,0) | 1 | M00 = t |
| (1,0) | 2 | 2t^2-4t+3; also M01 = (t+1)^2 for (0,1) |
| (1,1) | 4 | B4; -2t^4+t^3/3+4t^2-t-5 |
| (2,0) | 4 | see models.log |
| (2,1) | 5 | see models.log; L5 is also a model, with (R) true |
| (2,2) | 7 | see models.log |
| (3,0) | 5 | see models.log |
| (3,1) | 7 | see models.log |

- The swapped types (k-,k+) follow by t -> -t, x -> -x.
- Minimality: below s_tau (gcd(3,s)=1) no element of A_{s,tau} has c_s != 0. Exact kernel check: minimality.sage, minimality.log.
- A first exploratory run with seed 1 (output not saved, therefore NOT claimed) also found models for (3,2),(3,3),(4,1).

## 6. First gap and next step

1. A uniform real model for every (k+,k-) satisfying (R), or a proof that (R) holds for some real member of A_{s_tau,tau}. With that, Theorem A closes the entire degree-3-coordinate class with ordinary nodes.
2. Fresh review of Lemmas 2-4. The load-bearing points are the e=+-1 detour choice, the Zariski properness in Lemma 4, and the claim that U_{s,tau} is exactly the class.
3. Oracle replay of one higher-type model (e.g. (2,2), s=7) with oracle_gen.py. This was not run in this round.
