# Fresh independent review: shared-end (2,3)/(2,3) cubic pairs, (B) everywhere, (A) off III*, exclusion by Theorem SE (bb6)

CARD
- VERDICT: INDEPENDENT-PASS-WITH-SCOPE for (i), (ii) and (iii) as stated. No bad bridge. One unargued step (generic translate has a squarefree resultant) is repaired below.
- SCOPE: an actual plane Keller map whose ramified part is exactly two (2,3) curves (singular polynomial cubics) with the common end q. Excluded for any mu, Y and
  affine contact whenever the pair is outside III* = {c^2=1, e2=0, 2al+3b=2c1 (c=1 normalisation)}, i.e. distinct kappa (L=6) and equal kappa with L=5 or L=4.
- DEPENDS: Theorem SE and Lemma G (bb5-shared-end-product, IPWS in its review-opus), (F)/Theorem A (IPWS). QUOTED, same class as the SP/CP IPWS: Zariski's
  classification of germs, topological triviality of equisingular projective families, Kleiman. No new quoted input.
- COMPUTATION: s.2 is re-derived by hand and by sympy (contact_check.py). (B) is reproduced on all 12 strata by my own numerical ZvK (zvk_mine.py, not Sage). It
  uses a third projection and new sample values, and each result is a decisive product presentation after GAP Tietze (decisive.g). The (V) control comes out NON-product.
- NOT established: III* (including (V) and (L)); k>=3; cubic partners of type (1,3) or other types; whether any row-8c leaf is realised by such a pair (s.5 is D-level only).
- NOVELTY: new at all mu. It overlaps with R/excess-one-mu8 (cusp u nodal cubic, mu=8) and agrees with the parallel bb6-r7-equal-kappa-strata on II and III-generic.
- Frozen: base beb26c00, directory untracked; proof.md sha256 853f6311; strata_B.sage 2f7d317a, contact_symbolic.sage 66bf55d2 (= s.6).
- JC2, row 8c and R7 stay OPEN. No status change is made here.

## 1. Reconstruction
Normal form. Two (2,3) curves with a common end. An affine map fixing [0:1:0] and L_inf, (x,y) -> (ax+b', gx+dy+e'), plus reparametrisation, gives C_1=(t^2,t^3+al t).
For C_2, an s-shift and an s-scaling give (s^2+b, c s^3+e2 s^2+c1 s+e0). s -> -s is (c,c1) -> (-c,-c1). The implicit forms f_1=y^2-A and f_2=(y-B)^2-C are correct,
with A=x(x+al)^2, B=e2(x-b)+e0 and C=(x-b)(c(x-b)+c1)^2. Own types: C_2 has pairs +-s with cs^2+c1=0. The node branches are always transverse (the tangent test
gives -2c1 != 0), and c1=0 is an A_2 cusp after the shear y-e2 x. Translation changes only (b,e0). Each curve is smooth at q with (L_inf.C_i)_q=3.
Contact (s.2). Both f_i are monic in y, so deg_x Res_y is the affine intersection count, and q is the only common point at infinity; hence contact_q = 9 - deg.
Res = (A+B^2-C)^2 - 4B^2 A (the sympy identity holds). The leading coefficients are (1-c^2)^2 / -4e2^2 / (2al+3b-2c1)^2 / -4e0^2 (III*) / b^2(3b-4c1)^2/16
(III*, e0=0). All five agree with contact_symbolic.log. (A): a translate moves only b and e0. On I and II the deciding coefficient is translation invariant. On III it is
(2al+3b-2c1+3tv_1)^2, nonzero near t=0. On a III* pair the deg-4 coefficient of the translate is 9t^2v_1^2, so the contact drops from >=6 to 5: (A) FAILS. VALID.
(B) (s.3). Generic translates land in I, II or III, and III* goes to III. Each stratum times {A_1,A_2}^2 is an irreducible parameter set, e.g. II = {c=1, e2 in C*}
(c=-1 gives the same curve set via s -> -s). On the good open set the union C_1 u C_2 u L_inf keeps its own types and has L transverse nodes. At q it is three
smooth branches with contacts (3,3,9-L), whose topological type is fixed by the pairwise contacts. So the family is equisingular and pi_1 is constant (quoted,
as in CP). The step "literal cross commutators => [N_1,N_2]=1" is right: H_1 and H_2 commute and generate G, so each is normal and contains N_i. VALID.
Repair (not load-bearing). The proof calls on Kleiman for "generic translate has a squarefree resultant", but Kleiman gives only transversality.
Two affine points on one vertical line need A(x0)=C(x0') up to a sign, and those (x0,x0') form a curve. So the bad w lie in a curve in C^2, and generic w is good.
Equivalently, one can take the good set to be "L reduced affine points". That set is open because the intersection scheme is finite of constant degree L.
Exclusion (s.4). On I, II and III the actual pair has L>=4 affine points (a mutual point exists), (A) holds, and (B) holds. Theorem SE (IPWS) is general in (A) and (B), and
its proof uses only these hypotheses plus (F) at the actual mutual points. So no Keller F exists. The (B) input is plane topology alone; the Keller content is Theorem A. VALID.

