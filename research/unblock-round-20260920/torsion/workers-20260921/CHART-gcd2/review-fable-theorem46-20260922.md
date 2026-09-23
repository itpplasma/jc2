# Independent hostile review: Theorem 46 (constant-leading `(4,6)`/`(6,4)` charts, `u` integral)

Reviewer: fresh Fable/Claude (Opus 5), 22 September 2026, no prior context on this
packet. Read first: `CLAUDE.md` sections 5-6, `docs/agent/research-workflow.md`
section 6, `docs/target.md`. No git operations; the candidate was not edited.
Scratch: `/mnt/storage/claude-scratch/jc2/review46/`. Own script:
`check_review46_20260922.sage` (this directory), receipt
`review-fable-theorem46-20260922-receipt.txt`. JC2 remains OPEN; nothing here is
a JC2 statement.

## Frozen inputs

`git rev-parse HEAD` = `ce2a687b470bd33c12d10d7a5e76042d0f764e18`. The candidate
files below are identical at `HEAD` and in the working tree (`git rev-parse HEAD:path`
equals `git hash-object path` for `02-result.md`, `newton46.sage`, `k_formulas.sage`,
`candidate46.sage`, `family46.sage`, `receipt.txt`); the blob hashes are the
binding identifiers.

Candidate (`research/unblock-round-20260920/torsion/workers-20260921/CHART-gcd2/`,
`git hash-object`):

| file | blob |
|---|---|
| `02-result.md` | `d7cc1427f6e3c741b8e31afdda7243da005bcfb8` |
| `01-target-and-bridge.md` | `f834a0b0af435fa8ca8cbe564948b93941cda58d` |
| `README.md` | `cdb4a05d94040a7c8f7b573409957815a948889f` |
| `receipt.txt` | `4d7c676a0f66caa3f50ac0fe23e20061dd113b0e` |
| `k_formulas.sage` | `a295ca3b972c76d80200161cdcd17f9f75c0eeae` |
| `newton46.sage` | `b395ef634a5a8069117ab24824afab91416eda7f` |
| `candidate46.sage` | `e7203c311f841518e4949a851b610118cac5caeb` |
| `family46.sage` | `0d841642d4d965f9bac214444bc27933cc99b699` |
| `t4_reduced.sage` | `a326e4dd04b56f688dee65e4d86593720be894e3` |
| `search46.sage` | `835b390e826c10c4be45a188d93254d450a48201` |
| `expansion46.sage` | `62b99f46e73f6e5c633619c1ea402ddfca786671` |
| `expansion_radical.sage` | `5022546065f0a229e41e662b7921cf2786295c60` |

Dependencies read at the theorem/hypothesis level:

| file | blob | used for |
|---|---|---|
| `CUBIC-cascade/02-result.md` | `216738e50b2eb4e73ccf71d00709025d96f24fac` | Fact 0, Fact 1, degree bound 2.1, Lemma A, 2.4-2.5 (Case F) |
| `route-A-20260921/CI-37e70a97-astra/01-chart-integrality-and-retained-line.md` | `8440220cc91ab131ff88349acad814d18cb38f63` | Theorem RL statement and proof |
| `.../CI-37e70a97-astra/review-ci-20260921/review.md` | `a8d7c4a4fc06d6f6eb8332f089d30dcffb613e4d` | RL review: mechanism consumes only integrality |
| `R1-embedding-E-in-Y/review-fable-chart-normal-form-20260921.md` | `fb0ee7cd5d8c1670edfdd0b1f1a8243933527d65` | S1, S2, per-prime chart, residue degree |
| `final-assembly-20260921/06-coverage-refresh-20260922.md` | `86f5393c6c6949c649669cebe0a205bcbcf38f32` | section 7: entrance (E0)-(E4) |
| `CHART-nonconstant-leading/review-fable-reduction-20260922.md` | `99238c014aebd91f437ff78cb0fca353afd3a3b8` | entrance wording standard (Cor. 4.1) |

Tooling: Sage 10.9 (`/usr/bin/sage`), exact rational arithmetic throughout; all
computations foreground with explicit timeouts (max 480 s).

## VERDICT

