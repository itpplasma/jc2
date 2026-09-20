# V-INV-B-fibres-1 — adversarial replication and scope verification

**Verifier.** Adversarial verifier (Opus 5, Claude Code), 20 September 2026.
Lens: **replication and scope**. Target: `P-INV-B-fibres-1.md` (idea
`INV-B-fibres-1`, claimed PARTIAL). `/home/ert/proj/jc2` read-only throughout.

**Verdict: CONFIRMED** for the main statement (Theorem A): true as stated,
proof valid. Two secondary findings:

1. **Theorem A needs neither AMS nor constancy of `J`.** §3.1 gives an
   independent proof (**PROVED-HERE**, no rectification, no compactification)
   of the strictly stronger **Theorem A\***: "`J` a nonzero constant" weakens
   to "`J` has no zero on `C`". The packet's only flagged import (AMS,
   recorded there as *not* verified at theorem level) is **removable**, so
   Theorem A is unconditional.
2. **One sub-claim is REFUTED** (§3 Step-4 parenthetical, §5.1 "Reading of
   Control 2"): "`J = 2xy+1` nowhere zero on `{x=1}`" is false, and the
   conclusion drawn from it — "`d_C=1` is a consequence of *constancy* of
   `J`, not of mere nonvanishing" — is false (§3.3). This is a wrong reading
   of a control; it does not touch Theorem A's proof.

Novelty: the packet's own verdict ("UNRESOLVED / presumed folklore, no
novelty claim made") is the honest one; see §5, where Theorem A turns out to
be a one-line corollary of the packet's own (S4). The header "What is new"
oversells the depth, not the truth.

## 1. Replication log — every script re-run

Environment: `python3 -c "import sympy; print(sympy.__version__)"` -> `1.14.0`
(identical to the packet). All commands run in the scratchpad `unblock/`
directory.

    for s in controls mate vertical; do
        python3 P-INV-B-fibres-1-$s.py > VREP/rep-$s.out 2>&1; echo "$s exit=$?"
        diff P-INV-B-fibres-1-$s.out VREP/rep-$s.out && echo IDENTICAL; done
    controls exit=0   IDENTICAL
    mate     exit=0   IDENTICAL
    vertical exit=0   IDENTICAL

Byte-identical re-runs. `P-INV-B-fibres-1-controls.py` seeds its randomised
Control 7 (`random.seed(20260920)`), so the run is deterministic, as claimed.

I then checked that the three fenced blocks pasted in the packet are the
*same bytes* as the `.out` files (a packet can paste a doctored transcript):
3 blocks, `64/24/38` lines, each **EQUAL** to its `.out` file. So "Full
output (64 / 24 / 38 lines, not truncated)" is accurate three times.
I read all three scripts: the oracles are independent of the theorem
(`deg_on_param` computes a degree from an explicit parametrisation), and no
script compares a result only to its own expectation.

**Section 5.4 (repository greps) also replicates, against a pinned revision.**
The ledger grep reproduces exactly (the quoted command omits `-E`; with
`grep -niE` it returns precisely the claimed lines 108, 212, 1429, 2796, 3892,
3906-3908, 4037, 4365, and 3906-3908 is indeed the whole-*irreducible*-fibre
AMS use). `grep -n blocked_inferences docs/proof-graph.yaml` returns **8811**
at today's HEAD `a86fc93f`, not 7642 — but `git show d5297d6e` (09-20 17:54,
the live state when the packet was written) gives exactly **7642**: honest
record, moving file. Re-verified at HEAD: no id or reason among the 115
`blocked_inferences` entries mentions Abhyankar/rectification/affine
line/`A^1` fibre component/`deg(Q`, and both ids the packet names exist.

## 2. Import audit — refuted or unreviewed claims consumed?

None. Checked one by one against `docs/literature-statements.yaml`:

* `CHAU04-T1` (line 38, `read: primary-text`, `QUOTED-CHECKED`): the packet's
  quotation of hypotheses and statement matches the registry verbatim,
  including the `deg = deg_y` frame caveat, which it carries explicitly and
  neutralises correctly (the conclusion used is about `S_F subset T`,
  invariant under the source linear change reaching the frame). Used only in
  B(iv) and Corollaries C/D, flagged each time.
* The *derived* `AUTHOR-PROOF` statement at registry line ~303 (hypothesis
  `r,s>1`) is explicitly **not** used — correct, it is unreviewed and narrower.
* `JEL93-T15` (19), `KAL93-T1` (141, caveat carried, Corollary D only),
  `KAL93-NOMULT` (151, reproved in-packet as (S1)/(S2)), `FRIEDLAND99-C52`
  (160), `CHAU12-SAMEGENUS` (183): all `QUOTED-CHECKED`, used as described.
