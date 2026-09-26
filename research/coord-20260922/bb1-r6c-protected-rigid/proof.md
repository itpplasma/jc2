# R6(c) smallest instance: the rigid deepest (4,10) member with two cusps has complement group Z

    CLAIM      For p=t^4+4t, deepest (4,10) members with two bad points form one rigid orbit
               q = t^10+10t^7-(10/3)t^6+30t^4-20t^3+20t^2+20t (up to rotation t->zeta t,
               shears y+h(x) and constants). Its image C has pi_1(A^2\C)=Z, so it is excluded
               as the complete nonproper divisor of every Keller map with mu>1.
    STATUS     EXACT-COMPUTATION-SCOPED (one rigid orbit; two projections plus an own Artin-action
               oracle; positive nonabelian control). Author only, not reviewed.
    BASE       ecc349be (HEAD 15837cbd at freeze; nothing in between touches this cell)
    CELL       FA/08 s.4 R6(c) = FA/06 s.9 R6(c): protected-rigid nonprimitive, I>=2, smallest instance
    MECHANISM  a meridian local group at any point of C already surjects (G=Z); C/267 s.1 or the
               abelian consumer (UNBLOCK_20260920_ABELIAN_COMPLEMENT_AUTOMORPHISM, IPWS) then closes it
    DEPENDS    torsion/42 normal form (C/277 scoped PASS); C/267 s.1 (IPWS) or the abelian consumer (IPWS)
    CONTROLS   s.4 below; each fails before the "pi_1=Z" line or at the consumer's source hypothesis
    FIRST GAP  all-member statement: (4,2s), s>=7, p with a nonzero t^2 term, and nonabelian members
               of R6(c) (none found here); membership check nonshear(V)=0 (torsion/48 tool) not run

## 1. The instance (script `curve.sage`, receipt `receipt.txt`)

Type (m'r,m's)=(4,2s), r=2, m'=2. Deepest level (torsion/42 s.2, C/277):
q = Pol_{>=1}(Q(w)) + c, w = p^{1/2} = t^2(1+4t^{-3})^{1/2}, Q monic of degree s.
For p=t^4+4t, Pol(w)=t^2, Pol(w^3)=t^6+6t^3, Pol(w^5)=t^10+10t^7+30t^4+20t (exact Laurent
computation). Even powers of w give polynomials in p, i.e. target shears y -> y+h(x), which
change neither the bad points nor pi_1. Bad points are common roots of p'=4(t^3+1) and q'.

* **s=3 has at most one bad point.** For q = Pol(w^3)+b t^2 (+shears), at t^3=-1:
  q' = 6t^5+18t^2+2bt = 2t(6t+b), so q'(t0)=0 iff b=-6t0: one bad point. (This is the
  ordered-corridor orbit b=6, C/293.) Hence the smallest two-bad-point instance for this p
  has s=5, type (4,10).
* **s=5.** q = Pol(w^5)+a3 Pol(w^3)+a1 t^2. At t^3=-1, q'(t0) = -40+12 a3 t0^2+2 a1 t0.
  Bad at both roots of t^2-t+1 (i.e. -zeta, -zeta^2) iff 12a3+2a1=0 and -40-12a3=0:
  a3=-10/3, a1=20 (unique; Sage variety also returns this one solution). At t0=-1 then
  q'(-1)=-120 != 0: a smooth fold. The other two choices of pair are the images under
  t -> zeta t: w(zeta t)=zeta^2 w(t), so Pol(w^j)(zeta t)=zeta^{2j} Pol(w^j)(t), and the
  rotated member equals a member of the same form up to the linear target map
  (x,y) -> (zeta^{-1}x, zeta^{-1}y). One orbit; rigid.

Exact data of q = t^10+10t^7-(10/3)t^6+30t^4-20t^3+20t^2+20t:

    gcd(p',q') = t^2-t+1                          two bad points, fold at t=-1
    deg_T gcd(p(T)-p(t), q(T)-q(t)) = 1           birational, normalization A^1
    germ at -zeta, -zeta^2: ord X=2, ord(Y-cX)=3  two ordinary cusps A_2 (unibranch)
    Res_T(divided differences) = (t^2-t+1)^2 R12, R12 squarefree of degree 12 -> six nodes
    nu_1 = [t^-1] Q(w) = 40 != 0                  (protected residual condition of W/SI-deepest-residual)
    delta_bad = 2 >= beta = s-2-floor((s-1)/2) = 1   (rigid residual)

Node count: R12 squarefree and coprime to p' gives ordinary nodes as in C/293 s.3; the
x-discriminant pattern (1,1)(2,3)(6,2) of degree 19 = 1 fold + 2 cusps (braid exponent 3)
+ 6 nodes (exponent 2) confirms it independently; the y-discriminant (2,3)(6,2)(7,1) of
degree 25 = 2 cusps + 6 nodes + 7 folds agrees.

