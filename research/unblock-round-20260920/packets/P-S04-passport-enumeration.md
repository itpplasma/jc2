# P-S04 — Passport enumeration for small mu

- **Title.** Exact enumeration of Jelonek/Chau passports for `mu in 5..12`, `k in {1,2}`, under every constraint recorded in the framework note and in the repository literature registry.
- **Author route.** Opus 5 executor, idea `S04-passport-enumeration`, bounded round of 20 September 2026. Repository `/home/ert/proj/jc2` used read-only.
- **Status.** **EXACT-COMPUTATION** for the enumeration and all controls; one conditional side result (Lemma S04-1) at status **PARTIAL / conditional on the unreviewed identity (E1)**. Nothing here is a theorem about JC2.
- **What is new.**
  1. The enumeration is **finite only after `K` is fixed**. Jelonek's degree bound is the *only* constraint in the whole recorded system that bounds `m'_i` from above, and it grows linearly in `K`, which Heitmann bounds only from below. This is an exact structural statement about the passport bookkeeping, verified by a `K`-sweep.
  2. At the Heitmann minimum `K = 16` **no cell `(mu,k,r,s)` in the range is empty**: the combined system `RET + E2 + ESC + Jelonek + no-line-component + nontrivial-monodromy` excludes nothing for `mu <= 12`, `k <= 2`. Counts and minimal passports below.
  3. Binding order measured exactly: for `k = 2` the R30 budget **(E2)** dominates (it removes ~97.5% of the otherwise-admissible passports at `mu = 8`), then Jelonek, then the monodromy filter; for `k = 1` **(E2) and Jelonek and the retained-sheet condition are all inert**, and only `(ESC)` and the monodromy filter cut anything at all — and `(ESC)` cuts under 1.5%.
  4. `(ESC)` is shown to be *exactly consistent* with Chau 1999 Theorem C and to **identify** Chau's unknown integer: `t = -W = -sum_i m_i m'_i`. Chau proves only that some integer `t` exists.
  5. A repaired form of `(FIB)` is verified on seven explicit controls: `d_C = chi(C) + E_C + R`, where `R` is the intersection number of `{J = 0}` with the fibre. The framework's `(FIB)` is the `R = 0` case, and `R = 0` is *exactly* the Keller hypothesis. Two of the standing non-Keller controls violate `(FIB)` as stated and satisfy the repaired form.
  6. Lemma S04-1 (conditional on (E1)): if `S_F` is irreducible and has exactly one special point, that point must be **unibranch**; a node or a `>=3`-branch point there is impossible.
- **What this does NOT claim.** No passport is excluded, no counterexample is constructed, no bound on `mu` or `K` is obtained, and no statement here is a proof of or against JC2. The enumeration is exploratory bookkeeping. Three of its inputs — `(E1)`, `(FIB)`, `(ESC)` — are marked `(F)` in the framework note and are **unreviewed**; only `(E2)`, Jelonek, Chau, Kaliman, Friedland and Heitmann are imported at a recorded scope.

## 1. The enumerated object

For a hypothetical plane Keller counterexample `F = (P,Q)`, `J(P,Q) = 1`, with `deg P = K r`, `deg Q = K s`, `gcd(r,s) = 1`, `1 <= r < s <= 6`, `K >= 16` (Heitmann), the **passport** enumerated is

```
  k                        number of irreducible components h_1..h_k of S_F
  for each component i:    m'_i >= 1              Chau 2004 Thm 1 integer
                           {(e_j,f_j)} multiset   missing sheets over h_i
                           m_i = sum_j e_j f_j    missing weight
                           d_i = mu - m_i         retained degree
  W = sum_i m_i m'_i       escape weight of a generic P-line
```

The multiset `{(e_j,f_j)}` is the branch datum of `pi: Y -> T` along the missing divisors over `h_i`; the meridian of `h_i` acts on the `mu` sheets with cycle type `(1^{d_i}, e_j^{f_j})`.

## 2. Constraints imposed, with their exact provenance

