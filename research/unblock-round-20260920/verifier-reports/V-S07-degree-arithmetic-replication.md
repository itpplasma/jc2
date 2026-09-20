# V-S07 — adversarial replication + scope review of P-S07-degree-arithmetic

**Verifier role:** replication and scope. **Date:** 20 September 2026.
**Target:** `P-S07-degree-arithmetic.md` (claimed status PARTIAL).
**Verdict: CONFIRMED-WITH-SCOPE.**

Lemma 1 is mathematically correct and survives an independent re-derivation by
a different method. All three scripts replicate byte-for-byte on the pasted
numbers. The defects are (a) a one-line gap in Lemma 1's properness reduction,
(b) two PROVED-HERE labels that are actually CONDITIONAL-on-(F), and (c) a
**false prior-art claim**: the packet's section 6 "Prior-art collision found:
none" is refuted by the repository itself.

---

## 1. First bad step

**Section 3.1, proof of Lemma 1, the parenthetical justification.** The packet
writes:

> "the proper parametrization has coordinate degrees `(m'_i r/nu, m'_i s/nu)`,
> which is again of Chau's form with the smaller integer `m'_i/nu` (both
> entries are integers because `nu` divides the degree of the map onto the
> image, hence divides both coordinate degrees)."

The stated reason gives only `nu | m'_i r` and `nu | m'_i s`, which does
**not** give `nu | m'_i`, what "the smaller integer `m'_i/nu`" requires.
Without a further input `nu | m'r`, `nu | m's` permit `m'=1, r=2, s=3, nu=6`.

**Repair (one line, inputs already available).** `nu | m'_i r` and
`nu | m'_i s` give `nu | gcd(m'_i r, m'_i s) = m'_i gcd(r,s) = m'_i`, because
`gcd(r,s) = 1` is part of the hypothesis. With that sentence inserted the proof
is complete. The conclusion is therefore **unaffected**; this is a writing gap,
not an error.

Two inputs the proof uses silently and should name: `h_i^nu = A^1` (so the
factoring map `A^1 -> h_i^nu` is a polynomial of degree `nu`; from JEL93
C-uniruledness plus "a morphism `A^1 -> C*` is constant"), and surjectivity of
the proper parametrization onto `h_i` (a birational morphism `A^1 -> A^1` is an
isomorphism; normalization is surjective).

---

## 2. Replication log

Environment: `python3`, `sympy 1.14.0` (`python3 -c "import sympy;
print(sympy.__version__)"` -> `1.14.0`). Working directory for every command:
`/tmp/claude-1000/-home-ert-proj-jc2/0466a1d3-54e7-4ee4-9ce9-043f3321fdf2/scratchpad/unblock`.

| script | command | result |
|---|---|---|
| controls | `python3 P-S07-degree-arithmetic-controls.py` | exit 0, **41 lines**, identical line-for-line to the block pasted in section 5 (saved `V-S07-controls-rerun.out`) |
| enumeration | `python3 P-S07-degree-arithmetic-enum.py` | exit 0, 84 lines, **81 data rows** (`grep -c '^('` -> 81), the 12 head rows, the 4 tail rows and the final `shapes excluded ...: NONE` all identical (saved `V-S07-enum-rerun.out`) |
| mutation | `python3 P-S07-degree-arithmetic-mutation.py` | exit 0, 24 data rows, identical up to trailing whitespace (saved `V-S07-mut-rerun.out`) |

Two cosmetic miscounts: the controls output is 41 lines, not "43 lines"; the
mutation run emits no "imported module's own banner", so "filtered to remove"
is inaccurate. Neither touches a number.

**Hand check of the four mutation shapes** (no script): `K r s (K-1)` =
`36*2*3*35 = 7560`, `16*3*8*15 = 5760`, `25*2*5*24 = 6000`, `20*5*7*19 = 13300`;
Bezout `K^2 r s` = `7776`, `6144`, `6250`, `14000`. All four agree with the
pasted `max mu` and `Bezout` columns, and every ratio is `(K-1)/K`.

---

## 3. Independent check of the main computation, by a different method

Scripts written by me: `V-S07-independent.py`, `V-S07-independent-BC.py`.

