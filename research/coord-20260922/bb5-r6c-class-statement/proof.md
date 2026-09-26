# R6(c): the (4,14) s=7 two-cusp family has pi_1=Z off an explicit finite set

    CLAIM      p=t^4+4t, q_a=Pol(w^7-(3a/10)w^5+a w^3+(70-6a)w), a in C (the bb2 family).
               For every a outside the zero set E of an explicit degree-32 polynomial,
               pi_1(A^2\C_a)=Z, so C_a is not the complete nonproper divisor of a Keller map
               with mu>1. Also a in {0, 120/23, 28/3} are excluded. Open: 29 algebraic values.
    STATUS     Lemma LC: AUTHOR-PROOF. Family statement: EXACT-COMPUTATION-SCOPED (exact
               discriminant factorisation in Q[a,x] plus one certified Z sample with two
               oracles). Author only, not reviewed. No class theorem.
    BASE       3a5be80d (clean tree; files in this directory only)
    CELL       FA/08 s.4 R6(c) = FA/12 s.3 R6(c) (audit H2): protected-rigid nonprimitive I>=2
    MECHANISM  Lemma LC (pi_1 is locally constant where the monic x-discriminant is an
               unramified cover), then the abelian consumer / C/267 s.1 as in R/bb1 s.3
    DEPENDS    torsion/42 normal form (C/277); abelian consumer or C/267 s.1 (IPWS);
               C/307 (IPWS) for a=0; R/bb2-r6c-4-14-family s.1 (family derivation)
    CONTROLS   s.5; all fail at the consumer line (s.4), none at Lemma LC
    FIRST GAP  29 irrational a in E (roots of factors of degree 2,2,2,2,4,6,11); general
               p=t^4+ct^2+bt; every other (m'r,m's) and I>=3: no class argument (s.6)

## 1. Lemma LC (local constancy of pi_1 in a family)

Let S be a connected complex manifold and F(s,x,y) holomorphic in s, polynomial in (x,y),
monic of fixed degree d in y. Let D(s,x)=disc_y F. Suppose, for all s in S, D(s,.) has fixed
degree n and exactly k distinct roots. Then pi_1(C^2\{F_s=0}) is independent of s in S.

*Proof.* Delta={(s,x): D=0} -> S is proper (leading x-coefficient nonzero on S) and has
constant fibre cardinality k, hence is a k-sheeted covering. Since D(s,.) is not identically
zero, F_s is squarefree (reduced). F_s monic in y means the projection C_s -> C_x is proper
(no vertical asymptotes), so affine Zariski-van Kampen gives
pi_1 = <g_1..g_d | g_i = g_i . beta_j(s)>, beta_j(s) the braid of a loop gamma_j around the
j-th root, in a geometric basis based at x_b. Near s_0 the k roots stay in disjoint small
disks; fix x_b and the gamma_j outside them. For s in a small ball B, gamma_j avoids Delta_s,
so the fibre configurations along gamma_j form a continuous map S^1 x B -> UConf_d(C) with the
basepoint arc fixed; the braids beta_j(s) are therefore equal after the canonical
identification of pi_1(UConf_d, fibre over x_b) along B, and the free generators g_i
(meridians in the line x=x_b) are carried along continuously. The presentations coincide on
B; S is connected, so the group is constant. QED.
No equisingularity or genericity of the projection is used: only the count of distinct
discriminant roots and the degree.

## 2. Exact bad set (`locus.sage`, `bad.sage`, `check_e.sage`; each < 1 s)

F(a,x,y)=Res_T(T^4+4T-x, q_a(T)-y): monic of degree 4 in y (lc_y=1), degree 14 in x.
In Q[a,x] (Singular factorisation):

    D = disc_y F = u (x+3) (x^2-3x+9)^3 f10(a,x)^2,  u in Q^*, deg_x f10 = 10, deg_a f10 = 6.

x+3 is the fold value p(-1); x^2-3x+9 the two cusp values p(t0)=3t0, t0^2-t0+1=0; f10 the node
x-values. So D_a has 13 distinct roots and degree 27 exactly when a is not a root of

    E(a) = lc_x(f10) . disc_x(f10) . Res_x(f10, x+3) . Res_x(f10, x^2-3x+9)

(specialisation of disc/Res is valid wherever lc_x f10 != 0). Exact factors:
lc_x f10 = 2250000 (a-28/3)^2; Res(f10,x+3) ~ a (a-120/23) (a^2-8780/731 a+29100/731)^2;
Res(f10,x^2-3x+9) ~ two quadratics times a quartic g4^2; disc_x f10 ~ (quadratic)^2 g4^3
(sextic)^6 (degree 11). Squarefree part: degree 32; rational roots {0, 120/23, 28/3}; real
roots 0, 5.2174, 6.4836, 9.3333, 11.7094, 11.8539. Samples a in {1,2,-3} are not in E.

Independent cross-check of the value 28/3: the protected residual nu_1=[t^{-1}]Q(w) computed
from the Laurent series of w=t^2(1+4t^{-3})^{1/2} (power series, not the discriminant) is
nu_1(a)=112-12a, zero exactly at a=28/3, where lc_x f10 vanishes (one node goes to infinity:
the pattern drops to (1,1)(2,3)(9,2)). So a=28/3 is the unprotected member, outside R6(c).

## 3. The family statement