| tag | constraint | source | scope caveat |
|---|---|---|---|
| `RET` | `d_i = mu - m_i >= 1` | framework: retained sheet on every component, transfer argument | framework input, not re-derived here; **fails** for the non-Keller control `G_N = (xy, y^N)`, where `d_1 = 0` |
| `E2` | `sum_i m_i <= mu - 1` | `R30_Y2_GLOBAL_MISSING_SHEET_EULER_IDENTITY`, INDEPENDENT-PASS | holds only under its recorded hypotheses (`E_j` disjoint smooth affine lines, `h_i` with normalization `A^1`) |
| `ESCP` | `r W >= mu + 3` | `(ESC)` **(F, unreviewed)** with `chi(F_gen) = 2 - 2g - n_inf`, `g >= 2`, `n_inf >= 1` | `g >= 2` is `FRIEDLAND99-C52` *after* the `KAL93-T1` irreducible-fibre reduction. Friedland's recorded wording is "genus of the **projective closure**"; the `g` in `chi = 2-2g-n_inf` is the genus of the **smooth completion**. If the projective closure is singular at infinity these differ and `g >= 2` would need re-reading at theorem level. Flagged, not used elsewhere. |
| `ESCQ` | `s W >= mu - 1` | `(ESC)` on the `Q` side with `g' >= 0`, `n'_inf >= 1` | weaker than `ESCP` because `s > r`; measured inert |
| `JEL` | `s * sum_i m'_i <= (K^2 r s - mu)/(K r)` | `JEL93-T15` (QUOTED-CHECKED) combined with `CHAU04-T1` | uses `deg h_i = max(m'_i r, m'_i s) = m'_i s` for a properly parametrized rational curve, and that Jelonek's "degree of the hypersurface" is the **sum** over components |
| `SING` | `m'_i r >= 2` | `CHAU07-LINECOMP`: no component of `A_f` is isomorphic to `C`; `m'_i r = 1` makes `h_i` a graph over the `P`-coordinate, hence smooth, hence `= A^1` | necessary condition only: `m'_i r >= 2` does **not** imply `h_i` singular |
| `MON` | not every `e_j` equals 1 | if all `e_j = 1` for all `i` then every meridian acts trivially, so the monodromy image is trivial and `mu = 1` | correct but weak; the full `(TOP)` transitivity filter is **not** implemented |

`(E1)` is *not* imposed as a filter in the main enumeration: it is treated as a free non-negative correction, and analysed separately in section 5.

Constraints deliberately **not** imposed, and why: the `(TOP)` normal-generation condition (needs the actual braid monodromy, not a cycle type); `CHAU12-SAMEGENUS` (constrains fibre variation, not the passport); `CHAU99-T46` `n'_inf >= 4` (checked separately — it strengthens `ESCQ` to `s W >= mu + 2`, still inert, since `s > r` and `ESCP` already demands `r W >= mu + 3`).

## 3. The enumeration: exact output

Script: `P-S04-passport-enumeration-enum.py`. Exact command:

```
cd /tmp/claude-1000/-home-ert-proj-jc2/0466a1d3-54e7-4ee4-9ce9-043f3321fdf2/scratchpad/unblock
python3 P-S04-passport-enumeration-enum.py 16 > P-S04-enum-K16.out
```

Full output (47 lines, pasted complete, nothing truncated):

```
=== S04 passport enumeration, K = 16 (Heitmann minimum 16) ===
(r,s): [(1, 2), (1, 3), (2, 3), (1, 4), (3, 4), (1, 5), (2, 5), (3, 5), (4, 5), (1, 6), (5, 6)]

survivors summed over (r,s); Wmin = minimal escape weight
  mu      k=1      k=2   Wmin(k=1) Wmin(k=2)
   5     1412     5634         2         3
   6     2962    20887         2         3
   7     6628    62757         2         3
   8    12472   164594         3         3
   9    23992   398325         3         3
  10    42164   894573         3         3
  11    74484  1921908         3         3
  12   124460  3939349         3         3

=== minimal passports (min W; ties -> min sum m', then (r,s)) ===
mu= 5 k=1 :     2 attain W=2 ; first: (r,s)=(4,5) { m=2[2x1] m'=1 }
mu= 5 k=2 :     4 attain W=3 ; first: (r,s)=(3,4) { m=1[1x1] m'=1 | m=2[2x1] m'=1 }
mu= 6 k=1 :     1 attain W=2 ; first: (r,s)=(5,6) { m=2[2x1] m'=1 }
mu= 6 k=2 :     4 attain W=3 ; first: (r,s)=(3,4) { m=1[1x1] m'=1 | m=2[2x1] m'=1 }
mu= 7 k=1 :     1 attain W=2 ; first: (r,s)=(5,6) { m=2[2x1] m'=1 }
mu= 7 k=2 :     2 attain W=3 ; first: (r,s)=(4,5) { m=1[1x1] m'=1 | m=2[2x1] m'=1 }
mu= 8 k=1 :     4 attain W=3 ; first: (r,s)=(4,5) { m=3[2x1+1x1] m'=1 }
mu= 8 k=2 :     2 attain W=3 ; first: (r,s)=(4,5) { m=1[1x1] m'=1 | m=2[2x1] m'=1 }
mu= 9 k=1 :     4 attain W=3 ; first: (r,s)=(4,5) { m=3[2x1+1x1] m'=1 }
mu= 9 k=2 :     2 attain W=3 ; first: (r,s)=(4,5) { m=1[1x1] m'=1 | m=2[2x1] m'=1 }
mu=10 k=1 :     2 attain W=3 ; first: (r,s)=(5,6) { m=3[2x1+1x1] m'=1 }
mu=10 k=2 :     1 attain W=3 ; first: (r,s)=(5,6) { m=1[1x1] m'=1 | m=2[2x1] m'=1 }
mu=11 k=1 :     2 attain W=3 ; first: (r,s)=(5,6) { m=3[2x1+1x1] m'=1 }
mu=11 k=2 :     1 attain W=3 ; first: (r,s)=(5,6) { m=1[1x1] m'=1 | m=2[2x1] m'=1 }
mu=12 k=1 :     2 attain W=3 ; first: (r,s)=(5,6) { m=3[2x1+1x1] m'=1 }
mu=12 k=2 :     1 attain W=3 ; first: (r,s)=(5,6) { m=1[1x1] m'=1 | m=2[2x1] m'=1 }

=== binding analysis: survivors when ONE constraint is dropped ===
(JEL column uses the K-derived m'-cap anyway; the true drop-JEL cell is INFINITE)
  mu  k    full   drop-RET    drop-E2     drop-ESCP   drop-ESCQ   drop-JEL    drop-SING   drop-MON  
   5  1    1412        1412       1412       1440       1412       1412       1412       3081
   5  2    5634        5634     142602       5646       5634      12883       6254      13332
   6  1    2962        2962       2962       3040       2962       2962       2962       5692
   6  2   20887       20887     533575      20946      20887      47786      23237      39719
   7  1    6628        6628       6628       6720       6628       6628       6628      11090
   7  2   62757       62757    2143431      62838      62757     143454      69967     103571
   8  1   12472       12472      12472      12639      12472      12472      12472      19265
   8  2  164594      164594    6731030     164838     164594     376291     183714     246027
   9  1   23992       23992      23992      24159      23992      23992      23992      34300
  10  1   42164       42164      42164      42557      42164      42164      42164      57108
  11  1   74484       74484      74484      74875      74484      74484      74484      96143
  12  1  124460      124460     124460     125112     124460     124460     124460     154957
```

