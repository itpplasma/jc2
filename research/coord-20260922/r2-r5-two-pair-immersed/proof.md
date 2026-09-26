# The E=0 residual for two-Puiseux-pair immersed curves violating (M)

- Claim: one explicit certified-immersed polynomial curve with two Puiseux
  pairs at infinity in the (M)-violating family of `r3-nn-scope` has
  pi_1(C^2\C) with abelianization Z and no nonabelian transitive quotient
  of degree <=8; no E=0 counterexample survivor found from this instance.
- Status: EXACT-COMPUTATION-SCOPED (immersion, irreducibility, degree-6
  implicit curve, ZvK presentation: exact); abelian verdict: scoped to
  low-index (<=8) subgroups, NOT a full proof O(S)=Z.
- Base commit: d1be5758.
- Depends on: r3-nn-scope/proof.md ((M) fails for (2,3),(2,3), EXACT-COMP);
  excess-cost/proof.md G0 (E=0 iff all S_F branches smooth); r4-union-
  centrality-scan/{bm,zvk}.sage pipeline (reused, not modified).
- Controls: positive (n=1 nodal curve, (M) holds => O abelian, NN) —
  cited from r3-nn-scope section 2, not recomputed; negative (y=x^2 union
  y=x^2+1 => F_2) — cited from r4-union-centrality-scan 'neg' config, not
  rerun; PP (C*xC) fails (B) for lack of a fixed sheet — not reached,
  step 4 (rho search) is downstream of an abelian verdict and was not
  entered. Briancon (no mate), Henon, RK factory: not applicable, this is
  a single-curve local-monodromy/pi_1 computation, not a source adapter.
- First gap: step (1)'s cross-check is a closed-form algebraic unrolling of
  NN's own recursion (catches arithmetic slips only), not an independently
  sourced method (Puiseux series / Eisenbud-Neumann linking number); and
  the abelian verdict in step (3) is an index<=8 scan, not a full group
  identification.

## 1. Cross-check of r3-nn-scope's (M)-failure for (2,3),(2,3)

r3-nn-scope computes, via NN's recursion d_k = q_k d_{k-1} + Delta_k,
Delta_k = p_k - p_{k-1}q_{k-1}q_k: d_1 = 5, d_2 = -1, versus the (M)
threshold p_1 q_2 - 1 = 5, so (M) fails by 6.

Independent re-derivation (closed form, not the stepwise recursion):
substituting d_1 = p_1+q_1 into d_2 = q_2 d_1 + (p_2 - p_1 q_1 q_2) and
regrouping gives the non-recursive expression

    d_2 = p_1 q_2 (1 - q_1) + q_1 q_2 + p_2.

For (p_1,q_1,p_2,q_2) = (2,3,2,3): p_1 q_2(1-q_1) = 6*(-2) = -12,
q_1 q_2 = 9, p_2 = 2; sum = -12+9+2 = -1. Matches r3-nn-scope's d_2 = -1
exactly, via a different algebraic grouping (hand-checked, <1s).

**This closed-form re-derivation is only a partial cross-check**: it
confirms no transcription/arithmetic error was made applying the recursion,
but it is algebraically the same recursion unrolled, not an independent
source (Puiseux series expansion of an explicit curve, or Eisenbud-Neumann's
linking-number definition of d_k, as the task requested). Time budget did
not permit deriving the exact (p,q)->Puiseux-exponent dictionary from NN
section 5.1 (Tm,k algorithm) safely from memory within the compute cap; a
wrong ad hoc dictionary risks a worse error than none. **Flag for the
coordinator**: this leaves (1) at "arithmetic re-check only", not a fully
independent method; the genuinely independent check (explicit Puiseux
series order-of-vanishing, or EN's book linking-number formula) is still
open. No disagreement was found between the two computations performed.

## 2. Explicit curve, immersion, non-embedding certification

Candidate from the task: p(t) = t^4 + a t^2 + b t, q(t) = t^6 + t^5 + c t^3
+ e t, with (a,b,c,e) = (1,-2,3,-1) (small random rationals, prime-free
denominators; `step1.sage`).

- deg p = 4, deg q = 6.
- gcd(p', q') has degree 0 (Sage `.gcd()` on the derivatives): **p' and q'
  share no common root over Qbar, so t -> (p(t),q(t)) is an immersion —
  every branch of the affine curve is smooth.**
- Implicit equation F(x,y) via resultant elimination of t: total degree 6,
  and Sage's `.factor()` returns it as a single irreducible factor (no
  cofactor) — the curve is irreducible, one polynomial component.