**Theorem 46 (`(4,6)` and `(6,4)`, one constant leading coefficient,
`J in C[u]\{0}` implies `u` integral over `C[A,B]`): PASS** at its exact algebraic
scope. Every link (Lemma E for `d = 4`, Lemmas R/B/D, Lemma N with its certificate,
the cluster geometry, Case F via the cubic packet's isobaric argument) was
reconstructed by hand and the computational parts were replayed and independently
re-derived; the `(6,4)` case is the literal symmetry `(A,B) -> (B,A)`.

**Lemma E, `c_k`-form (general `d`): PASS.** `J(A,B) = A_Z sum_k c_k' A^(k/d)` and
`J in C[u]` iff `c_k' = 0` for `k >= -(d-2)`, then `J = d c_(-(d-1))'`; reconstructed
in `C[u]((Z^(-1)))` and verified on random non-constant data (section 1).

**Lemma E, `K_j`-form ((E.2) with "`K_1, ..., K_(d-2)` constant"): PASS-WITH-SCOPE.**
Correct for `d = 3` and for depressed `d = 4` (the only case Theorem 46 uses), where
the transition coefficients `[Z^(-2)]A^(-1/4) = [Z^(-3)]A^(-1/2) = 0`. For `d >= 5` the
stated equivalence is FALSE as written: `ct_(-3) = -K_3 - (a_(d-2)/d) K_1`, so with
`K_1 in C^*` and `a_(d-2)` nonconstant, "`K_3` constant" differs from the true
condition "`ct_(-3)` constant" (section 1.3; exact computation for `d = 5`). Repair:
state the conditions on the re-expansion coefficients `ct_(-j)`, or on
`K_j + (triangular corrections)`. This does not touch Theorem 46.

**`rho = -4K_3' - K_1 a_2'` (depressed `d = 4`): PASS.** Reconstructed from the
triangular relation; verified on the family member with `K_1 = -45 != 0`.

**Lemma R: PASS.** Both directions hold (height-one kernel, norm argument
`f^d = P N(h)`, `P = c P_min^j`). **Lemma B: PASS.** **Lemma D: PASS**, with the
remark that hypothesis (b) is a consequence of (a) for all `X_0` (section 2.3); the
proof as written is correct, and (N.2) is load-bearing only for the stated degree
formulas, not for integrality.

**Lemma N (leading orders) and `newton46.sage`: PASS.** Hand proof reconstructed
case by case (including `a_1 = 0`, `r = 0`, no odd `c_m`); the tie-line certificate
replays (14 survivors, three `(a,b)` types); an independent brute force over all
integer degree data for `2w = 1..10` and exact full boxes for `w = 1/2, 1` agree
(section 3). Parity `w in 2Z` is a correct consequence.

**Explicit pair and family: PASS.** `J`, `Res` (`u`-degree 30, lc `1/2`), `Disc`
(`u`-degree 18, lc 512) reproduced by a different resultant path; integrality
certified DIRECTLY by `2 Res(A,B,u) = 0` in `Q[Z,u]` (a monic degree-30 equation for
`u` over `C[A,B]`), independent of Lemmas R/B/D (section 5).

**Section 0 applicability reading: PASS-WITH-SCOPE.** As an algebraic statement
about W16-type polynomial pullbacks with `J in C[u]\{0}` it is correct and RL's
reviewed mechanism consumes only integrality. The words "constrains every missing
prime" are conditional on the chart entrance (E0)-(E4) of
`06-coverage-refresh` section 7 (author-level BGV imports and adapters, `X u M_j`
smooth along `M_j`), and on the constant-leading normalization; the candidate names
smoothness and constant `lc_c` but not (E0)/(E4). That conditionality must travel
with every consumer sentence (section 7).

**Novelty: NOVELTY-UNRESOLVED.** The method is the Abhyankar-Moh expansion of `B`
in `A^(1/d)` with a Newton-polygon step; no primary-source comparison was made here.

## 1. Lemma E reconstructed

**1.1 Setting.** `L := C[u]((Z^(-1)))`, Laurent series in `Z^(-1)` with polynomial
coefficients; `Z^(-1)`-adic topology. For monic `A = Z^d(1 + x)`, `x = sum_(i<d) a_i
Z^(i-d)` (negative `Z`-degree), the binomial series `A^(1/d) := Z(1+x)^(1/d)` converges
in `L`, has leading term `Z`, is invertible, and `(A^(1/d))^d = A`. Every `F in L` has
a unique expansion `sum_(k<=k_0) c_k(u) A^(k/d)` (triangular elimination of leading
terms). Termwise `∂_Z`, `∂_u` are continuous derivations of `L`; differentiating
`S^d = A` gives `∂S = (1/d) S^(1-d) ∂A`, hence `∂(A^(k/d)) = (k/d) A^(k/d - 1) ∂A`, and
(E.1) `J(A, c A^(k/d)) = c' A^(k/d) A_Z` (the `c (k/d) A^(k/d-1)` terms cancel).

**1.2 The `c_k` form.** `J(A,B) = A_Z sum_k c_k' A^(k/d)` (continuity), of `Z`-degree
`d - 1 + max{k : c_k' != 0}` if any `c_k' != 0`. `J` is a polynomial; `J in C[u]` iff
this degree is `<= 0` or `J = 0`, i.e. iff `c_k' = 0` for all `k >= -(d-2)`; then
`J = d c_(-(d-1))' + O(Z^(-1)) = d c_(-(d-1))'`. Correct. Applying `[ ]_+` (coefficientwise,
continuous, kills `k < 0`) gives (E.2) with constants `c_0, ..., c_N`; conversely for
such constants `B - Theta = -[Theta]_-` has `Z`-degree `<= -1` and re-expands with
coefficients `ct_k`, `k <= -1`, and `B`'s own expansion is `sum_(k>=0) c_k A^(k/d) +
sum_(k<=-1) ct_k A^(k/d)` by uniqueness. So `J in C[u]` iff `ct_(-1), ..., ct_(-(d-2))`
are constants, and then `J = d ct_(-(d-1))'`. Correct.

**1.3 The `K_j` form.** With `K_j := [Z^(-j)] Theta` and `e_(i,j) := [Z^(-j)] A^(-i/d)`
(elements of `C[u]`), comparing coefficients of `-[Theta]_- = sum_(k<=-1) ct_k A^(k/d)`
gives the triangular system `-K_j = sum_(i<=j) ct_(-i) e_(i,j)`, `e_(j,j) = 1`. For
depressed `A` (`a_(d-1) = 0`): `e_(1,2) = 0`, `e_(2,3) = 0`, `e_(1,3) = -a_(d-2)/d`. Hence
`ct_(-1) = -K_1`, `ct_(-2) = -K_2`, `ct_(-3) = -K_3 - (a_(d-2)/d) K_1`.
- `d = 4`: the conditions are `K_1, K_2 in C`, and `J = 4 ct_(-3)' = -4K_3' - K_1 a_2'`
  (`a_2 = 2q`; `K_1` constant). Exactly the candidate's formula. PASS.
- `d >= 5`: the required condition `ct_(-3) in C` reads `K_3 + (a_(d-2)/d) K_1 in C`,
  which is NOT "`K_3 in C`" when `K_1 != 0` and `a_(d-2)` is nonconstant. The
  sentence "the constancy of `ct_(-1), ..., ct_(-(d-2))` is equivalent (triangularly)
  to the constancy of `K_1, ..., K_(d-2)`" is false in general (the transition
  coefficients are in `C[u]`, not in `C`). Exact check: part `E5` of my script prints
  `[Z^-3]A^(-1/5) = -a3/5`, `[Z^-2]A^(-1/5) = [Z^-3]A^(-2/5) = 0`. Also, without
  depression, `e_(1,2) = -a_(d-1)/d` already breaks the `j = 2` step for `d = 4`. The
  `d = 4` statement in section 2 silently assumes `a_3 = 0` (it is depressed in
  section 3 before use, so Theorem 46 is unaffected).