U = C \ E is connected (a finite set removed). Lemma LC with S=U applies by s.2.
At a=1 in U: pi_1=Z by (A) Sage sirocco braid monodromy, 13 braids, exponent sums
1,3,3,2x10, simplified `<x0|>` (`pi1_1.out`; bb2 had the same with a GAP low-index check), and
(C) our own right Artin action on the saved braids plus GAP SimplifiedFpGroup, not using
Sage's presentation code (`zvk_own.sage`, copied from R/bb1; 47 relators -> one generator,
no relator; `oracleC_1.out`). Hence **pi_1(A^2\C_a)=Z for every complex a not in E.**

Exceptional values handled directly:
* a=0: q_0=Pol(w^7+70w); rescaling t=lambda s, lambda^3=4, gives Pol(w'^7+(35/128)w') with
  p=s^4+s, the C/307 rotational multicore member (IPWS). Excluded there.
* a=120/23 (a node x-value meets the fold value): pattern (1,3)(2,3)(9,2); oracles A and C
  both give Z (`pi1_120_23.out`, `oracleC_120_23.out`).
* a=28/3 (outside the class, nu_1=0): oracle A gives Z (`pi1_28_3.out`).

## 4. Exclusion

For a not in E, or a in {0,120/23,28/3}: G=pi_1(A^2\C_a)=Z (a=0 by C/307 instead). A Keller
F with complete nonproper divisor C_a and mu>1 gives a connected mu-sheeted etale cover of
A^2\C_a with abelian monodromy, excluded by the abelian consumer
(UNBLOCK_20260920_ABELIAN_COMPLEMENT_AUTOMORPHISM, IPWS); equivalently every local group
contains a meridian, which generates G, so every local action is transitive, contradicting
C/267 s.1 (the based local core is any single point; C/284 is not needed). This is R/bb1 s.3
verbatim; only the pi_1 input is new.

## 5. Controls (where each fails)

Lemma LC is a statement about plane-curve complements and holds for every control's curve
data; it cannot distinguish them. Each control fails at s.4:
* Punctured-plane C* x C pairs: source not A^2; the abelian consumer's source step and C/267's
  actual source point are unavailable; fails at s.4 "contradicting C/267 s.1".
* Danielewski etale maps A^2 -> Y_(l+1) (review-luna): target Y, not A^2; ZvK in Lemma LC is
  for C^2 minus a curve; fails at s.1 "affine Zariski-van Kampen".
* Fold cusp W=(z^3+wz,w): proper, not etale; its curve is a branch locus, the cover is
  ramified, so no etale cover of the complement; fails at s.4 "etale cover".
* Briancon (no mate): no Keller map; the s.4 hypothesis "A Keller F" is empty.
* 3D control (docs/control-normalization.md): the nonproper set is a surface in A^3; Lemma LC
  and ZvK are statements about plane curves (fibre = points of a line); fails at s.1.
* RK maps (registry line 217): source not A^2; fails at s.4 as for C* x C.

## 6. Class statement: status and why it does not follow

The class R6(c) (all (m'r,m's) nonprimitive, all p, all protected-rigid Q with I>=2) is not
proved. What this packet gives is a reduction, not a theorem:
(R) For a fixed type and an irreducible stratum S of protected-rigid members (with p fixed or
varying), pi_1 is constant on S minus the zero set of lc*disc*Res of the reduced x-discriminant
(Lemma LC); one Z sample per component excludes the open part, and the bad set is again a
finite union of lower-dimensional strata, so Noetherian induction ends each fixed type in
finitely many exact checks.
Why this is not a class theorem: the types (m',r,s) and deg p are unbounded, and no uniform
Z statement is available. The uniform deepest-level Z claim (T/42 s.6) is exactly such a class
statement and failed review at its first bridge (C/286: C/283 needs gcd(deg p, deg q)=1,
false for nonprimitive pairs; T/42 s.6 also assumes r>=3, while (4,14) has r=2). Lemma LC
cannot replace it: it propagates Z only within one connected stratum, and different strata
(different bad-point patterns, different p) are not connected by any equisingular path. No
nonabelian R6(c) member is known (bb1, bb2, this packet: all Z), so no counter-model either.
Implication retired: none. The implication "Z at one sample of a stratum => Z on the stratum
off an explicit discriminant set" is now proved (Lemma LC) and makes the bb2 s.4 sketch exact.

## 7. First gap and next step

1. The 29 irrational values in E (roots of the two quadratics from the cusp resultant, the
   fold-resultant quadratic, the disc quadratic, g4, the sextic and the degree-11 factor).
   Next: decide which are mere alignments (two node x-values equal, or a node over a fold/cusp
   value) by a second projection x+lambda*y (monic of degree 14, since the only weight-maximal
   monomials of F are x^14 and y^4), where Lemma LC with the second discriminant covers them;
   the genuine degenerations (node collisions, A_2 -> worse) need ZvK over a number field.
2. p=t^4+ct^2+bt (the two-parameter p-family) at s=5,7: rerun s.2 with (c,b,a) symbolic.
3. A class argument needs a uniform abelianness mechanism for nonprimitive deepest members
   (Nori-type or line-slice at r=2); none is known.

Files: locus.sage (F, D, factorisation; Dfac.sobj), bad.sage (E; bad.sobj), check_e.sage
(samples, nu_1, roots), pi1_at.sage (oracle A; bm_*.sobj), zvk_own.sage (oracle C),
pi1_*.out, oracleC_*.out. Every run under timeout 120 (max 50 s, a=28/3).
