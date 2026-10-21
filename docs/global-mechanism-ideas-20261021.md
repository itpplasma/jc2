# Global mechanism ideas (21 Oct 2026)

Strategy inventory, not evidence and not a queue. It records the diagnosis of
[PLAN.md](../PLAN.md) sections 4-5 and the mechanisms from other fields that
could supply the missing global input. `PLAN.md` and
`docs/discovery-queue.json` select work; acceptance lives only in
`docs/proof-graph.yaml`.

## Diagnosis

Every surviving route stops at one implication: at a mixed-sign missing prime
E of the normalization A, the same global polynomial outputs with constant
Jacobian must force a relation that the local data do not contain. JC2 is
equivalent to "A has no missing prime", so this is the whole problem localized.

Evidence for the diagnosis (author-only unless stated):

- [Local realization no-go](../research/experiments/source-first/local-realization-nogo-20261021/result.md):
  actual non-Keller polynomial maps realize coprime mixed values (-M,a),
  residue degree one, line boundary image and e=a+(n-1)M to any finite Keller
  order, e.g. `g=s+s^2y`, `H_N=-y(1+U+...+U^N)`, `J=1-(N+2)U^(N+1)`, U=1+sy
  (recomputed by the controller). Finite-order data at affine missing primes
  cannot exclude those profiles. The general replacement `(P+P f(P,Q)^N, Q)`
  is conditional on a hypothetical Keller pair and refutes nothing by itself.
- [Boundary-defect transport](../research/experiments/source-first/boundary-defect-transport-20261021/result.md):
  for a generic level curve C, `chi(C)=mu-R_aff-B`; non-Keller controls pay
  for missing boundary with affine critical points, Keller maps have R_aff=0,
  and the three-variable Keller map satisfies the same identity (chi=-5=3-8).
  The reviewed slack is exactly `L_local-chi(C)`.

Pattern: a local-global principle. Local data at one place are consistent;
the constraint is global; such problems are settled by laws summing over ALL
places (residue theorem, Riemann-Hurwitz, Weil reciprocity, Fuchs relation).
Hasse-principle caution: a balanced law can still allow a nonexistent object.

Kill test for any proposed law: it must FAIL for the three-variable Keller
map (constant Jacobian, missing boundary, satisfies every dimension-uniform
identity). Separating Keller maps from non-Keller controls is not enough,
since J=kappa already does that.

## Mechanisms

Status: KNOWN = already in the repository at the cited place; NEW = not used
in the repository before 21 Oct; RECALLED = literature fact recalled from
memory, not yet read in the primary source (must be verified and entered in
`docs/literature-statements.yaml` before it carries weight).

