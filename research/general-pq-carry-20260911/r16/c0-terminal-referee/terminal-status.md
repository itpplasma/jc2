# R16-C0 hostile terminal referee

Date: 2026-09-16. Checkpoint 5: live-head delta after checkpoint 4 `79376eb3c19144b9d9dd09cc75a1472a4f031cdc`.
Assigned branch: `worker/r16-c0-terminal-referee-20260916`.
Base main: `9da00616268507be84b6c548bdf1ef222c43dde5`, rechecked unchanged.

## Terminal contract and verdict

PROOF requires arbitrary `P,Q in C[x,y]`, `J(P,Q)=kappa in C*`, an explicit polynomial inverse `A,B in C[U,V]`, and all four identities `A(P,Q)=x`, `B(P,Q)=y`, `P(A,B)=U`, `Q(A,B)=V`. COUNTEREXAMPLE requires explicit characteristic-zero polynomial `P,Q`, exact constant nonzero Jacobian and independently verified noninvertibility. No newly inspected branch satisfies either contract.

Each result below has exactly one review label from INDEPENDENT-PASS, AUTHOR-PROOF, CONDITIONAL, EXACT-COMPUTATION, NEGATIVE-CONTROL, INVALID, DUPLICATE, OPEN.

## Material new publications after checkpoint-4 snapshot S4

The previous checkpoint observed U4 at `7056c97c...`, G1 at `357517d...`, D1 at `fd55d121...`, X3 at `e33a98e...`, HC3 at provenance-only `7dd4d89...`, and P3 at `de4a0f96...`. Current live heads are substantially later: U4 `1ebfd33a349ff72424da97fc1e1c649aa0a4978b`, G1 `908d3567363fadc37e9be13c14e543e670de2ed4`, D1 `5b7b9fd751bc5ed1e337c76055edc844dc4a9b17`, X3 `afd41f02a629375e468125df7761e73b6d20ce49`, HC3 `53d9a4fee3f39b298fac675f56ae61234c56ea70`, and P3 `f3e71f95fe54acf27819e0e3b28585dfc9275492`. U3 remains `e7eb4cdb...`.

### G1

INDEPENDENT-PASS: the arbitrary actual-end coefficient calculation in `03-arbitrary-end-and-complete-fe-consumer.md`. With a true uniformizer `x=t^-a`, `P(t^-a,Y)=p` and `Q=q0+q_e t^e+...`, the exact equations are

    P_y Y_p=1,
    Q_t=kappa*a*t^(-a-1)Y_p,

hence `ord_t(P_y)=-a-e`, `ord_t(Y_p)=a+e`, and `[t^(a+e)]Y_p=e q_e/(kappa a)`. This retains actual finite-Q ramification and does not substitute projection multiplicity.

CONDITIONAL: the complete FE-to-four-inverse consumer. Geometric generic integrality and Riemann-Hurwitz give

    sum_finite(e_v-1)=n+r+2g-2.

Under FE, `n=1,r=1,g=0`. Original field equality is then converted to polynomial inverse coordinates by actual-plane denominator cancellation; all four identities are proved separately. Unramified finite holes are not counted away before inverse assembly.

NEGATIVE-CONTROL: the new polynomial-jet and formal-completion families. For arbitrary finite base thickenings there are genuine polynomials matching `J=1` to that finite order while retaining ramified end index `e`; no single global polynomial Keller mate results. Finite truncation and coherent completion are not polynomiality.

OPEN: universal FE remains unproved.

### D1

NEGATIVE-CONTROL: the inverse-different-to-P1-principal-part producer is definitively false locally because `O^vee dQ=O dt` at `Q-a=t^e`.

INDEPENDENT-PASS: the no-finite-full-rank-stable-lattice theorem at a ramified local place; repeated normalized derivatives have valuations tending to `-infinity`.

OPEN: the global implication `delta(B) subset B`, or an equivalent intrinsic finite full-rank stable lattice for the actual finite `K[Q]` normalization, remains unproved. The new note 03 supplies only the conditional zero-different/FE/four-inverse consumer.

### P3

The full current actual-source note and handoff were read, resolving the checkpoint-4 author-scope reservation.

INDEPENDENT-PASS: tangent-exit lemma. Conditional on an actual Keller map containing a suitable nonlinear finite-image component `E`, a tangent target-coordinate choice forces a positive finite-contracted neighboring attachment in the adapted SNC resolution; its excess `a-m=1` persists under the required node blowups. Local etaleness therefore cannot exclude such attachments.

