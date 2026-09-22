# CHART-nonconstant-leading: exact target and first unsupported bridge

Worker: Fable/Claude (Opus), 22 September 2026. Live main at start:
`712cac157cef9397eb4439c141eb3b1bd7db293c`. Inputs read in full:
`research/route-A-20260921/CI-37e70a97-astra/01-chart-integrality-and-retained-line.md`
(Theorems CI, RL; review scope in `review-ci-20260921/review.md`),
`03-legal-target-descent-and-unresolved-coverage.md` (residual: leading
coefficients `a = alpha h^(d/g)`, `b = beta h^(N/g)`, `h` possibly
nonconstant), `CUBIC-cascade/02-result.md` (Theorems 1, 1', 2; Lemma A;
isobaric resultant) and its reviews, `grok.md` "Not removed",
`R1-embedding-E-in-Y/02-result.md` Part A (chart `theta`, (A.4.1)) and Part C,
`ONE-PRIME-monomial-jacobian/02-result.md` Lemma 2.1 (triangular system
`(R_s)`). Author-level worker output; no promotion; JC2 remains OPEN. The
parallel worker `CHART-gcd2/` owns constant-leading `gcd(d,N) >= 2`; this
packet does not touch it.

## EXACT TARGET

**Nonconstant-leading chart theorem (coprime bidegree).** Let
`A, B in C[Z,u]` with `d := deg_Z A >= 1`, `N := deg_Z B >= 1`,
`gcd(d,N) = 1`, and

    J := A_Z B_u - A_u B_Z in C[u] \ {0}.

(The actual one-prime chart has `J = -q u^(e-1)`; only `J in C[u]\{0}` is
used.) Write `lc_Z(A) = alpha h^d`, `lc_Z(B) = beta h^N` with `h in C[u]`
monic, `alpha, beta in C^*` (the form forced by the top Jacobian equation,
packet 03 section 3), and allow `h` NONCONSTANT. Then `u` is integral over
`C[A,B]`.

Quantifiers: every `d, N >= 1` coprime, every `h`, no bound on any
`u`-degree, no genericity, no (AD) or weighted-homogeneity hypothesis. Source
frame: the chart ring `C[c,u]` of W14/W16, `Z = c`; no chart automorphism is
applied before the theorem (depression `Z -> Z - a_(d-1)/(d a_d)` is NOT
polynomial when `h` is nonconstant, so it is not assumed). The claim concerns
the whole polynomial pair, not a jet or a component.

Downstream reviewed consumer: Theorem RL (`review-ci-20260921/`): `u`
integral over `C[A,B]` for `A = P o theta, B = Q o theta` gives
`u^q = 1/x in C[x,y]`, contradiction. Hence: **no Keller pair has a W16 chart
pullback with coprime `c`-degrees `(deg_y P, deg_y Q)`, whatever the leading
coefficients.** Statement made unnecessary: the "nonconstant leading
coefficient `h`" entry of packet 03 section 3 / PLAN P1-AT / `grok.md` "Not
removed" for every coprime bidegree, including all `(3,N)`, `3 !| N`, and
`(4,5)`, `(3,5)`, `(3,7)`, `(3,8)`. Not made unnecessary: nondividing
`gcd(d,N) >= 2` (constant or nonconstant `h`), see 02 RESIDUAL.

## FIRST UNSUPPORTED BRIDGE

The proposed route (task statement) was to redo Lemma A and the isobaric
resultant with the leading coefficient present. The earliest unsupported
arrow on that route is: **"the top faces of `(A,B)` for weights adapted to
`h` have nonzero Jacobian"** -- false as stated: for
`wt(u) = 1, wt(Z) = -deg h` the faces are `F(Z u^(deg h)), G(Z u^(deg h))`
with Jacobian identically zero, and for other slopes the Euler dependence
`B_0^d = c A_0^N` yields `A_0 = (h_top Z + eta u^(deg h + lambda))^d`, which
the missing polynomial depression cannot exclude. The bridge actually needed
is different and is what 02 proves:

**Reduction bridge.** Under the hypotheses, `h^i | a_i` and `h^k | b_k` for
every `i, k`; equivalently `A, B in C[hZ, u]`. Then `(A,B) = (At, Bt) o
(hZ, u)` with `At, Bt in C[V,u]` constant-leading, coprime, and
`J_(V,u)(At,Bt) = J/h in C[u] \ {0}` (in particular `h | J`), and the reviewed
constant-leading Theorem 2 of `CUBIC-cascade/02-result.md` applies to
`(At,Bt)` inside the same ring `C[A,B] = C[At,Bt]`.

The bridge is proved by a lowest-weight-face argument at each root of `h`
(02 section 3): a pole in some `a_i/h^i` or `b_k/h^k` produces faces whose
Jacobian is nonzero (Euler + `gcd = 1` + vanishing constant terms) but has
zero `V^0`-coefficient, whereas the lowest face of `rho/h` is a pure power
of `u - u_0`. Falsification preceded the proof: exact full-pipeline cascades with
`h = u, u^2, u^3, u+1, u(u-1)` for `(3,4), (3,5), (4,5)` produced no member
violating the divisibility (`receipt.txt`); explicit polynomials `A`
violating it (`h = u^2`; `h = u^3` tuned to pass the leading-order face
test; a `(4,5)`, `h = u+1` branch admitted by the `Z^(>=3)` cascade alone)
have no mate by bounded-degree linear algebra (`check_reduction.py` C4, C9,
C11).
