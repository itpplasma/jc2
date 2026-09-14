# H2(ii) general-m endgame: the exact depression identity and the tied-coefficient
# nonvanishing, for every m

14 September 2026 (Sonnet, packet h2ii-general-m-endgame). Reviewed 14 September
(GPT Luna, log `controller-uniform/reviews/h2ii-sonnet.md`): FAIL for the terminal
claim (the section 4 "global part" dominance sentence is unsupported for general m);
Lemma 1 with its corollary and Lemma 2 accepted as PROVED IN FULL. Superseded by
`h2ii-general-m-endgame-opus-20260914.md`. **OPEN: two of the four
named sub-gaps are closed in full generality (every m>=3, every n), the other two
are not attempted here; the terminal claim (residual emptiness for every m,n) is
NOT proved.** Checker `check_h2ii_general_m_endgame.py`, 31 exact SymPy blocks,
3.7 s. Read against `chris@57d2b61` (worktree HEAD at packet issue).

## Working packet

```
TERMINAL CLAIM: for every m>=3 and every n>m coprime to m, under r-collapse
  (deg_r F=m in the shifted d=4 chart), the residual system
  I_1'=b, I_2'=a, I_j'=0 (3<=j<=m-1), with G=sum_k c_k[F^(k/m)]_+, has no
  solution with kappa!=0.
ESTABLISHED: the shifted-chart setting and r-collapse consequences (a)-(c) of
  s-coordinate-reduction.md section 1; the s-coordinate reduction to m-1 rows
  (section 2) and the row formula (section 2, "Lemma (residual rows)"); the
  all-m triple-root necessity M=-(w-alpha)^3 of finite-moment-coordinates-all-m.md
  section 3 (given r-collapse, independent of the high-row normal form); the
  m=3 model being generalized, m3-weighted-collapse-and-pole-endgame.md
  section 4 (pole case split, finite no-gap lemma) and section 5 (n=4 equality
  endgame) -- used only as the pattern to generalize, not assumed for m>=4.
FIRST GAP: item (4) of the packet -- bounding ord_v(F_j/M^j) (j=0,...,m-2)
  from corner-degree data for general m (the general-m analogue of "R has pole
  order at most three" in m3-weighted-collapse-and-pole-endgame.md section 4),
  which fixes the domination threshold between the two branches of Lemma 3
  below, and completing the T0-regular branch (Branch B): both open, named
  precisely in "First gap" below.
FALSIFIER: an explicit solution at leading pole order for some (m,n) in
  {(4,5),(4,7),(5,6),(5,7)}; a vanishing g_k in the range checked; the
  hostile controls.
FORBIDDEN INFERENCES: "nonzero in every case checked" is not a proof (Lemma 2
  below is a genuine closed-form/induction proof for every n, not a scan);
  truncating tails without the leading-form bound (Lemma 1 below is an EXACT
  algebraic identity, not a leading-order truncation); using r-collapse for
  m>=4 as a proved fact (it is not used here at all: Lemma 1 needs only
  deg_r F=m, F_m=M^m, the definition of T0, which are consequences of
  r-collapse already recorded in s-coordinate-reduction.md, not a re-proof of
  r-collapse); any Laurent-in-s step (F stays a polynomial in s throughout).
CHECK: (a) SymPy at (m,n) in {(4,5),(4,7),(5,6)} plus others, from the
  definitions, no vanishing found (done, see checker P1, P3, P4); (b) prove
  the tied-coefficient nonvanishing for all n and all m (done here, Lemma 2,
  full generality, not just m=3); (c) general pole bookkeeping (not done,
  named as the first gap); (d) hostile controls (done, "Controls" below).
```

## 1. What is proved here and what is not

Two of the packet's four named sub-gaps are closed completely:

- **Lemma 1** (item 1): the local polynomial `1 + sum_j D_j u^(m-j)` has EXACT
  leading part `(1-phi u)^(m-1)(1+(m-1)phi u)` with `phi = T0`, for every
  `m>=3` -- not an asymptotic statement, an exact algebraic identity with an
  explicit, fully bounded correction term.
- **Lemma 2** (item 3): the tied coefficients `g_(n+1),...,g_(n+m-1)` of
  `(1-u)^((m-1)n/m)(1+(m-1)u)^(n/m)` are nonzero for EVERY `m>=3` and EVERY
  `n>=1` (not just `n<400` at `m=3`, and not just `m=3`).

