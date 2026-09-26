# R7(v) sole-active, r=3: the cusp budget excludes mu=7 and every 3-cycle datum

- CLAIM (Theorem SA7). No noninvertible plane Keller map has a sole-active branch curve W with
  r=deg x|W=3 for some target coordinate x and mu=7. With SA3/PIN+LAT+SF (A_6, mu=6) this closes every
  r=3 sole-active datum whose meridian sigma is a 3-cycle (MG allows 3-cycles only at mu=6,7).
  (Lemma CB, all r=3 sole-active data) mu <= 3s-2c-1-u, with s=|supp sigma|, c=#nontrivial cycles, u=#companions.
- STATUS: AUTHOR-PROOF, unreviewed (s.2-s.3). Census: EXACT-COMPUTATION-SCOPED, two engines (GAP, Python).
- BASE: befbc3aa (main, fetched). Writes only this directory.
- CELL: FA/08 R7(v) = FA/14 s.3 R7(v), audit hole H3; smallest open instance r=3, mu=7.
- MECHANISM: fibre-basis transitivity forces two meridians at a cusp to move >= mu-s+c sheets. Each of the
  two critical places of x|W is a unibranch cusp, so it costs Delta >= mu-2s+c. The reviewed saturated budget
  sum Delta = mu-1-u-s cannot pay 2(mu-2s+c) at mu=7. An independent pencil Euler count gives the same budget.
- DEPENDS: [MG] bb7 Lemma MG and Cor. SA3 (s<=m_W<=mu/2, r(s-c)>=mu-1; Opus review, used as in bl1 PIN);
  [ZvK] MG Step 1, a geometric basis of a generic fibre {x=c} generates the transitive image;
  [SAT] C_20260923_SATURATED_MULTI_ACTIVE_WEIGHTED_CORE (IPWS): per-branch local factors on disjoint orbits,
  Delta_y = sum_beta (s_(y,beta)-e) >= 0, sum_y Delta_y = mu-1-u-e (e = meridian support);
  [TA] Theorem A (IPWS); [ONE] C_20260923_ONE_FIBRE_ACTIVE_CORE (IPWS), used only as a second route.
- CONTROLS (first failing line): fold cusp (z^3+wz,w): r=2, mu=3 fails [MG] (s.2 line (a) has no r=3 fibre);
  C*xC pairs: s.2 (B) fails, chi(source)=0 breaks [SAT]'s chi(U)=1+u; Danielewski A^2->Y_(l+1): no pencil of
  lines in a plane target, s.2 (Z) fails; Briancon: no mate, no rho, hypothesis fails; 3D control
  (docs/control-normalization.md): branch locus a surface, no 3-strand fibre basis, s.2 (Z) fails; RK maps:
  Omega != C^2, [TA]/[SAT] fail at (B). A_6 PIN datum (mu=6): CB holds with equality (u=0, Delta=1+1), so CB
  alone is silent there, as it must be. PIN needed LAT+SF.
- FIRST GAP: r=3, mu=8, sigma a 4-cycle (e=4,f=1), u<=1: the smallest CB survivor (s.4). Then mu=9 (4-cycle, u=0).

## 1. Checkpoint census (reproduces SA3, then r=3, mu=7)

Class level (census.log, cb_table.log): MG kills the transposition at mu=6,7 (3*ind<mu-1). HS3 (2s<=mu)
kills every other nontrivial class except the 3-cycle: 8 of 10 classes at mu=6, 12 of 14 at mu=7.
SA2 is subsumed. Tuple level (g1 fixed = class rep, totals = |class|*count):

| mu | class | transitive triples | groups | product type | F1 (non-nilp., NC(Stab)=G) |
|---|---|---|---|---|---|
| 6 | 3-cycle | 576*40 = 23040 | A_6 only (order 360, primitive) | (1,5) 7200, (2,4) 11520, (3,3) 4320 | silent |
| 7 | 3-cycle | 504*70 = 35280 | A_7 only (order 2520, primitive) | 7-cycle, all 35280 | silent |

