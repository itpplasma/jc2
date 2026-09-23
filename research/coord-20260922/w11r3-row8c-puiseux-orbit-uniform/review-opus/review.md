# Review (fresh, independent): w11r3 row-8c Puiseux orbit (LC_PQ), (Eu), (G), (X27)

- VERDICT: INDEPENDENT-PASS-WITH-SCOPE for the local results (LC_PQ at g=0, (G), the trefoil local exclusions used by X27). (X27) itself is CONDITIONAL on w11r2 (E1') + structural list (AP+ECS, unreviewed).
- SCOPE: unibranch torus-knot (P,Q) points only (iterated Puiseux types s.1(d) not covered); (Eu) passes as author sketch + two independent oracles, not as a written proof.
- BASE: 15837cbd; frozen inputs sha256 prefixes proof.md 7f16f8ab, check_orbit.py 1e851b43, check_cases.py 016f6ad6, check_consumer.py 090d8c2f.
- ORACLE: review-opus/oracle.py (own enumeration of (x,y) with x^2=y^Q, m=y^-k x; H_1 by Reidemeister-Schreier on the 2-bridge complex; own Smith reduction). Log: oracle.log.
- RESULT: T(2,3), n<=6: 2007 labelled reps, 1887 genus 0; LC 1887/1887, (Eu) 1887/1887, b_1=2g 2007/2007. T(2,5), n<=6: 4833 reps, 3993 genus 0, 0 mismatches.
- KEY: X27-smooth does NOT need (Eu) in general: (e,a)=(3,1) has H_1=Z/2 for all 24 labelled reps (direct), and (18,5) dies by LC for every normal Y.
- DEPENDS-ON (open): w11r2 (E1'), (I1'), structural list {(24,(3),9,(18)),(8,...)}: AP+ECS, no review found (frontier-index l.324).
- DEFECT (minor): s.3 case cone {3}, c=1: the system gives 6a=4 (non-integral), not "N=2, e=1"; conclusion unchanged.
- CONTROLS: consistent (s.7). FIRST BAD BRIDGE: none in the local part. First gap: review of w11r2; mu>=54; iterated Puiseux types.
- NON-CLAIMS: row 8c, R6 depth>=2, R7 multi-active and JC2 remain OPEN. No graph/PLAN change.

## 1. Setting and applicability (checked)
Actual pair: X=C^2 in the finite normalizer Y, Z=Y-X disjoint A1 curves M_j (Theorem A, IPWS), f_j=1. At q in M_j over p, U_q is a conic neighbourhood;
U_q is connected (Y normal, locally irreducible). Over a generic point of the carrying branch the germ (M_j,q) maps birationally (f_j=1), so there is one
M_j-point of ramification e; all other preimages lie in X where F is etale. So m has type (e,1^a), n=e+a, a = deg_q - e_j = w11r2's a_q. The link of q is the
Fox completion of the unbranched cover of S^3-K. Correct.

## 2. (a),(b): centre, tori, multiplicities (reconstructed)
h=x^P is central; the image of h centralises a transitive group, so it is semiregular (cycle length c). Fix(m) and supp(e-cycle) are h-invariant, so c|a, c|e.
On a lifted boundary torus the stabiliser lattice L in <m,h>=Z^2 has index s, contains m^l (primitive in the m-direction) and h^c (primitive in the h-direction),
and m.h=1 on the torus-knot boundary (the fibre is the (PQ,1) cable slope). Multiplicity = det(m^l,h^c)/covol(L) = lc/s. On supp S: h|_S lies in the
centraliser <sigma> of the e-cycle, so the orbit is S, s=l=e, alpha=c. On Fix(m): L=<m,h^c>, alpha=1 (no cone). Both correct.

## 3. (c) LC_PQ (re-derived from scratch)
Orbifold chi of the unfilled base: 2-2g-b-sum_short(1-l/P or 1-l/Q) = N(1/P+1/Q-1), b=1+a/c. Counting x-cycles on the N h-orbits as N/P+sum_short(1-1/alpha)
gives z_P+z_Q+b-N = 2-2g, and with Nc=e+a:
    a(P+Q) = e(PQ-P-Q) + cPQ(1 - Delta - 2g).
At g=0 this is the author's (LC_PQ), exactly. S^3/lens links force g=0 (h lifts coherently, so the base is orientable) and <=2 cones: standard. Oracle: 5880/5880.
Reviewer's strengthening (used below): since Delta>=0 and g>=0, for every normal Y one has a(P+Q) <= e(PQ-P-Q) + cPQ.

## 4. (Eu) |H_1| = N prod(alpha)/(cPQ)
Standard shape (Euler number scales by base degree / fibre degree under a fibre-preserving map; |H_1| = |e| prod alpha over S^2; e(S^3->S^2(P,Q)) = +-1/PQ).
The branched-along-a-regular-fibre case is only sketched by the author. My oracle (different presentation complex, different enumeration, own SNF) agrees
on all 5880 genus-0 reps (n<=6), and the author's path B agrees on 136 conjugacy-class reps. Status: PASS as sketch+oracle. Before (Eu) is used beyond this
range (the general trefoil identity e=2a, the (P,Q) table), a written proof of the branched case is owed.

## 5. (G) (reconstructed)
Only M_j passes through q (disjointness), and the germ (M_j,q) maps into the single branch beta_0. So preimages of the other branches in U_q lie in X, where F is
etale, and their meridians act trivially. The action factors through pi_1(B_p - K_{beta_0}). If beta_0 is smooth this is Z, and a transitive cyclic image
with m as generator forces n=e, a_q=0. It holds for any normal Y and covers tangencies and triple points. PASS.

## 6. (X27) consumer (hand re-derivation, not the author's code)
The input is w11r2's list: d=(24,9), one missing curve per side (e=3 over C_1, e=18 over C_2), delta=6, so by (E1') sum a_q = 5.
The other entry has delta=-10 and dies. By (G), only the cusp Z-points contribute. C_i are cubic-type polynomial curves, so the unique singular point is a node or an A2 cusp.
- C_1 cusp (e=3): a in [1,2], c | gcd(3,a) = 1. The bound in s.3 gives 5a <= 9, so a=1. Direct oracle: every (3,1) rep has H_1 = Z/2, so the link is never S^3 (no (Eu) needed).
- C_2 cusp (e=18): c | gcd(18,5) = 1 and 5a <= 18+6 = 24, so a=5 is impossible for EVERY normal Y (not only smooth or lens).
- So with smooth Y at the cusp Z-points: C_1 nodal, and sum a = a(C_2 cusp) = 5 is impossible. Every configuration dies. CONFIRMED, conditional on w11r2.
- Singular scope: the a-values give exactly one pattern in EVERY normal scope, (1,4) with both curves cuspidal: C_1 must have a=1, so C_2 needs a=4.
  In lens scope, a=4 means c=1 with cone {3}; LC(18) lens = {4,6,9}, which I re-derived by hand; |H_1| = 2 and 11 follow via (Eu).
  Lens is the right scope: missing points are cyclic quotient per the reviewed A1 cyclic chart (research/a1-20260923/, registry l.387).
  The author's wording "with singular Y" should read "with cyclic-quotient Y".