**1.4 Computational replay (part `K`).** Fourth root built by Newton iteration
`S <- S - (S^4 - A)/(4S^3)` in my own truncated-Laurent code (not the binomial
series of `k_formulas.sage`): `K_1, K_2, K_3` equal the formulas printed in section 2
of the candidate (typed from the text); `[Theta]_+` equals the text's closed form of
`B` including the `c_5` bracket; `[Z^-3]A^(-1/4) = -a_2/4`, `[Z^-2]A^(-1/4) =
[Z^-3]A^(-1/2) = 0`. Lemma E identity `J(A,B) = A_Z sum_(k<=-1) ct_k' A^(k/4)` holds
on three random polynomial triples `(q, a_1, r)` with random constants (where
`K_1, K_2` are NOT constant) to `Z^(-10)` (deeper exponents are truncation-limited;
the polynomial `J` has `Z`-degree `2 = 3 + max{k : ct_k' != 0}` in all trials), and
`ct_(-1) = -K_1`, `ct_(-2) = -K_2`, `ct_(-3) = -K_3 - K_1 a_2/4` hold exactly.

## 2. Lemmas R, B, D

**2.1 Lemma R.** `p := ker(C[X,Y,u] -> C[Z,u])` is prime; `C[A,B,u] subset C[Z,u]` is
integral over `C[A,u]` (`A` monic in `Z`), so `dim C[A,B,u] = 2` and `ht p = 1`;
`C[X,Y,u]` is a UFD, so `p = (P_min)`. `P in p`: `Res_Z(A(Z,u) - A(Z',u), B(Z,u) -
B(Z',u)) = 0` (common root `Z = Z'`; `A - X` monic so vanishing of the resultant is
equivalent to a common root). `p subset sqrt((P))`: `ker(C[X,Y,u][Z] -> C[Z,u]) =
(X - A, Y - B)` trivially (substitution), `F := C[X,Y,u][Z]/(A - X)` is free of rank
`d`, `P = det(mult. by B - Y on F)` up to sign, and `f in p` gives `f = (B-Y) h` in
`F`, so `N(f) = f^d = ± P N(h)`. Hence `P = c P_min^j`, `j >= 1`. "`u` integral over
`C[A,B]`" iff some `f in p` is monic in `u` iff `lc_u(P_min) in C^*` (a monic `f = P_min
g` forces `lc_u P_min` a unit) iff `lc_u P in C^*`. Both directions PASS. "Constant"
means a nonzero element of `C` independent of `X, Y`, exactly as used.

**2.2 Lemma B.** `A_Z Z_i' + A_u = 0` and `A_Z (B_Z Z_i' + B_u) = rho` are the chain
rule in the Puiseux field `C((u^(-1)))^alg` (formal derivative, valid). Simplicity of
the roots: a repeated Puiseux root has `A_Z = 0` hence `A_u = 0` along it, so
`rho(u) = J(A,B)(Z_i(u),u) = 0`, contradiction. `deg_u B(Z_i) = deg rho - deg A_Z(Z_i) + 1`
when the right side is `> 0` (derivative of a series with leading exponent `e != 0`
has leading exponent `e - 1`); `-1` is impossible (no `u^(-1)` term in the derivative
of a Puiseux series); `< -1` gives `deg_u B(Z_i) <= 0`, and then a monic equation
`u^n + sum g_i(A,B) u^i = 0` restricted to the branch has a unique top term
`u^n`: not integral. `sum_i deg A_Z(Z_i) = 2 sum_(i<j) deg(Z_i - Z_j) = deg_u Disc`. PASS.

**2.3 Lemma D.** `P(X_0,Y,u) = ± prod_i (B(Z_i) - Y)` (specialization commutes with
the resultant since `A - X_0` stays monic of degree `d`). Under (a) each factor has
positive `u`-degree `D_i(X_0)` with `Y`-free leading term, so `deg_u P(X_0,Y_0,u) =
sum_i D_i(X_0) = d(deg rho + 1) - deg_u Disc(A - X_0) =: D(X_0)` for every `Y_0`. If
`D(X_0) = D` is `X_0`-independent (b), then `deg_u P = D` and `p_D(X_0,Y_0) != 0` on all
of `C^2`, so `p_D in C^*`; Lemma R. PASS.

*Remark (not an error).* (b) is implied by (a) for all `X_0`: let `D' := deg_u P`. For
generic `(X_0,Y_0)`, `p_(D')(X_0,Y_0) != 0`, so `D(X_0) = D'` generically; for every
`X_0`, `D(X_0) <= D'`, i.e. `deg_u Disc(A - X_0) >= d(deg rho + 1) - D'` = its generic
value; and `deg_u Disc(A - X_0) <=` generic value always (specialization of
`Disc_Z(A - X) in C[X][u]`). Hence `deg_u Disc(A - X_0)` is constant. So Theorem 46
needs from section 3 only (N.1) and `deg rho >= 3w - 1`; the finer (N.2) is
load-bearing only for the stated values `deg_u Disc = (m+6)w`, `deg_u Res = 3(m+2)w`,
which I verified separately (section 3.4) and which hold.

