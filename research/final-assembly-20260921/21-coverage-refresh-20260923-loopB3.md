# Coverage refresh 21 (23 September 2026, loop B3): RED cells after the bm3 blitz and the G44 actual-pole return

Base: `main@746eb72e` (= origin/main at writing). Predecessor: `20-coverage-refresh-20260923-loopB2.md` (base 19cf64fb).
This file supersedes FA/08-20 as the current map. It is a coverage record: it changes no graph status and promotes
only what a scoped review states. Key: IPWS = INDEPENDENT-PASS-WITH-SCOPE, AP = AUTHOR-PROOF, ECS =
EXACT-COMPUTATION-SCOPED, `R/` = `research/coord-20260922/`, `A/` = `research/autonomous-20260923/`, `C/` =
`research/connector-20260923/`. Inputs: FA/20; the nine bm3 packets `R/bm3-*` with reviews in `R/bm3-bm3-*/`
(`review.md` or `review-opus/`); `R/dig/crosswalk.md`; `R/cr1-synthesis.md`; the w11r* packets (unchanged since
FA/19); the parallel commits cb36594a..746eb72e (14b723fb, 9a819df5, ab7c900d, 9db2459c, f6baa25b, 5a7b8dbf,
bbb7cbb4, 1d7721c8, f83f591e, 982e3fe6, f58ffcaa, 9cce9ce9, 1eb3e1da, eff35648, 19640000; Luna reviewed where
stated, registry rows present), notably `C/g44-e1-return-obstruction/`. JC2 remains OPEN.

## 1. What moved since FA/20 (reviewed items first)