GAP (census.g) and Python (census_py.py: all triples, union-find, closure orders) agree on every count,
and the mu=6 row reproduces PIN s.3 exactly (144/180/40 Hurwitz orbits of sizes 50/64/108). At mu=7 the
7-cycle product is forced: 2-2g = mu + c_inf - r(s-c) = 1 + c_inf, so g=0 and c_inf=1. A_7 is also forced by
Jordan's theorem, since 7 is prime and the group contains a 3-cycle. F1, F2 (HS), the F3 collapse filter
(x=t^3-3t has no collapsed fibre) and the group filters therefore leave the single class (A_7; three
3-cycles). As at mu=6, no permutation-only filter can exclude it. The contact data decide:
Hurwitz census (census_py.log): 720 orbits of size 49. **Every adjacent pair in every orbit is disjoint
or shares exactly one point** (support 5); adjacent support-4 pairs, the PIN A_4 cusp, never occur.
Second engine (pairs.g, GAP): the minimum pair-union support is 5 in all 504 triples at mu=7, against
{4: 432, 5: 144} at mu=6.
Infinity (not needed below): (s1 s2) has periods 7 and 21 on every orbit, so a (3,d) end forces 7 | d.

## 2. Lemma CB (cusp budget), r=3, any sigma. AUTHOR-PROOF

Setting: F Keller, noninvertible, pi:Y->A^2 its finite normalizer, W the only branch curve, sigma a
generic meridian with s=|supp|, c cycles, and u index-one companions. Let x be a coordinate with
deg x|W=3, W^nu=A^1 [TA]. x|W^nu is a cubic polynomial. By Riemann-Hurwitz, sum over places of (k-1) = 2,
where k is the x-order. So either (i) one place with k=3, or (ii) two places t_+, t_- with k=2 on
different fibres (sum k over a fibre is 3).
(Z) Let w lie on a special fibre L={x=x_0}. A geometric basis (a,b,c) of pi_1 of a nearby generic fibre,
chosen so that the meridians of the strands entering w are consecutive, generates the transitive image
G [ZvK]. Each entry is a meridian of W at a smooth point, hence conjugate to sigma. If all three strands
enter w, the local group G_w is all of G.
(a) Smooth vertical tangency at a unibranch w (k=2, smooth branch): pi_1(ball minus a smooth germ) = Z,
  so the two local meridians have equal images a=b. Then <a,c> is transitive, so 2(s-c) >= mu-1. But
  s<=mu/2 [MG], so 2(s-c) <= mu-2c <= mu-2. Contradiction.
(b) A point w with >=2 branches where all three strands enter: G_w=G is transitive. But [SAT] splits the
  local image into factors, one per branch, on disjoint nonempty orbits (each of support >= s > 0). So there
  are at least two nontrivial orbits. Contradiction. Since sum k = 3, a k=2 place at a multibranch point is
  always of this kind.
(c) Case (i): the k=3 place is unibranch. Otherwise it is case (b). G_w=G, so one factor has support mu, and
  Delta_w = mu-s > mu-1-u-s. This contradicts [SAT] (B) below; [ONE] excludes it independently (collapsed fibre).
(d) So (ii) holds, and each t_+- is a unibranch singular point of multiplicity 2 (a (2,n) cusp, n odd).
  Its local group is <a,b>, with one branch factor of support U = |supp a u supp b|. The group <a,b> has
  at least mu-U+1 orbits, and c merges at most s-c of them. Transitivity gives U >= mu-s+c, hence
      Delta_(w+-) = U - s >= mu - 2s + c.                                    (D)
(B) [SAT] with one active component (e=s): sum_y Delta_y = mu-1-u-s, and every Delta_y >= 0. So by (D),
      2(mu-2s+c) <= mu-1-u-s,  i.e.  mu <= 3s - 2c - 1 - u.                   (CB)  QED.

Independent route to (B) (pencil Euler count, PIN s.1 generalised, f=1 case). Y is normal, and the non-Z
points over W are etale (ZN purity). Also chi(Y) = chi(X) + chi(Z) + u = 2+u [TA]. Fibring Y by x.pi, the
generic fibre has chi = mu - r(s-c). Each special branch contributes 2(k-1) + s - |O_beta|. With r=3, s=3,
c=1, mu=7 this gives chi(Y) = 1 + 4 - E, with E = sum_beta (|O_beta|-3). So E = 3-u, which is [SAT]'s value.

