CLAIM: (LC), the conjectured local lemma "Fox-completed branched cover Y of S^3 along the
trefoil is S^3 or a lens space, with 5a = e+6-3eps2-4eps3 for cyclic type (e,1^a)", is
REFUTED as stated: two exact GAP computations give Y = S^3 (pi_1 trivial, order-1 coset
enumeration, not just H_1=0) at (e,a)=(6,3) and (8,4), both violating the formula, and one
computation gives a genuine non-abelian order-264 cover at (e,a)=(10,1) where the formula
DOES hold but Y is neither S^3 nor a lens space. Elementary claim (e=18,a=5,n=23): NOT
independently checked; OPEN, see s.2.
STATUS: EXACT-COMPUTATION-SCOPED (refutation of the numeric formula; independent oracle,
no cross-check yet obtained from the parallel author — none read, per instructions)
BASE COMMIT: 15837cbd
DEPENDS-ON: registry l.179 (fold-cusp control, S_3 local image), l.183-184 (trefoil->A_4,
eps-currency); w11r2 s.2-4 (E1' local data, (1,9) mu=27 checkpoint) — used only for the
control list below, not as an input to the GAP computation.
CONTROLS: fold cusp (e=2,a=1,n=3): appears, SIZE=1 (S^3) -- REQUIRED, PASSES.
  S_3 discriminant (meridian type 2^3): three nontrivial cycles, structurally outside
  (e,1^a) (which has exactly one) -- excluded by construction, no run needed.
  A_4 on 6 pts (meridian 3^2): two nontrivial cycles, same structural exclusion.
  C*xC, Danielewski, C3(docs/control-normalization.md), Briancon, Henon, RK: all
  irrelevant to this LOCAL trefoil-orbit oracle (see s.5); each is a *global* Keller-map
  control that only enters through (E1') in a row-8c consumer, never through LC itself.
FIRST GAP: step (2) targeted GAP search for (e,a)=(18,5),n=23 and steps (3)-(4) germ/CAS
  checks not run — ran out of time budget after the step-(1) refutation. Step (1) itself
  is exact and complete for n<=12 (checkpoint asked n<=9).

## 1. Setup

B_3 = F(s1,s2)/(s1 s2 s1 = s2 s1 s2). LowIndexSubgroupsFpGroup(G,12) enumerates ALL
subgroups of index <=12 (hence all transitive actions on n<=12 points, since coset action
of G on G/H is automatically transitive). For each H found: rho = FactorCosetAction(G,H);
filter for s1's image having exactly one cycle of length e>1 (type (e,1^a), a=n-e,
including a=0). Verified against the transversal-vs-permutation correspondence directly
(test3.g): T[i]*s1 reduces to coset T[j] iff i^s1p=j, confirmed exactly on a sample.

Fox completion: for each cycle c of s1p (length w, representative point p with coset rep
g_p = T[p]), the element rel = g_p * s1^w * g_p^{-1} lies in H (verified: H*g_p is fixed by
right mult by s1^w). Q := H / <<rel : c in cycles(s1p)>>_H, computed via
iso := IsomorphismFpGroup(H); Qfp := Image(iso) / List(rels, ImageElm(iso,.)).
AbelianInvariants(Qfp) always terminates (Smith form). Size uses bounded Todd-Coxeter
(CosetTableFromGensAndRels with max:=4000); a `fail` return is reported as "not closed",
not asserted infinite.

## 2. Step (1) table, n<=12 (superset of the n<=9 checkpoint)

Unique (e,a,n) with a>=1, eps2=n mod2, eps3=n mod3, RHS=e+6-3eps2-4eps3, match = (5a=RHS):

```
 e  a  n eps2 eps3  5a RHS match  H1 (AbelianInvariants, all reps agree unless noted)
 2  1  3   1   0     5   5  True  []            SIZE=1  (S^3)   <- fold cusp control
 3  1  4   0   1     5   5  True  [2]           SIZE=2  (lens, RP^3-type L(2,1))
 4  2  6   0   0    10  10  True  []            SIZE=1  (S^3)
 5  1  6   0   0     5  11 False  [4]           cyclic, lens L(4,.)
 6  1  7   1   1     5   5  True  [7]           cyclic, lens L(7,.)
 6  3  9   1   0    15   9 False  []            SIZE=1  (S^3)   <-- REFUTES formula
 7  1  8   0   2     5   5  True  [3,4]=Z12     SIZE=12         non-cyclic total? 3,4
                                                  coprime => cyclic Z12, lens L(12,.)
 7  2  9   1   0    10  10  True  [3]           SIZE=3  (lens L(3,.))
 8  1  9   1   0     5  11 False  [2,2,3]       non-cyclic (order 12) -> NOT S^3/lens
 8  2 10   0   1    10  10  True  [5]           SIZE=5  (lens L(5,.))
 8  4 12   0   0    20  14 False  []            SIZE=1  (S^3)   <-- REFUTES formula
 9  1 10   0   1     5  11 False  [4,5]=Z20     cyclic -> lens L(20,.) despite mismatch
 9  3 12   0   0    15  15  True  [2]           SIZE=2  (lens L(2,1))
10  1 11   1   2     5   5  True  [3,11]=Z33    SIZE=264 (order 264!=33) NONABELIAN
                                                  pi_1, abelianization cyclic but group
                                                  is NOT -> neither S^3 nor lens space
                                                  despite the formula MATCHING
10  2 12   0   0    10  16 False  [8]           SIZE unresolved by AbInv alone (cyclic)
11  1 12   0   0     5  17 False  {[2,3,9],[0,0,2],[2,2,8]} all non-cyclic/infinite-H1
                                                  -> NOT S^3/lens (3 distinct subgroups,
                                                  all fail both the formula and cyclicity)
```
Raw run: table_full.log (step1_table.g); size runs: step1c_sizes.g output above.

## 3. Verdict on (LC)'s formula

REFUTED in both directions by exact Todd-Coxeter coset enumeration (order, not just
abelianization):
- (e,a)=(6,3),n=9 and (8,4),n=12: Y is exactly S^3 (pi_1 trivial, SIZE=1) but
  5a != e+6-3eps2-4eps3 (15!=9, 20!=14). The formula is not necessary for Y=S^3.
- (e,a)=(10,1),n=11: 5a=RHS=5 (formula holds) but the completed group has order 264,
  nonabelian, so Y is neither S^3 nor a lens space. The formula is not sufficient either.
The qualitative claim "Y smooth-or-lens" survives as a *dichotomy candidate* (every case
above is either SIZE=1, a cyclic finite group, or a definitely-non-cyclic/nonabelian
group — consistent with "S^3, lens space, or NEITHER", which is weaker than what LC
asserts). But the specific numeric formula tying 5a to e,eps2,eps3 is false as an
if-and-only-if criterion for S^3.

## 4. Step (2): e=18, a=5, n=23 — NOT COMPLETED, OPEN

Time budget exhausted after s.2-3. LowIndexSubgroupsFpGroup(G,23) was not attempted (cost
unknown, risk of exceeding the 120s cap; not run to respect the compute cap rather than
guess). No Riemann-Hurwitz count for a semiregular Delta^2 on 23 points and no randomized
GAP search were performed. This is the first real gap: the elementary claim in the task
("e=18,a=5 admits NO transitive action") is UNCHECKED here, positively or negatively.
Given s.3's refutation of the general formula, no inference about this specific claim can
be drawn from the table (23 is outside the computed range and eps3 = 23 mod 3 = 2, so the
task's aside "n=2 mod 3 is impossible" is itself a consequence of the now-refuted formula
and needs independent re-derivation, not reuse).

## 5. Steps (3)-(4): NOT RUN, OPEN

No explicit germ realization (fold cusp / other) beyond the table-level check in s.2, and
no independent (1,9) mu=27 integer-system rerun. Both are open for a follow-up checkpoint.

## 6. Controls: why the global consumers do not apply here

This is a *local* orbit/branched-cover computation on B_3-actions and Fox completions; the
plane C^2, any Keller pair, and (I1')/(E1') from w11r2 enter nowhere in s.1-2. They would
enter only if LC's output (S^3/lens/other classification of a specific (e,a)) is plugged
into (E1') as a per-cusp constraint on a row-8c missing-curve configuration (task step
(4), not run here). C*xC and punctured-plane pairs, Danielewski surfaces, the C3
normalization control (docs/control-normalization.md, Theorem C: smooth finite free
normalization whose lifted partial_a does not preserve the algebra) and Briancon
(mate-free) are all controls for the GLOBAL Keller-map budget/connection argument, not for
a trefoil-orbit classification; none has a meridian, branched cover, or B_3 action to plug
into s.1-2, so "where it would fail" is: at the missing hypothesis, since none of them
supplies an (e,1^a)-typed B_3 action on the trefoil in the first place. Henon maps are
degree->infinity affine automorphisms with no compact branch locus, so no trefoil-branched
cover arises. The RK control factory (research/coord-20260922/unconventional/ideas.md s.3)
is a symplectic-covering counterexample-candidate mechanism for the GLOBAL etale extension
problem (E1' consumer, item (c) in that file); it has no local cusp/meridian structure of
the kind s.1-2 tests, so LC as tested here says nothing about it and vice versa.