**(A) `deg h_i = m'_i s` by elimination, not by the generic-line argument.**
The packet proves this by counting roots of `alpha p + beta q + gamma` on a
generic line. I instead implicitized: computed `Res_t(u - p(t), v - q(t))`,
took the radical via `factor_list`, and read its total degree; the
parametrization degree `nu` was measured independently as
`deg gcd_t(p(t) - p(t_0), q(t) - q(t_0))` for a random `t_0`. 60 cases,
`(r,s) in {(2,3),(3,5),(2,5),(3,4),(1,3)}`, `m in {1,2,3}`, each in a proper
version and three deliberately **non-proper** versions (`t -> t^2`, `t -> t^3`,
`t -> t^2+1`). Result: **60/60 `OK`**, `deg(reduced implicit) = m' s` in every
case with `m' = deg q/(nu s)` always an integer. Nothing printed the
`nu does not divide coordinate degrees` warning, i.e. the divisibility the
packet asserts without proof is empirically true and is exactly the `gcd(r,s)=1`
fact of section 1 above.

**(B) The same conclusion from a different characterization of `S_F`.**
CHAU04-C1 gives the *implicit* normal form
`R_0 = C(A^s u^s - B^r v^r)^M + sum_{ir+js<Mrs} c_ij u^i v^j`, which is
logically independent of CHAU04-T1's parametrization. I built `R_0` explicitly
with random admissible lower terms for `(r,s) in {(2,3),(3,5),(2,5),(3,4),
(3,8),(2,7)}`, `M in {1,2,3}`, and measured `total_degree`. **18/18 give
`deg R_0 = M s` exactly**, with the largest admissible lower monomial of total
degree `M s - 1` in every row. So `deg S_F = M s` (for reduced `R_0`) follows
from the normal form alone; feeding it into (JEL) reproduces
`mu <= K r s (K - M)` without ever using the parametrization. The packet's
Corollary `M <= K - 1` is thereby independently confirmed, and the packet's
side-claim "`M = M'` when `R_0` is reduced" is confirmed
(`deg_u R_0 = Ms`, `deg_v R_0 = Mr`, so `deg_u/s = deg_v/r = M = deg S_F/s`).

**(C) Arithmetic.** 475020 integer instances of
`s M' <= (K^2 r s - mu)/(K r)  <==>  mu <= K r s (K - M')`: **0 disagreements**.
Search for `(K,r,s,M',mu)` with `mu >= 1`, `mu <= K r s (K - M')` and
`M' > K - 1`: **0 instances**. No off-by-one anywhere in the chain
`deg S_F = sM' -> mu <= Krs(K-M') -> M' <= K-1 -> deg S_F <= deg Q - s ->
mu <= (1-1/K) deg P deg Q`.

**Smallest-case hand computation.** `(K,r,s) = (36,2,3)` = GGHV survivor
`(72,108)`: `min(deg P,deg Q) = 72 = Kr`, (JEL) reads `deg S_F <= (7776-mu)/72`,
`M'=1` gives `deg S_F = 3`, so `mu <= 7776-216 = 7560 = Krs(K-1)`, and
`deg S_F <= 3*35 = 105 = 108-3 = deg Q - s`. Matches the packet row.

**Conclusion of section 3: Lemma 1 is CORRECT** (statement, quantifiers and
the arithmetic), given the one-line repair of section 1.

---

## 4. Input hygiene: does the packet consume refuted or unreviewed claims?

- **Lemma 1**: uses only JEL93-T15 and CHAU04-T1, both `status: QUOTED-CHECKED`
  in `docs/literature-statements.yaml` (lines 19-27, 38-48); the packet's
  quoted forms match the registry in content. **Clean.** The CHAU04-T1
  `caveats` field ("stated in a frame with `deg = deg_y`") is not mentioned by
  the packet; harmless here, since `A_f`, `d`, `e` live in the target and are
  invariant under the source automorphism achieving `deg = deg_y` — but say so.
- **(FRI)** is used in `(S9)` and in Lemma 4 while the packet's own input table
  flags that its Kaliman bridge is blocked
  (`kaliman_irreducibility_is_free_inside_rns`, `docs/proof-graph.yaml`
  `blocked_inferences`). Disclosure is present and MUT-2 shows the input is
  inert, so nothing load-bearing rests on it. **Acceptable.**
- **(ESC)/(FIB)** are (F)/UNREVIEWED and are correctly flagged.
- No `blocked_inferences` entry and no `docs/route-ledger.md` line retires the
  Jelonek-plus-Chau substitution (greps `jelonek|chau|nonproper|degree|parametr`
  over `blocked_inferences`; `route-ledger.md` has no "Jelonek" at all).