## 2. Computation audit and independent oracle
- The author's files match the hashes in s.6. The logs show 24/24 runs (12 strata x 2 projections) with squarefree resultant of degree L, a letter partition, and literal cross commutators.
  One gap: both author projections are Sage/sirocco, so there is no engine-independent oracle (the author says so).
- My oracle, zvk_mine.py, is my own code. It uses numpy root tracking on star loops from a base point chosen for clearance, and a rotated y-frame, because at real x the
  conjugate roots share a real part. Steps are accepted only if the match is a bijection with displacement < 0.2 of separation, and each order change is one adjacent swap.
  The half-twist action g_k -> g_{k+1}, g_{k+1} -> g_{k+1} g_k g_{k+1}^-1 (left strand below) is derived from the invariant g_n...g_1. The projection
  is (x,y) -> (x-2y/9, y+5x/17), which is not the author's. Samples: b=-2/3, e0=3/5; I: c=3, e2=-1/2; II: c=1, e2=-2 (and c=-1); III: c=1, e2=0;
  al in {0,2}, c1 in {0,5}. All 13 x-resultants are squarefree of degree 6/5/4.
- decisive.g runs GAP Tietze and then searches for a partition L1|L2 of the simplified generators such that every cross commutator is a literal relator and the other side's
  letters in each meridian word cancel freely. This is a proof for that presentation. Result: TRUE in all 12 strata and in the II c=-1 sample (decisive.log).
  Groups: Z^2, Z x B_3, B_3 x Z and B_3 x B_3, as the generator counts in zvk_direct.log predict. LowIndex<=5: 0 actions with noncommuting rho(N_1), rho(N_2) (lowindex.log).
- Controls on the same code: (V) al=c1=b=0, c=1, e2=0, e0=3/5 gives NO decisive product, and 10 of 22 index<=5 actions have noncommuting normal closures.
  This matches bb5-r7 and shows that the oracle can detect a non-product. III* nodal/nodal samples (e0=0 and e0=3/5) give Z^2.
  So Lemma G alone kills those particular actual pairs, but there is no stratum theorem, and the author claims none.
- Caveat: the oracle uses floating point and is not interval-certified. It confirms the certified sirocco results on a different code path and does not replace them.

## 3. Controls: where the argument stops
- 3D control: there is no plane-curve complement, so (B) and the strata of s.3 do not exist. C*xC, RK and (z^2,w^2): the plane topology passes, and the argument fails only
  at (*) of Lemma G, because Theorem A needs source C^2. Danielewski: the target is not A^2. Fold cusp: one (2,3) curve, so k=1 and there is no pair. Briancon: no mate, no rho.
- (V) and parallel parabolas: these are equal leading forms with (A) false. The argument stops at the (A) line, exactly where the non-product group lives (checked above).
  The dimension-two input is used only through Theorem A and the plane-complement pi_1.

## 4. Remarks for the coordinator (none blocks the pass)
1. Reach: (iii) applies only when the ramified part is exactly the two cubics. Row 8c (a)-(c) and R7(i) gain this sub-case only after an adapter shows that the leaf forces that shape.
   s.5 correctly says the w11r2 leaf input does not transfer to shared ends.
2. III* remains RED: (V) is non-product, (L) is open, and the nodal III* samples are Z^2 (so per-pair Lemma G works there).
3. s.5 "T(4,6), lk 6" is author reasoning and is flagged as not load-bearing. I did not check it.
