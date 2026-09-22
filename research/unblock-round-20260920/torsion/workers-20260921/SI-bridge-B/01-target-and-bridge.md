# SI-bridge-B: target and first unsupported bridge

22 September 2026. Fable/Claude frontier worker (Opus 5). Worker-preamble
rules apply. AUTHOR/EVIDENCE level only; no authoritative status changed; no
git write commands run (read-only `git rev-parse`/`hash-object` for
provenance). Live `refs/heads/main` at start:
`85e080d07d466db17fe384c2b3a2f4089dadb309`. Input blob ids: README.md.

## EXACT TARGET (restated)

**Setting.** `(P,Q)` a polynomial Keller pair, `mu = [L:K] > 1`, whose
complete reduced nonproper divisor `C` is irreducible with finite birational
polynomial normalization `t -> (p(t), q(t))` of type `(n_1, n_2) = (m'r, m's)`,
`m' = 2`, `gcd(r,s) = 1`, `2 <= r < s`; first `(r,s) = (2,3)` (type `(4,6)`,
deepest members of C/293 and C/280) and `(2,5)` (type `(4,10)`, the lam=3
family of SI-crossed-corridor). Hypotheses H1'--H2': the finite normalization
`Y` is smooth, `Y \ X = M = A^1` is one reduced missing prime of residue
degree one and normal index `e`, and the common compactification/marked
normal-disk cap are built as in the coprime case (slack-one/03, C/201--202,
C/126). Frame: original source ring `S = C[x,y]`, the actual `Y`, the target
sphere at infinity `S^3_T` with its complex orientation, the source sphere
`partial W_X = S^3` (C/03--04, reviewed source-end adapter: for an actual
Keller source the filled end is `S^3`).

**Statement B (Bridge B, to prove or refute).** Let `K_inf subset S^3_T` be
the link at infinity of `C`, the iterated torus knot `C_{m',a_2}(T(r,s))`,
`a_2 = m's(r-1) + beta_2` (`beta_2` = second Puiseux characteristic exponent
at infinity; deepest level `beta_2 = -k_1 < 0`). The end `partial W_Y` of `Y`
is the `mu`-fold branched cover of `S^3_T` over `K_inf` whose meridian
`mu_K` acts as one `e`-cycle (the end of `M`) and fixes `d = mu - e` sheets.
Then:

(i) the graph-manifold structure of `partial W_Y` (covers of the two JSJ
pieces `E(T(r,s))` and the cable space `C(m',a_2)`) and the exact conditions
under which the filled source end `partial W_X = (partial W_Y \ N(K_M)) u V_lambda`
is `S^3`;

(ii) from that `S^3`, the meridian `m_M = h_0`, the cap meridian
`lambda = d_0 - b h_0` and the corner data `k = eb + n_1 + n_2 - 1`, the
integer framing `n` and the knot `K_cap` with `W_Y = X_n(K_cap)`, i.e. the
analogue of the coprime (0.1), and the value `n + e = sl(beta_M)`;

(iii) the comparison with the transverse bound `n + e <= 2 tau(K_cap) - 1`
(Theorem T, reviewed PASS-WITH-SCOPE), concluding exclusion or exact
survival for types `(4,6)` and `(4,10)`.

Quantifiers: for every such `(P,Q)` and every such `Y` in the two types,
every level `beta_2`, every finite singularity configuration. Concerns the
COMPLETE nonproper divisor. Consumer:
`C_20260921_SPECIAL_INFINITY_NONPRIMITIVE_FRONTIER` (PLAN P1-SI). Statement
made unnecessary on success: the "multi-piece version" of T123/07 section 7
for `m' = 2`.

## FIRST UNSUPPORTED BRIDGE

The coprime chain (Theorem S) is: corner normal form -> Seifert exterior
with central fibre `h` -> retained-deck `rho(h) = 1` (Euler formula (1.2))
-> transfer `sum [m_j] = (mu/rs)[h]` -> Seifert `S^3` determinant ->
(0.1) `a = 1, e = 2AB-A-B-1, E_fill = -1/AB` -> `K_cap = T(A,-B)`,
`n = 1-AB` -> `n+e = 2g(T(A,B))-1 > 2 tau(T(A,-B)) - 1`.

For `m' = 2` the first arrow not available is the SECOND: `E(K_inf)` has two
JSJ pieces glued along `T = partial N(T(r,s))` where the two Seifert fibres
`h_1 = lambda_1 + rs mu_1` and `h_2 = m' lambda_1 + a_2 mu_1` intersect
`h_1 . h_2 = a_2 - m'rs = -kappa`, `kappa = n_2 - beta_2 >= 1`. No element
of `pi_1(E)` is central, so the retained-deck argument (which needs a central
element of a TRANSITIVE image) gives only per-component fibre degrees, the
single transfer relation splits into per-piece relations with unknown
retained-end classes, and there is no single Seifert determinant.

What survives verbatim (02-result of SI-stein-trace, review section 4):
the corner normal form and its adjunction `k = eb + n_1 + n_2 - 1`, the cap
meridian `lambda = d_0 - b h_0`, `m_M = h_0`, `W_Y = X_n(K_cap)`,
`|c_1.Sigma| = e - 1`, and Theorem T's `n + e = sl(beta_M) <= 2 tau(K_cap) - 1`.

## Falsification-first plan (executed; results in 02-result.md)

(a) Reproduce `m' = 1` from my own derivation: (0.1) and Theorem S's numbers
    (script `cable_invariants.py` Part B) and, independently, the actual
    `T(3,4)`, `mu = 10`, `e = 6` end cover by the GAP pipeline, which must
    return `partial W_X = S^3`, `n = -5`, `K_cap` = trefoil with
    `Delta = t^2 - t + 1` (`end_covers.g` section 2).
(b) Existence of the branched cover against the one-bad counting
    (R1-no-fixed-sheet Theorem 1.1: one `A_{2h}` plus nodes forces
    `mu = 2e`, `2e - 1 | 2h + 1`) and against the lam=3 member's
    `pi_1 = Z` (cyclic covers force `mu = e`, contradicting (1.2)).
(c) An abstract control: covers with the required local data whose filled
    end is NOT `S^3` (found in the enumeration; excluded by C/03--04, not by
    arithmetic).
(d) The chirality of every peripheral system is calibrated on the trefoil
    (which of `lambda mu^{+-6}` is central), so that the cap-lattice
    constraint and the sign of `n` are not conventions of the script.