## 3. Theorem SA7 (r=3, mu=7). AUTHOR-PROOF

By [MG], 3(s-c) >= 6 and s <= m_W <= 7/2. So s=3 and c=1: sigma is a 3-cycle, there is one ramified Z
(e=3, f=1), and m_W=w_W=3 (no unramified missing prime over W). (CB) reads 7 <= 9-2-1-u = 6-u, which is
false. Concretely, (D) gives U >= 5 at each cusp, so Delta_+ + Delta_- >= 4 > 3-u. (U=5 exactly: this is
s.1's support-5 adjacency.) No such Keller map exists. QED.
3-cycle corollary. A 3-cycle sigma needs 3*2 >= mu-1 and 3 <= mu/2, so mu in {6,7}. mu=6 is the A_6 PIN
datum (closed IPWS, C_20260923_R7_SOLE_ACTIVE_A6_ALL_DEGREE_EXCLUSION); mu=7 is SA7. So no sole-active datum
with r=3 has a 3-cycle meridian.
Where the plane enters: (Z) uses a pencil of lines in a plane target, and (B) uses chi(U)=1+u and disjoint
A^1 boundary curves (Theorem A). The 3D control has neither.

## 4. The window left open (cb_table.log) and the first gap

CB, MG and HS3 together, by cycle type (u bound in brackets): mu=8: 4-cycle (u<=1); mu=9: 4-cycle (u=0);
mu=10: 5-cycle (u<=2), 3+2 (u=0); mu=11: 5-cycle (u<=1); mu=12: 6, 5, 4+2, 3+3; mu=13: 6, 4+2, 3+3;
mu=14: 7, 6, 5+2, 4+3. CB also kills mu=4 (transposition, reproving Domrina) and one class at mu=10 and 13.
The window grows with mu. **Counting alone does not close r=3.** At mu=6 CB is tight; LAT+SF were needed there.
- First gap: mu=8, sigma a 4-cycle, Z with e=4, f=1, budget 3-u. Each cusp has U in {5,6}, and the Delta
  distribution is (1,1)+1 spare, (1,1) with u=1, or (1,2). The next tests are (1) which 4-cycle pairs with
  union support 5 or 6 satisfy a T(2,n) relation; (2) the Hurwitz and infinity census over 4-cycle triples
  in S_8 (420 elements, so fix g1); (3) LAT (u=0), or LAT with the one-curve restriction when u=1, applied to
  the cusp links. The u=1 extension is immediate from the bl3 proof: restrict to the singular points on Z.
- A uniform r=3 statement needs a sharper per-cusp bound than (D), for example from the T(2,n) relation.

## 5. Extra data, not used by SA7 (link5.g, link5_pi1.g)

Covers of T(2,n) with 3-cycle meridians: k=4 sheets exist iff n=3 mod 6, with H1 = Z/(2n/3) (matches SF). k=5
sheets (A_5) exist for n=5,15,25,35 (n=5 mod 10 among those tested), with H1=0; at n=5, pi_1=1. **A support-5
cusp is invisible to LAT**: at n=5 its Y-point has a simply connected link, so it is plausibly smooth.
SA7 does not need LAT, but LAT cannot replace CB at such cusps.

## 6. Files and non-claims

census.g/.log (GAP classes, tuples, groups, F1, products); census_alltuples_partial.log (earlier all-class
tuple run, timed out, not used); census_py.py/.log (independent Python census and Hurwitz orbits);
pairs.g/.log (second engine for pair supports); cb_table.py/.log; link5.g/.log; link5_pi1.g/.log.
Every run used timeout 120. No R7(v) closure beyond r=3 with 3-cycle meridians; no JC2 claim. SA7 and CB need
a fresh review. The checkpoints are s.2 (b), the per-branch splitting at a point where all strands enter,
taken from [SAT]; and (a), a=b at a smooth vertical tangency.