## 3. Lemma N and its certificate

**3.1 Setting (section 3 of the candidate).** After depression (`Z -> Z - a_3/4`,
Jacobian one, fixes `u`, preserves `rho` and integrality) and `b_6 = 1`, `w :=
max(deg a_2/2, deg a_1/3, deg a_0/4) > 0` (Fact 1 of the cubic packet transfers:
`a_2, a_1, a_0` all constant gives `A_u = 0`, `J = A_Z B_u`, `Z`-free only if `B_u = 0`,
`J = 0`). The degree bound `deg b_k <= (6-k) w` is the cubic cascade with the
`d = 4` coefficient recursion `4 b_(m-3)' = -2a_2 b_(m-1)' - a_1 b_m' + (m-1) a_2'
b_(m-1) + m a_1' b_m + (m+1) a_0' b_(m+1)`; I re-derived the induction, it uses no
gcd. So `A_0, B_0` (top faces, weights `4W, 6W`) exist, `B_0` has the term `Z^6`.
Case S: the cubic packet's Euler argument (I re-derived it: `J(A_0,B_0) = 0` and
`E A_0 = 4W A_0`, `E B_0 = 6W B_0` give `B_0^(4W) = c A_0^(6W)`, hence `B_0^2 = c' A_0^3`
in the UFD, so every prime multiplicity of `A_0` is even, `A_0 = H^2`, `H` monic of
`Z`-degree 2, depression forces `H = Z^2 + g_0 u^(2w)`, `g_0 != 0` since `A_0 != Z^4`,
so `2w in Z`). The rescaling `u -> lambda u`, `lambda^(2w) = 1/g_0`, is legitimate.
Consequences: `deg q = 2w` with `lc q = 1`, `deg a_1 < 3w` or `a_1 = 0`, `deg r < 4w`
or `r = 0` (the `u^(4w)` term of `a_0 - q^2` cancels). Correct.

