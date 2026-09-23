# CHART-gcd2-uniform: uniform Lemma N for constant-leading charts with gcd(d,N) >= 2

Worker: Fable/Claude (Opus 5), 22 September 2026. Live main at start:
`ce2a687b470bd33c12d10d7a5e76042d0f764e18` (advanced to
`4a5c20c77398dad580c9b52d5eb795b0bd6d5503` during the first reads; the
consumed blobs are pinned in `README.md`). No git operations by this worker.

## EXACT TARGET

**Statement (U).** Let `d, N >= 2`, `g := gcd(d,N) >= 2`, `d ∤ N`, `N ∤ d`,
`d = g d'`, `N = g N'`. Let `A, B in C[u][Z]` have `Z`-degrees `d, N` with
`lc_Z A in C^*` (then `lc_Z B in C^*`, Fact 0) and
`J(A,B) := A_Z B_u - A_u B_Z = rho(u) in C[u] \ {0}`. Then `u` is integral over
`C[A,B]`.

Quantifiers: every such pair, every bidegree, no bound on `deg_u`, no
genericity, `rho` an arbitrary nonzero polynomial (constants allowed; the RL
entrance supplies `rho = -q u^(e-1)`, `e >= 1`). Frame: the ring `C[Z,u]`
itself; lawful transports are the depression `Z -> Z - a_(d-1)/d` (Jacobian
one, fixes `u`), `u -> lambda u + mu`, and target automorphisms
`B -> B - c A^k`, all preserving `C[A,B]`, `J` up to a constant, and
integrality. The claim concerns the whole chart pair, not a component.

Method prescribed by the assignment: derive from Lemma E (CHART-gcd2 §2, general
`d`) the leading orders of `K_1, ..., K_(d-2)` and of `rho`, the cluster
splitting of the roots of `A - X_0` at `u = infinity`, and verify the two
Lemma D conditions for every bidegree; or isolate the bidegrees where this
fails, with an explicit pair.

Consumer: Theorem RL (`research/route-A-20260921/CI-37e70a97-astra/01-…`,
reviewed at scope) applied per missing prime `M_j` with `X ∪ M_j` smooth
(R1-embedding Part A, per-prime reading in CHART-gcd2 §0); PLAN item P1-AT.
Statement that becomes unnecessary if (U) holds: the constant-leading
`gcd >= 2` nondividing branch of packet 03 §5's residual, for every bidegree.

## FIRST UNSUPPORTED BRIDGE

The proof scheme of Theorem 46 (CHART-gcd2 §3-4) needs, per bidegree, a lower
bound `deg rho >= L(d,N,w)` in the same-face case `J(A_0,B_0) = 0`, produced
by a Newton-polygon analysis of the `d-2` constancy conditions (Lemma N).
The first unsupported implication in the uniform programme is therefore

    (Case S, Lemma E constants)  ==>  deg rho >= (d-1) w - 1        (LB)

(with (LB), Lemma D' of `02-result.md` §1 finishes every bidegree at once).
No bidegree other than `(4,6)/(6,4)` has this in the repository.

**Obstruction found before any proof attempt (02-result.md §2).** For
`rho` constant, statement (U) for *all* bidegrees is equivalent to the
two-dimensional Jacobian conjecture, and (LB) implies it: a Keller pair in
generic coordinates is a constant-leading pair to which (U)/(LB) applies, and
integrality of `u` (and symmetrically of `Z`) makes the Keller map finite,
hence an isomorphism. Hence no bookkeeping proof of (LB) uniform in `(d,N)`
can exist short of a proof of JC2; the per-bidegree statements are partial
JC2 results in their `J in C^*` slice and must be compared with Heitmann's
leading-form theorem (HEIT90-T112): for `g = 2` that slice is classical, for
`g >= 3` it contains sectors Heitmann does not exclude.

## Falsification plan (executed; receipt.txt)

1. Prove/refute the reduction of (U) to (LB) exactly (Lemma D': the
   discriminant-degree condition of Lemma D is implied by the branch
   inequality on every fibre).
2. Build explicit pairs for `(4,10)`, `(6,8)`, `(6,9)`, `(6,10)`, `(8,12)` via
   Lemma E (general-`d` K-formulas, saturated Groebner solves), compute
   `deg rho`, `deg_u Res`, `deg_u Disc`, the leading coefficients, and test
   (LB) and integrality directly on every member found.
3. Controls: `(4,6)` reproduces Theorem 46's family; a coprime bidegree
   `(4,5)` reproduces the coprime mechanism (Case F, no Lemma E constants
   needed); the `J = 0` pair `(H^(d'), H^(N'))` is excluded by hypothesis;
   for `(6,9)` test the Heitmann-admissible face `(Z - c u^w)^4 (Z + 2 c u^w)^2`.
