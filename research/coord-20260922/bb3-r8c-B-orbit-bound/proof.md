# Row 8c, (N)/(1,9) leaf at partner degree 54: single-piece complementary regions are classified, and both j=2 patterns die at mu=54 (bb3, checkpoint 1)

- CLAIM: (L) Let W be a region beyond an outer torus T~'_k of Q~ that is a SINGLE lifted P_1 piece R~ with Keller inner fills (retained, or missing f=1) and
  base degree d = deg(T~'_k -> T)/9 in {1,2,3,4}, h~_2 of fibre degree 9, d | 5o. If W embeds in S3 (H_1(W)=Z, genus-0 base, <=2 exceptional fibres), then
  (Lam, F(lambda), q) is one of: d=1: ({u=3v mod 9}, (-3,2), 13) [the V~_1 type], (<(9,0),(0,1)>, (0,1), 2); d=2: (<(18,0),(0,1)>, (0,1), 1); d=3,4: NONE.
  In particular no single-piece W has q = |lambda.h~_2| = +-6 mod 13. (C) Hence both surviving (J2) patterns, a=3 with outer (1,1,4) or (1,2,3), are
  impossible when every complementary region is a single piece, i.e. when mu = 54. Any (1,9) leaf at partner degree 54 needs mu > 54, with a second
  P_2-lift inside W_2 (pattern (1,1,4)) or inside W_3 (pattern (1,2,3)).
- STATUS: (L) EXACT-COMPUTATION-SCOPED (two parametrisations: Keller-block enumeration + PARI integral kernel; direct t-enumeration + exact rational
  kernel; they agree on every embeddable cover, see s.3), resting on Lemma P (AUTHOR-PROOF, group identities machine-checked). (C) AUTHOR-PROOF on (J2)
  (bb2, AUTHOR-PROOF, unreviewed) + (L). No review. The j=2 leaf is decided only at mu=54; mu>54 (multi-piece W_k) is OPEN. Row 8c OPEN.
- BASE: 3a495f80 (untracked bb3 sibling dirs of other agents present; only this directory written).
- CELL: FA/08 row 8c (FA/10 s.3 RED: (N)/(1,9) leaf, j=2, two patterns); FA/10 s.5 attack 2.
- MECHANISM: per-piece orbit bound, done exactly: the permutation model of pi_1(P_1) (Lemma P) turns every single-piece region into a pair (Lam, t) with
  t^3 = translation by h_1; the Keller dichotomy on <m,h_1>-orbits plus the S3 filter leave a finite list, and q is read off F(lambda).
- DEPENDS-ON: bb2 (J2) and its inputs (Q27 + review-opus IPWS: Lam(T~), F(mu~_V), alpha=13, degree 27j; w9r3 (S) cap menu; L2 centrality); bb1
  graph-manifold-covers s.1 (GAP-checked presentation of pi_1(P_1), Keller fill slopes m and sigma = h^-1 m^4, sign convention); QUOTED: Moser (Seifert
  knot exteriors in S3 are torus-knot exteriors), Alexander duality (H_1 of a submanifold of S3 with torus boundary is Z).
- CONTROLS (failing line): C*xC: dW=S1xS2, so the S3 filter of (L) (H_1(W)=Z, s.2 step 3) and the <=2-fibre count of (J2) Step 3 fail. Danielewski
  A2->Y_(l+1): no plane link, no P_1, Lemma P void (s.1). Fold cusp W=(z^3+wz,w): not etale, the cover of E is branched and the permutation model of
  Lemma P does not describe it (s.1). Briancon: no mate. 3D control: link S5, no JSJ torus, s.1 void. RK maps: dW_X != S3, s.2 step 3 fails.
  Sanity control: the V~_1 piece of the (N) leaf is recovered by (L) with exactly the reviewed data F(mu~_V)=(-3,2) (B coordinates), q=13, cone 4.
- FIRST GAP: multi-piece W_k (mu>54). Re-embedding the deeper regions U by solid tori (bb2 Step 1) adds cone points of unknown order |lambda_U.h~_1|;
  a two-level classification (P_1 pieces with several T-lifts, deeper regions from the swapped list of (L)) is needed. Uniform statement in s.5.

## 1. Lemma P (the permutation model of a lifted P_1 piece)
Coordinates of counter-model B (bb1 graph-manifold-covers s.1): pi_1(P_1) = <a0,a1,a2,t | t^-1 a_k t = a_(k+1)>, l_y = a2 a1 a0, l_x = a0^-1 a1^-1 t,
m_1 = a0, h_1 = t^3 = l_x^3 l_y^2. In (l_x,l_y): h_1 = (3,2), h_2 = (2,3) (swap image), V_1 meridian l_y = (0,1). (bb2 coordinates are the swap of these;
all quantities used below are absolute values of determinants, so orientation conventions do not enter.)
Lemma P. pi_1(P_1) = <x,y,t | [x,y], t^3 = x^3 y^2> with x=l_x, y=l_y, and m_1 = t^-1 x y.
Proof. l_x l_y = a2 t = t^-2 a0 t^3, and t^3 is central, so a0 = t^-1 l_x l_y; conversely a_k = t^-k a0 t^k. Hence t, l_x, l_y generate, and the two
relations hold ([l_x,l_y]=1 and t^3 = l_x^3 l_y^2, checked in the free-by-cyclic model: wk_enum.check_group). The group is Z^2 *_Z Z (T group amalgamated
with the cone generator over the fibre), the standard presentation of a cable space; the map a0 -> t^-1 xy, t -> t inverts the substitution. QED.
Consequence. A connected cover of P_1 of degree N with ONE lift T~ of T of index N (T-group transitive) is exactly: points Z^2/Lam (Lam = F_* pi_1(T~),
index N), x, y acting by translation, and a permutation t with t^3 = translation by h_1. Its inner tori are the <m_1,h_1>-orbits (<m,h> has finite index in
the peripheral group since h = l_K + 6 m). Keller: retained iff m_1 fixes every sheet of the orbit; missing (f=1) iff sigma = h_1^-1 m_1^4 fixes every sheet.
W = R~ u (fills), fill 2-cells along the lifted m (retained) or sigma (missing); lambda = generator of ker(Lam -> H_1(W)); on T~,
q = |lambda.h~_2| = |det(F lambda, h_2)|/d and |lambda.h~_1| = o|det(F lambda,h_1)|/N (index formula, as in bb2 s.4).

## 2. Theorem L (single-piece regions of degree 9d, d <= 4)
Hypotheses: N = 9d, Lam of index N containing 9h_2 with h_2 of order exactly 9 in Z^2/Lam (fibre degree 9 from the Q~ side), o = order of h_1, d | 5o.
Step 1 (Euler, used as a filter in path 1, derived in path 2). Base B~ of R~ covers the annulus with one cone point of order 3 with degree D_b = N/o. With
n_1 regular and n_3 cone-3 preimages of the cone point (n_3 + 3 n_1 = D_b; n_3 = 0 when 3 | o), genus 0 and one outer hole give b = 1 + 2 n_1 inner holes.
Step 2 (Keller blocks). On a missing orbit, m has one cycle of length e with m^4 = h: base degree g = gcd(e,4), o = e/g, cap cone 4/g (w9r3 (S)).
g=1 or 2 need o odd. Retained orbits are single h-cycles (cone 1).
Step 3 (S3 filter). W is Seifert over a disk, so in S3 it is a solid torus (<=1 exceptional fibre) or, by Moser, a torus-knot exterior (exactly 2);
H_1(W) = Z (Alexander duality). Covers with a positive-genus base give rank H_1(W) >= 3 and are discarded.
Result (wk_enum.log path 1; xcheck_t.log path 2): the embeddable covers are exactly
  d=1: Lam=<(3,1),(0,3)> = {u = 3v mod 9}, o=3, inner tori {R,R,M(e=3)}, cone 4: F(lambda)=(-3,2), q=13, |lambda.h~_1|=4 (the V~_1 piece itself);
       Lam=<(9,0),(0,1)>, o=3, all retained, no cone: F(lambda)=(0,1), q=2;
  d=2: Lam=<(18,0),(0,1)>, o=6, all retained: F(lambda)=(0,1), q=1;
  d=3, d=4: none.
All other covers found have H_1(W) of rank 3 or 5 (positive-genus base) or torsion Z/2 (base D(2,2), the twisted I-bundle over the Klein bottle).
Hand checks. d=4: o in {4,12,36}; o=36 needs a cone-3 single with 3|o, impossible; o=12 forces all-retained, then t = translation by (1,1) and
t^3 = h_1 puts (0,1) in Lam, so Lam = <(36,0),(0,1)>, which misses 9h_2 = (18,27); o=4 needs 7 blocks of sizes {1,4} summing to 9, impossible.
d=3: o in {3,9,27}; o=27 impossible as above; o=3 forces x_2 = 2 blocks of size 2 (x_2 + 3x_4 = n_3 + n_1 - 1 = 2): base D(2,2), torsion, not in S3;
o=9 (Lam <(3,3),(0,9)> or <(3,6),(0,9)>) and o=27: no embeddable cover in either path. Coverage (lattices.log): path 2 skips only
(d,o)=(3,3) and (4,4) (too many t); those two rest on path 1 plus the hand counts above. All-retained pieces are unbranched covers of V_1,
which is why F(lambda) is the V_1 meridian (0,1) there.

## 3. Evidence and cross-check
Path 1 (wk_enum.py, run_all.py): enumerate m = a as Keller blocks over the h_1-cycles, t = x y a^-1, keep t^3 = h_1 and the Euler counts; integral
kernel of Lam -> H_1(W) by PARI matkerint on the covering 2-complex plus fill 2-cells; H_1 by matsnf. Path 2 (xcheck_t.py): enumerate t directly
(triples and cube-root singles of h_1-cycles), derive a, test Keller on <a,h>-orbits, no Euler filter; kernel over Q by exact Fraction elimination.
Agreement: every rank-1 torsion-free cover of path 2 is in the path-1 list with the same (Lam, F lambda, q), and conversely (path 2 for d=2 was run
in the first batch; its output, identical to path 1, is quoted in s.2 and was not re-logged). The one torsion case
(Lam=<(3,2),(0,3)>, o=1, cones {2,2}) appears in both (path 1: H_1 = Z+Z/2, integral kernel (-6,2); path 2: rational kernel line (-3,1)); both discard it.
Sanity: path 1 reproduces the reviewed V~_1 data (Lam(T~), F(mu~_V) = (2,-3) in bb2 coordinates, alpha = 13, cone c = 4) with no input from them.

## 4. Corollary C (both j=2 patterns at mu = 54)
Setting of (J2): a=3, inner {R9,R9,M36}, M' = V~_1 u Q~ u inner fills is Seifert over an annulus with one cone 13 (a cable space, boundary incompressible).
By (J2) Steps 1-4 (re-embedding S3 = M'(lambda_2,lambda_3), at most two exceptional fibres, mod-13 lattice test) exactly one q_k >= 2 with
q_k = +-6 mod 13, and the other q_k' = 1; q_k depends only on W_k (it is |det(F lambda_k,h_2)|/d_k, with lambda_k the W_k-side kernel).
mu = 54 iff Q~ is the only P_2-lift; the dual graph of S3 is a tree, so then each W_k is a single P_1 piece with one T-lift, and (L) applies.
Pattern (1,1,4): the d=1 region has q in {2,13}: neither 1 nor +-6 mod 13. Dead. Pattern (1,2,3): the d=3 region does not exist as a single piece. Dead.
So at mu = 54 the (N)/(1,9) leaf at partner degree 54 is impossible; at mu > 54 the region named in the CLAIM must contain a further P_2-lift.

## 5. Uniform statement for j >= 3 (formulated, not proved)
(U) In a Keller cover of E = E((2,3)|(2,3)) with total space S3 inside the (N) leaf, every region W beyond a lifted T~ entered from the Q~ side
(fibre degree 9 of h~_2 on T~, base degree d) satisfies |det(F lambda_W, h_2)|/d not in {6,7} mod 13.
Recursion that would prove it: level 0 = list (L) (P_1 side) and its swap (P_2 side); level n+1 = P_1 pieces with several T-lifts whose extra
T-lifts are filled by level-<=n regions (Step 1 re-embedding keeps lambda), filtered by H_1 = Z and <=2 exceptional fibres. The observed invariant at
level 0 is F(lambda) in {V_1 meridian (0,1), cap type (-3,2)}; (U) holds if every level keeps F(lambda) in the orbit of these two under the
lattice changes, which is the statement to test next. For j >= 3 the M'-side count ((J2) Steps 2-4 with a-1 outer tori) needs, beyond (U), that
all but one outer region have q = 1.

## 6. Non-claims
No exclusion at mu > 54; no uniform o = 1; no claim for singular Y or f = 2 inner tori (scope of (J2)); no review. Row 8c and JC2 remain OPEN.