**3.2 Hand proof, reconstructed.** The key principle is right: the top
`u`-coefficient of a polynomial in `(q, a_1, r)` with constant coefficients is the
initial form evaluated at the leading coefficients `(1, alpha, beta)`, so a constant
`K_j` whose top weighted degree is positive needs at least two monomials at that
degree with cancelling leading coefficients. I re-checked every case:
(i) `a_1 = 0`: `K_2 = (3/8) r^2 + (1/2) c_2 r` forces `r in C`; then `K_1`'s terms of
degrees `6w, 4w, 2w` force `c_5 = c_3 = c_1 = 0`; `Theta` is then a series in
`A^(1/2) = G(1 + r/G^2)^(1/2)` with `r` constant, even in `Z`, so `K_1 = K_3 = 0` and
`rho = 0`. (ii) `D_2 > 2w + 2a`: the only tie above `2w + 2a` is `T1 = T5` at
`b = 2w + a/2` (I verified each of the six other pairings is excluded by `b < 4w`,
`a >= 0`, or by `T5` exceeding), and then `S1 = 6w` is the unique top of `K_1`.
(iii) partners of `T2` at exactly `2w + 2a`: `T1` iff `a = 2w`, `T4` iff `a = 0`,
`T5` iff `b = w + a`; `T3`, `T6`, `T7` impossible. (iii-1) and (iii-2) give unique
tops `S1`, `S4` in `K_1` regardless of further partners. (iii-3) `beta^2 = alpha^2`,
then `S5 = (3/4) a_1 r` of degree `w + 2a` with nonzero leading coefficient needs a
partner among `S1 (6w), S4 (4w), S8 (2w)` (`S2, S3, S6, S7` are strictly smaller at
the relevant `a`); the three sub-cases give `a = 5w/2, 3w/2, w/2` with
`(3/4) alpha beta = -C_m c_m`. The `K_3` top coefficients `(35/128) c_5`, `(5/16) c_3`,
`(3/8) c_1` at degree `(m+3) w` are correct (I listed all twelve monomial degrees
of `K_3` at each `(a,b)`; all others are strictly smaller). `deg(K_1 a_2') <= 2w - 1 <
(m+3) w - 1`, so `deg rho = (m+3) w - 1`. Parity: `a = m w/2 in Z` with `m` odd and
`2w in Z` force `4 | 2w`. PASS.