Neither closes the terminal claim. What is missing is item (4): a bound on
the pole orders of the "other" rational pieces `R_j = F_j/M^j`
(`j=0,...,m-2`) at `v=0` from the corner's degree data, which is what turns
Lemma 1+2 into a contradiction (Branch A below), and a general-`m` version of
the `T0`-regular branch (Branch B), where the `m=3` note needed a second,
structurally different argument (its section 5, the `n=4` equality case).
Both are stated precisely in "First gap".

## 2. Lemma 1: the exact depression identity

**Setting** (s-coordinate-reduction.md section 1, established): `F = sum_{k=0}^m
F_k(w) r^k`, `F_m = M^m`, `T0 = F_{m-1}/(m M^{m-1})`, `s = M r + T0`, and `F`,
written in `s`, is `F = s^m + sum_{j=0}^{m-2} D_j(w) s^j` (the `s^{m-1}`
coefficient vanishes by the choice of `T0`; this is why `T0` is defined that
way, and is not re-derived here).

**Lemma 1.** For `j = 0,...,m-2`,

    D_j = [s^j] (s-T0)^(m-1) (s+(m-1) T0)  +  sum_{k=j}^{m-2} C(k,j) (F_k/M^k) (-T0)^(k-j).

*Proof.* Substitute `r = (s-T0)/M` into `F = sum_k F_k r^k` and collect powers
of `s` by the binomial theorem:

    [s^j] F = sum_{k=j}^m F_k C(k,j) (-T0/M)^(k-j) / M^j
            = sum_{k=j}^m (F_k/M^k) C(k,j) (-T0)^(k-j).                      (*)

Split the sum at `k=m-1,m`. Using `F_m=M^m` (so `F_m/M^m=1`) and
`F_{m-1}=m M^{m-1} T0` (so `F_{m-1}/M^{m-1}=m T0`), the `k=m-1,m` part of (*) is

    C(m,j)(-T0)^(m-j) + m T0 C(m-1,j)(-T0)^(m-1-j) = [s^j] (s-T0)^m + m T0 [s^j](s-T0)^{m-1}
      = [s^j] [(s-T0)^{m-1}((s-T0)+mT0)] = [s^j] (s-T0)^{m-1}(s+(m-1)T0),

by the elementary identity `mT0(s-T0)^{m-1} = ((s-T0)+mT0-(s-T0))(s-T0)^{m-1}`,
i.e. `(s-T0)^m + mT0(s-T0)^{m-1} = (s-T0)^{m-1}(s-T0+mT0)`. The `k=0,...,m-2`
part of (*) is exactly the stated correction sum. QED.

This is also the elementary "depression of a two-term polynomial" fact: a
polynomial with only its top two coefficients present, `r^{m-1}(Mr+mT0)`,
has roots `0` (multiplicity `m-1`) and `-mT0/M`; translating by the mean
`-T0/M` (the depression `s=Mr+T0`) sends these to `T0` (multiplicity `m-1`)
and `-(m-1)T0`, giving exactly `(s-T0)^{m-1}(s+(m-1)T0)`.

**Checked** (checker P1, independent oracle: direct substitution vs. the
closed formula, generic symbolic `F_0,...,F_{m-2}`, `M`, `T0`): `m=4,5,6`.
Hand-verified against the note's own `m=3` formulas `D_1=b=R-3T0^2`,
`D_0=c=F_0-T0 R+2T0^3` (`m3-weighted-collapse-and-pole-endgame.md` section 4):
substituting `T0` for the note's `T` reproduces both exactly.

**Corollary (main-term coefficient, item 2, local part).** `[s^j](s-phi)^(m-1)
(s+(m-1)phi) = -m(m-1-j)/(m-j) C(m-1,j) (-phi)^(m-j)`, manifestly nonzero for
`phi!=0` and every `j=0,...,m-2` (since `1<=m-1-j`, `2<=m-j`, `C(m-1,j)!=0`
there). Checked, checker P2, `m=3,...,10`. So whenever `T0`'s own pole
dominates every `R_j=F_j/M^j` (`j<=m-2`) in the weighted sense `ord(R_j) <
(m-j) ord(T0)`, the leading pole part of every `D_j` is the corresponding
term above with `phi` = the leading singular part of `T0`, and it is never
accidentally zero: the vanishing needed for a contradiction below can only
come from the tail coefficients `g_k`, never from this local coefficient.

## 3. Lemma 2: the tied coefficients are nonzero for every m and n

Write `A=(m-1)n/m`, `B=n/m` (`A+B=n`), `Phi(u)=(1-u)^A(1+(m-1)u)^B = sum_k
g_k u^k`. Since `gcd(m,n)=1` and `m>=2`, neither `A` nor `B` is an integer
(`n/m` integer forces `m|n`, and with `gcd(m,n)=1` this forces `m=1`).