- Smooth-Y scope applies to the zero-loss cell: the cyclic-chart surplus is IPWS and forces smooth Y. The lens survivor moves to positive loss (R5), as the author says.

## 7. Other claims; controls
- Trefoil smooth => e=2a: I re-derived all cone cases. Only {2,c} and {c} give solutions for c>1; {3,c} fails because c | a; the {3}, c=1 slip is noted in the card. This depends on (Eu).
- The general (P,Q) identity a(P+Q-1) = e(P-1)(Q-1) is only a table for e<=40 (ECS, correctly scoped). X27 does not use it.
- The uniform k=2 statement is false at the integer level. By hand, both tuples satisfy mu = d_i + e, delta-1 = sum a, n_node = 2d-mu, n_cusp = d-a. They are not counterexamples: infinity pieces are unimposed, and the author says so.
- Controls:
  - Fold (z^3+wz, w): (2,1,1), cone {2}, S^3; my oracle lists it among the S^3 types, so the local lemma is consistent with a genuine map.
  - C*xC: fails at the "1+" of (E1') and the w11r2 list, which are outside this packet.
  - C3 (Theorem C): there is no plane-curve knot and no 3-manifold link, so s.1 is void.
  - Briancon: no mate. Henon: D is empty.
  - RK: Theorem A and (B) fail, so the inputs of X27 are absent.
  - The dimension-two input is the plane-curve torus knot in S^3 with a Seifert lift; the budget (E1) is plane-specific.
- Next: independent review of w11r2 (E1') + structural list, which makes X27-smooth unconditional at mu=27. Then a written proof of (Eu) for branched fibres. Then mu = 27k.