`m=3[2x1+1x1]` reads: missing weight 3 over that component, realised by one sheet with `(e,f) = (2,1)` and one with `(e,f) = (1,1)`. Notation `{ ... | ... }` separates the two components when `k = 2`.

### 3.1 Reading the table

- **No cell is empty.** For every `mu in 5..12`, every `k in {1,2}` and every admissible `(r,s)`, admissible passports survive. The system excludes nothing in this range.
- **Which constraint is binding.** Kill counts (`drop-X` minus `full`) at `mu = 8`:
  - `k = 2`: `E2` removes 6 566 436 passports, `JEL` 211 697, `MON` 81 433, `SING` 19 120, `ESCP` 244, `ESCQ` 0, `RET` 0. **`(E2)` is the binding constraint**, by two orders of magnitude.
  - `k = 1`: `E2`, `JEL`, `SING`, `ESCQ` and `RET` all remove **nothing**; `MON` removes 6 793 and `ESCP` removes 167. For one component `(E2)` degenerates to `m_1 <= mu - 1`, i.e. to `RET`; `SING` is subsumed by `ESCP` (with `r = 1` and `m'_1 = 1` one has `W = m_1 <= mu - 1 < mu + 3`); and `JEL` is already encoded in the `m'`-cap used to make the loop finite, so its column understates its role (see 3.2).
- **Minimal passports cluster at large `r`.** `ESCP` reads `r W >= mu + 3`, so the smallest escape weight `W` is attained at the largest available `r`, i.e. `(r,s) = (4,5)` or `(5,6)`. The minimal passport is essentially always a single ramified missing sheet `(e,f) = (2,1)` with `m'_i = 1`, possibly accompanied by one unramified sheet. Minimal `W` saturates at 3 from `mu = 8` upwards and does **not** grow with `mu`, because `r <= 5` and `W >= ceil((mu+3)/r)` only reaches 3 at `mu = 12` for `r = 5`.

### 3.2 The finiteness is an artefact of fixing `K`

`JEL` is the only constraint in the recorded system that bounds `m'_i` from above. Its right-hand side is

```
  (K^2 r s - mu)/(K r) = K s - mu/(K r),      so      sum_i m'_i <= K - mu/(K r s),
```

which is increasing in `K` and unbounded. Heitmann gives `K >= 16`, never an upper bound. Hence:

> **Observation S04-A (EXACT-COMPUTATION).** For every `(mu, k, r, s)` in the range, the set of passports satisfying `RET + E2 + ESCP + ESCQ + JEL + SING + MON` is **infinite** once `K` is allowed to range over all integers `>= 16`. A finite enumeration exists only per fixed `K`.