**Step 1: the depressed ODE.** `Phi'/Phi = -A/(1-u) + (m-1)B/(1+(m-1)u)`, so

    (1-u)(1+(m-1)u) Phi'(u) = [(m-1)B - A - (m-1)n u] Phi(u).

Since `(m-1)B = (m-1)n/m = A` identically, the constant term vanishes:

    (1-u)(1+(m-1)u) Phi'(u) = -(m-1) n u Phi(u).                             (dagger)

**Step 2: the 3-term recurrence.** Expanding (dagger) in powers of `u` gives

    (k+1) g_(k+1) = -(m-2) k g_k + (m-1)(k-1-n) g_(k-1),   g_0=1, g_1=0.      (rec)

(`g_1=0` because `[u^1]Phi = -A+(m-1)B = 0`, the same identity `A=(m-1)B`.)
At `m=3` this is exactly `(k+1)g_(k+1) = -k g_k + (2k-2-2n) g_(k-1)`, the
recurrence of `s-coordinate-reduction.md` section 6 -- (rec) is its
`m`-generalization, derived from the ODE, not guessed. Checked against direct
`sympy.series` expansion of `Phi(u)` (independent oracle) at `(m,n)` including
the packet's falsifier pairs `(4,5),(4,7),(5,6),(5,7)` and several others
(checker P3): every coefficient to order `n+m` matches.

**Step 3: the tied range in closed form.** Write `g_(n+r) = C(B,n+1) m^(n+1)
h_r(n)` for `r>=1` (`C(.,.)` the generalized binomial coefficient). Setting
`k=n+r-1` in (rec) and dividing by the common factor `C(B,n+1)m^(n+1)` gives

    h_1 = 1,   h_2 = (n+1)(2-m)/(n+2),
    (n+r) h_r = -(m-2)(n+r-1) h_(r-1) + (m-1)(r-2) h_(r-2)   (r>=3).          (rec-h)

Checked (checker P4) against the closed hypergeometric sum
`h_r = sum_{N=1}^r C(B,n+N) m^N C(r-1,r-N) / C(B,n+1)`, obtained by expanding
`Phi(u) = (1-u)^n (1+mu/(1-u))^B` and extracting only the finitely many terms
that survive at `k=n+r` (the rest vanish because `C(n-j,n+r-j)=0` for
`0<=j<=n`, `r>=1`, an ordinary binomial choosing more than available); at
`m,n` in the pairs listed in the checker, matches `g_(n+r)` from Step 2
directly, for every `r=1,...,m-1`.

**Lemma 2.** `(-1)^(r-1) h_r(n) > 0` for every `r>=1`, every `m>=3`, every
real `n>0`. Hence `g_(n+1),...,g_(n+m-1)` are all nonzero, for every `m>=3`
and every `n>=1` (no coprimality needed for THIS step; combined with `C(B,
n+1)!=0` from `gcd(m,n)=1`, `m>=2`, above, the full tied coefficient is
nonzero).

*Proof, by strong induction on `r` using (rec-h).* Base cases: `h_1=1>0`.
`h_2=(n+1)(2-m)/(n+2)`, and `(-1)^1 h_2 = (m-2)(n+1)/(n+2) > 0` for `m>=3`,
`n>0`. Inductive step, `r>=3`: assume `(-1)^(r-2) h_(r-2) > 0` and
`(-1)^(r-3) h_(r-1) > 0` -- write `sigma_k = (-1)^(k-1)`, so the hypotheses
are `sigma_(r-1) h_(r-1) > 0` and `sigma_(r-2) h_(r-2) > 0`, and `sigma_r =
-sigma_(r-1) = sigma_(r-2)`. Multiply (rec-h) by `sigma_r`:

    (n+r) sigma_r h_r = (m-2)(n+r-1) [sigma_(r-1) h_(r-1)] + (m-1)(r-2) [sigma_(r-2) h_(r-2)].

For `m>=3`, `n>0`, `r>=3`: `(m-2)(n+r-1)>0` and `(m-1)(r-2)>0`, and both
bracketed quantities are `>0` by the induction hypotheses, so the right side
is a sum of two strictly positive terms; since `n+r>0`, `sigma_r h_r>0`. QED.

