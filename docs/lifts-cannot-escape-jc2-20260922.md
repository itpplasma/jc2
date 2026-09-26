# Why DC2 and HC4 cannot route around JC2

22 September 2026. Coordinator assessment (Claude). STRATEGY NOTE, not a
theorem: the structural claim in section 3 is an explanation of reviewed and
author-level evidence, stated so that it can be refuted by one counterexample
invariant. Repository heads read: jc2 `d68ae960`, dc2 `982f7b2`, hc4 `55e0239`.

## 1. The two lifts

**DC2 (Dixmier for A_2).** A plane Keller map F=(P,Q) lifts to the Weyl
algebra endomorphism x -> F, d -> (JF^{-1})^T d. This is the classical
DC_n => JC_n argument (Bass-Connell-Wright): the lift is an automorphism iff
F is invertible. Checked directly; correct.

**HC4 (Hessian conjecture in four variables).** Put
Psi(x,y,u,v)=uP+vQ. Then grad Psi=(u grad P+v grad Q, P, Q) has Hessian
determinant (det JF)^2, a nonzero constant, and grad Psi is invertible iff F
is. Checked directly; correct.

## 2. Evidence that JC2 is the hard core of both

DC2 (`dc2` PLAN.md sections 3-4 at `982f7b2`):

* (AA1) C_A(S)=T and C_A(T)=S hold for every plane Keller lift, invertible
  or not; the specialization K=T => A=B "contains all of JC2".
* All ordinary Hochschild cohomology and homology of A/B vanish on every
  Keller lift; the proper A3 control satisfies the same statements.
* The remaining plane producer, universal vanishing of the residue
  polynomials on V=C[x,y]/D_Q(C[x,y]) (GB1-GB3), is recorded there as
  "JC2-hard". It was transferred to JC2 on 13 September
  (`dc2` docs/jc2-crossrepo-boundary-transfer-20260913.md) and became the JC2
  connection lane.
* The JC2 no-slack theorem (C_20260922_COMPACT_MONODROMY_NO_SLACK,
  independent pass) shows that lane's finiteness target is equivalent to the
  terminal contradiction.

HC4 (`hc4` PLAN.md and commit `2e4670a`, docs/doubled-net-rank-seven-no-escape-20260910.md):

* Doubled plane maps have Hessian coefficient span exactly 7 (H7). The
  strongest standalone HC4 result, H6 (docs/hesse-rank-six-theorem.md), does
  not reach them.
* At rank 7 the doubled annihilator is (c,d)^2; the Legendre transform of the
  doubled potential of F is the doubled potential of F^{-1}. The pivot branch
  of H7 "is JC2 with an explicit dictionary and no new invariant"; the
  no-pivot branch is disjoint from JC2.

## 3. The structural reason (assessment)

A Keller map is etale. Invertibility is a global property: geometric degree
mu=1. Every structure the two lifts carry (Weyl-algebra endomorphism,
centralizers, D-modules, Hochschild groups, doubled Hessian nets, apolar
algebras) is built from the map's etale-local data and its polynomial
coefficients, and behaves identically for mu=1 and mu>=2. Hence a setting
that contains JC2 through such a lift inherits JC2 as its hard core, which
is what both repositories found from opposite sides. A bigger setting helps
only through a theorem proved uniformly by a global method that does not
factor through the lift; neither DC2 nor HC4 has one (H6 misses rank 7;
the DC2 detectors reduce to the same boundary residue problem).

Refutation test: exhibit one DC2 or HC4 invariant that differs on some
invertible and some noninvertible Keller lift. None is known.

## 4. What does separate mu=1 from mu>=2

Only global non-proper structure: the missing curves Z_i of the finite
normalizer, the non-properness set S_F, the mu-sheeted covering of
C^2 minus S_F and its fundamental group, the forced genus drop, and the
degree mu itself. This is the JC2 covering route (torsion notes 19 and 47,
docs/frontier-index.md), and the two new mechanisms that use mu>=2 directly:
iteration (mu^n growth against S_{F^n} built from S_F) and the isoperiodic
translation-surface family defined by the mate.

## 5. Other directions examined

* DC_1 inside JC2: JC_2 implies DC_1 (Belov-Kanel-Kontsevich, via
  characteristic p), so a DC_1 counterexample would give a JC2
  counterexample. A proof of DC_1, such as the Zheglov v5 route
  (`dc2` docs/dc1-zheglov-v5-corrected-proof-20260911.md), would not give
  JC2. At most a counterexample hedge; not funded.
* Characteristic p: a counterexample reduces to a Keller map over F_p of
  degree below p, where D_P^p=0 and F_p[x,y] is free over ker D_P with basis
  Q^i (Tsuchimoto, Belov-Kanel-Kontsevich). Strong but etale-local in the
  same sense; useful only combined with global counting.

## 6. Decision

DC2 and HC4 are parked as routes to JC2. Reopening trigger: a global
invariant as in section 3, or a uniform theorem not factoring through the
lift. JC2 effort stays on the global non-proper structure.