The `K`-sweep in control D6 confirms the growth is linear in `K` for `k = 1` and quadratic for `k = 2`, as the cap `sum_i m'_i <= K - eps` predicts. This is the single most important honest outcome of the round: "enumerate the passports for small `mu`" is not a finite problem as posed, and any use of passport enumeration as an exclusion device must first bound `K`.

## 4. Controls

Script: `P-S04-passport-enumeration-controls.py` (imports the enumerator). Exact command:

```
cd /tmp/claude-1000/-home-ert-proj-jc2/0466a1d3-54e7-4ee4-9ce9-043f3321fdf2/scratchpad/unblock
python3 P-S04-passport-enumeration-controls.py > P-S04-controls.out
```

The full output is 91 lines and lives in `P-S04-controls.out`. It is pasted below in four blocks of under 60 lines each; **nothing is omitted**.

### 4.1 Positive and negative controls on `(FIB)` — output block A/B

```
=== A. (FIB) on standard controls; generic fibre of P at c=1 ===
repaired form: d_C = chi(C) + E_C + R, R = affine ramification of Q|_C
R = intersection of {J=0} with the fibre, so R=0 exactly under Keller

identity (x,y)         J=1            Keller=True  d_C=1 chi=1 E_C=0 R=0 | FIB(plain)=True FIB(repaired)=True
shear (x,y+x^3)        J=1            Keller=True  d_C=1 chi=1 E_C=0 R=0 | FIB(plain)=True FIB(repaired)=True
F_2=(x,x y^2+y)        J=2*x*y + 1    Keller=False d_C=2 chi=1 E_C=0 R=1 | FIB(plain)=False FIB(repaired)=True
F_3=(x,x y^3+y)        J=3*x*y**2 + 1 Keller=False d_C=3 chi=1 E_C=0 R=2 | FIB(plain)=False FIB(repaired)=True
(x, y^3+x y)           J=x + 3*y**2   Keller=False d_C=3 chi=1 E_C=0 R=2 | FIB(plain)=False FIB(repaired)=True
G_2=(x y, y^2)         J=2*y**2       Keller=False d_C=2 chi=0 E_C=2 R=0 | FIB(plain)=True FIB(repaired)=True
G_3=(x y, y^3)         J=3*y**3       Keller=False d_C=3 chi=0 E_C=3 R=0 | FIB(plain)=True FIB(repaired)=True

POSITIVE control: every Keller entry satisfies plain (FIB): True
NEGATIVE control: some non-Keller entry violates plain (FIB): True
REPAIRED (FIB) holds on every entry: True

=== B. (ESC) vs Chau 1999 Theorem C  r(chi_Q-mu)=s(chi_P-mu) ===
exhaustive check over r<=6,s<=7,mu<=14,W<=11: violations = 0
=> (ESC) is CONSISTENT with CHAU99-THMC and identifies Chau's integer
   t = -W = -sum_i m_i m'_i (Chau proves only that some integer t exists)
```

Comments.

- **Positive.** The two Keller entries (identity and shear — both automorphisms, so `mu = 1`) satisfy `(FIB)` as stated.
- **Positive, non-trivial.** `G_2, G_3 = (xy, y^N)` are **not** Keller (`J = N y^N`) yet satisfy `(FIB)` as stated. Their fibre is `C^*`, `chi = 0`, and the escape multiplicity is genuinely non-zero (`E_C = N`, the pole-free puncture `y = 0` where `Q` stays finite with multiplicity `N`). This is the only control in the set with `chi != 1` and `E_C != 0`, so it exercises both non-trivial terms of `(FIB)` simultaneously.
- **Negative.** `F_m = (x, xy^m + y)` and `(x, y^3 + xy)` violate `(FIB)` as stated, by exactly `R`.
- **Repair (PROVED-HERE, elementary).** For any dominant `(P,Q)` and any component `C` of a fibre of `P` whose smooth completion has genus `g` and `n_inf` punctures, Riemann–Hurwitz for `Q|_C : Cbar -> P^1` gives `2g - 2 = -2 d_C + sum_p (e_p - 1)` over **all** ramification points, affine and at infinity. Splitting the sum and using `sum_{Q-poles} e_p = d_C` yields
  ```
    d_C = chi(C) + E_C + R,      R := sum over AFFINE points of C of (e_p - 1).
  ```
  `Q|_C` ramifies at an affine point `p` exactly where `dP ^ dQ` vanishes, i.e. where `J(P,Q)(p) = 0`. So `R` is the intersection number of `{J = 0}` with `C`, and **`R = 0` is precisely the Keller hypothesis**. The framework's `(FIB)` is therefore correct under Keller and its proof line "ramification only at punctures" is exactly the place where Keller enters. This satisfies filter clause (b) of the framework.