Checked two ways (checker P4-general): (i) the recursion (rec-h) reproduces
the direct hypergeometric sum for `m=3,...,8`, several `n`; (ii) for every
`m=3,...,14` and `r=1,...,m-1`, the polynomial `(-1)^(r-1) h_r(n) (n+r)` is
computed symbolically in `n` and its coefficient list (as a polynomial in
`n`, denominator cleared) is nonnegative and not identically zero -- this is
the induction's conclusion re-derived independently by direct symbolic
expansion at each `(m,r)`, not merely a numeric scan over `n`. The two match.

**Falsifier outcome.** None triggered: no vanishing `g_k` was found at
`(4,5),(4,7),(5,6),(5,7)` (predicted before running, checker P4/P5) or at any
of the other `(m,n)` in the checker, consistent with Lemma 2's unconditional
proof.

## 4. What this buys: Branch A of the case split, and item 2

The packet's item (2) ("which tail coefficient carries the dominant pole and
why no cancellation") splits into a local part and a global part.

**Local part (answered).** Corollary of Lemma 1 above: the coefficient of
`s^j` in the local model is never itself zero; only the tail coefficients
`t_l` (equivalently `g_k`) could vanish, and Lemma 2 shows they do not, for
the top mode `c_n[F^(n/m)]_+` alone, at the range `l=1,...,m-1` that matters.

**Global part, across modes `c_k` (`k<n`), (sketched, not new).** In the
actual cascade `G = sum_k c_k [F^(k/m)]_+`, each mode `c_k [F^{k/m}]_+`
contributes to `t_l` a term of the shape `phi_0^(k+l) g_(k+l) v^{-(k+l)
kappa_T}` (`kappa_T` the `v`-weight of `T0`'s pole, `phi_0` its leading
coefficient), by the same computation as `s-coordinate-reduction.md` section
6 (`m=3`) generalized verbatim: the exponent `(k+l)kappa_T` is strictly
increasing in `k`, so the top mode `k=n` strictly dominates every `k<n`,
independent of `m`. This is elementary once Lemma 1/2 supply the `m`-general
local model; it is not claimed as new.

