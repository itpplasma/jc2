# ONE-PRIME-monomial-jacobian: target and first unsupported bridge

21 September 2026. Fable/Claude worker (Opus 5), under
`docs/agent/worker-preamble.md`. LIVE SHA at start:
`9f9e3e587f9d939827f1751b7daf046c9275ec0b` (main, shared checkout, dirty
worktree with unrelated files; none touched). AUTHOR/EVIDENCE scope only.
No git command was run; no file outside this directory was edited.
Dependency blobs are listed in `README.md`.

## EXACT TARGET (restated)

**Monomial-Jacobian chart theorem (as assigned).** Let `q >= 1`, `e >= 2`,
`n = q + e`, `beta(w) = sum_{k=1}^{d} b_k w^k` with `d <= n-1`, some
`b_k != 0` (nontrivial torsor) and `gcd(q, {k-n : b_k != 0}) = 1` when
`q >= 2` (separated, smooth `Y`). Put

    theta(c,u) = (x,y) = (u^{-q}, u^{n}(c - beta(1/u))).

There is NO `Pi = (Pi_1, Pi_2) in C[c,u]^2` with

    (J)  d(Pi_1,Pi_2)/d(c,u) = lambda u^{e-1},  lambda in C^*,
    (R)  Pi_i(y x^{n/q} + beta(x^{1/q}), x^{-1/q}) in C[x,y]  (i = 1,2)

such that `F := Pi o theta^{-1}` (the polynomial map defined by (R)) has
`mu = [C(x,y):C(P,Q)] > 1`.

Quantifiers: for every `q, e, beta` as above and every `Pi`; source frame
= the W14 normal-form chart of the sphere-like surface `Y(q,n,beta) = A^2 u M`
(`research/unblock-round-20260920/torsion/workers-20260921/R1-embedding-E-in-Y/02-result.md`
Part A, author level, BGV Lemma 11.1 / Thm 11.2 imports). The claim concerns
the complete nonproper divisor only through the hypothesis "exactly one
missing prime of residue degree one and index `e`", which is what produces
the chart. Downstream consumers: the reviewed one-bad R1 reduction
(`review-global-line-51b82ecf`, `mu = 2e`, one residue-one prime, `M = A^1`,
`Y` smooth), the BP22 `I = Lambda = 1` equality sector (one residue-one
prime componentwise; globally for irreducible support), and the Route-A
endpoint `C_20260921_CA_TWO_TRACE_ENDPOINT` (Theorem T of
`research/route-A-20260921/CA-663c97d4-astra/02-two-traces-and-pole-order.md`).
The statement that would become unnecessary: the same-tube/no-fixed-sheet
generation for the one-bad sector (PLAN H_A) and the Route-A trace
regularity on the one-prime residue-one sector.

**Sharpening found in the falsification phase (Lemma 1 of `02-result.md`).**
The clause `mu > 1` is redundant: every `Pi` satisfying (J) and (R) gives a
Keller map `F` that is NOT an automorphism, because `P, Q` lie in the proper
subring `O(Y) = {g : g o theta in C[c,u]}` of `C[x,y]` and `x` does not
(`x o theta = u^{-q}`). Hence the exact target is literally

    for all admissible (q, n, beta): the class K(q,n,beta) := { Keller pairs
    (P,Q) with P, Q in O(Y(q,n,beta)) } is EMPTY,

i.e. unrestricted JC2 restricted to Keller maps admitting a smooth affine
one-prime extension `A^2 u M` on which both components are regular. Any
member of `K(q,n,beta)` is a JC2 counterexample, so by MOH83-DEG100 /
GGHV22-125 (registered, `docs/literature-statements.yaml`) no member has
`max(deg P, deg Q) <= 100`. Every bounded-degree search below is therefore a
CALIBRATION of the chart derivation, not a counterexample instrument; the
same applies to the requested degenerate calibrations `e = 1` and `beta = 0`
(both predicted EMPTY by Lemma 1, not "automorphisms").

## FIRST UNSUPPORTED BRIDGE

Nothing between the reviewed inputs and the target is reviewed. The bridge is
the whole implication

    P, Q in O(Y(q, q+e, beta)),  e >= 2,  dP ^ dQ = kappa dx ^ dy  ==>  contradiction.

Lemma 1 shows this bridge is not weaker than JC2 on the class; no partial
sub-implication of it is independently reviewed. The reviewed and
author-level inputs consumed are: BP21-01 (`e >= 2`, reviewed at exact
scope), the one-bad reduction (reviewed), `C/immersed-source-extension`
Section 4 (`K_Y = (e-1)M`, reviewed as C/299), W14 A.1--A.4 (author level:
the chart, `n = q+e`, polynomiality of `Pi`, criterion (R)).

## Falsification phase (design and outcome; details in `02-result.md`)

1. Exact linear description of `O(Y) cap C[x,y]_{deg_y <= a}` (finite
   dimensional, `deg_x <= n a / q` forced), computed over `Q`
   (`chart_ring.py`); controls: the classical non-Keller `(x, xy^2-y)` in
   the W14 swapped frame and the W14 non-Keller `F_e` controls are regular
   with NON-monomial chart Jacobian, `x` is never regular, and the transport
   identity `Jac_(c,u)(Pi) = q u^{e-1} Jac_(x,y)(F) o theta` holds exactly
   (`controls.py`).
2. Bilinear Keller search in the chart ring for small `(q, e, beta, a, b)`
   by reduced Groebner bases (`keller_search.py`, `run_grid.py`; msolve
   over `F_32003`, and over `Q` for the smallest cases; an initial
   Singular run was superseded and agreed where it finished). Solver controls: with the
   regularity dropped on one side the system is NONEMPTY (automorphisms
   such as `(y, -x)`), with regularity on both sides it is EMPTY, as Lemma 1
   predicts. The degenerate calibrations `e = 1` and `beta = 0` are EMPTY
   too, as Lemma 1 predicts (they are not automorphism sectors).
3. Structural attack (task item 3): the `e`-jet of `Pi` along `u = 0` is a
   reparametrisation of the image curve (Lemma 3), the `mu_e`-invariant case
   `Pi in C[c,u^e]^2` gives a smaller Keller non-automorphism but no
   contradiction (Lemma 4), and invariance is not forced (the obstruction is
   the extension of the local deck transformation across the non-Galois
   cover). No proof of the target is reached; the exact residual is recorded
   as a finite combinatorial statement with its smallest open parameters.