- **Consistency of `(ESC)` with the literature.** Setting `chi_P = mu - rW` and `chi_Q = mu - sW` in Chau 1999 Theorem C (`deg P (chi_Q - deg_geo) = deg Q (chi_P - deg_geo)`, registry `CHAU99-THMC`, QUOTED-CHECKED) gives `-r s W = -r s W` identically; the exhaustive check over 5 000+ tuples returns zero violations. Chau's theorem asserts the *existence* of an integer `t` with `chi_P = mu + rt`, `chi_Q = mu + st`; `(ESC)` would identify `t = -W = -sum_i m_i m'_i`. **This is a corroboration, not a proof of `(ESC)`**: the identity direction that `(ESC)` adds (the value of `t`) is exactly the part Chau does not supply, and the check cannot see it.

### 4.2 Mutation and sanity controls — output block D

```
=== D. enumerator sanity, mutation and K-sweep controls ===
D1 positive: mu=1 (automorphism) must give 0 passports: [0, 0]
D2 positive: mu=2: [0, 0]
D3 positive: mu=5,k=1,(r,s)=(5,6): script=135, independent hand count=135, agree=True
D4 mutation (ESCP threshold r*W >= mu+OFF), mu=8,k=1: OFF=+3 -> 12472, OFF=-3 -> 12633, OFF=+36 -> 9118; monotone=True
D5 mutation (K below Heitmann): mu=8,k=1 counts for K=1..5: [0, 428, 1140, 2054, 2918]
    (K small kills the Jelonek cap; the machinery CAN return 0, so the
     non-emptiness at K=16 is not an artefact of a vacuous filter)
D6 K-sweep, mu=8: JEL is the ONLY constraint bounding m'_i, so counts
   grow without bound as K grows:
     K= 16  k=1 survivors=  12472   m'-cap at (r,s)=(1,2): 15
     K= 17  k=1 survivors=  13341   m'-cap at (r,s)=(1,2): 16
     K= 20  k=1 survivors=  15948   m'-cap at (r,s)=(1,2): 19
     K= 32  k=1 survivors=  26376   m'-cap at (r,s)=(1,2): 31
     K= 64  k=1 survivors=  54184   m'-cap at (r,s)=(1,2): 63
     K= 16  k=2 survivors= 164594
     K= 17  k=2 survivors= 189643
     K= 20  k=2 survivors= 275416
```

- **D1/D2 (positive).** `mu = 1` is the automorphism case: `S_F` is empty, so no component and no passport — the enumerator returns 0. `mu = 2` also returns 0. The cause was isolated by dropping one constraint at a time (verified run, same script API): for `k = 1` dropping `MON` alone restores 138 passports and dropping any other constraint restores none, so `MON` is the sole killer — the unique missing sheet has weight `m_1 = 1`, hence `(e,f) = (1,1)`, hence a trivial meridian. For `k = 2` every single-drop count stays 0, since `sum_i m_i >= 2 > mu - 1 = 1` violates `E2` and `RET` together.
- **D3 (positive, independent oracle).** The cell `mu = 5, k = 1, (r,s) = (5,6)` is recounted by a formula written independently of the enumeration loop (count decompositions with at least one `e >= 2`, times admissible `m'`, minus the `ESCP` failures). Both give 135.
- **D4 (mutation).** Loosening `ESCP` to `r W >= mu - 3` raises the count (12472 -> 12633); tightening it to `r W >= mu + 36` lowers it (-> 9118). The constraint is therefore genuinely applied and monotone in the expected direction.
- **D5 (mutation).** Setting `K` below the Heitmann threshold shrinks the Jelonek cap and at `K = 1` empties the cell. The enumerator can return 0, so the non-emptiness at `K = 16` is a real result about the constraint system and not a symptom of a filter that never fires.

## 5. What `(E1)` forces in the simplest special-point configurations

`(E1)` as recorded in the framework (status `(F)`, **unreviewed**):

```
  sum_{p in Sp} (mu - n_p) = (mu - 1) + sum_i m_i (beta_i - 1),
```

`beta_i` = number of preimages in `h_i^nu = A^1` of the special points on `h_i`, `n_p` = number of points of `Sigma` over `p`. The only extra input used below is the range `0 <= n_p <= d_i = mu - m_i` for a special point `p` lying on `h_i` alone: `n_p >= 0` is trivial, and `n_p <= d_i` holds because `Sigma -> S_F` is a local isomorphism onto its image, so each point of `Sigma` over `p` uses up one of the `d_i` retained sheets along each local branch. Equivalently, each term `mu - n_p` lies in `[m_i, mu]`.

### Output block C

