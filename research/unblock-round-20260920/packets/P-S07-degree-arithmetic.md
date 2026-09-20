# P-S07 — Degree arithmetic of a hypothetical JC2 counterexample

**Route:** executor for idea S07-degree-arithmetic (unblocking round, 20 September 2026).
**Author:** Opus executor, single pass, no repository writes.
**Status:** **PARTIAL.**
Lemma 1 is PROVED-HERE from the quoted Jelonek and Chau inputs. Lemma 4 and
Proposition 3 are conditional on the unreviewed escape/fibre inputs recorded
below. Section 4 is EXACT-COMPUTATION (no admissible degree shape is excluded).
Nothing here excludes a counterexample.

**What is new.** One exact inequality that is not in the repository's existing
degree ledger (`research/r18-literature-constraints/01-degree-constraints.md`,
which is purely about `(deg P, deg Q)` and never mentions `mu`):

> **mu <= K r s (K - M')**, hence **M' = sum_i m'_i <= K - 1** and
> **mu <= (1 - 1/K) · deg P · deg Q**.

This is Jelonek's bound with Chau's parametrization substituted for
`deg S_F`. It improves the Bezout ceiling `mu <= deg P deg Q` by the additive
amount `K r s = deg P deg Q / K`, i.e. by a factor `(K-1)/K <= 15/16`, and it
is an `s`-fold improvement over what Jelonek gives with the trivial input
`deg S_F >= 1`. It also caps Chau's normal-form exponent `M` (CHAU04-C1) by
`K - 1`, which the registry does not record.

**What it does NOT claim.**
- It does not exclude any degree shape. The exact enumeration of section 4
  finds the full system feasible for every admissible `(K,r,s)` with
  `deg Q <= 200`, and finds no lower bound on `mu` beyond `mu >= 2`.
- It is not a detector and not a reduction; it is a necessary numerical
  condition only.
- Novelty against the primary literature is **unverified**: Jelonek 1993 and
  Chau 2004 are both in the registry, and their combination is an obvious one.
  Treat "new" as "new in this repository"; verify at theorem level before any
  priority claim.
- The `mu`-level arithmetic is independent of, and weaker than, GGHV22-125.
  No prior-art collision with GGV/GGHV was found (section 6).

---

## 1. Notation and the inputs, with their status

`P,Q in C[x,y]`, `J(P,Q) = 1`, `F = (P,Q)`. All symbols as in
`00-framework.md` section 1. Additional abbreviations used throughout:

| symbol | meaning |
|---|---|
| `K` | `gcd(deg P, deg Q)` (the framework's `K`; the repository's `g` and `u+v`) |
| `r,s` | `deg P = K r`, `deg Q = K s`, `gcd(r,s)=1`, `r < s` |
| `mu` | `[L:K] = ` cardinality of the generic fibre of `F`. **Not a polynomial degree.** |
| `k` | number of irreducible components `h_i` of `S_F` |
| `m_i` | missing weight over `h_i` = `sum_{j over i} e_j f_j`; `d_i = mu - m_i` |
| `m'_i` | Chau exponent of `h_i` (from the **proper** parametrization) |
| `M'` | `sum_i m'_i` |
| `Sm` | `sum_i m_i` |
| `W` | `sum_i m_i m'_i` |
| `g_P, n_P` | genus and number of places at infinity of the generic fibre `{P=c}` |
| `g_Q, n_Q` | the same for the generic fibre of `Q` |
| `delta_P` | total delta invariant at infinity of the projective closure of `{P=c}` |

Inputs, with the status each carries **into** this packet:

| tag | statement | status |
|---|---|---|
| (H) | `K >= 16` | HEIT90-T223 / GGV17-B16, QUOTED-CHECKED in the registry |
| (ABH) | `K` is not 1, prime, or 4, when `r,s >= 2` | ABH94-T36, QUOTED-CHECKED, one parallel reader only |
| (GGV) | `K != 2p` for prime `p` | GGV17-B16, QUOTED-CHECKED |
| (GGHV) | `max(deg P, deg Q) >= 125` unless `(deg P, deg Q) = (72,108)` | GGHV22-125, QUOTED-CHECKED |
| (JEL) | `deg S_F <= (deg P deg Q - mu)/min(deg P, deg Q)` | JEL93-T15, QUOTED-CHECKED |
| (CHAU) | every component of `S_F` is properly parametrized by `xi -> (a xi^{m' r} + ..., b xi^{m' s} + ...)` | CHAU04-T1, QUOTED-CHECKED |
| (SUZ) | `chi(F_gen) = 1 - lambda_P` for a Keller `P` (no affine critical points) | Suzuki 1974 / Ha-Le 1984, **imported hypothesis**, bibliographic depth only |
| (FRI) | `g_P >= 2` and `g_Q >= 2` | FRIEDLAND99-C52, QUOTED-CHECKED, **scope: all fibres of `P` irreducible** (Kaliman reduction; the reduction's compatibility with the degree normalization is itself blocked, see `kaliman_irreducibility_is_free_inside_rns` in `proof-graph.yaml`) |
| (ESC) | `mu = chi(F_gen) + r W`, `mu = chi(F'_gen) + s W` | **(F) — UNREVIEWED**, `00-framework.md` section 3 |
| (FIB) | `d_C = chi(C) + E_C` | **(F) — UNREVIEWED** |
| (E2) | `Sm <= mu - 1` | R30_Y2 INDEPENDENT-PASS *with scope* (`E_j` disjoint smooth affine lines, `h_i^nu = A^1`) |
| (BEZ) | `mu <= deg P deg Q` | classical |

Everything below that uses (ESC)/(FIB) inherits their **(F)** status and is
therefore at best CONDITIONAL. The two statements marked PROVED-HERE
(Lemma 1 and Lemma 4) use **only** (JEL), (CHAU) and elementary algebra, so
they survive if (ESC) is refuted.

---

## 2. The assembled system

All variables are integers. For a hypothetical counterexample:

```
(S0)  K >= 16,  K composite,  K != 2p,   2 <= r < s,  gcd(r,s) = 1
(S1)  K s >= 125   or   (K r, K s) = (72, 108)                       (GGHV)
(S2)  mu >= 2
(S3)  mu <= K^2 r s                                                  (BEZ)
(S4)  1 <= M' <= K - 1   and   mu <= K r s (K - M')                  (JEL)+(CHAU)  [Lemma 1]
(S5)  Sm <= mu - 1,  m_i <= mu - 1                                   (E2)
(S6)  M' <= W <= M' (mu - 1)                                         from (S5), m_i >= 1
(S7)  r W = mu + 2 g_P - 2 + n_P                                     (ESC)+(FIB)+RH  [Lemma 2]
(S8)  s W = mu + 2 g_Q - 2 + n_Q                                     (ESC)+(FIB)+RH
(S9)  2 <= g_P <= (K r - 1)(K r - 2)/2,   2 <= n_P <= K r            genus formula + (FRI)
(S10) 2 <= g_Q <= (K s - 1)(K s - 2)/2,   2 <= n_Q <= K s
```

`(S0)` writes `r >= 2` because the standard reduction (`deg P | deg Q` allows
replacing `Q` by `Q - c P^{s}` and lowering `deg Q`, using the classical
common-power relation CHAU04-LEAD `P_top^s = const · Q_top^r`) applies to a
*minimal* counterexample. **Scope warning:** `r >= 2` and `s >= 2` are
minimality-quantified, not per-pair. (ABH) has the same scope requirement
(neither degree divides the other). `(S1)`, `(H)`, `(GGV)` are per-pair.

`(S9)` combines the plane-curve genus formula
`g_P = (Kr-1)(Kr-2)/2 - delta_P` with `delta_P >= 0` (upper bound), and (FRI)
(lower bound). It carries no information beyond those two bounds, because
`delta_P` is otherwise a free non-negative integer: for a plane curve with
two points at infinity of high multiplicity, `delta_P` can be anywhere in
`[0, (Kr-1)(Kr-2)/2 - 2]`. This is why `(S9)` turns out to be inert
(section 4, MUT-2).

---

## 3. Derived statements

### 3.1 Lemma 1 (PROVED-HERE, uses only (JEL) + (CHAU) + `mu >= 2`)

> Let `(P,Q)` be a polynomial Keller pair with `S_F` non-empty, `deg P = K r`,
> `deg Q = K s`, `gcd(r,s) = 1`, `r < s`. Let `h_1,...,h_k` be the components
> of `S_F` with Chau exponents `m'_i` taken from the **proper** (birational
> onto image) parametrizations, and `M' = sum_i m'_i`. Then
>
>     mu <= K r s (K - M'),    and in particular   M' <= K - 1,
>     deg S_F = s M' <= s (K - 1) = deg Q - s,
>     mu <= K r s (K - 1) = (1 - 1/K) · deg P · deg Q.

*Proof.* (CHAU) gives a parametrization `xi -> (p_i(xi), q_i(xi))` of `h_i`
with `deg p_i = m'_i r`, `deg q_i = m'_i s`. If that parametrization has
degree `nu > 1` onto `h_i`, factor it through the normalization: the proper
parametrization has coordinate degrees `(m'_i r/nu, m'_i s/nu)`, which is again
of Chau's form with the smaller integer `m'_i/nu`. Indeed, `nu` divides both
coordinate degrees and `gcd(r,s)=1`, so
`nu | gcd(m'_i r,m'_i s)=m'_i`; the normalized component is `A^1` by the
Chau input. Thus we may and do take `m'_i` proper. For a proper
parametrization, the degree of the image plane curve is the number of
preimages of a generic line `alpha u + beta v + gamma = 0`, i.e. the number of
roots of `alpha p_i + beta q_i + gamma`, which is `max(m'_i r, m'_i s) = m'_i s`
since `s > r`. Hence, `S_F` being reduced,

    deg S_F = sum_i deg h_i = s · sum_i m'_i = s M'.

(JEL) with `min(deg P, deg Q) = K r` gives
`s M' <= (K^2 r s - mu)/(K r)`. Multiplying by `K r > 0`:

    K r s M' <= K^2 r s - mu,   i.e.   mu <= K r s (K - M').

Since `mu >= 2 > 0` and `K r s > 0`, `K - M' > 0`, so `M' <= K - 1`, and
substituting the minimal value `M' = 1` (`S_F` non-empty, so `M' >= 1`) gives
`mu <= K r s (K - 1)`. QED

**Corollary (registry-level).** In Chau's normal form CHAU04-C1,
`R_0(u,v) = C(A^s u^s - B^r v^r)^M + lower`, one has `M = M'` when `R_0` is
reduced (both equal `deg_v R_0 / r = deg_u R_0 / s`), hence `M <= K - 1`. The
registry entry CHAU04-C1 records no bound on `M`.

**Scope.** `r < s` is used twice (for `min` and for `max`). For the excluded
case `r = s = 1` the statement degenerates. `S_F` non-empty is the
counterexample hypothesis (CHAU07-EQ).

### 3.2 Lemma 2 (CONDITIONAL on (ESC)+(FIB); pure bookkeeping)

> Assume (ESC), (FIB) and that the generic fibres of `P` and of `Q` are
> irreducible. Then
>
>     r W = mu + 2 g_P - 2 + n_P,     s W = mu + 2 g_Q - 2 + n_Q,
>     (s - r) W = 2(g_Q - g_P) + (n_Q - n_P),
>     2 (r g_Q - s g_P) = (s - r)(mu - 2) + s n_P - r n_Q.
>
> Consequently `mu = chi(F_gen) mod r` and `mu = chi(F'_gen) mod s`, and if
> `r n_Q <= s n_P` then `r g_Q >= s g_P`: the generic fibre of `Q` has genus at
> least `(s/r)` times that of `P`.

*Proof.* `chi(F_gen) = 2 - 2 g_P - n_P` for an irreducible smooth affine curve
with `n_P` places at infinity; substitute into (ESC) `mu = chi(F_gen) + rW`.
Same for `Q`. Subtract the two to get the third line; multiply the first by
`s`, the second by `r`, subtract, and use `s·rW - r·sW = 0` to get the fourth.
Divisibility is immediate from `r | rW`. The last claim: `mu >= 2` makes
`(s-r)(mu-2) >= 0`, and `s n_P - r n_Q >= 0` by hypothesis. QED

*Independent consistency check of (FIB).* Riemann–Hurwitz for `Q|_C` on the
smooth completion of an irreducible generic fibre `C`: `2g - 2 = -2 mu +
sum_p (e_p - 1)`, where the sum is over **all** ramification points. The Keller
hypothesis `dP ^ dQ != 0` kills affine ramification, so the sum runs over the
`n` places at infinity only; splitting these into `n_pole` poles (whose `e_p`
sum to `mu`) and `n - n_pole` escape places (whose `e_p` sum to `E`) gives
`2g - 2 = -2mu + (mu - n_pole) + (E - (n - n_pole)) = -mu - n + E`, i.e.
`E = mu + 2g - 2 + n = mu - chi(C)`. This reproduces (FIB) exactly and
identifies where Keller is used. Control C5 of section 5 exhibits the failure
when affine ramification is present.

### 3.3 Proposition 3 (CONDITIONAL structural observation): (E2) is not independent

> Under (ESC), (SUZ) and the framework's local escape computation, the
> inequality (E2) `Sm <= mu - 1` is **equivalent** to the statement
> `corr <= 0` already contained in that computation. The two therefore cannot
> contradict each other, and combining them yields no new constraint.

*Proof.* (SUZ) for a Keller `P` (total affine Milnor number `0`) gives
`chi(F_gen) = 1 - lambda_P`. (ESC) gives `mu = chi(F_gen) + r W`, so

    mu - 1 = r W - lambda_P.                                      (*)

The framework's local computation gives
`lambda_P = sum_i m_i (m'_i r - 1) + corr` with `corr = -sum_q eps_q`.
Substituting into (*):

    mu - 1 = r sum_i m_i m'_i - sum_i m_i (m'_i r - 1) - corr
           = sum_i m_i - corr = Sm + sum_q eps_q.

So `Sm <= mu - 1` holds iff `sum_q eps_q >= 0` iff `corr <= 0`, which is the
framework's own assertion about the local excesses. QED

**Consequence for the strategy at the present level of the packet.** The apparent "tension" between a large
escape weight `rW >= mu + 4` and the budget `Sm <= mu - 1` is an illusion: the
same identity produces both. Any genuine contradiction must come from an input
outside the triangle **unless the singular-point correction `corr` is evaluated
independently**. An exact evaluation of those corrections could still produce a
contradiction within this bookkeeping framework.
This is confirmed numerically by mutation control MUT-3 (section 4).

### 3.4 Lemma 4 (PROVED-HERE modulo (ESC)): the `r = 1` case needs `m' >= 2`

> If `r = 1` (i.e. `deg P = K` divides `deg Q`) and (ESC), (FRI), (E2) hold,
> then `max_i m'_i >= 2`, so `S_F` cannot be a union of components each of
> which is properly parametrized with coprime coordinate degrees `(1, s)`.

*Proof.* `W = sum_i m_i m'_i <= (max_i m'_i) · Sm <= (max_i m'_i)(mu - 1)` by
(E2). (ESC)+(FRI)+`n_P >= 2` give `r W = mu + 2 g_P - 2 + n_P >= mu + 4`.
With `r = 1`: `(max m'_i)(mu-1) >= mu + 4`, so `max m'_i > 1`. QED
(For `r >= 2` the same computation gives only `max m'_i >= (mu+4)/(r(mu-1))`,
which is `< 1` once `mu >= 6`: vacuous. This is the honest reach of the
argument.)

---

## 4. Exact enumeration (EXACT-COMPUTATION)

**Script:** `P-S07-degree-arithmetic-enum.py` (in this directory).
**Command:**

```
cd /tmp/claude-1000/-home-ert-proj-jc2/0466a1d3-54e7-4ee4-9ce9-043f3321fdf2/scratchpad/unblock
python3 P-S07-degree-arithmetic-enum.py
```

What it does: generates every shape `(K,r,s)` with `deg Q = K s <= 200`
satisfying `(S0)` and `(S1)`; for each, scans `mu` downwards from
`min(BEZ, JEL)` and decides, by exact integer search over `(M', W, g_P, n_P,
g_Q, n_Q)`, whether `(S2)-(S10)` admit a solution. Parity of `n` is handled
exactly (`2g + n = rW - mu + 2` fixes `n mod 2`). Relaxation used: `(S6)`
replaces the combinatorial realizability of `W = sum m_i m'_i` by the
necessary interval `M' <= W <= M'(mu-1)`; this can only make the system
*easier*, so a "NONE" verdict would still be a genuine exclusion, while
"feasible" is only feasibility of the relaxation.

**Output (81 data rows; first 12 and last 4 reproduced, middle 65 elided — the
`binds` column is `J` and the `max mu` column equals `K r s (K-1)` in every
single row):**

```
shape list: K>=16 composite, K!=2p, 2<=r<s, gcd(r,s)=1, GGHV filter, deg Q <= 200
(K,r,s)      (dP,dQ)   Bezout(B)   Jelonek(J)  max mu      binds     witness at max mu
(36, 2, 3)   (72, 108) 7776        7560        7560        J         M'=1 W=3782 gP=2 nP=2 gQ=1893 nQ=2
(25, 2, 5)   (50, 125) 6250        6000        6000        J         M'=1 W=3002 gP=2 nP=2 gQ=4505 nQ=2
(25, 3, 5)   (75, 125) 9375        9000        9000        J         M'=1 W=3002 gP=3 nP=2 gQ=3005 nQ=2
(25, 4, 5)   (100, 125) 12500       12000       12000       J         M'=1 W=3001 gP=2 nP=2 gQ=1502 nQ=3
(18, 2, 7)   (36, 126) 4536        4284        4284        J         M'=1 W=2144 gP=2 nP=2 gQ=5362 nQ=2
(18, 3, 7)   (54, 126) 6804        6426        6426        J         M'=1 W=2144 gP=3 nP=2 gQ=4291 nQ=2
(18, 4, 7)   (72, 126) 9072        8568        8568        J         M'=1 W=2143 gP=2 nP=2 gQ=3216 nQ=3
(18, 5, 7)   (90, 126) 11340       10710       10710       J         M'=1 W=2143 gP=2 nP=3 gQ=2145 nQ=3
(42, 2, 3)   (84, 126) 10584       10332       10332       J         M'=1 W=5168 gP=2 nP=2 gQ=2586 nQ=2
(16, 3, 8)   (48, 128) 6144        5760        5760        J         M'=1 W=1922 gP=3 nP=2 gQ=4808 nQ=2
(16, 5, 8)   (80, 128) 10240       9600        9600        J         M'=1 W=1921 gP=2 nP=3 gQ=2884 nQ=2
(32, 3, 4)   (96, 128) 12288       11904       11904       J         M'=1 W=3970 gP=3 nP=2 gQ=1988 nQ=2
   ... 65 rows elided, all identical in structure ...
(18, 5, 11)  (90, 198) 17820       16830       16830       J         M'=1 W=3367 gP=2 nP=3 gQ=10103 nQ=3
(20, 3, 10)  (60, 200) 12000       11400       11400       J         M'=1 W=3802 gP=3 nP=2 gQ=13310 nQ=2
(25, 3, 8)   (75, 200) 15000       14400       14400       J         M'=1 W=4802 gP=3 nP=2 gQ=12008 nQ=2
(40, 2, 5)   (80, 200) 16000       15600       15600       J         M'=1 W=7802 gP=2 nP=2 gQ=11705 nQ=2

shapes excluded by the assembled degree system: NONE
```

### 4.1 Which chain is tight

The `binds` column is `J` in all 81 rows, and `max mu = K r s (K-1)` exactly.
Reading off the witnesses: the extremal configuration always has `M' = 1`
(a single component of `S_F` with the primitive Chau exponent `m'_1 = 1`),
`g_P` at or just above the Friedland floor `2`, and `n_P in {2,3}`.
**Lemma 1 is the unique binding constraint on `mu` in the whole system**, and
it binds exactly at its `M' = 1` endpoint. The genus formula and the
Friedland floor are slack by several thousand in every row (compare `g_Q`
in the witness with `(Ks-1)(Ks-2)/2`: e.g. `(36,2,3)` has `g_Q = 1893` against
a ceiling of `5671`).

### 4.2 Mutation controls on the enumeration

**Script:** `P-S07-degree-arithmetic-mutation.py`. **Command:**

```
python3 P-S07-degree-arithmetic-mutation.py
```

**Output (filtered to remove the imported module's own banner; full run is
24 data rows, all reproduced):**

```
variant                        (K,r,s)      min mu     max mu
BASELINE (all inputs)          (36, 2, 3)   2          7560
MUT-1 drop Jelonek+Chau (J)    (36, 2, 3)   2          7776
MUT-2 drop Friedland g>=2      (36, 2, 3)   2          7560
MUT-3 drop (E2) Sm<=mu-1       (36, 2, 3)   2          7560
   Bezout K^2 r s = 7776,  Jelonek-Chau K r s (K-1) = 7560,  ratio = (K-1)/K
BASELINE (all inputs)          (16, 3, 8)   2          5760
MUT-1 drop Jelonek+Chau (J)    (16, 3, 8)   2          6144
MUT-2 drop Friedland g>=2      (16, 3, 8)   2          5760
MUT-3 drop (E2) Sm<=mu-1       (16, 3, 8)   2          5760
   Bezout K^2 r s = 6144,  Jelonek-Chau K r s (K-1) = 5760,  ratio = (K-1)/K
BASELINE (all inputs)          (25, 2, 5)   2          6000
MUT-1 drop Jelonek+Chau (J)    (25, 2, 5)   2          6250
MUT-2 drop Friedland g>=2      (25, 2, 5)   2          6000
MUT-3 drop (E2) Sm<=mu-1       (25, 2, 5)   2          6000
   Bezout K^2 r s = 6250,  Jelonek-Chau K r s (K-1) = 6000,  ratio = (K-1)/K
BASELINE (all inputs)          (20, 5, 7)   2          13300
MUT-1 drop Jelonek+Chau (J)    (20, 5, 7)   2          14000
MUT-2 drop Friedland g>=2      (20, 5, 7)   2          13300
MUT-3 drop (E2) Sm<=mu-1       (20, 5, 7)   2          13300
   Bezout K^2 r s = 14000,  Jelonek-Chau K r s (K-1) = 13300,  ratio = (K-1)/K
```

Reading:
- **MUT-1** (delete Lemma 1) moves `max mu` from `K r s (K-1)` up to the Bezout
  value `K^2 r s` in all four cases. Lemma 1 is therefore genuinely active and
  the enumeration is genuinely detecting it, not reporting a default.
- **MUT-2** (delete the Friedland floor `g >= 2`, allow `g >= 0`) moves
  nothing. The genus input is **inert** for the `mu`-range question.
- **MUT-3** (delete (E2)) moves nothing. This is the numerical shadow of
  Proposition 3: (E2) is not an independent constraint.
- `min mu = 2` under every variant: **the assembled degree system supplies no
  lower bound on `mu` whatsoever.** A witness at `mu = 2` is
  `k = 1, m_1 = 1, m'_1 = M' = W = 3, g_P = 2, n_P = 2, g_Q = 2, n_Q = 5`
  (verify by hand: `rW = 2·3 = 6 = mu + 2g_P - 2 + n_P = 2+4-2+2`;
  `sW = 3·3 = 9 = 2 + 4 - 2 + 5`; `Sm = 1 <= mu - 1 = 1`;
  `mu = 2 <= K r s (K-3)`).

**No degree shape is excluded. The answer to "is any case excluded" is NO.**

---

## 5. Controls on the inputs (EXACT-COMPUTATION, sympy 1.14.0)

**Script:** `P-S07-degree-arithmetic-controls.py`. **Command:**

```
python3 -c "import sympy; print(sympy.__version__)"     # -> 1.14.0
python3 P-S07-degree-arithmetic-controls.py
```

`mu` is computed as `deg_x Res_y(P - c, Q - d)` with `c,d` symbolic
(generic), i.e. an exact independent oracle, not a restatement of the claim.

**Output (43 lines, full):**

```
=== C1 POSITIVE: Keller automorphisms, mu must be 1, S_F empty ===
  identity                   P=x                      Q=y                      J=1                mu=1  lead=1
  shear N=3                  P=x                      Q=x**3 + y               J=1                mu=1  lead=1
  nonlinear aut              P=x + (y**2 + y)**2      Q=y                      J=1                mu=1  lead=1

=== C2 POSITIVE (Jelonek, tight): non-Keller F_m = (x, x y^m + y) ===
  F_2                        P=x                      Q=x*y**2 + y             J=2*x*y + 1        mu=2  lead=1
      S_F = {u=0} (x=0 fibre y->y has 1 point, generic has 2): deg S_F = 1 ;  Jelonek bound (dP dQ - mu)/min = 1  -> HOLDS  [TIGHT]
  F_3                        P=x                      Q=x*y**3 + y             J=3*x*y**2 + 1     mu=3  lead=1
      S_F = {u=0} (x=0 fibre y->y has 1 point, generic has 3): deg S_F = 1 ;  Jelonek bound (dP dQ - mu)/min = 1  -> HOLDS  [TIGHT]
  F_5                        P=x                      Q=x*y**5 + y             J=5*x*y**4 + 1     mu=5  lead=1
      S_F = {u=0} (x=0 fibre y->y has 1 point, generic has 5): deg S_F = 1 ;  Jelonek bound (dP dQ - mu)/min = 1  -> HOLDS  [TIGHT]

=== C3 POSITIVE (Jelonek): G_N = (x y, y^N) ===
  G_2                        P=x*y                    Q=y**2                   J=2*y**2           mu=2  lead=-d
      S_F = {v=0} ; deg S_F = 1 ; Jelonek bound = 1 -> HOLDS
  G_3                        P=x*y                    Q=y**3                   J=3*y**3           mu=3  lead=d
      S_F = {v=0} ; deg S_F = 1 ; Jelonek bound = 3/2 -> HOLDS
  G_4                        P=x*y                    Q=y**4                   J=4*y**4           mu=4  lead=-d
      S_F = {v=0} ; deg S_F = 1 ; Jelonek bound = 2 -> HOLDS

=== C4 MUTATION: replace min(deg) by max(deg) in Jelonek ===
  F_2: mutated bound (dP dQ - mu)/max = 1/3 , deg S_F = 1 -> FAILS as required
  F_3: mutated bound (dP dQ - mu)/max = 1/4 , deg S_F = 1 -> FAILS as required
  F_5: mutated bound (dP dQ - mu)/max = 1/6 , deg S_F = 1 -> FAILS as required

=== C5 NEGATIVE: (ESC) mu = chi(F_gen) + E(c) needs the Keller hypothesis ===
  F_m = (x, x y^m + y).  Generic fibre of P=x is {x=c} = A^1: g=0, n_inf=1,
  chi = 2-2g-n_inf = 1.  Q|_{x=c}: y -> c y^m + y has NO pole-free puncture,
  so E(c) = 0 and chi + E = 1.
    m=2: mu = 2, chi(F_gen) + E(c) = 1  ->  (ESC) FAILS (as required: F_m is not Keller)
      affine critical points of Q|_{x=c}: deg_y Q' = 1  (zero only if m=1);  dP^dQ = J = 2*x*y + 1
    m=3: mu = 3, chi(F_gen) + E(c) = 1  ->  (ESC) FAILS (as required: F_m is not Keller)
      affine critical points of Q|_{x=c}: deg_y Q' = 2  (zero only if m=1);  dP^dQ = J = 3*x*y**2 + 1
    m=5: mu = 5, chi(F_gen) + E(c) = 1  ->  (ESC) FAILS (as required: F_m is not Keller)
      affine critical points of Q|_{x=c}: deg_y Q' = 4  (zero only if m=1);  dP^dQ = J = 5*x*y**4 + 1

=== C6 POSITIVE: (ESC)/(FIB) on Keller controls (mu=1, W=0) ===
  identity       mu=1  chi(F_gen)=1  W=0  ->  mu = chi + r*W ?  HOLDS
  shear N=3      mu=1  chi(F_gen)=1  W=0  ->  mu = chi + r*W ?  HOLDS
  nonlinear aut  mu=1  chi(F_gen)=1  W=0  ->  mu = chi + r*W ?  HOLDS
```

Reading:
- **C2 is the important positive control**: `F_m = (x, x y^m + y)` makes
  Jelonek's inequality an **equality** (`deg S_F = 1 = (1·(m+1) - m)/1`) for
  every `m`. So the `min` in (JEL) is the sharp normalization, and Lemma 1
  cannot be improved by a naive constant factor on that side.
- **C4 mutation**: replacing `min(deg P, deg Q)` by `max` makes the bound
  `1/(m+1) < 1 = deg S_F`, i.e. false. The mutation is detected. This confirms
  that Lemma 1's use of `min = K r` (which requires `r < s`) is load-bearing,
  and that using `K s` there would be an error.
- **C5 negative control**: `(ESC)` is **false** for the quasi-finite non-Keller
  `F_m`, with the exact reason exhibited (`Q|_{x=c}` has `m-1` affine critical
  points, so the Riemann–Hurwitz sum in section 3.2 is not supported on the
  punctures). This localizes the Keller hypothesis inside (ESC) at
  `dP ^ dQ != 0`, as required by filter (b) of the framework.
- **C6 positive control**: (ESC) holds on the Keller controls available
  (`mu = 1`). *Honest limitation:* there is no Keller control with `mu > 1`
  (that would be a counterexample), so (ESC) is only ever tested at `W = 0`
  in the Keller case. Its `(F)` status is not reduced by these controls.

---

## 6. Literature comparison and prior-art collision

**Which classical theorem this is or refines.**
Lemma 1 is Jelonek 1993 Theorem 15 with Chau 2004 Theorem 1 substituted for
`deg S_F`. Neither half is new; the substitution is elementary. Mark the
combination **"verify at theorem level"** — Jelonek's own later papers on the
geometry of the non-properness set may contain it, and neither of them is in
`literature/`.

**GGV / GGHV comparison.** The repository's degree ledger
(`research/r18-literature-constraints/01-degree-constraints.md`, checked
by `constraints.py`, 21 exact checks) records exactly four degree facts:
`K >= 16` (Heitmann via GGV17-B16), `K != 2p` (GGV17-B16), `K` composite
(ABH94-T36), and `max(deg P, deg Q) >= 125` unless `(72,108)` (GGHV22-125).

- **All four are constraints on `(deg P, deg Q)` alone.** None of them mentions
  `mu`, `S_F`, `M'`, `W`, `g_P` or `n_P`. Lemma 1 is a constraint on `mu`
  *given* the degrees. **No collision.**
- The `gcd` structure is the same object in both frames: GGV's
  `B = min gcd(v_{1,1}(P), v_{1,1}(Q))` is this packet's `K`, and the
  repository's RNS `u + v`. The quantifier distinction recorded in the r18
  note is respected here: `B >= 16` is used as a per-pair fact
  (it bounds a minimum from below), while `B = 16 or B > 20` is **not** used,
  because it constrains only the global minimum.
- GGV16-CORNERS-DISCARDED and GGV16-C16-SLOPE1 are Newton-polygon statements
  about `H(P)`; this packet never touches the Newton polygon. No collision.
- The enumeration *consumes* GGHV22-125 as filter `(S1)`, which is why
  `(72,108) = (K,r,s) = (36,2,3)` heads the table and why `(32,48)`
  (`K=16, r=2, s=3`) does not appear — it is already discarded by GGHV, in
  agreement with the r18 note.

**Repository-level prior-art correction.** The special case
`(K,r,s,M')=(36,2,3,1)` already occurs in
`research/r21-reverse-af/01-first-layer.md`; the genuinely incremental
repository outputs are the all-`M'` inequality, the proper-parametrization
reduction, and its corollaries. Priority against the primary literature remains
unverified. Prior-art *dependence* is total: every input is imported.

---

## 7. First unsupported step, and what survives

**The route does not produce an exclusion.** The first step that would have
been needed and is not supported:

> **Unsupported step.** To turn the system into a contradiction one needs a
> *lower* bound on `mu`, or an *upper* bound on `W`, of order `deg P · deg Q`.
> The system supplies neither. Concretely, the missing statement is an upper
> bound on the total delta invariant at infinity `delta_P` of the generic
> fibre `{P = c}` — equivalently a *lower* bound on `g_P` stronger than
> Friedland's `g_P >= 2`. With `g_P >= c · (K r)^2` for any fixed `c > 0`,
> (ESC) would force `W >= 2c K^2 r / 1`, and Lemma 1 plus (E2)
> (`W <= M'(mu-1) <= (K-1) K r s (K-1)`) would become a genuine competition.
> Without it, `delta_P` absorbs everything: `delta_P` is a free non-negative
> integer in `[0, (Kr-1)(Kr-2)/2 - 2]`, and the enumeration confirms the
> feasible witnesses all sit at the Friedland floor `g_P = 2` or `3`.

**Lemmas that survive independently of that failure:**

1. **Lemma 1** — `M' <= K - 1`, `deg S_F <= deg Q - s`, and
   `mu <= (1-1/K) deg P deg Q`. If the Chau leading coefficient is reduced,
   this also gives `M <= K - 1` for its normal-form exponent. PROVED-HERE from
   QUOTED-CHECKED inputs only; independent of every `(F)` item; unaffected by
   the failure above. Consumable by any route that needs to bound the number or
   the degree of the components of `S_F` (e.g. the monodromy formulation (TOP),
   where `deg S_F <= deg Q - s` bounds the complexity of
   `pi_1(T \ S_F)`).
2. **Proposition 3** — (E2) is algebraically equivalent to the residual sign
   condition while `corr` is unevaluated, conditional on (ESC)+(SUZ)+the local
   escape computation. An independent exact evaluation of the singular-point
   corrections could still produce a contradiction.
3. **Lemma 2's cross relation** `2(r g_Q - s g_P) = (s-r)(mu-2) + s n_P - r n_Q`
   and the congruences `mu = chi(F_gen) mod r`, `mu = chi(F'_gen) mod s` —
   CONDITIONAL on (ESC), but a usable passport constraint: it is the only
   statement in this packet that couples the two generic fibres.
4. **Lemma 4** — the `r = 1` case forces `max m'_i >= 2`. Narrow, and `r = 1`
   is excluded for a minimal pair anyway.

**Admissibility re-check against framework section 4.** (a) the conclusion is a
numerical necessary condition, not equivalent to JC2 — satisfied; (b) Keller is
used in a named place, `dP ^ dQ != 0` inside (ESC) (control C5 shows removing
it breaks the identity) and via the Keller hypothesis of (JEL)/(CHAU) —
satisfied; (c) the decisive test is the finite enumeration of section 4 —
run, negative; (d) grep of `docs/route-ledger.md` for `jelonek`, `degree
arithmetic`, `escape identity`, `Bezout`, `genus formula` and of
`blocked_inferences` in `docs/proof-graph.yaml` found no matching retirement,
and no repository file records the combination `K r s (K - M')`.

**Recommended disposition.** Record Lemma 1 and Proposition 3; retire
"assemble the degree constraints into a contradiction" as a route. The
remaining leverage in this direction is entirely in bounding `delta_P` from
above for the generic fibre of a Keller `P` with two points at infinity — that
is a Newton-polygon / branch-at-infinity question, not a degree-arithmetic one,
and it belongs with the GGV lower-side machinery.