| item | status | scope actually reviewed | file |
|---|---|---|---|
| G44 actual-E1 pole return | Luna IPWS (C_20260923_ROW8C_G44_E1_POLE_RETURN_EXCLUSION), plus a second fresh-reviewed derivation (power-pole divisibility) | exact admitted d=22, G44 common TD/T chart: the maximal upper face forces its root r=res(X^2Y); the reviewed reciprocal A, B are then E1-regular, contradicting the actual E1 pole 2. Second route: GGV17 edge powers in the integral Laurent ring make the E1 pole divisible by 22. **G44 excluded; exact chart even d>=24; exact NQ carrier h_N>=80; both twigs h_N=77, 209 excluded.** Arbitrary row-8c admission OPEN | `C/g44-e1-return-obstruction/` (review-original.md, review-power-pole.md) |
| G44 column/face control | Luna IPWS (control) | x-degrees (6,9), face 2z a b'-3z a'b-ab=-kappa; a quadratic-field pair with bracket -x satisfies the face with monomial tops. Face-equation-only exclusion retired | `A/row8c-g44-bracketx-consumer-low/` |
| bm3 G44 trio | AP + ECS, no review; **moot for the admitted cell** | MOH/[ALG] IM=16 and Prop 6.1 k-test silent on the chain data; K7 key root fails on the h77 twig; bracket-x descent consistent at depths 1-2 (sympy + Singular) | `R/bm3-r8c-g44-bracket-x-descent-cas/`, `R/bm3-bm3-r8c-g44-*` |
| Nonmonomial leading integral | Luna IPWS (C_..._ROW8C_NONMONOMIAL_LEADING_INTEGRAL_OBSTRUCTION) | first-free toric carrier: a(B)^(1/r)dB/B must be algebraically exact; visible single-root faces with fractional multiplicity excluded at every degree. Multi-root control and later stages survive | `A/row8c-nonmonomial-poleone-max/` |
| Multichart support bound | Luna IPWS (control) | fixed local poles, D0 faces and finite jets allow unbounded original degrees (explicit family with a critical point, no mate): a bounded CAS scan needs a global support theorem | `A/row8c-multichart-support-low/` |
| CAS 2k3k cascade | evidence only | canonical completion with tops S^2, S^3 forces J=0 at k=3..6 (3 primes); not the full solution space | `R/cas-2k3k-cascade/` |
| R4 mu=11, r=3 | Luna IPWS (C_20260923_R4_MU11_R3_GLOBAL_SOURCE_EXCLUSION) | R_y=8+r; r=3 gives R_y=mu, contradicting the every-coordinate two-polar source theorem. **mu=11 needs r>=4** | `A/r4-mu11-r3-global-source-low/` |
| R6 prime actual-source bridge | Luna IPWS (C_20260923_R6_PRIME_ACTUAL_SOURCE_BRIDGE_EXCLUSION) | complete irreducible (4,2s), I=1, prime s>=5: j=2s+1 and 2s+5 excluded at every index via SP1/SP3 -> CAP-SI -> Bridge B. **(4,14) j=15, 19 CLOSED** | `A/r6-prime-actual-source-bridge-max/` |
| Thm C414 (bm3) | Opus IPWS s.1-3; s.4 CONDITIONAL | (4,14) cusp ceiling N<=23/21/17/15/13 at j>=1/3/5/7/9 (j>=9 now two engines), literal levels j<=21, line-E ceiling e<=12/11/9/8/7. s.4 G-lemma at T(2,7) conditional on three unreviewed inputs | `R/bm3-bm3-r6b-4-14-cusp-ceiling/` |
| c=-12 census (bm3) | Opus IPWS, ECS (sirocco, one engine, two projections) | unique index-9 class, normal, quotient C9 (GAP + own Sims enumerator); F1 gives mu=1; grading orbit lemma. **Whole residue curve c=-12 excluded** | `R/bm3-bm3-r6a-c-minus12-census/` |
| id7/id8 strata (bm3) | Opus IPWS **only on the c=1 orbit** {(s,s^2,24s^3)}; broader claim FAILS | first bad bridge s.2/s.3: the anchor (1,1,24) also lies on id3 (ordinary triple point at (24,-72)); same for id8's anchor. id8 nonabelian at c=3, census over budget | `R/bm3-bm3-r6a-genuine-e-strata-pi1/` |
| R6(c) orbit representatives (bm3) | AP checkpoint, no independent review | F6 Galois transport sound for the abelian consumer (one reading); second-projection Lemma-LC shortcut fails; no second oracle, no pi_1 at Q3/Q4/a=28/3 | `R/bm3-r6c-414-orbit-representatives/` |
| Lemma LG (bm3) | Opus IPWS; H1 ECS (sirocco + GAP) | local generation at one point with smooth branches + OB + Euler mu-1>=m_K. **MT n N1 (-8/9,+-4i/27) and MT n N2 (-8/3,+-4sqrt3/9) excluded at every mu** | `R/bm3-bm3-r7-nodal-e-points-ob-euler/` |
| R7 retained vertical fibres | Luna IPWS (..._RETAINED_NODAL_FIBRES_, ..._RETAINED_ALL_VERTICAL_FIBRES_EXCLUSION) | exact pair y^2=x(x+1)^2, (y-1)^2=(x+2/3)^3 plus any finite set of active lines x=a, including a=0,-2/3, excluded at every degree | `A/r7-retained-*-fibres-*-low/` |
| Thm SA8 (bm3) | Opus IPWS | sole-active W, deg x\|W=3: a 4-cycle meridian needs mu in {8,9}; **mu=8 closed for every u**; (6b,6b) closed at mu=9 | `R/bm3-bm3-r7v-sole-active-r3-mu8-4cycle/` |
| MLAT smooth normalizer | Luna IPWS (control) | excess-one, index-two, odd A_(n-1) cusp carrier (incl. mu=6 H=S3 two-transposition): full normalizer smooth, link groups zero, same-Z_i MLAT vacuous | `A/r7-mlat-smooth-normalizer-low/` |
| Literature | notes, evidence only | no published uniform ratio-3/2 exclusion; (88,132) outside published scopes; Gao arXiv:2608.00222, Santibanez-Leal (frontier (72,108)) | `R/lit-2k3k/` |