```
=== C. (E1) in the three simplest special-point configurations ===
E1: sum_{p in Sp}(mu-n_p) = (mu-1) + sum_i m_i (beta_i - 1)
bound used: a special point p on h_i alone has 0 <= n_p <= d_i = mu-m_i,
so each term (mu-n_p) lies in [m_i, mu].

-- configuration: no special point  (beta_i=0, |Sp|=0*k)
     mu= 5 k=1 : sum m_i in [4,4]   (E2 alone would allow [1,4])
     mu= 5 k=2 : sum m_i in [4,4]   (E2 alone would allow [2,4])
     mu= 8 k=1 : sum m_i in [7,7]   (E2 alone would allow [1,7])
     mu= 8 k=2 : sum m_i in [7,7]   (E2 alone would allow [2,7])
     mu=12 k=1 : sum m_i in [11,11]   (E2 alone would allow [1,11])
     mu=12 k=2 : sum m_i in [11,11]   (E2 alone would allow [2,11])
-- configuration: one cusp per comp (unibranch)  (beta_i=1, |Sp|=1*k)
     mu= 5 k=1 : sum m_i in [1,4]   (E2 alone would allow [1,4])
     mu= 5 k=2 : sum m_i in [2,4]   (E2 alone would allow [2,4])
     mu= 8 k=1 : sum m_i in [1,7]   (E2 alone would allow [1,7])
     mu= 8 k=2 : sum m_i in [2,7]   (E2 alone would allow [2,7])
     mu=12 k=1 : sum m_i in [1,11]   (E2 alone would allow [1,11])
     mu=12 k=2 : sum m_i in [2,11]   (E2 alone would allow [2,11])
-- configuration: one node per comp (2 branches)  (beta_i=2, |Sp|=1*k)
     mu= 5 k=1 : sum m_i in [1,1]   (E2 alone would allow [1,4])
     mu= 5 k=2 : sum m_i in [2,6]   (E2 alone would allow [2,4])
     mu= 8 k=1 : sum m_i in [1,1]   (E2 alone would allow [1,7])
     mu= 8 k=2 : sum m_i in [2,9]   (E2 alone would allow [2,7])
     mu=12 k=1 : sum m_i in [1,1]   (E2 alone would allow [1,11])
     mu=12 k=2 : sum m_i in [2,13]   (E2 alone would allow [2,11])
```

Reading:

- **No special points.** `(E1)` collapses to `sum_i m_i = mu - 1` exactly, i.e. `(E2)` with equality and no local excess `epsilon_q`. But this configuration is **REFUTED outright**, independently of `(E1)`: `CHAU07-LINECOMP` (Chau, arXiv:0710.5212, corollary preceding Thm 1.2, registry status QUOTED-CHECKED) says no component of `A_f` is isomorphic to `C`. Each `h_i` is an affine rational curve with normalization `A^1`, so `h_i = A^1` iff `h_i` is smooth. Hence **every component of `S_F` is singular**, `Sp` is non-empty, and the equality case of `(E2)` is not forced.
- **One unibranch (cusp-like) special point per component.** `(E1)` reduces to exactly the `(E2)` budget `sum_i m_i <= mu - 1` and adds nothing. This is the configuration compatible with everything.
- **One node per component.** For `k = 1` this forces `m_1 = 1` (and then `n_p = 0`). For `k = 2` it is weaker than `(E2)` and adds nothing.

### 5.1 Lemma S04-1 (conditional on `(E1)`)

> **Lemma S04-1.** Let `F = (P,Q)` be a plane Keller counterexample whose non-proper set `S_F` is **irreducible** (`k = 1`) and has **exactly one** special point `p`, with `b` local branches of `S_F` through `p`. Assume `(E1)`. Then `b = 1`: the unique special point is unibranch. In particular `S_F` cannot be a rational curve whose only singularity is a node, nor one whose only singularity has three or more branches.

**Proof.** With `k = 1`, `Sp = {p}` and `beta_1 = b`, `(E1)` reads `mu - n_p = (mu - 1) + m_1 (b - 1)`, i.e.

```
  n_p = 1 - m_1 (b - 1).
```

Since `n_p >= 0` and `m_1 >= 1`, we get `m_1 (b - 1) <= 1`. Hence either `b = 1`, or `b = 2` and `m_1 = 1`, and `b >= 3` is impossible. (Exhaustive arithmetic check over `mu = 2..12`, `m_1 = 1..mu-1`, `b = 1..5` in output block E below: only these solutions occur.)