**3.3 Certificate replay and independent brute force.** `newton46.sage` replays in
1.3 s: 62 candidate `(a,b)` points, 14 survivors, exactly the three types
`(5/2, 7/2)`, `(3/2, 5/2)`, `(1/2, 3/2)` with `d3 = 8, 6, 4`, `K3top` a unit, and
leading relations `al^2 - be^2`, `al be + (5/12) c5` resp. `+ (1/2) c3`, `+ (2/3) c1`
(i.e. `(3/4) alpha beta = -C_m c_m`). Coverage audit of the script: it needs a
`K_2` tie always (`T2` is present once `a_1 != 0`, so `K_2`'s top degree is positive)
and a `K_1` tie unless `K_1`'s top degree is `<= 0`, which happens only at `(a,b) =
(0,0)` or `(0, r=0)` with `c_5 = c_3 = c_1 = 0`; both are in its safety set. Parallel
distinct tie lines have no common point; identical lines are sampled generically
and their special points are intersections with other tie lines, which are
enumerated. `a_1 = 0` is not in the script (hand case (i)). Independently
(part `N` of my script, 19 s), I brute-forced ALL integer degree data `2w = 1..10`,
`a in [0,3w)` or `a_1 = 0`, `b in [0,4w)` or `r = 0`, all 16 zero patterns, by
substituting the monomials `q = u^(2w)`, `a_1 = al u^a`, `r = be u^b` and solving the
top-coefficient equations with saturation: survivors with `deg K_3 > 0` occur only
for `2w in {4, 8}` and are exactly `(a,b) = (mw/2, (m+2)w/2)`, `m in {5,3,1}`, with
`deg K_3 = (m+3) w` and unit top coefficient; the 40 other survivors all have
`a_1 = 0` and `K_3` constant (hand case (i)). Exact full boxes (part `W`, no
leading-order reduction, all lower coefficients free): `w = 1/2` (9 unknowns) and
`w = 1` (13 unknowns): every `u`-coefficient of `rho = -4K_3' - K_1 a_2'` lies in
`sqrt(I)` of the constancy ideal, i.e. `rho = 0` on the whole variety. This is the
parity claim by an independent route. (`w = 3/2`, 18 unknowns, did not finish in
480 s; no claim.)

**3.4 Cluster geometry (N.1)-(N.2).** Top face of `A - X_0` is `(Z^2 + u^(2w))^2` for
every `X_0` (weight `0 < 4W`), so Newton-Puiseux gives two roots `~ i u^w` and two
`~ -i u^w`; cross-cluster differences have degree exactly `w`, so `deg A_Z(Z_i) = 2w +
deg(Z_i - Z_(i')) < 3w` (N.1) for every `X_0`. Finer: `G(Z_j)^2 = X_0 - a_1 Z_j - r`,
and by Lemma N `a_1 Z_1 + r = (i alpha + beta) u^(a+w)(1 + o(1))` with `i alpha + beta
!= 0` (`beta = ± alpha`, `alpha != 0`), `a + w > 0 = deg X_0`, so `deg G(Z_j) = nu :=
(a+w)/2 = (m+2)w/4` for all four roots and every `X_0`. `G(Z_1) + G(Z_2) =
-a_1/(Z_1 + Z_2)` (division by `Z_1 - Z_2 != 0` by squarefreeness) has degree
`a - w < nu` iff `a < 3w`: true. So `deg(G(Z_1) - G(Z_2)) = nu`, `deg(Z_1 - Z_2) = nu -
w` (negative for `m = 1`, fine), `deg A_Z(Z_i) = nu + w = (m+6) w/4`, `deg_u Disc = (m+6)
w`. Lemma D (a): `(m+3) w - 1 - (m+6) w/4 = 3(m+2) w/4 - 1 >= 9w/4 - 1 > -1`. PASS.

## 4. Theorem 46 assembly, Case F, `(6,4)`

Case F (`J(A_0,B_0) != 0`): the cubic packet's 2.4-2.5 transfer verbatim with
`3W -> 4W`: `J(A_0,B_0)` is the top weight component of `rho(u)`, hence a monomial
`rho_top u^(deg rho)`, nonvanishing off `u = 0`; the weighted-cone argument gives no
common zero of `A_0, B_0` with `u_0 != 0`, so `Res_Z(A_0,B_0) = rho_res u^(24w)`,
`rho_res in C^*`; isobarity (`wt X = 4W`, `wt Y = 6W`, all terms of `Res_Z(A-X,B-Y)`
of weight `<= 24W`, `u^(24w)` only in the top component with coefficient
`rho_res`) gives a constant leading `u`-coefficient. Whether Case F is nonempty is
irrelevant. Case S: Lemma E (`d = 4`, depressed) gives constants `c_k` with `K_1, K_2
in C` and `rho = -4K_3' - K_1 a_2'`; Lemma N gives `m`, `deg rho`; (N.1)-(N.2) give
Lemma D's (a),(b) for every `X_0`; Lemma D and Lemma R conclude. All normalizations
(depression, `b_6 = 1`, `u -> lambda u`) preserve `C[A,B]` up to the corresponding
automorphism of `C[Z,u]`, `J in C[u]\{0}`, and integrality. The hypothesis "at least
one leading coefficient constant" gives both by Fact 0 (`[Z^(N+d-1)] J = d a_d b_N' -
N a_d' b_N`), symmetric in the two roles. `(6,4)`: apply the `(4,6)` statement to
`(B, A)`; `J(B,A) = -rho`, `C[B,A] = C[A,B]`. There is nothing else to check; the
mutation (M4) confirms it on the explicit pair. PASS.

## 5. The explicit pair (part `P` of my script)

`A = Z^4 + (2u^4 - 4u) Z^2 - u^3 Z + u^8 - 3u^5 + 2u^2` (equal to the stated `A`), `B =
[A^(3/2)]_+ + 2 [A^(3/4)]_+` built by my own Laurent code (not from the closed form):
`B = Z^6 + 3u^4 Z^4 - 6u Z^4 + 2Z^3 - (3/2) u^3 Z^3 + 3u^8 Z^2 - (21/2) u^5 Z^2 + 9u^2 Z^2
- (3/2) u^7 Z + 6u^4 Z - 6u Z + u^12 - (9/2) u^9 + (51/8) u^6 - (7/2) u^3`.
- `J(A,B) = -(3/4) u^2 (u^3 - 2)(40u^6 - 61u^3 + 16)` exactly; `deg_Z J = 0`, `deg_u J = 11`.
- Lemma E data: `K_1 = 0`, `K_2 = 0`, `deg K_3 = 12`, `-4K_3' - K_1 a_2' = J`.
- `Res_Z(A - X, B - Y)` (Sage univariate resultant over `Q[u,X,Y]`): `u`-degree 30,
  leading `u`-coefficient `1/2`. `Disc_Z(A - X)`: `u`-degree 18, leading coefficient
  512. These match the candidate's `candidate46.sage` receipt and the formulas
  `3(m+2)w = 30`, `(m+6)w = 18`, `(m+3)w - 1 = 11` with `m = 3, w = 2`.
- **Direct integrality certificate.** Substituting `X = A(Z,u)`, `Y = B(Z,u)` into
  `Res` gives `Res(A,B,u) = 0` identically in `Q[Z,u]`. Hence `2 Res(X,Y,u)` is a
  monic degree-30 polynomial in `u` over `C[X,Y]` vanishing at `(A,B,u)`: `u` is
  integral over `C[A,B]`. This uses no part of Lemmas R/B/D.
- Groebner elimination of `Z` from `(A - X, B - Y)` (lex, Singular) did not finish
  within 480 s (part `G`); no claim from it. The substitution certificate above is
  the independent method and is complete.
- Family member `lambda = 3, c_2 = 5` (part `M6`): `J in C[u]`, `deg J = 11`, `Res`
  `u`-degree 30 with leading coefficient `729/2 in C^*`, `K_1 = -45 = -lambda^2 c_2`,
  `rho = -4K_3' - K_1 a_2' = J` while `-4K_3' != J`: the `K_1 a_2'` term is load-bearing
  in the formula exactly as the candidate says.

## 6. Mutations (part `M`)

- (M1) `(H^2, H^3)`, `H = Z^2 + u^2`: `J = 0`; `Res` has `u`-degree 0 with a
  nonconstant leading coefficient (`u` not integral). Excluded by `rho != 0`, which
  enters through Lemma N (i) and through Lemma B's simple-root argument.
- (M2) same `A`, `c_3 = 0` (so `K_2` nonconstant): `J` has `Z`-degree 2 (`J not in
  C[u]`), yet `Res` still has constant leading coefficient. The theorem's hypothesis
  is sufficient, not necessary; no claim of the candidate is contradicted.
- (M3) `A = u Z^4 + Z`, `B = Z^6`: nonconstant leading coefficient, `J not in C[u]`,
  `Res` leading coefficient nonconstant. Outside scope, as the candidate states
  (Fact 0 and the polynomial depression fail).
- (M4) `(B, A)`: `J = -rho`, same `Res` degree and leading coefficient `1/2`.
- Parity: the exact `w = 1/2, 1` boxes (section 3.3) show no pair with `w` odd or
  half-integral at those `w`, consistent with `w in 2Z`.

## 7. Applicability reading (candidate section 0)

What the reviewed sources actually say. Theorem RL (`8440220c`, section 3) and its
review (`a8d7c4a4`, "RL and the q>1 subfield issue") use of the chart theorem only
the conclusion "`u` integral over `C[A,B] subset theta(C[x,y])`", then `u^q =
theta(1/x) in Frac`, normality, contradiction. So any theorem with that conclusion
composes with RL; Theorem 46 in place of CI is a trivial (author-level) substitution
with no new mathematics. The review of R1 Part A / ONE-PRIME Corollary 2
(`fb0ee7cd`) states the forward chain: `X u M_j` affine (BGV Cor. 11.4(2)); if smooth,
A.1-A.3 give `theta_j` with `beta_j` of arbitrary degree (S1) and `n_j = q_j + e_j`,
`P, Q in O(X u M_j)`, polynomial `A_j, B_j` with `J = -q_j kappa u^(e_j - 1)`; residue
degree affects only birationality of `Pi_j(c,0)` onto `C_j`, not (J)/(R); and `e_j >= 2`
(S2) is not supplied per prime for reducible support. The candidate's two claims,
"(S1) is a restatement" and "(S2) is not needed because `e_j = 1` gives `J = -q_j kappa`,
still in `C[u]\{0}`", are both correct readings of that review. Theorem 46 assumes
nothing about `beta_j`, `q_j`, `e_j`.

What the candidate under-states. `06-coverage-refresh` section 7 (`86f5393c`)
records the entrance as (E0) `Y_j` affine [BGV import], (E1) `Y_j` smooth along `M_j`
[hypothesis], (E2) derived, (E3) residue degree one [status not recorded], (E4)
BGV adapted coordinates / `A^1`-fibration [author adapter], and lists all excluded
chart classes as "conditional on (E0)-(E4) for that prime". The sibling review of
`CHART-nonconstant-leading` (`99238c01`, Cor. 4.1) requires that this
"conditionality must travel with the corollary". The candidate's section 0 names
smoothness of `X u M_j` and the constant-`lc_c` normalization as the open entrance
conditions and calls the rest "no new mathematics", but does not name (E0)/(E4) as
author-level imports; its sentence "what remains open per prime is only nonconstant
`lc_c(A_j)`, bidegrees not yet covered, and singular `X u M_j`" omits the entrance
adapters. Its section 6 SCOPE paragraph does say "the chart entrance ... is consumed
at its own author/review level", which is the correct hedge. Verdict: the reading is
correct as a conditional per-prime statement ("for each missing prime `M_j` at which
the entrance (E0)-(E4) holds and the depressed chart pair has constant leading
coefficient and bidegree `(4,6)` or `(6,4)`, RL excludes the Keller map"), and the
headline "the chart theorems constrain every missing prime" must be read with that
conditionality. No Keller member is excluded unconditionally by this packet.

Intrinsic meaning of the constant-leading hypothesis (from `06` section 7): `lc_c
A_j = u^(n a) P_a(u^(-q))` is constant iff `P_a(x)` is a single monomial of exact
degree `n a/q` (`q | n a`). This is a genuine restriction on the source; the
candidate correctly leaves nonconstant `lc_c` to `CHART-nonconstant-leading`
(coprime case) and open for `gcd >= 2`.

## 8. Novelty

NOVELTY-UNRESOLVED. Lemma E is the expansion of `B` in powers of `A^(1/d)` (the
Abhyankar-Moh approximate-root technique) and Lemma N is a Newton-polygon analysis
of the second characteristic exponent; the candidate itself flags `AM73-DEF`,
`AM73-APPROXROOT-DEF`, `MOH75-POWER` and did not read the PDFs. I did not read the
primary sources either; correctness and novelty are independent, and only the
former is certified here.

## First bad bridge

None in the load-bearing chain of Theorem 46. The only incorrect sentence in the
packet is in Lemma E's general-`d` restatement: "the constancy of `ct_(-1), ...,
ct_(-(d-2))` is equivalent (triangularly) to the constancy of `K_1, ..., K_(d-2)`"
(section 2 of `02-result.md`). Exact repair: the equivalence holds iff the transition
coefficients `e_(i,j) = [Z^(-j)] A^(-i/d)` with `i < j <= d-2` are constants; for
depressed `A` this is automatic for `d <= 4` (`e_(1,2) = 0`) and fails for `d >= 5`
(`e_(1,3) = -a_(d-2)/d`). The correct general condition is "`ct_(-j) in C` for `j = 1,
..., d-2`", equivalently `K_j + sum_(i<j) ct_(-i) e_(i,j) in C` with `ct_(-i)` defined
recursively. Theorem 46 uses only `d = 4` after depression, where the statement is
correct, and its section 3 also assumes depression for the `rho` formula (the
formula `J = -4K_3' - K_1 a_2'` needs `a_3 = 0`; the text of section 2 does not say
so). Consumers of Lemma E for the next bidegrees (`(6,8), (6,9), (6,10), (8,12)`)
must use the `ct`-form; the `d = 4` bidegree `(4,10)` is unaffected.

Two non-blocking remarks: (1) Lemma D's hypothesis (b) follows from (a) (section
2.3), so the proof can be shortened; (2) the packet's `t4_reduced.sage 5` timeout and
the `w >= 4` non-enumeration are correctly recorded as no-claims and are not needed.

## Exact scope boundary and non-claims

Certified (independent PASS at exact scope): for `A, B in C[u][Z]` with `Z`-degrees
`(4,6)` or `(6,4)`, at least one leading `Z`-coefficient in `C^*`, and `J(A,B) in
C[u]\{0}` (any degree, any `deg_u`, `J` constant allowed), `u` is integral over
`C[A,B]`; in Case S the degrees `deg rho = (m+3)w - 1`, `deg_u Res = 3(m+2)w`,
`deg_u Disc(A - X_0) = (m+6)w` for every `X_0`, `w in 2Z_(>0)`, `m in {5,3,1}`. The
`(4,6)` class is nonempty (explicit pair, integrality directly certified).

Not certified / not claimed: nonconstant leading coefficients; any bidegree other
than `(4,6)`, `(6,4)`; Lemma E's `K_j`-form for `d >= 5` (false as stated); the
existence of a `(4,6)` pair with monomial `J` (open, not needed by RL); the chart
entrance (E0)-(E4) for any actual Keller map (author-level imports/adapters; (E3)'s
load-bearing status unrecorded); singular `X u M_j`; exclusion of any Keller member;
novelty; the `w = 3/2` box and the Groebner elimination (timed out, no claim).
Composition with RL is a per-prime conditional exclusion at the evidence class of
its weakest input, which is the entrance, not Theorem 46.

## Reopening condition

Reopen if: (a) any blob in the Frozen inputs table changes in a load-bearing place
(Lemma E `d = 4` statement, Lemma N, sections 3-4 of `02-result.md`, the cubic
packet's 2.1/2.3-2.5, RL section 3); (b) a pair with `Z`-degrees `(4,6)`, one constant
leading coefficient and `J in C[u]\{0}` is exhibited with nonconstant leading
`u`-coefficient of `Res_Z(A-X, B-Y)` (would refute the theorem; my Lemma N brute
force and boxes say none exists for `2w <= 10` resp. `w <= 1`); (c) the K-form of
Lemma E is used for `d >= 5` without the `ct`-repair; (d) the applicability sentence
is promoted without the (E0)-(E4) conditionality.

## Receipt

`review-fable-theorem46-20260922-receipt.txt` (this directory): full stdout of
`sage check_review46_20260922.sage all` (parts K, N, W, P, M, E5) with timings, plus
the replays of `k_formulas.sage`, `newton46.sage`, and the timeouts of parts `W3`
and `G`.
