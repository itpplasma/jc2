# R16-C0 contradiction and falsifier registry

17 September 2026. Checkpoint 20. F01-F169 from checkpoint 19 and its ancestry remain operative except where explicitly scope-corrected below. Rational/formal controls are never polynomial JC2 counterexamples; finite checks are never universal proofs.

| ID | Label | Exact result, control, or rejected inference |
|---|---|---|
| F170 | INDEPENDENT-PASS | Chau frame adapter: the determinant-one source shear `(X,Y)->(X+Y,Y)` takes literal RNS to a frame with `deg=deg_Y=r(u+v),s(u+v)` and nonzero scalar Y-leading coefficients, while preserving `A_f` and `(r,s)`. CHAU04-T1 therefore applies literally. |
| F171 | INDEPENDENT-PASS | Simple-root target orbit: factoring Chau's `(mr,ms)` parameterization through normalization preserves a common `(r,s)` factor. With local `ell<=r mu`, a simple face root `mu=1` forces `ell=r`; the r local target limits are distinct conjugates and every surviving source branch has index one. This is classification, not contradiction. |
| F172 | INDEPENDENT-PASS | Repaired coupled `(2,3)` theorem: at a simple nonzero root, `B-A=1`, rows 1/2 force `p1(alpha)=0`; cluster trace plus individual Liouville residue exactness proves the degenerate `Delta=p1 C''-p1' C'=0`, hence `p1'(alpha)=0`. The `d=1` homogeneous `D1=lambda C^2` mode is retained. |
| F173 | INVALID | Checkpoint 19 reused the older R20 `Delta=0` relation after forcing `p1(alpha)=0`, although that derivation assumed `p1(alpha)!=0`. The theorem survives only through F172's cluster-trace repair. |
| F174 | INDEPENDENT-PASS | Scalar-Faber associated graded: possible LEADING degrees in `V_Faber intersect R_native` satisfy `m<=c` or `h|m`; each graded degree is at most one-dimensional, giving `dim <= c+1+s*g/h-floor(c/h)`. |
| F175 | INVALID | Checkpoint-19 F164 overpromoted F174 to coefficientwise vanishing in a full Faber sum. Higher modes have lower homogeneous layers and can cancel at a forbidden degree; a separate triangular theorem is required. |
| F176 | EXACT-COMPUTATION | R23 reports actual scoped replays: coupled 22/22; split 4741/4741 plus 79/79 oracle; low-Faber 26 direct + 28 census + 28 oracle; ingest 474/474. No full gate. |
| F177 | OPEN | Exact geometric survivor after F170-F173: a simple nonzero face root yields r index-one escaping source branches with finite Q-limits forming one degree-r target orbit. Simultaneous original-plane polynomiality has not been shown to forbid that orbit. |
| F178 | OPEN | Algebraic survivor after F174-F175: the filtered Faber intersection has a strict associated-graded dimension bound, but coefficientwise elimination requires lower-layer triangular control. |

## Scope guards retained

- Rational or formal source changes are not polynomial automorphisms.
- Fixed weights or fixed surfaces are not arbitrary-plane coverage.
- Common powers or approximate roots are not coordinates unless a legal polynomial map is supplied.
- Finite truncations, bounded supports and CAS certificates are not polynomiality theorems.
- Linear bracket equations do not replace decomposability of an actual pair.
- Family exclusions do not imply unrestricted JC2.
- Singular parametrization multiplicity is not normalized finite-end ramification.
- Aggregate residues do not replace componentwise original-source data. F172 uses the valid direction: individual zero residues are summed to a cluster trace; it does not infer individual regularity from an aggregate zero.
- P2 selected finite-image and `c_E>=2` hypotheses remain mandatory.
- Any terminal inverse consumer must construct A,B and verify all four identities separately.

## Execution scope

Fresh GitHub refs and exact files were read. The Chau monic-frame transfer and normalization-degree argument, corrected coupled row-2/cluster-trace proof, and associated-graded Faber theorem were independently reconstructed. Exact spot checks retained the `d=1` row-1 homogeneous mode, verified the simple-root residue coefficient, and checked 108 generalized-binomial coefficient identities. The primary CHAU04-T1 statement was independently read. Producer-wide suites, repository-wide gate, Lean build and formal proof were not rerun.

OPEN