Suppose `b = 2` and `m_1 = 1`. Then `m_1 = sum_j e_j f_j = 1` forces a single missing sheet with `e_1 = f_1 = 1`. The meridian of `S_F` therefore acts on the `mu` sheets with cycle type `(1^{d_1}, 1^1) = (1^mu)`, i.e. as the identity. Since `S_F` is an irreducible plane curve, Zariski's theorem says `pi_1(C^2 - S_F)` is normally generated by one meridian of `S_F`; the monodromy representation `rho` therefore has image the normal closure of `rho(meridian) = id`, i.e. the trivial group. The covering `X - Sigma -> T - S_F` of degree `mu` would then split into `mu` disjoint copies of `T - S_F`. But `X - Sigma = A^2` minus a curve is connected, so `mu = 1` and `F` is an automorphism — contradicting that `F` is a counterexample. Hence `b = 2` is excluded and `b = 1`. `QED` (conditional on `(E1)`).

### Output block E

```
=== E. Lemma S04-1: irreducible S_F with exactly ONE special point ===
E1 with k=1, |Sp|={p}, b branches of S_F through p, beta_1 = b:
   mu - n_p = (mu-1) + m_1 (b-1)   =>   n_p = 1 - m_1 (b-1)
n_p >= 0 and m_1 >= 1 force m_1 (b-1) <= 1.
   b=1 : allowed m_1 values over mu=2..12 -> [1, 2, 3, 4, 5, 6, '...']
   b=2 : allowed m_1 values over mu=2..12 -> [1]
so b=1 (unibranch) leaves m_1 free; b=2 forces m_1=1; b>=3 is empty.

m_1 = 1 forces the missing-sheet multiset to be {(e,f)}={(1,1)}:
   decomps(1) = [((1, 1),)] -> the meridian of S_F is the IDENTITY
   on the mu sheets. S_F irreducible => pi_1(C^2 - S_F) is normally
   generated by that meridian (Zariski), so the monodromy image is
   trivial, the cover of T - S_F splits, and connectedness of A^2 - Sigma
   gives mu = 1: no counterexample. Hence b=2 is excluded too.
CONCLUSION (conditional on the UNREVIEWED identity (E1)):
   an irreducible S_F with exactly one special point must be UNIBRANCH
   there (cusp-like), never a node and never a >=3-branch point.
```

**Honest scope of Lemma S04-1.** It is conditional on `(E1)`, which is unreviewed `(F)` material, and on the hypothesis "exactly one special point", which is a very restrictive configuration — `Sp` also collects every point where the fibre count `n_p` differs from the generic `d_i`, not only the singular points of `S_F`, so "exactly one special point" is stronger than "exactly one singularity". It is **not** an exclusion of any `(mu, k)` cell of the enumeration, and it does not interact with the counts in section 3, where `(E1)` is carried as a free correction. It is a genuine but narrow consequence, stated so that it can be checked or refuted.

## 6. First unsupported step, and what survives

The round did **not** attempt a proof that some `(mu, k)` cell is empty. Where a proof attempt would have to start, and where it breaks:

**First unsupported step.** To turn this bookkeeping into an exclusion one needs an **upper bound on `K` in terms of `mu`** (or, equivalently, a constraint bounding `m'_i` that does not come from Jelonek). No such bound is in the framework note, in `docs/literature-statements.yaml`, or anywhere in `docs/route-ledger.md` that I located. The natural candidate is the other half of `JEL93-T15`, `deg F^{-1}(S_F) <= deg P deg Q - mu = K^2 r s - mu`, but its left-hand side is the degree of `Sigma`, which is **not** part of the passport as defined, and relating `deg Sigma` to `(mu, m_i, m'_i)` needs a fibre-degree adapter that I did not construct. Concretely, the step that fails is:

> *unsupported:* "since `mu <= 12`, the degrees `deg P = Kr`, `deg Q = Ks` are bounded, hence `m'_i` is bounded."

`mu` bounds nothing about `K`: `mu = deg_geo F` can be small while `deg P, deg Q` are arbitrarily large (already for automorphisms, `mu = 1` with unbounded degree). Any reader tempted to read the section-3 tables as finite lists must stop here.

**Second unsupported step (smaller).** `SING` is implemented as the necessary condition `m'_i r >= 2`. The true content of `CHAU07-LINECOMP` is that `h_i` is singular. A properly parametrized rational curve of bidegree `(m'_i r, m'_i s)` with `m'_i r >= 2` **may still be smooth** (it is smooth iff the parametrization is an isomorphism onto its image), so the implemented filter is strictly weaker than the theorem. Making it exact would require, for each `(m'_i, r, s)`, deciding whether a curve of that bidegree with one place at infinity can be smooth — a finite but unperformed computation.

**What survives as a reusable lemma.**