* The unreviewed (F) identities (FIB), (ESC), (E1) are **not** used in
  Theorems A/A'/B or Corollaries C/C'; §4.2 quarantines the (ESC)-conditional
  items as CONJECTURE with a correct non-contradiction note. Heitmann and
  Suzuki/Ha–Le enter only §5.2 and Corollary D, flagged unverified, and
  Corollary D is declared weaker than Friedland 1999 Cor. 5.2 — correct.

## 3. Independent check of the main computation, by a different method

### 3.1 Independent proof (PROVED-HERE) — no AMS, no rectification

> **Theorem A\* (PROVED-HERE).** Let `P,Q in C[x,y]`, `c in C`, and let `C`
> be a closed irreducible curve contained in `{P=c}` with `C iso A^1` as an
> abstract variety. Assume `J(P,Q)` has **no zero on `C`** (e.g. `J` a nonzero
> constant: the Keller case). Then `Q|_C : C -> A^1` is an isomorphism,
> `d_C = 1`, `C` has one puncture, `Q|_C` has a pole of order 1 there, and
> `E_C = 0`.

*Proof.* Let `phi = (f,g) : A^1 -> C` be an isomorphism, so `C[f,g] = C[t]`.
Pick `R in C[x,y]` with `R(f,g) = t`; differentiating, `R_x f' + R_y g' = 1`,
so `(f',g')` never vanishes simultaneously (immersivity — proved, not
assumed, and needing no smoothness input). From `P(f,g) = c`,
`P_x f' + P_y g' = 0`. Put `q := Q(f,g)`, so `Q_x f' + Q_y g' = q'`. With
`M(t) := [[P_x,P_y],[Q_x,Q_y]]|_{phi(t)}`, `det M = J(phi(t)) != 0`:

    M . (f',g')^T = (0, q')^T   =>   (f',g')^T = (q'/J|_C) . (-P_y, P_x)^T|_C .

If `q'(t_0) = 0` then `f'(t_0) = g'(t_0) = 0`, contradiction. So `q' in C[t]`
has no zero, hence is a nonzero constant, hence `q = a t + b` with `a != 0`.
So `Q|_C` is an isomorphism; `C iso A^1` has one puncture; `at+b` has a simple
pole at `t = infinity`, so no puncture keeps `Q` finite and `E_C = 0`. []

A different route: the packet rectifies `C` to `{x=0}` by AMS and reads
`1 = G(0,y)Q_y(0,y)`; here nothing is rectified and no automorphism of `A^2`
appears. Hence (a) Theorem A is not conditional on AMS, so the packet's one
"verify at theorem level" flag can be dropped, and (b) the hypothesis is
weaker (`J` nonvanishing *along `C`*).

### 3.2 Exact computations backing §3.1 (EXACT-COMPUTATION)

`python3 V-INV-B-fibres-1-independent.py` (full output in
`V-INV-B-fibres-1-independent.out`) checks `J|_C (f',g') = q' (-P_y,P_x)|_C`
symbolically and reads off `deg q`:

* **A.** `P=x, Q=y+x^3`, `C={x=0}`: identity True, `q=t`, `deg 1` (hand case).
* **B. curved, non-rectified `A^1` fibre** — where the packet needs AMS and
  this proof does not: `P = x+(y+x^2)^3`, `Q = y+x^2` (`J=1`), fibre
  parametrised `t -> (c-t^3, t-(c-t^3)^2)` (degree 6, not a coordinate line).
  For `c = 0, 2, -5/3`: identity True, `q = t`, `deg = 1`. **PASS.**
* **C./D. mutations** with `J|_C` vanishing: `(x+x^2y, y^2)` on the `A^1`
  component `{x=0}` of the *reducible* fibre `{P=0}` gives `q=t^2`, `q'=2t`;
  `(x, xy^2+y)` on `{x=1}` gives `q=t^2+t`, `q'=2t+1`. Both `deg = 2`; the
  identity still holds, and what fails is exactly `J|_C != 0`.

A **second, independent characterisation of `d_C`** (no parametrisation) in
`V-INV-B-fibres-1-elim.py` / `.out`: count `#{P=c,Q=d}` by elimination. For
the curved Keller fibre, `c in {0,2}`, `d in {0,1,7/2}`: exactly **1** point
every time; for the non-Keller controls, 2 every time. Same `d_C`.

### 3.3 REFUTED sub-claim of the packet (§3 Step 4, §5.1 Reading of Control 2)

