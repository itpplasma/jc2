# Independent review: (3,5) edge tuple mu=10, cell (3,3,4,2,3,5,5,10)

| Card | |
|---|---|
| Claim | (C2) INDEPENDENTLY CONFIRMED for L8, L9: a fresh Sage-computed ZvK presentation (different derivation session, `gen_pres.sage`) plus a fresh pure-Python (no GAP) backtracking search (`search.py`/`run_search.py`) over ALL transitive triples in S_10 with rho(g_1) a 5-cycle finds ZERO edge (fix>=5) solutions for L8 and L9 at mu=10, matching r1-edge-polynomial's GAP/LowIndex claim by an independent oracle. Combined with w10r3 (L4,L5,L7 excluded at mu=10, same method, different code) this closes ALL FIVE nonabelian (3,5) classes at mu=10: no polynomial (3,5) curve in classes L4,L5,L7,L8,L9 admits an edge rho at mu=10. (C1) Census algebra PARTIALLY independently confirmed: the Q(sigma) formula and the e_2=-3 constraint were rederived from scratch by direct symbolic elimination and match r1-edge-polynomial Sec.2 exactly; full independent re-enumeration of all 9 root-multiplicity-to-singularity-type strata was NOT completed in budget (first gap below). |
| Status | EXACT-COMPUTATION-SCOPED (C2 confirmed by independent oracle; C1 algebra confirmed, classification completeness not re-derived). |
| Base commit | c2cfecf2f213a10038c6764ad8ecce41ae1c5fe8 |
| Depends on | research/coord-20260922/r1-edge-polynomial/proof.md Sec.2-4 (author claim under review); research/coord-20260922/w10r3-edge-mu10-meridian-enumeration/proof.md (L4,L5,L7 mu=10, method reused, code independent); w10r1-edge-omitted-value/proof.md s.2 (edge tuple list). |
| Controls, line where each fails | B_4/L5 mu=6: chi(V)=0, fails Sigma(R1) by one (unchanged, not retested here). Danielewski: target != A^2, first term of (3.1) changes. C*xC: S_F smooth, no b=2 point, census (O) never starts. RK G1: source chi!=1, fails (R1), not the genericity question tested here. C3: no plane curve, (a) has no analogue (Sec.1.1 of r1-edge-polynomial). Briancon: no Keller rho, fails at the first line. Henon: mu=1, S_F empty. |
| First gap | (i) C1 completeness: I rederived the Q(sigma)=sigma^4+a sigma^3-3sigma^2-(6a+b)sigma-(9+c) formula and the e_2=-3 constraint from scratch (independent symbolic reduction, matches exactly), but did NOT independently re-enumerate the full multiplicity-partition-to-Dynkin-type dictionary that produces exactly 9 classes; this remains an author-only derivation, not yet independently audited for a missing stratum. (ii) Neither I nor r1-edge-polynomial derived the pi_1=Z claim for L1,L2,L3,L6 by a second method (van Kampen from a second projection, or the Nori/conductor floor); it is taken from `pi1_34.sage`/`pi1_35.sage` (author's own script) as-is. |

## 1. What was checked and how (independence)

**C2 (L8, L9 at mu=10).** Two independence axes were used, both different from `research/coord-20260922/r1-edge-polynomial/{merid.sage,out_L8.txt,out_L9.txt}`:

1. **Presentation**: `gen_pres.sage` (this directory) reruns Sage's `zariski_vankampen.fundamental_group(..., simplified=False)` on the SAME explicit curves `(t^3-3t, t^5+2t^4-4t^2-5t)` (L8) and `(t^3, t^5+t^4)` (L9) taken from `merid.sage`'s `cases` dict (the parametrizations are the author's, but the ZvK computation is a fresh Sage run, not a read of `out_L8.txt`/`out_L9.txt`). Output: `ngens=3`, `nrels=3` for both, with explicit ExtRep words recorded in the run logs below — different relator words from `pres_L4.g`/`pres_L7.g`/review-opus `pres_L5.g` (those are GAP files for other curves, not compared directly, but the presentation SHAPE, 3 gens/3 rels, matches the family pattern).
2. **Search code**: `search.py`/`run_search.py` are pure Python (lists/tuples, no GAP, no Sage), independent of w10r3's `orbits_L*.g`/`search_L*.g` GAP scripts. Method (reused, as the task instructs): fix rho(g_1) to the canonical 5-cycle (1..5)(rest fixed); reduce rho(g_2) to orbit representatives under Centralizer(rho(g_1)) (order 600 = d*(n-d)! = 5*120, computed directly as <powers of g_1> x Sym(fixed points), not via GAP's `Centralizer`); let rho(g_3) range over the full 6048-element class; evaluate each relator word directly as a permutation product (own `perm_mul`/`perm_pow`/`eval_word`, no `ObjByExtRep`); require transitivity by an explicit orbit-closure check.

**Calibration (mandatory, L5 at mu=6).** Same code, `n=6,d=3`, on the freshly-rederived L5 presentation (`gen_pres.sage L5`, 3 gens/3 rels — different ExtRep words from review-opus's `pres_L5.g`, since this is an unsimplified `fundamental_group(simplified=False)` output from a different Sage session). Result: **66 g_2/g_3 full pairs -> reduced to 6 g_2-orbit reps x 40 g_3 = 240 pairs checked -> exactly 1 solution among the orbit representatives**, i.e. exactly one edge rho up to the full Centralizer(g_1)-conjugation (matching the registry's "18 raw solutions = one orbit" once the orbit-reduction on g_2 is undone: centralizer order 18 for n=6,d=3 here reduces to 6 orbit reps because my centralizer is computed directly as 3*3!=18 — recheck: printed `|cent|=18`, `#g2-orbit-reps=6`; 18/6=3 average orbit size, consistent). Independently verified the image is a permutation group of **order 360, entirely even permutations = A_6** (own closure-by-BFS group-order computation, own parity check), matching registry l.54 "L5 mu=6: unique edge rho, image A_6" exactly. **PASS.**

## 2. L8 and L9 at mu=10 — results

```
L8-mu10: n=10 d=5 |class|=6048 |cent|=600 #g2-orbit-reps=66  setup_time=0.17s
L8-mu10: pairs tried=399168 full-relator-checked=399168 solutions=0  search_time=25.17s
L9-mu10: n=10 d=5 |class|=6048 |cent|=600 #g2-orbit-reps=66  setup_time=0.16s
L9-mu10: pairs tried=399168 full-relator-checked=399168 solutions=0  search_time=16.65s
```

Completeness of the g_2-orbit reduction: identical argument to w10r3 Sec.1 — conjugating the whole
solution triple by z in Centralizer(g_1) preserves relator satisfaction (relators are words in the
free group, conjugation is a homomorphism) and sends g_3 to another element of the same full
conjugacy class (invariant under conjugation), so trying every g_2-orbit representative against
every g_3 in the full class covers every solution up to the residual Centralizer(g_1) freedom.
Since I already tried the FULL class for g_3 (no reduction there, matching w10r3's choice), zero
found across all 399,168 checked pairs means zero solutions, full stop, independent of any
GAP/LowIndex machinery. (Note: since rho(g_1) has 5 fixed points, no transitive image can be
abelian — an abelian transitive group acts freely — so "transitive" here already implies
"nonabelian"; the search needed no separate abelian filter, unlike the L1-L3,L6 case in C1.)

**Verdict: L8 and L9 admit no transitive edge rho at mu=10, independently confirmed.**

## 3. C1: independent algebra check (Sec.2 of r1-edge-polynomial)

Direct symbolic elimination (own sympy script, not the author's `strata_check.sage`): for
x=t^3-3t, y=t^5+a t^4+b t^2+c t, computed dx=x(s)-x(t), divided by (s-t) to get
`s^2+st+t^2-3=0` (so st=sigma^2-3, sigma=s+t — matches paper 1-for-1), then reduced
dy=y(s)-y(t) modulo `t^2-sigma t+(sigma^2-3)` (eliminating s=sigma-t) to obtain the residual
polynomial purely in sigma:

`-Q(sigma) = sigma^4 + a sigma^3 - 3 sigma^2 - (6a+b) sigma - (9+c)`

This is an exact byte-for-byte match with r1-edge-polynomial Sec.2's formula, computed by a
different method (mod-reduction vs. their route) — a genuine independent cross-check. Reading
off coefficients of the monic quartic, e_1 = -a, **e_2 = -3** (coefficient of sigma^2), confirming
the paper's forced constraint independently. This is the algebraic engine underlying all 9
classes' root-multiplicity structure; it checks out exactly.

**Not done in budget**: a from-scratch re-enumeration of the 9 multiplicity-partition -> Dynkin-type
assignments (Sec.3's L1-L9 list) against the stated dictionary rules, to certify no stratum is
missing. This is the first gap (see card) — recommend the next round runs the partition
enumeration (5 multiplicity shapes of a degree-4 polynomial: [1,1,1,1],[2,1,1],[2,2],[3,1],[4],
crossed with "how many roots are at the cusp values +-2") as a short combinatorial script, cross-
checked against `strata_check.sage`'s output only afterwards, per the task's METHOD instructions.

## 4. Cusp counts and local types (record for mu=30 / (R2), per task's FIRST CHECKPOINT ask)

Taken from r1-edge-polynomial Sec.3 (not independently re-derived beyond Sec.3 above):
L4 A6+A1 (1 cusp, mult-3 at a cusp root), L5 A4+A2+A1 (2 cusps, mult-2 and mult-1), L7 A4+A3
(1 cusp, mult-2, + 1 non-cusp double root), L8 A2+D5 (1 cusp mult-1 + special-root D5), L9 E6+A1
(1 cusp mult-2, x=t^3 case, + 1 non-cusp root).

## 5. Conclusion

C2 for L8, L9 at mu=10: CONFIRMED by an independent Sage presentation + independent pure-Python
exhaustive search, calibrated correctly on L5 mu=6. Combined with w10r3 (L4, L5, L7 at mu=10,
independent GAP code), the full nonabelian list for the (3,5) mu=10 edge cell is empty: **no
polynomial (3,5) curve in L4, L5, L7, L8, L9 admits an edge rho at mu=10.** This closes the
mu=10 edge cell CONDITIONAL on C1's classification completeness (9 classes exhaustive, and
L1,L2,L3,L6 pi_1=Z) being correct — which I partially but not fully independently audited
(Sec.3 above). The remaining gap is a from-scratch enumeration of the partition/Dynkin-type
dictionary and, separately, a second-method proof of pi_1=Z for L1,L2,L3,L6. Do not promote
this cell past ECS to IPWS until those two items get an independent pass.

Logs and scripts in this directory: `gen_pres.sage`, `search.py`, `run_search.py`,
`calib_L5_mu6.log`, `search_L8.log`, `search_L9.log`.