This member is outside the ordered-corridor orbit (one bad point, s=3), outside the rotational
multi-core (all three roots of p' bad, (4,14), C/307), and outside the SI-deepest-residual
s=5 family (bad point at -1 with a1=6a3-20; our a1=20, a3=-10/3 gives 6a3-20=-40 != 20).
Registry grep (lines 166, 172, 343) lists no (4,10) two-bad-point member.

## 2. Complement group (scripts `pi1.sage`, `zvk_own.sage`)

F(x,y) = Res_T(p(T)-x, q(T)-y) is monic of degree 4 in y and of degree 10 in x (no vertical
asymptotes in either projection), so the affine Zariski-van Kampen theorem applies to both.

* Oracle A, x-projection (fibre B_4): sirocco-certified braid monodromy (Sage 10.9), 9 braids,
  exponent sums 1,3,3,2x6 (sum 19 = disc degree), product braid permutation a 4-cycle (one place
  at infinity). Sage's presentation simplifies to `< x0 | >`: G = Z. GAP low-index count:
  exactly one conjugacy class of subgroups of each index 1..6, as for Z.
* Oracle B, y-projection (fibre B_10): 15 braids, exponent sums 3x2, 2x6, 1x7 (sum 25 = disc
  degree). Presentation `< x0 | >`: G = Z; same low-index counts.
* Oracle C (independent of Sage's presentation code): our own right Artin action
  x_i.s_i = x_i x_{i+1} x_i^{-1}, x_{i+1}.s_i = x_i on the saved braids of A and B, relators
  x_k.beta = x_k fed to GAP `SimplifiedFpGroup`: one generator, no relator, for both (28 and 61
  relators before simplification). A convention error (mirror or inverse) cannot change the
  answer here, because C is defined over Q, so the mirrored monodromy is that of the complex
  conjugate curve, which is C itself.
* Positive control (same pipeline): (t^2, t^4+t^3), the r=1-wall curve with complement B_3
  (registry line 172): oracle C returns `< f1,f2 | f2 f1 f2 = f1 f2 f1 >`, nonabelian. The
  pipeline therefore detects nonabelian groups and does not trivialise by construction.

## 3. Exclusion (transitive-image test)

Let F: A^2 -> A^2 be a Keller map of generic degree mu>1 whose complete nonproper divisor is C.
H_1(A^2\C) = Z is generated by a meridian of the irreducible curve C, and G=Z, so every
meridian generates G. At any point y of C (smooth point, node or cusp) the based local
complement group contains a meridian, so its image is all of G, which acts transitively on the
mu sheets (connected cover). This contradicts C/267 s.1 (every local action is nontransitive;
at a unibranch y the actual source point over y has a singleton orbit). Equivalently the
abelian consumer (IPWS) makes F an automorphism, so there is no such F with mu>1.
The local core is based trivially here: the check "transitive image" holds at every point of
C at once. The C/284 fixed-sheet consumer is not needed for this instance.

## 4. Controls (where each fails against this argument)

* Punctured-plane C* x C pairs: the source is not A^2, so C/251-252 (actual source point over a
  unibranch point, with singleton orbit) and the abelian consumer's retained-sheet transfer
  are unavailable; fails at s.3 line "at a unibranch y the actual source point".
* Danielewski etale maps A^2 -> Y_(l+1) (review-luna): the target is Y, not A^2; s.2 computes
  pi_1 of A^2 minus a plane curve, and ZvK on A^2 does not apply to Y minus a divisor; fails at
  s.2 line "affine Zariski-van Kampen theorem applies".
* Fold cusp W=(z^3+wz,w): proper and not etale, so C is a branch curve, not a nonproper divisor;
  the singleton-orbit step needs etaleness; fails at s.3 line "contradicts C/267 s.1".
* Briancon (no mate): no Keller map exists, so there is no cover to test; the consumer input
  "Let F be a Keller map" is absent.
* 3D control (docs/control-normalization.md): its nonproper set is a surface in A^3 and its
  finite normalizer is smooth with a connection pole; ZvK for plane-curve complements and the
  A^1-normalized curve hypothesis of C/267 are dimension-two statements; fails at s.2.
* RK factory (registry line 217, chi(X)=1): the source is not A^2, so as for C* x C the
  consumer's source-point step is unavailable. Not re-examined beyond the registry line.

Dimension-two specificity is carried by the consumers (plane curve ZvK, normalization A^1,
C/267), not by the computation, which is instance-specific.

## 5. Scope, first gap, next step

Proved (ECS): one rigid orbit, the smallest instance for p=t^4+4t, is excluded. Not proved: the
cell. Open inside R6(c): (4,2s) with s>=7 and two or more bad points (s=7: two cusps leave a
one-parameter family; with delta_bad>=beta=2 the rigid members are A_2+A_2 or worse), p with a
t^2 term (p=t^4+a t^2+b t), and m'>=3. No nonabelian R6(c) member is known from this packet;
if every I>=2 rigid member turns out to have abelian complement, the natural all-member route
is Nori-type or line-slice (Lemma S) abelianness for the rigid stratum, not a corridor.
Membership check not run: nonshear(V)=0 for this member (torsion/48 tool); the exclusion holds
whatever its classification. Next checkpoint: the s=7 two-cusp family (one parameter), with the
same three-oracle pi_1 test on random rational parameters, then the p=t^4+at^2+bt rigid members.

Files: curve.sage, pi1.sage, zvk_own.sage, control.sage, zvk_control.sage, receipt.txt,
pi1_swap1.out, bm_swap0.sobj, bm_swap1.sobj, bm_control.sobj. Each run under timeout 120.