`python3 V-INV-B-fibres-1-scope.py` (output `V-INV-B-fibres-1-scope.out`):

    J = 2*x*y + 1   J|_{x=1} = 2*y + 1   zeros on the component: [-1/2]
    J at (x,y)=(1,-1/2): 0

So "`J = 2xy+1` nowhere zero on `{x=1}`" is **false**: `J` vanishes at
`(1,-1/2)`, exactly where `q' = 2t+1` vanishes. The packet's inference —
"**constancy** of `J`, not mere nonvanishing, is load-bearing" — is therefore
unsupported, and §3.1 shows it is false. Witnesses with `J` non-constant but
nowhere zero on `C`, all giving `d_C = 1` (same script, TEST 2):

    P = x,        Q = x y^2 + y,    C={x=0}: J=2xy+1      J|_C=1, q=t,  deg 1
    P = x + x^2 y, Q = y,           C={x=0}: J=2xy+1      J|_C=1, q=t,  deg 1
    P = x,        Q = x^3 y^4 + y,  C={x=0}: J=4x^3y^3+1  J|_C=1, q=t,  deg 1

**Scope repair (a strengthening, not a restriction):** replace "Keller input
#4: `J` is constant, not merely nonvanishing" by "`J` has no zero on `C`" and
delete the Control-2 gloss. Control 2 still shows correctly that `d_C=1` is
not a consequence of the fibre *shape*; it does not separate constancy from
nonvanishing, because on `{x=1}` the map is not even étale there.

## 4. First bad step

**In Theorem A: none.** Step 1 (closed + reduced + abstractly `A^1` gives
`C[f,g]=C[t]`), Step 2's AMS hypothesis check (honestly flagged), Step 3's
`k>=2 => dP|_{x=0}=0`, Step 4's `1 = G(0,y)Q_y(0,y) =>` both constant (`C[y]`
a domain, unit product) and Step 5's `jac(alpha)` transport are all correct.
The *first defect anywhere in the packet* is the Control-2 reading (§3.3),
which is commentary, not proof.

**Downstream (checked anyway).** (S3)'s miracle flatness is correctly applied
(`Y` normal surface `=> CM`, `T` regular, `pi` finite with 0-dimensional
fibres); B(iii)'s decomposition `mu = n + sum_j a_j f_j` is correct, including
the Zariski-main-theorem step `Cbar_i = C_i` and `m_i = 1`. The first
non-self-contained step is where the packet says: **B(iv)**, resting wholly on
`CHAU04-T1` at registry level; the `F_2=(x,xy^2+y)` control in §5.3 correctly
shows B(iii)(b) is not vacuous by topology, so the import cannot be dropped
for free. Corollary C' and the passport consequence follow, using
`chi = 1 <=> C iso A^1` for a *smooth* connected affine curve, true by (S2).

## 5. Novelty note

* **Not in the repository.** Greps over `docs/route-ledger.md`,
  `docs/proof-graph.yaml` (nodes and `blocked_inferences`) and `research/`
  return no component-level `A^1` rigidity statement; the single AMS use
  (ledger 3906-3908, `R30_E_SPECIAL_FINITE_MONODROMY_COORDINATE`) rectifies a
  **whole irreducible** fibre under extra hypotheses — strictly different.
* **But it is not deep, and the "What is new" header oversells that.** The
  round framework (§1, classical list) already states "every fibre component
  `C` of `P=c` is a smooth affine curve and `Q|_C` is unramified", and the
  packet reproves it as **(S4)** (étale base change along `{u=c} -> T`).
  Given (S4), Theorem A is one line: `Q|_C` is an étale `A^1 -> A^1`, i.e. a
  polynomial `q` with `q'` nowhere zero, so `q' = const != 0` and `deg q = 1`.
  The packet states (S4) and then proves Theorem A in five steps through AMS
  without noticing that its own §1 already closes it. So the content is
  "classical input + one line", consistent with the packet's own
  "UNRESOLVED / presumed folklore, no novelty claim made", which I accept.
  Nothing matching was found in `docs/literature.md` either; priority stays
  unverified, so no novelty claim should be promoted.
* **Usable:** the statement itself (a free structural fact, now unconditional
  and in the stronger form A\*), and B(iii)/Lemma B3's decomposition, for
  which I found no match either way.

## 6. Files written (scratchpad only; repository untouched)

`V-INV-B-fibres-1-replication.md` (this file), `V-INV-B-fibres-1-{independent,
elim,scope}.py` with their `.out`, `VREP/rep-{controls,mate,vertical}.out`.