## 2. Refreshed status of every open cell

* **R5(ii).** CLOSED at the non-special coprime marked-end contract for every H [Luna, Opus IPWS]. Unchanged.
* **R6(a').** I=1 CLOSED. I=2 special (4,6) two-cusp mu=9 survivor: excluded off E, on the calibration curve, on
  id-12 off the 9 curves, on the full residue curves c=-2, 4/3, -32, -3/4, 8/81 and now **c=-12** [Opus IPWS, ECS].
  No id-12 residue curve of the FA/20 list stays open. id7: only the c=1 orbit closed [IPWS scope]. Open:
  id7 elsewhere, id8, ids 2, 3, 4, 9, 10, 11; multiplicity-3 I=2; I>=3; gcd(m',j)>1.
* **R6(b).** (4,6), (4,10) I=1 CLOSED. (4,14) I=1: ceiling C414 s.1-3 [Opus IPWS] and j=15, 19 [Luna IPWS]; the
  G<=2 exclusion (s.4) is CONDITIONAL, leaving 20 (j,e) cells. Open: (4,14) residue, (6,9) and other types, I=2.
* **R6 depth>=2, R6(c).** Depth>=2 gated by row 8c. (c): Q2 closed; Q3 (6), Q4 (11), a=28/3 open; 8 quadratic
  values single-oracle; F6 soundness has one reading only.
* **R7.** Nodal III*: MT n N1 and MT n N2 CLOSED [Lemma LG, Opus IPWS]; N1 n N2=(0,0) is the C1=C2 single-curve
  case (Lemma N gives mu=1, AP note in the LG packet s.5, not separately reviewed). Open: the remaining E points,
  artefact meetings b=0,-1,-2 and artefact components; Z^2 points (-5,5), (-16/3,4) conditional on certified Z^2.
  Multi-active: exact cubic pair plus any vertical lines CLOSED [Luna IPWS]. Sole-active r=3: mu=7, mu=8 CLOSED;
  mu=9 (6a,6a)/(6a,6b) open; mu>=10, r>=4 open. (B_k) k>=3, equal kappa, E=0 chains, mu=6 r_0>=3 unchanged.
* **Row 8c** (o=1, e_j | k_j). OPEN. (b2) chart: G44 excluded, **even d>=24** [Luna IPWS, printed-table trust];
  (b1) NQ exact carrier **h_N>=80** [Luna IPWS]; both carriers contract-scoped: arbitrary row-8c admission OPEN.
  Admission: monomial E weights and visible single-root fractional faces excluded; multi-root faces open.
  (a), (c), (d) unchanged.
* **R4 f=2.** mu=11: r<=3 closed [VOB + global source, Luna IPWS]; r>=4 open; mu>=12 open.

## 3. New exact RED set (smallest instances are record minima, not certified minima)

* **Row 8c.** (a) (N)/(1,9) j=2 leaf, mu>54: pattern (1,2,3) with (U0), (Kc), (Kp); (1,1,4) with (U0), (Kc) at
  d=1, 4. Shared-end two (2,3) cubics in III*: only the residual E points, artefact components and the two Z^2
  points (see R7). k>=3: (B_k).
  (b1) NQ, exact same-morphism carrier: smallest **d=24 with h_N>=80** (the d=24 twig split has not been derived);
  plus NQ production from arbitrary row 8c.
  (b2) chart: smallest **even d=24**; its standard-pair cells have not been listed (rerun the d22 raw-table +
  original u-degree filter). Admission: multi-root nonmonomial faces and later nonmonomial stages, arbitrary chart
  admission. (c) marked nodal (N)/(1,9) o=3 attachment, shared end. (d) j>=3.
* **R6(a').** Special (4,6) mu=9 survivor on E: smallest **id7 off the c=1 orbit** (the generic id7 point off id3;
  the reviewed anchor was not generic), then **id8** (nonabelian at c=3; index-9 census over budget), then ids 2, 3,
  4, 9, 10, 11 (never parametrized); multiplicity-3 I=2; I>=3; gcd(m',j)>1.
* **R6 depth>=2.** g=2 primitive end; per-piece inequality for level-1 subtrees.
* **R6(b).** (i) (4,14) I=1: unconditionally the odd levels j<=21 other than 15, 19 below the C414 ceilings; if s.4
  is made unconditional, 20 cells (1,4),(1,8),(1,12),(3,7),(5,3),(5,4),(5,6),(5,8),(5,9),(7,5),(9,4),(11,3),
  (11,6),(13,4),(17,3..7),(21,4), smallest **(j,e)=(5,3), (11,3), (17,3)**. (ii) (6,9) and other types at I=1;
  (4,2s) prime s>=7 at j other than 2s+1, 2s+5. (iii) I=2 of any type; reducible support.
* **R6(c).** Q3 (6 values) and Q4 (11) of the (4,14) s=7 family; a=28/3; Q1, Q5, Q6, Q7 single-oracle;
  p=t^4+ct^2+bt; other types; I>=3.
* **R7.** (i) Nodal III* shared ends: the remaining E points and the **artefact meetings b=0,-1,-2** (not yet run),
  the artefact components (b=0,-1,-2, C2 through v1, C1 through v2), the Z^2 points (-5,5), (-16/3,4) (closed by the
  abelian consumer once Z^2 is certified), N1 n N2 pending review of the Lemma N note; singular partners (nodal
  (2,4), (3,4) with 3A_1, A_3+A_1, A_5, D_4, deeper (2,5)/(2,5), (2,k) k=6 or k>=8, m>=3); (B_k) k>=3; smooth
  partner at equal ratio; active supports beyond the exact cubic pair + vertical lines. (ii) Equal kappa beyond
  (2,3): smallest (2,3) vs (4,6). (iii) E=0 AM chains, smallest (k,m,e)=(3,9,3), degrees (18,27). (iv) mu=6,
  H=S_3, r_0>=3, smallest Gamma_0 (3,4) with an A_2 cusp against (2,s). (v) Sole-active: smallest **r=3, mu=9,
  u=0, 4-cycle meridian, cusp pair (6a,6a) or (6a,6b)** with coprime link orders, then r=3 mu>=10, r>=4.
* **R4 f=2.** mu=11 with D' of vertical degree r>=4, first r=4; mu>=12.

## 4. Hard blockers: mechanisms tried and how each failed

**Row 8c.** FA/09-20 items 1-60 stand (monomial support windows, key roots K7-K9/Lemma W, full-line injectivity,
minimal-pair bridge + [ALG] tables, orbit minimality, GGHV22 per-pair bound, stub production, nodal normal form
U/N/S, corner transfer, Suzuki pencil Euler, curve-only Euler, E2/E1 transport, printed tables + u-degree transport,
G44 edges + polynomial reduction, adjacent-coordinate entrance). New:
61. Actual E1 pole return at G44 (Luna IPWS): **succeeds**. The forced upper root equals the E1 residue, so the
polynomial reduction becomes E1-regular. Not yet run at d>=24; each new cell needs its own integral carrier, forced
root and valuation return.
62. Power-pole divisibility via GGV17 edge powers (fresh-reviewed second derivation): succeeds at G44 (pole divisible
by 22 vs 2). Fails as a general filter unless the lattice D Z^2 hypothesis and whole positive interval are proved;
fractional-exponent carriers give only M | l*p.
63. MOH/[ALG] intersection multiplicity + Prop 6.1 k-test (bm3, AP no-go): IM=16 computed, both tests silent on
the chain data; Im needs P's support below A0'=(3,1) and the GGHV19 definitions of P_m, delta_tau.
64. K7 key root on the h77 twig (bm3, AP): fails; on lambda0=0 the NQ data add nothing beyond the reviewed faces.
65. Homogeneous bracket-x descent (bm3, ECS two engines): depths 1-2 consistent (rank 33 of 55, rank 32 of 53);
depth 3 needs a parametrization of an 18-quadric variety. No contradiction found.
66. Face-equation-only analysis (Luna control): a quadratic-field bracket -x pair meets the face. Retired.
67. Canonical-completion CAS cascade (evidence): J=0 forced at k=3..6, but the canonical completion is not the full
solution space.
68. Global leading integral (Luna IPWS): kills visible single-root faces with fractional multiplicity; the multi-root
control survives.
69. Bounded multichart CAS scan (Luna control): fixed poles, D0 faces and finite jets admit unbounded degrees; a scan
needs a global support theorem first.
**R7 shared ends, nodal III*.** Items 1-28 stand. New: 29. Lemma LG (Opus IPWS): succeeds where one point with
smooth branches has locally generating meridians (H1). Its H1 has been computed only at MT n N1, MT n N2; it fails
wherever no single point generates (then only O4-type support unions remain). 30. OB quotient G_pair x F(A) with free
line lassos (Luna IPWS): succeeds for vertical lines added to the exact cubic pair; says nothing about non-vertical
extra curves.
**R7 sole-active (H3).** Items 1-11 stand. New: 12. SA8 (Opus IPWS): S_5 local group + non-cyclic H_1 of the
5-sheeted T(2,n) branched link + LAT/MLAT closes mu=8 and (6b,6b). At mu=9, type 6a (S_4 on 6 points, n=3 mod 6)
has H_1=Z/(n/3) observed only for n<=45; no all-n proof. 13. MLAT on smooth excess-one normalizers (Luna control):
vacuous there (link groups zero), including the mu=6 H=S3 two-transposition profile of R7(iv).
**R6(a') I=2 residue.** Items 1-7 stand. New: 8. Index-9 census + F1 + orbit lemma (IPWS at c=-12): succeeds on
id-12. 9. One anchor per E-stratum (id7, id8): fails, since the anchors (1,1,24), (1,1,0) lie on id3; each stratum
must first be stratified by the others. 10. id8 GAP low-index census: 62 s at index<=8 on 4gen/5rel, index 9 over
budget.
**R6(b) other types.** C410-type ceiling now exists for (4,14) (C414 IPWS) and the prime bridge closes j=15, 19. The
G-lemma transplant at T(2,7) is CONDITIONAL on three unreviewed inputs (CAP-SI with the literal cable
C_(2,28-j)(T(2,7)), Bridge B at (2,2,7), a17-extension homology); abstract caps survive at G>=3; the (4,10) e<=4
census does not transfer. No ceiling yet for (6,9).
**R6(c).** F6 Galois transport (one reading); the second-projection Lemma-LC shortcut fails; no second oracle.
**R4 f=2.** VOB closes r<=2; the global-source count R_y=8+r closes r=3 (R_y=mu). For r>=4, R_y>mu and the two-polar
theorem is silent; a new source inequality or a complement representation is needed.

## 5. Six most promising next attacks (ranked by reach toward unrestricted JC2)

1. **Row 8c: uniform actual-pole return on the exact chart (duplicated).** G44 fell to the original E1 divisor, not
   to intrinsic bracket-x analysis (items 61-67). Mechanism: list the d=24 cells (d22 raw-table + u-degree filter),
   then for each apply the E1 pole return (forced upper root = E1 residue => E1-regular outputs) or the power-pole
   divisibility test; aim at a d-uniform lemma "maximal upper-face root forced to the E1 residue => contradiction
   with pole 2", which would close the exact chart and the exact NQ carrier at once. Controls: the multichart
   unbounded family and the formal nonstub pair must fail at the pole-return line. Team: **connector / Sol / Astra
   Max** (uniform lemma); **Claude** (d=24 cell list, per-cell return); **Astra Low** (independent Algorithm 8
   enumeration to remove the printed-table trust point).
2. **Row 8c admission adapter (duplicated).** Mechanism: extend the global leading integral (a(B)^(1/r)dB/B exact)
   from single-root to multi-root faces and later nonmonomial stages, then produce the exact common chart and the
   same-morphism NQ carrier from an arbitrary row-8c source. Controls: multi-root control, formal nonstub, the
   everywhere-etale C* x A1 map, the J=0 stub. Team: **connector / Sol / Astra Max** (adapter); **Claude** (hostile
   controls at each named Keller step). Reach: without it every chart/NQ floor stays contract-scoped.
3. **R7(i) residual E points by Lemma LG.** Mechanism: sirocco + GAP generation test (bm.sage, gen.g) at every
   remaining E point and at the artefact meetings b=0,-1,-2; where H1 fails, O4 support unions + Euler. Certify Z^2
   at (-5,5), (-16/3,4) with two engines (the abelian consumer then closes both); one-line review of the N1 n N2
   Lemma N note. Team: **Astra Low** (per-point ZvK, second oracle); **Claude** (review, and a two-point version of
   LG for points without local generation). Reach: R7(i), row 8c (a)(c).
4. **R6(a') remaining E strata.** Mechanism: stratify id7 and id8 by the other ids first (genuinely generic anchors,
   off id3's triple-point locus), then LC constancy + grading orbits + index-9 census + F1, using the own Sims
   enumerator from the c=-12 packet for id8's 4gen/5rel presentation; then ids 2, 3, 4, 9, 10, 11. Team:
   **Astra Low** (CAS, ZvK, census); **Claude** (review of the consumer chain).
5. **R6(b) (4,14) I=1 closure.** Mechanism: review the three T(2,7) inputs of C414 s.4 (CAP-SI with the literal cable,
   Bridge B at (2,2,7), a17-extension) to make G<=2 unconditional; then the smallest cells (5,3), (11,3), (17,3) by
   the T(2,7) N=1 slope lemma at j=17 and a G>=3 companion enumeration; try the prime bridge at other j. Team:
   **Claude** (T(2,7) inputs, slope lemma); **Astra Low** (companion enumeration); **Sol/Astra Max** (a (6,9)
   ceiling of C414 type).
6. **Cheap finite closures.** R7(v) mu=9: prove H_1=Z/(n/3) for the 6a link at all n=3 mod 6 (as Lemma SF did for
   A_6), then LAT/MLAT on (6a,6a), (6a,6b); R4 mu=11 r=4: a source inequality beyond the two-polar equality; R6(c):
   second oracle on Q1, Q5, Q6, Q7 and pi_1 at Q3/Q4/a=28/3 representatives. Team: **Astra Low** (censuses, SNF);
   **Claude** (link and source lemmas).

## 6. Records owed, scope notes, and non-claims

Graph nodes owed (bm3, Opus IPWS): Lemma LG + MT n N1/N2 exclusion (H1 ECS); SA8 with the mu in {8,9} restriction and
(6b,6b); C414 s.1-3 (s.4 CONDITIONAL); c=-12 census exclusion (ECS base); id7 c=1-orbit exclusion with the failed
broader claim recorded. Carried from FA/20: N3-Delta, grading orbits, c=8/81, Thm U/Lemma G, SA7 + CB, props U/N/S.
The bm3 G44 trio, the CAS cascade and the R6(c) checkpoint are evidence only. Route ledger: record the actual-pole
return and Lemma LG as established; record face-equation-only G44 analysis, single-anchor stratum censuses and the
second-projection LC shortcut as failed at their scopes. Scope: d>=24 and h_N>=80 import the printed standard-pair
tables; every E-point and residue exclusion rests on sirocco anchors (ECS). Non-claims: AP/ECS is evidence only;
minima are record minima; chart/NQ statements inherit the open admission adapter. JC2 OPEN.