1. **(PROVED-HERE, elementary, verified on 7 controls.)** For a dominant `(P,Q)` and a component `C` of a fibre of `P`, `d_C = chi(C) + E_C + R` with `R` = intersection number of `{J(P,Q) = 0}` with `C`. The framework's `(FIB)` is the `R = 0` specialisation, and `R = 0` is exactly the Keller hypothesis. Consequently the summed form is `mu = chi(F_c) + E(c) + R(c)` for every `c`, with `R(c) = 0` under Keller — this is where `(ESC)` earns its Keller input, and it is the form to use when transporting `(ESC)` to any non-Keller control.
2. **(EXACT-COMPUTATION.)** Observation S04-A: with `K` free above 16, the passport set is infinite for every cell in the range; passport enumeration is a finite exclusion device only after `K` is fixed.
3. **(EXACT-COMPUTATION.)** For `k = 1` the recorded constraint system reduces, in practice, to `m_1 <= mu - 1`, "some `e_j >= 2`", and `r m_1 m'_1 >= mu + 3`. `(E2)`, Jelonek's bound, the retained-sheet condition, the `Q`-side escape identity and the no-line-component condition are all inert there.
4. **(PARTIAL, conditional on `(E1)`.)** Lemma S04-1.
5. **(REFUTED, unconditionally.)** The `(E1)` configuration "no special points", which would force equality `sum_i m_i = mu - 1` in `(E2)`, cannot occur: `CHAU07-LINECOMP` makes every component of `S_F` singular.

## 7. Literature comparison

| item here | classical statement it is or refines | how used |
|---|---|---|
| passport datum `(m'_i; {(e_j,f_j)}; m_i, d_i)` | Jelonek 1993 Thm 15 + Chau 2004 Thm 1 (both QUOTED-CHECKED in the repository registry) | imported at recorded scope |
| `JEL` filter | `JEL93-T15` first bound, `deg S <= (prod deg f_i - mu)/min_i deg f_i` | rewritten via `deg h_i = m'_i s`; the identification `deg h_i = max(m'_i r, m'_i s)` is elementary for a properly parametrized curve but is *my* step, not Jelonek's |
| `ESCP`, `ESCQ` | Chau 1999 Theorem C (`CHAU99-THMC`, read by a parallel reader, marked "spot-check before load-bearing use") | consistency verified exhaustively; `(ESC)` would strengthen Chau by identifying `t = -W`. **This strengthening is unproved here.** |
| `g >= 2` | `FRIEDLAND99-C52` after `KAL93-T1` | **verify at theorem level**: Friedland's recorded phrasing is "genus of the projective closure"; the `g` in `chi = 2 - 2g - n_inf` is the genus of the smooth completion. These agree only if the projective closure of a regular fibre is smooth, or if Friedland means geometric genus. I did not read the primary text. |
| `n'_inf >= 4` variant | `CHAU99-T46` | checked, inert |
| `SING` | `CHAU07-LINECOMP` | implemented as a strictly weaker necessary condition |
| `K >= 16` | Heitmann, as recorded in the framework note | **verify at theorem level**; I did not read Heitmann. Note the repository blocks `heitmann_corner_families_are_a_constraint` as REFUTED — that blocked inference concerns Heitmann's Thm 2.25/Cor 2.26 computer-search target lists, not the `gcd >= 16` bound, which is used here. |
| Lemma S04-1 | no classical counterpart located | new, conditional on `(E1)`; the Zariski normal-generation step is classical (Zariski–van Kampen) |
| repaired `(FIB)` | Riemann–Hurwitz; the observation that affine ramification of `Q|_C` is the `{J=0}` intersection is standard | used only as a control and as the Keller-entry point of `(ESC)` |

**Novelty.** Nothing in section 3 is claimed as novel mathematics. Observation S04-A and Lemma S04-1 are, as far as I checked (`docs/route-ledger.md` grepped for `passport`, `enumerat`, `degree bound`, `jelonek`, `chau`; `docs/proof-graph.yaml` `blocked_inferences` read in full), not recorded in the repository — but the repository's own word "passport" refers throughout to the unrelated **RNS passports** of the `r24`/`r26` degree-125 frontier, so a name collision, not prior art, is what the grep returns. Priority for Observation S04-A against the general literature is **unverified**; it is in any case an elementary remark.

## 8. Files

- `P-S04-passport-enumeration.md` — this packet.
- `P-S04-passport-enumeration-enum.py` — the enumerator (constraints switchable; `ESCP_OFFSET` is the mutation hook).
- `P-S04-passport-enumeration-controls.py` — controls A–E; imports the enumerator.
- `P-S04-enum-K16.out` — 47 lines, pasted complete in section 3.
- `P-S04-controls.out` — 91 lines, pasted complete across sections 4.1, 4.2, 5 and 5.1.

Environment: `python3` with `sympy 1.14.0` (`python3 -c "import sympy; print(sympy.__version__)"` -> `1.14.0`). The repository `/home/ert/proj/jc2` was not modified; `git status` was not altered by this round.
