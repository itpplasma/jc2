# CUBIC-cascade worker: exact target and first unsupported bridge

Worker: Fable/Claude (Opus), 21 September 2026. Live main at start:
`dca22cf13728cb7b454c6df171c989a2a4c62204`. Inputs (read fully):
`research/external-intake/grok-20260921/01-theorem34-constant-leading-34-chart.md`,
`grok.md` sections 3, 4, 8, `check_theorem34.py`,
`research/route-A-20260921/CI-37e70a97-astra/01-chart-integrality-and-retained-line.md`
(Theorems CI, RL), `03-legal-target-descent-and-unresolved-coverage.md`, and the
review verdict/scope in `review-ci-20260921/review.md`. Author-level worker
output; no promotion; JC2 remains OPEN.

## EXACT TARGET

**Constant-leading depressed cubic theorem.** Let `N >= 1` be an integer.
Let `A = Z^3 + f(u) Z + g(u)` and `B = Z^N + sum_{k<N} b_k(u) Z^k` in `C[Z,u]`
(both with constant leading coefficient in `Z`), with

    J := A_Z B_u - A_u B_Z  in  C[u] \ {0}.

Then `u` is integral over `C[A,B]`.

Quantifiers: all `N >= 1` (the assigned statement was `N >= 4`, `3 ∤ N`, with
`3 | N` descending by the reviewed divisibility lemma; the result here covers
every `N`, because the descent stays inside the class, see 02 §4). No bound on
`deg f`, `deg g`, `deg b_k`. No genericity. Source frame: the W14/W16 chart
ring `C[c,u]` after the Jacobian-one chart automorphism `Z = c + a_2(u)/3`
that depresses `A`; the hypothesis used is only `J in C[u]\{0}` (for the actual
chart `J = -q u^(e-1)`, not used). The claim concerns the whole chart pair
`(A,B)`, not a component or a jet.

Downstream reviewed consumer: Theorem RL (reviewed at scope in
`review-ci-20260921/`): if `u` is integral over `C[A,B]` for the pullbacks
`A = P∘theta, B = Q∘theta` of a polynomial pair, then `u^q = 1/x` lies in the
normal ring `C[x,y]`, contradiction. Hence: **no Keller pair has a chart
pullback with `deg_Z A = 3` and constant leading `Z`-coefficient** (for any
`deg_Z B`; the leading coefficient of `B` is then automatically constant, 02
§1). Statement made unnecessary: the constant-leading part of packet 03's
residual list for every bidegree `(3,N)`, and the "next theorem" of `grok.md` §8.

## FIRST UNSUPPORTED BRIDGE

The external note proposes: (i) the cascade forces `B`'s coefficients into
`C[f,g]` and the last condition is one curve `R_N(f,g) = delta`; (ii) all
polynomial points of that curve are reparametrizations of its weighted top
face; (iii) then a constant resultant leading coefficient gives integrality.
Bridge (ii) is unproved in the note and is in fact **false as stated** for
even `N` (02 §3: for `N = 8` there is a two-parameter family of *exotic*
polynomial points with `deg f = deg g`, on a line component through the
simple point at infinity of `R_8 = delta`, plus nodal (non-cuspidal)
deformations for every `N`).

The bridge actually needed is weaker and is what this packet proves: **for
the weights `wt(u) = 6, wt(Z) = W := max(3 deg f, 2 deg g)`, the top faces
`(A_0, B_0)` of `(A,B)` have `J(A_0,B_0) != 0`, hence `V(A_0,B_0) = {0}`,
hence `Res_Z(A - X, B - Y)` is `u`-monic up to a nonzero constant.** The only
input from the cascade is the elementary degree bound `deg b_k <= (N-k) W/6`,
obtained by integrating the top `Z`-coefficients of `J` downward. The
curve `R_N = delta` is then a *description* of the solution set, not a step of
the proof. Falsification phase (02 §3) preceded the proof: exact exotic
points were searched for and found; every one of them satisfies the theorem.