**Label defects.** The header says "Two statements are PROVED-HERE (Lemma 1,
Lemma 4)", but Lemma 4's own heading reads "PROVED-HERE **modulo (ESC)**" and
its proof also uses (FRI): it is CONDITIONAL-on-(F). Section 3.3 labels
Proposition 3 "PROVED-HERE" while its hypotheses are (ESC) (F), (SUZ)
(bibliographic depth only) and "the framework's local escape computation",
which `00-framework.md` line 52 explicitly leaves unfinished ("The
singular-point corrections are the part to be worked out exactly"). Prop 3's
algebra is correct *as a conditional*; its section-7 promotion — "the
(ESC)/(SUZ)/(E2) triangle is closed and cannot yield a contradiction" — is
unconditional phrasing of a conditional statement and must be scoped.

---

## 5. Novelty note — the packet's prior-art claim is FALSE

Packet section 6: "**Prior-art collision found: none.**" Refuted by two
repository files the packet never searched (it compared only against
`research/r18-literature-constraints/01-degree-constraints.md`, whose
characterization as "(deg P, deg Q)-only" I verified and is accurate):

1. **`research/r21-reverse-af/01-first-layer.md` section 1** already performs
   exactly this substitution, at `M'=1` for the flagship shape:
   > "`deg_{p,q} R_0 = 3` ... Jelonek's bound (JEL93-T15) is
   > `deg A_f <= (rs g^2 - mu)/(rg) = (7776-mu)/72`; `deg R_0 = 3` needs
   > `mu <= 7560` ... unless `mu` is within `216` of the trivial Bezout ceiling
   > `deg P * deg Q = 7776`."

   `7560 = K r s (K-1)` and `216 = K r s` are the packet's headline numbers for
   `(36,2,3)` and head its own enumeration table. This is the `M'=1`,
   `(36,2,3)` instance of Lemma 1, already inside a checker (`check_reverse.py`,
   28/28 PASS).
2. **`research/literature/01-nonproper-value-set.md` line 26** already records
   the mechanism in general: "an explicit normal form and **one integer `M`
   bounded through Jelonek's degree bound**." The same note's section 2
   (DERIVED-NOGRAPH) already argues on *proper* parametrization degrees
   `(m r, m s)`, flagging the uniqueness step as unwritten.

In the packet's favour: `grep -rn "K r s|K\*r\*s|(K - M|M' <= K|deg Q - s"`
over `docs/` and `research/` returns nothing — the literal general expression
is indeed absent.

**Corrected novelty statement (this is the scope repair).** New in the
repository: (i) the general `(K,r,s,M')` inequality `mu <= K r s (K - M')`
covering every shape and every `M'`, not just `M'=1` at `(72,108)`; (ii) the
corollaries `M' <= K - 1`, `deg S_F <= deg Q - s`, `mu <= (1-1/K) deg P deg Q`;
(iii) the properness reduction that makes `m'_i` well defined (the step
`01-nonproper-value-set.md` left "modulo writing out the uniqueness step").
Already in the repository: the substitution itself, and its numerical instance
at `M'=1`, `(72,108)`, `mu <= 7560`. Against the primary literature the packet's
own "verify at theorem level" caveat stands — Jelonek's later `S_f` papers
(`nonproper-curve-singularities-20260913.md` cites Jelonek 2001 Theorem 2.1,
"a resultant equation and a degree bound") are a live priority risk and are
**not** in `literature/`.

---

## 6. What survives, in the correct status

- **Lemma 1** (`mu <= K r s (K - M')`, `M' <= K-1`, `deg S_F <= deg Q - s`,
  `mu <= (1-1/K) deg P deg Q`, `M <= K-1`): **CONFIRMED**, after the one-line
  `gcd(r,s)=1` repair, from QUOTED-CHECKED inputs only. Independently
  re-derived here by implicitization and by the CHAU04-C1 normal form.
  Novelty: incremental over `r21-reverse-af/01-first-layer.md`, not new in kind.
- **Sections 4-5 (EXACT-COMPUTATION)**: **CONFIRMED**, replicates exactly; the
  negative conclusion ("no degree shape is excluded", "no lower bound on `mu`")
  stands and is the packet's most useful output.
- **Proposition 3**: correct algebra, **CONDITIONAL on (ESC)+(SUZ)+an
  explicitly unfinished (F) local computation**. Demote from PROVED-HERE.
- **Lemma 4**: **CONDITIONAL on (ESC) and (FRI)**, not PROVED-HERE; vacuous for
  `r >= 2`, i.e. for a minimal counterexample, as the packet admits.