| ID | Mechanism | JC2 reading | Plane-specific? | Status |
|---|---|---|---|---|
| GM-01 | Monodromy, Riemann existence | `C^2\F^-1(S_F) -> C^2\S_F` is a connected degree-mu etale cover; a meridian of S_F fixes retained sheets and has e_E-cycles on missing ones; meridians generate pi1, so some e_E>=2 | partly: braid relations reduce to a plane section in any dimension (Zariski-Lefschetz) | KNOWN (census input "at least one e_i>=2") |
| GM-02 | Log Bogomolov-Miyaoka-Yau, Kawamata, open-surface theory | apply to the etale cover in GM-01 and to the complement of S_F, using the rational components of S_F (JEL93-T15) | yes: a Chern-number inequality for surfaces only | KNOWN, stalled before the plane entered ([target-side BMY](../research/coord-20260922/w4r1-bmy-target-slack-oracle/proof.md)); reopen |
| GM-03 | Plane-curve genus and places at infinity | a generic level curve aP+bQ=c is one plane curve of degree d; bound its genus and punctures; this is the slack term of the transport packet | yes (space curves in dimension three) | running: reciprocity ledger |
| GM-04 | Parshin two-dimensional residues | polynomial forms g dx^dy (g in C[x,y]) are exact, `d(-G dx)`, so every flag residue vanishes and the ledger is identically zero, including dP^dQ ([no-go](../research/experiments/cross-library/parshin-polynomial-residue-no-go-20261021/result.md), PR #37, independently checked). Only non-exact forms (dlog f^dlog h with boundary-defining f,h and the x,y marks) or higher tame symbols remain; generic target-log forms dlog(P-c)^dlog(Q-d) also have no residue at affine missing divisors | surface-level law; to be tested | polynomial-form version REFUTED; log-form version open. Hypothesis (controller): double residues of dlog f^dlog h are valuation determinants, and their sums are the intersection identities (div f).D=0 on the compactification; the proved single-pencil Zariski/Camacho-Sad relation (obstructions.md) is the case f=G. Test whether f in {x,y,P,Q} adds equations bounding the boundary self-intersections and Theta, e.g. -M E^2 + sum_(D!=E) v_D(x)(D.E)=0 |
| GM-05 | Two-variable Grothendieck residues (Euler-Jacobi on P^2) | `sum over preimages of h/J` = minus the residues at infinity; for h=1 gives mu/kappa | partly | KNOWN, killed as a proof (unconventional ideas #11: infinity terms uncontrolled); usable as an exact ledger column |
| GM-06 | Residue theorem on level curves | for dQ restricted to C it is Riemann-Hurwitz, i.e. the transport identity | no | KNOWN (transport packet) |
| GM-07 | Fibres of P: Suzuki formula, rational generic fibre | all topology change of P is at infinity; a rational generic fibre forces invertibility | yes | KNOWN (Kaliman-direction work, KAL93-T1); the rational-fibre theorem is RECALLED |
| GM-08 | Arithmetic local-global (mod p bijectivity, Chebotarev) | invertibility as a statement over almost all primes | no: fails the three-variable test | RECALLED (Maubach) |
| GM-09 | Potential theory: maximum principle, psh exhaustions, volume | max of log-norms of inverse branches is psh off S_F with logarithmic growth along it; volume and energy versions reduce to the unit-determinant volume identity | no new input so far | KNOWN (Gaussian packets, [early rejection](early-rejection-20261005.md)) |
| GM-10 | Hartogs extension | needs codimension two; S_F is a curve | no | not applicable |
| GM-11 | Lojasiewicz exponent at infinity | positivity of the exponent is properness, hence equivalent to JC2; plane maps have a branch formula | yes, but a reformulation | RECALLED (Chadzynski-Krasinski) |
| GM-13 | Conformal maps, one variable | in one variable a polynomial with nonvanishing derivative is a finite covering of the simply connected plane, hence of degree one; JC2 lives exactly where finiteness (properness) is lost. Each fibre map `Q: {P=c} -> C` is etale, and JC2 holds as soon as one fibre is a line (Abhyankar-Moh) | yes, through the fibres of P | KNOWN in substance (GM-07); univalence criteria of Noshiro-Warschawski type need positivity of DF, which constant J does not supply |
| GM-14 | Planar foliation topology (Poincare-Bendixson, half-Reeb components) | real plane injectivity theorems (Gutierrez; Fernandes-Gutierrez-Rabanal) use topology of the level-curve foliation of R^2, a 2-dimensional-only argument; Pinchuk's real polynomial map (nonvanishing, nonconstant Jacobian, not injective) is the control showing the real Keller-type condition alone is insufficient | yes: Poincare-Bendixson fails in dimension three | NEW; RECALLED literature |
| GM-15 | Conformal rigidity (Liouville) | conformal maps are flexible in real dimension two and rigid (Mobius) in dimension at least three; the dimension pattern is opposite to JC, and Keller maps are not conformal in R^4 | no | analogy rejected |
| GM-16 | Foliation index theorems (Camacho-Sad, Baum-Bott) for the two commuting Hamiltonian foliations | a single-pencil Zariski/Camacho-Sad relation is PROVED but bounds the boundary self-intersection only from above ([obstructions](obstructions.md), lines 111-145); the coupled two-foliation identity is an unexecuted candidate (idea bank B0-I079). Kill test: commuting polynomial dual frames exist for Keller maps in every dimension, so the identity must use the surface index theorem | Camacho-Sad is surface-specific | KNOWN single pencil; coupled version NEW to execution |
| GM-17 | Function-field equations on the missing curve | leading-order Keller identities at E become equations in the residue function field k(E), via the weight-zero residue theta; Theorem B is the first instance (theta transcendental forces J's residue into theta C[theta]). Riemann-Hurwitz and Mason-Stothers on the compact curve E-bar are the next step | yes (curves on a surface) | NEW; first result author-only, review running |
| GM-18 | Formal algebraization (Artin approximation, Beauville-Laszlo patching) | finite-order, formal and polynomial solutions differ; s+s^2y has the rational mate 1/s with J=1 but no polynomial mate | conceptual | matches the local no-go |
| GM-12 | Anomaly inflow (physics analogy) | a boundary defect must be cancelled by a bulk term; Keller maps have no bulk (no Jacobian zeros) | analogy | strategy only |

## Literature to verify before use

Recalled from memory on 21 Oct; none of these is accepted until read at the
primary location and entered in `docs/literature-statements.yaml`:

- Jelonek (1999, testing sets / C-uniruledness): each component of S_F is the
  image of a polynomial map C -> C^2, hence rational with ONE place at
  infinity. The repository only has JEL93-T15 (components rational).
- Theorem that a Keller pair whose P has rational generic fibre is invertible
  (attributed to Razar, Heitmann, Le-Weber, Kaliman; exact hypotheses vary).
- Log Bogomolov-Miyaoka-Yau for open surfaces (Kobayashi-Nakamura-Sakai,
  Miyaoka) and its use in Lin-Zaidenberg type results; Kawamata addition.
- Parshin reciprocity laws for two-dimensional residues on surfaces.
- Maubach (2001): JC equivalent to mod-p bijectivity statements.
- Chadzynski-Krasinski: Lojasiewicz exponent at infinity of plane maps.
- Gutierrez (1995) and Fernandes-Gutierrez-Rabanal: spectral injectivity
  theorems for real plane maps; Pinchuk (1994) real counterexample.

## Next jobs implied

1. Reciprocity ledger (running): plane-curve genus and infinity places (GM-03).
2. Parshin-residue ledger (queued after 1): forms g dx^dy, g monomials in x,y,
   on one compactification of Spec A; both reciprocity laws at points where E
   meets W; exact checks on the G0 and polar-unit controls; three-variable
   kill test (GM-04 with GM-05 as a column).
3. Log BMY reopening (GM-02) at the step where the source plane enters, after
   the Jelonek one-place statement is verified.