**Branch A (T0 pole-dominant), the mechanism this proves.** IF `ord_v(T0) =
kappa_T >= 1` and this dominates every `R_j=F_j/M^j` (`j=0,...,m-2`) in the
sense `ord_v(R_j) < (m-j) kappa_T`, THEN by Lemma 1 the leading pole order of
`D_j` is exactly `(m-j)kappa_T` with the nonzero coefficient of the
Corollary, and by Lemma 2 and the global part above, the leading pole of each
tail row `l=1,...,m-1` (from the dominant top mode) is `(n+l)kappa_T` with a
nonzero coefficient. If this exceeds the fixed bound coming from the row's
right-hand side (`kappa/M^2`-type terms, `m`-independent in shape, `w`-power
bounded by the corner data), EVERY one of the `m-1` leading coefficients must
vanish for a solution to exist -- but by Lemma 2 none of them can, for any
`n`. This is exactly the `m=3` mechanism of
`m3-weighted-collapse-and-pole-endgame.md` section 4 ("For `n>=5` the highest
mode's first two leading local tail orders `n+1,n+2` exceed the bounds `5,6`
... the no-gap lemma ... forces `b_2=c_3=0`, contradiction") with its
two rows and its bound `5,6` replaced by `m-1` rows and an as-yet-unbounded
right-hand side. This reduces the pole comparison from the specific "`5`,
`6`, `k(3-b0)+1` vs `9-b0`" bookkeeping of the audited proofs to a single
inequality, `(n+1)kappa_T > (\text{bound})`, which holds for all but finitely
many `n` once the bound is fixed and `kappa_T>=1` -- but the bound itself,
and the range of `kappa_T` for which "T0 pole-dominant" even holds, both
depend on `ord_v(R_j)`, which is not computed here for general `m`.

## 5. First gap

The pole-order bound on `R_j = F_j/M^j` (`j=0,...,m-2`) at `v=0`, for
general `m`, is not established here. At `m=3` this bound (`ord(R)<=3` for
`R=F_1/M`) comes from the corner's degree data (not re-derived in
`m3-weighted-collapse-and-pole-endgame.md` section 4 either -- it cites the
"finite w-depth" of the descended chart, R3 of `PLAN.md` section 1, and the
explicit 57-coefficient parameterization of `chart-system-m3-reduction.md`,
neither of which is in this packet's reading list). Without the general-`m`
analogue, Branch A above cannot be turned into a finished contradiction: the
threshold separating "`T0` pole-dominant" from "`T0` regular" is unknown, and
so is the fixed bound each `D_j`'s leading pole must be compared against.

Second, even granting that bound, Branch B (`T0` regular, i.e. `ord_v(T0)`
too small to dominate) is not attempted here at all. At `m=3` this branch
needed a second, structurally different argument (`m3-weighted-collapse-and-
pole-endgame.md` section 4, "If `T` is regular...", using the pole order of
`R` itself rather than `T0`), and its hardest sub-case (`n=4`) needed a full
extra completion-and-invariant argument (section 5, the `I_1,I_2` invariants
and the final Bezout certificate `E(X)`, `P(X)`). Nothing here suggests this
generalizes cheaply; Lemma 1 (which is unconditional in `T0` and the `R_j`)
is exactly the tool that would be needed to attempt it, but the attempt is
not made.

Third, item (2)'s global part above is asserted by direct analogy with the
audited `m=3` computation, not reverified symbolically for `m>=4` in this
packet; it is elementary (a strict monotonicity of an exponent linear in
`k`) but is recorded here as a gap, not a proved step, since it was not run
through SymPy independently of the `m=3` note.

So: FIRST GAP = the pole-order bound on `R_0,...,R_{m-2}` for general `m`
(needed to fix Branch A's threshold and its comparison bound) and the entire
Branch B argument for `m>=4`; both open. The terminal claim is not decided
either way; nothing here contradicts it.

## 6. Controls

- **Abhyankar (weight-(1,0)) control**, mandatory per the preamble: `C = x^2
  y (y+1)^3`, `D = x y (y+1)`. Checked (checker P6): `J(C,D) = C` exactly --
  not a nonzero constant. Every claim in Lemmas 1-2 is stated for the actual
  chart, where `J_{r,w}(F,G) = -kappa(r+w)`, `kappa!=0` a genuine nonzero
  constant, so this control's Jacobian shape never satisfies the hypothesis
  and the control cannot be run through the mechanism as a counterexample to
  it. More to the point of the control's actual warning: Lemma 1 and Lemma 2
  never infer that a leading coefficient "is forced to be a perfect power"
  from tail-vanishing alone; Lemma 2's nonvanishing is a closed-form/
  induction fact about the fixed rational function `Phi(u)`, established
  without reference to any Jacobian identity, and the place where a
  power-forcing inference WOULD occur (the finite no-gap lemma of
  `m3-weighted-collapse-and-pole-endgame.md` section 4, reused unchanged in
  Branch A above) visibly needs `gcd(m,n)=1` (via `A`, `B` non-integer, Lemma
  2's opening line) and the specific right-hand side `kappa/M^2` coming from
  `J=-kappa(r+w)` and the top forms -- exactly the three ingredients the
  control's warning names as required.
- **Completion control `f+alpha w`.** Not applicable to this note's scope:
  Lemma 1 and 2 are statements about the depression of an abstract monic
  polynomial `F` in `r` (or the generating function `Phi`) and never use
  polynomial descent of `F,G` in `(x,y)` at all; there is no descent step
  here for the control to attack.
- **Automorphisms `P=x+y^n`, `Q=y+P^k`.** Same: no chart-level exclusion is
  claimed here, only the two general lemmas; nothing here asserts coverage of
  every counterexample, so this control has no step to falsify.

## 7. Verification and provenance

`check_h2ii_general_m_endgame.py`: 31 blocks, SymPy only, 3.7 s. P1 checks
Lemma 1 two ways (direct substitution vs. closed formula) for `m=4,5,6`
(`m=3` checked by hand against the audited note's own `b,c` formulas, see
section 2). P2 checks the Corollary for `m=3,...,10`. P3 checks the
recurrence (rec) against direct `sympy.series` for 9 `(m,n)` pairs including
all four falsifier pairs. P4/P5 checks the closed form for `g_(n+r)` against
the same series data, confirms no vanishing at any tested `(m,n,r)`, and
confirms `C(n/m,n+1)!=0`. The final P4-general block re-derives Lemma 2's
sign claim independently, symbolically in `n`, for `m=3,...,14`. P6 runs the
Abhyankar control. Nothing here imports from any other note's checker or
frozen data; every object is built from its own definition (substitution,
series expansion, or direct hypergeometric sum), per the packet's
independent-oracle requirement.

Upstream: `s-coordinate-reduction.md` (setting, `T0`, section 1-2),
`finite-moment-coordinates-all-m.md` (triple root, section 3),
`m3-weighted-collapse-and-pole-endgame.md` (the `m=3` model being
generalized, sections 4-5), `uniform-two-n-emptiness-author-proof.md` (the
`m=2` mechanism this whole family generalizes, section 5, skimmed per
packet). No claim of r-collapse for `m>=4`; no claim about H2(i); no claim of
B>20 or JC2.