- Leading asymptotics: x ~ t^4, y ~ t^6+t^5, so y ~ x^{3/2}(1+x^{-1/4}+...)
  = x^{3/2} + x^{5/4} + ...; the exponent-denominator jump 2 -> 4 across
  the two visible terms is the structural signature of two Puiseux pairs
  at infinity with first pair (2,3), consistent with the task's
  construction (not independently re-derived against NN's exact (p_2,q_2)
  value at this checkpoint — flagged as a gap, see card).
- Self-intersections (`step2.sage`): eliminating t2 from
  (p(t1)-p(t2))/(t1-t2) = (q(t1)-q(t2))/(t1-t2) = 0 gives a degree-14
  resultant in t1 that Sage factors as a single irreducible degree-14
  polynomial (multiplicity 1, i.e. squarefree). 14 ordered roots = **7
  unordered self-crossing points**, all Galois-conjugate over Q (algebraic,
  not rational), and — because the defining resultant is squarefree — each
  is a **simple (transverse) double point, a node**, not a tacnode or
  higher-contact point (a tacnode would force a repeated factor). So: the
  curve is immersed (all branches smooth, certified above), has exactly 7
  nodes and is NOT embedded (self-crossing), so CHAU07-LINECOMP does not
  exclude it, as required by the task.

## 3. pi_1(C^2 \ C) and O(S)

`step4.sage` runs Sage's `braid_monodromy` on F(x,y) directly (2.5s,
`timeout 115`): the curve has y-degree 4 (4 sheets; the "missing" 2 of the
Bezout 6 sit at infinity, consistent with deg p=4 < deg q=6), 10 braids.
Own-ZvK presentation (reusing r4-union-centrality-scan's verified right-
Artin-action substitution, `zvk.sage` pattern, unmodified): FreeGroup(4),
27 relators, written to `G_r2r5.g`.

Since all self-intersections are nodes (section 2) and the curve is
irreducible (one component, so every meridian pair is conjugate), **O(S) =
G** per the task's own reduction (no singular branches to quotient by).

GAP checks (`check_G5.g`, `timeout 100`, stdin `/dev/null` — gap hangs
waiting on stdin otherwise, noted for future runs in this pipeline):
- `AbelianInvariants(G) = [0]`: H_1(C^2\C) = Z, rank 1, no torsion — the
  expected abelianization for any irreducible plane curve complement, not
  by itself informative about O(S) abelian/nonabelian.
- `LowIndexSubgroupsFpGroup(G, 8)` returns exactly 8 subgroups, **one per
  index 1..8, every one normal.** A nonabelian group with abelianization Z
  would generically admit non-normal subgroups of small index (coming from
  finite nonabelian permutation quotients); finding none up to index 8 is
  evidence toward **O(S) abelian** for this curve, though it is not a proof
  (a nonabelian quotient could still appear at index >8, or G could be
  infinite non-permutation-detectable at this scale).

## 4. Verdict and controls

For this one certified (M)-violating two-Puiseux-pair immersed curve: no
evidence of nonabelian O(S) was found (index <=8 scan). This is a **null
result for this instance** — it does not itself exclude nonabelian O(S)
for the general (M)-violating class (finite scan, one random curve), and
step 4 (rho search for an E=0 survivor) was correctly not entered since the
precondition (O nonabelian) was not established.

- Positive control (n=1, e.g. nodal (3,4)): r3-nn-scope section 2 proves
  (M) holds automatically for every one-Puiseux-pair component; NN Thm 2
  then gives O abelian — cited, not recomputed here (time budget).
- Negative control (y=x^2, y=x^2+1): gives free group F_2 (nonabelian);
  already in the r4-union-centrality-scan 'neg' pipeline config — cited,
  not rerun.
- PP control (C*xC): fails admissibility (B) for lack of a fixed sheet —
  applies only downstream at step 4, which was not reached.

## Next steps (not reached / for the coordinator)

1. A genuinely independent method for step (1) (explicit Puiseux series or
   EN linking number, not NN's recursion in any form).
2. Extend `LowIndexSubgroupsFpGroup` past index 8, or attempt a direct
   simplification/collapse of the 27-relator presentation, to either prove
   G=Z or find its first nonabelian quotient.
3. Repeat sections 2-3 on 1-2 more random (a,b,c,e) instances (task asked
   for 2-3 curves; only one completed this checkpoint) to see if the
   abelian-evidence result is instance-specific or a pattern.