INDEPENDENT-PASS: finite-cluster maximum principle. For a connected finite-contracted cluster with all self-intersections at most `-2` and external finite-image neighbors satisfying `a=m`,

    M(b-1)=(-2-B_i^2+o_i+c_i)_i.

Negative definiteness forces every integral `b_i<=0`; a positive exit requires a `(-1)` curve under these hypotheses.

INDEPENDENT-PASS: original-normalization class-group basis. If `Y` is the finite normalization in the ORIGINAL field and `U=A2` is its open Keller source, the missing prime divisors freely generate `Cl(Y)`. The proof uses both `Cl(A2)=0` and `O(A2)^*=C*`; the localized P3 model fails precisely through a nonconstant unit/principal missing divisor.

NEGATIVE-CONTROL: the exact finite-image model remains only a localized/cylindrical source with explicit affine poles in attempted plane coordinates.

OPEN: no global contradiction excludes every relevant actual-plane attachment, and no exhaustion theorem shows every hypothetical nonautomorphism supplies a selected P2 configuration. P2's selected finite-image and `c_E>=2` guards remain mandatory.

### X3 and HC3

INDEPENDENT-PASS: X3 now proves for every actual `B_2` bracket-one pair that its negative depths have gcd greater than one. This independently agrees with U4 and is not limited to bottom `(2,3)`.

INDEPENDENT-PASS: X3's decoder/nonproper-end argument forces both coordinate restrictions on both `q=0` lines to have `r`-degree at least two; hence both negative depths are at least four. After legal equal-depth cancellation and the gcd theorem, the first distinct surviving negative depths are `(4,6)`.

INDEPENDENT-PASS: at minima `(4,6)`, the smallest possible common-root degree is six and the root is forced, up to scale, to

    h=w(w-1)(2w-1)^4,
    v=2w(w-1)(2w-1),

with an additional forced divisibility on the next negative coefficient. Higher root degrees and the coupled middle rows remain.

EXACT-COMPUTATION: X3 exports the complete remaining eight-row first-root system. It is unsolved and supplies no bracket-one pair.

INDEPENDENT-PASS: HC3's exact triangular lower-row arguments exclude the named coprime negative-depth families `(2,3)`, `(3,4)` and `(3,5)` without coefficient-degree caps.

DUPLICATE: HC3's `(4,5)` six-row residual is no longer a live construction frontier. The stronger X3/U4 theorem excludes every actual `(4,5)` pair because the negative depths are coprime. Its algebra and bounded `-48` certificate remain valid calculations.

OPEN: positive-end JD is still not proved. The negative gcd theorem must not be relabeled as positive Jung divisibility. Composite noncoprime negative depths, beginning with `(4,6)`, remain.

## Requested cross-lane compositions

| Composition | Label | Current blocker |
|---|---|---|
| U3 static coverage + U4 positive JD + fixed-`B_2` termination -> JC2 | OPEN | Universal static plane-to-fixed-`B_2` coverage and positive JD are both missing. No additional changing-source invariant is required for this static route. |
| Iterative U3/U4 changing-source descent -> JC2 | OPEN | Universal legal iterative coverage and a common well-founded invariant are missing. |
| G1 FE + P1 componentwise data -> degree one -> four inverses | OPEN | FE itself is missing; P1 finite-`P` residue-field control is not finite-`Q` unramifiedness. |
| D1 zero different -> degree one -> four inverses | OPEN | The global finite-normalization stability theorem is missing. |
| P3 attachment exclusion + guarded P2 dictionary -> degree one | OPEN | Universal actual-plane attachment impossibility and guarded configuration exhaustion are missing. |
| HC3 residual obstruction + U4 induction -> universal surface no-pair | OPEN | Coprime negative depths are closed, but positive JD and composite noncoprime residual regimes remain. JD is not imposed as a redundant premise on HC3. |
| X3 actual pair + X2 decoder -> explicit plane counterexample | OPEN | Decoder passes; no actual bracket-one surface pair has been produced. |

## Execution and provenance limits

Checkpoint 4 already records 3,231 scoped independent referee assertions. This checkpoint is a written hostile audit of the later published exact proofs and systems; it does not claim a new full replay of producer checkers, a repository-wide gate, or a Lean/kernel build. Exact X1, P1, P2 and R14-X2 inputs were re-read where the new claims depended on them. R15-U2 and both requested one-shot heads remained unchanged. Main and sibling branches were not written.

There is substantive progress on the negative end and on the conditional FE/D1 endgame, but no terminal premise has closed: positive JD, universal FE, global stable normalization, universal P3 attachment exclusion/configuration coverage, and an actual X3 bracket-one pair are all still absent.

OPEN
