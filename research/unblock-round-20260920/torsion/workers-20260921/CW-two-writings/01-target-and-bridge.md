# CW-two-writings: target and first unsupported bridge

21 September 2026. Fable/Claude worker (Opus 5). Live `refs/heads/main` at
start: `6a051b8d2c09bbb93a7e67c777a1fd2703fd68fc`. Lane: CC (coupled word,
`research/numerics-20260921/hc-cycle-joint/`) and the H_C frontier; author
packet only, no promotion. Origin: external intake
`research/external-intake/grok-ideas-20260921/README.md` items Coupled 1/12
and Universal 1.

## EXACT TARGET

**Two-writings lemma.** Let `(P,Q)` be a Keller pair on `A^2` (any
`mu >= 1`, no genericity), `F = (P,Q): A^2 -> A^2_{U,V}`, `D` the complete
nonproper divisor, `a in C` arbitrary, `L_a = {U = a}`, `S_a := {v_1,...,v_k}`
the `V`-coordinates of `D cap L_a` (finite for every `a`, possibly empty),
`G_a = {P = a}` the fibre (smooth, possibly disconnected), `q_a := Q|_{G_a}`.
Let `rho_a: pi_1(C \ S_a, v_0) -> Sym(q_a^{-1}(v_0)) = S_mu` be the monodromy
of the finite etale covering `q_a` over `C \ S_a`.

(i) For a circle `C_R = {|V| = R}`, `R > max |v_j|`, the permutation
`rho_a(C_R)` has cycle type `(n_xi)_xi`, `xi` running over the pole ends of
`G_a` (places at infinity with `Q -> oo`), `n_xi = -ord_xi Q`; and
`[C_R] = gamma_1 ... gamma_k` in `pi_1(C \ S_a, v_0)` for a geometric basis
`(gamma_j)` of line meridians taken in their cyclic order, so
`rho_a(C_R) = rho_a(gamma_1) ... rho_a(gamma_k)` (one fixed convention).

(ii) With Theorem E (CI-04, reviewed PASS, `(E.1)`): the pole ends and
their orders are the same `(n_1,...,n_{b_p})`, `sum n_i = mu`, for EVERY
`a`; hence for every `a` the cyclically ordered product of the local escape
permutations at the points of `D cap L_a` has cycle type exactly
`(n_1,...,n_{b_p})`, with `b_p` cycles whose lengths are the constant
`Q`-pole orders. Symmetrically, for lines `V = c`, with the `P`-pole
partition `(m_1,...,m_{b_q})` of the Keller pair `(Q,P)`.

(iii) `rho_a(gamma_j)` fixes the `mu - m_j` sheets through the affine
points of `F^{-1}(a,v_j)` (retained by every branch, C/31 (1)) and permutes
the `m_j` escaping sheets in cycles indexed by the nonproper places of
`G_a` over `v_j`, of lengths `e_xi = ord_xi(Q - v_j)` (the CI-03
dictionary); on the orbit `O_y` of each missing normalization point `y`
over `(a,v_j)` it acts through the meridians of the single exceptional
branch `beta_{j(y)}` alone (C/126 (L)). At a smooth transverse point these
cycles are the escape data of the component of `D`.

Consequence to be stated exactly: the necessary condition on any finite
passport that carries a complete line word, and the precise scope in which
`b_p >= 2` is known (`CHAU99-THMA` read at the theorem level).

Quantifiers: every Keller pair, every `a`, complete `D` (all components),
original coordinates, no frame change. Consumer: CC lane passports
(`hc-cycle-joint`), the H_C frontier, `R19_FIBRE_AT_INFINITY`. The statement
that would become unnecessary if the lemma is used: the CC lane's search for
"one source-derived complete based complement word" would acquire its
infinity datum (the partition `(n_i)`) without a new search.

## FIRST UNSUPPORTED BRIDGE

The topological identities in (i) are standard (cyclic covers of a punctured
disc; the boundary relation of a geometric basis). The first bridge that is
not independently reviewed is the **identification of the local monodromy of
the line meridian with the branch escape data of the surface normalization**
in (iii): the cycles of `rho_a(gamma_j)` are places of the fibre CURVE, while
C/31 and C/126 (L) speak about sheets and orbits of the SURFACE
normalization. The two agree because the closure of `G_a` in the finite
normalization `Y` is `pi^{-1}(L_a)` and its branches at a missing point `y`
are the nonproper places over `y`; this needs the affine-open lemma (X = Y
minus the missing primes, reviewed with C/03 and used by C/31) and flatness of
`pi` (normal surface over a smooth one). Everything else in (iii) is a
citation of reviewed C/31 (1) and C/126 (L) at their exact scopes.

A second, separate bridge is not mathematical but frame-level: the passport
of the CC lane carries node meridians in an unspecified common basing, not the
geometric basis of a line. The lemma constrains the latter. This is recorded
as a data requirement, not bridged.

## Falsification phase (executed before proof-writing)

* Non-Keller but fibrewise etale control `F_A = (x y (y-1), y^3/3 - y^2/2)`:
  the D-only identity must hold on every fibre `P = a != 0` (it uses only
  `dQ|_{G_a} != 0` and finiteness of `D cap L_a`), although `D` consists of two
  horizontal lines and (D1) fails. Exact Sage places + numerical monodromy:
  HOLDS (`(3) = (2,1)*(2,1)`).
* Non-Keller `F_2 = (g^2 + y, g^3)`: `q_a` has critical points off `D`;
  the D-only identity must FAIL. Exact + numerical: large circle `(9)`,
  D-only product `(2,2,1^5)`, full product over all seven branch points `(9)`.
* Localized Keller `(-x^{-a}/a, x^{a+1} y)` on `G_m x A^1`: `D = {U = 0}`;
  lines `U = c != 0` carry no D-point, identity trivial `(1^a)`; the line
  `U = 0` violates the finiteness hypothesis (fibre empty).
* Automorphism: `mu = 1`, partition `(1)`, `D` empty.
* Passport: no data invented; the decidable sub-tests are listed with their
  outcomes in `02-result.md` section 5.
