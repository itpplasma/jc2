# V-INV-B-fibres-1 — adversarial verification, lens: mathematical correctness

**Verifier.** Opus 5 (Claude Code), 20 September 2026. Target:
`P-INV-B-fibres-1.md` (`INV-B-fibres-1`, claimed PARTIAL). `/home/ert/proj/jc2`
read-only; nothing there created, modified, committed or pushed.

**Verdict: CONFIRMED** for the main statement (Theorem A) — and *stronger than
claimed*: it is **unconditional**, the Abhyankar–Moh–Suzuki import being
removable (section 2). Two citation-level scope repairs are needed downstream
for B(iv), C, C', D (section 4); the novelty claim drops further (section 5).

| Item | Finding |
|---|---|
| Theorem A (1)–(4), Theorem A' | **CORRECT as stated**; AMS not needed; see section 2 |
| (S1)–(S4), Theorem B(i)(ii)(iii), Lemma B3 | CORRECT (checked in detail, incl. the miracle-flatness argument in (S3)) |
| Theorem B(iv) | Correct only with the *implicit* hypothesis `A != 0` in CHAU04-T1's parametrisation — repair **S2** |
| Corollary C | Its `JEL93-T15` clause over-reads the registered statement — repair **S1**; conclusion survives via CHAU04-T1 |
| Corollaries C', D | Inherit S1/S2. D's self-assessment ("not new, weaker than Friedland 1999") is honest and I agree |
| Section 4.2 (C-ESC-*) | Correctly quarantined as CONJECTURE; consistency note right |
| Section 5 controls | Replicated (section 3); one wrong line number in 5.4, conclusion stands |

## 1. First bad step

**In Theorem A: none.** I re-derived each step from the *statement*, not the
prose:

* Step 1 ✔. `{P=c}` is smooth by (S2), hence regular, so its local rings are
  domains and irreducible components are disjoint connected components; `C`
  reduced is therefore a closed subscheme and `C[x,y] ->> O(C) = C[t]`. AMS's
  hypothesis is verified, not assumed.
* Step 3 ✔. `(Ptil,Qtil)` is Keller since `J(P o alpha, Q o alpha) =
  (J(P,Q) o alpha) jac(alpha) = kappa jac(alpha)`, `jac(alpha) in C^*`; `k >= 2`
  then kills `Ptil_x` and `Ptil_y` on `{x=0}`, contradicting (S1).
* Step 4 ✔. `Ptil_y|_{x=0} = 0`, `Ptil_x|_{x=0} = G(0,y)`, so
  `G(0,y) Qtil_y(0,y) = 1` in `C[y]` and `C[y]^* = C^*`.
* Step 5 ✔. `Q o alpha = jac(alpha) Qtil`, so `Q|_C` pulls back to the
  isomorphism `jac(alpha)(lambda y + c_0)`; one puncture, pole order 1, `E_C=0`.

**In Theorem B: (iv)**, as the packet says — my objection is sharper (S2). **In
Corollary C: the `JEL93-T15` clause** "every component of `S_F` is a polynomial
curve ... so `h_1^nu iso A^1`" (S1). Neither is fatal; both are repairable from
imports the packet already makes.

## 2. Theorem A is unconditional — the AMS import is removable

The packet's headline is "PROVED-HERE **modulo** AMS", and its own section 6.2
flags AMS as *not* read at theorem level. That conditionality is unnecessary.

> **PROVED-HERE (this file, complete).** `J(P,Q) = kappa in C^*`, `c in C`, `C`
> an irreducible component of `{P=c}` with `C iso A^1`. Then `Q|_C` is an
> isomorphism onto `A^1`.

*Proof.* Let `phi: A^1 -> C subset A^2`, `phi(t) = (f(t),g(t))`, be an
isomorphism onto `C`; `f,g in C[t]` since `C` is closed in `A^2`.
(1) `P(f,g) = c` identically, so `P_x(phi) f' + P_y(phi) g' = 0` in `C[t]`.
(2) `(P_x,P_y)` is nowhere `(0,0)` (Keller: `J != 0`), so the annihilator of
`(P_x,P_y)(phi(t))` is spanned by `(-P_y,P_x)(phi(t))`.
(3) `phi` is an isomorphism onto a smooth closed curve, so `d phi_t != 0`, i.e.
`(f',g')(t) != (0,0)` for all `t`.
(4) Hence `(f',g') = lambda . (-P_y,P_x)(phi)` with `lambda(t) != 0` for all
`t`; `lambda` is regular on `A^1` (`= -f'/P_y(phi)` where `P_y(phi) != 0`,
`= g'/P_x(phi)` where `P_x(phi) != 0`; these opens cover by (2)), so
`lambda in C[t]` is nowhere zero, hence `lambda in C^*`.
(5) `q(t) := Q(phi(t))` has
`q' = Q_x(phi) f' + Q_y(phi) g' = lambda . (P_x Q_y - P_y Q_x)(phi) = lambda kappa`,
a nonzero constant. (6) So `deg q = 1` and all four conclusions follow. []

Step (5) is exactly the packet's own (S4) ("`Q|_C` is unramified"), which is
also stated verbatim in the framework the author was handed
(`00-framework.md` line 17). A nowhere-ramified polynomial self-map of `A^1`
has nowhere-vanishing, hence constant, derivative. **AMS, the rectification,
and Steps 1–3 of the packet are not needed at all.** The status line for
Theorems A and A' should read *PROVED-HERE, unconditional*. Identity (5) is
certified symbolically below (T4).

## 3. Replication log

`python3 -c "import sympy; print(sympy.__version__)"` -> `1.14.0`; cwd = this
scratchpad. My scripts are independent of the packet's (I did not run or reuse
them): `V-INV-B-fibres-1-replication.py`, `V-INV-B-fibres-1-shortcut.py`.

### 3.1 `python3 V-INV-B-fibres-1-replication.py` (verbatim excerpt)

```
== T1: curved A^1 fibre components of genuine Keller pairs ==
  P=x+y^2, Q=y: J=1 const=True; P|_C-c=0; Q|_C=t; deg_t=1; d/dt=1
  P=x+y^2, Q=y+(x+y^2)^3: J=1 const=True; P|_C-c=0; Q|_C=c**3 + t; deg_t=1; d/dt=1
  P=x+y^3, Q=y: J=1 const=True; P|_C-c=0; Q|_C=t; deg_t=1; d/dt=1
  P=y, Q=x+y^5: J=-1 const=True; P|_C-c=0; Q|_C=c**5 + t; deg_t=1; d/dt=1
  P=x+(y+x^2)^4, Q=y+x^2: J=1 const=True; P|_C-c=0; Q|_C=t; deg_t=1; d/dt=1
== T2: mutation (J nonvanishing along the sampled fibre but NOT constant) ==
  P=x+y^2, Q=y^2+(x+y^2)*y: J=x + y**2 + 2*y const=False; Q|_C=c*t + t**2; deg=2
  P=x, Q=x*y^2+y (c=1): J=2*x*y + 1 const=False; Q|_C=t**2 + t; deg=2
```

T1 is a **stronger positive control than the packet's Control 1**, which only
samples the already-rectified lines `{x=c}`, on which the packet's Steps 1–3 are
vacuous. T1 uses genuinely curved `A^1` fibre components (parabola, cubic, a
quartic in the twisted coordinate `y+x^2`); `d_C = 1` in all five. T2 is the
mutation on constancy of `J`.

### 3.2 `python3 V-INV-B-fibres-1-shortcut.py` (verbatim excerpt)

```
== T4: exact identity (d/dt)Q(f,g) = lambda*J(P,Q), (f',g') = lambda*(-P_y,P_x) ==
   trial 0..5: q' == lam*J|_C  -> True (6/6)
   ALL PASS
== T6: F_2=(x, x*y^2+y) vertical-line control (non-Keller) ==
   J = 2*x*y + 1
   F^-1(1,1), F^-1(2,-3), F^-1(1/5,7): 2 points each
   F^-1(0,0), F^-1(0,1), F^-1(0,5/3): 1 point each
   branch: (-sqrt(4*d*eps + 1) - 1)/(2*eps)  limit eps->0: -oo
   branch: (sqrt(4*d*eps + 1) - 1)/(2*eps)  limit eps->0: d
```

(The compressed block above omits no result, only repetition; the six T4 lines
and T5 are in the script's stdout, which I ran.) T4 certifies step (5) of
section 2 as an exact polynomial identity for pseudo-random `(P,Q,f,g)` with
free `lambda`. T6 independently reproduces the packet's sharpest control: `F_2`
realises alternative (b) of B(iii) with `mu = 2`, `n = 1`, `S_F = {u=0}`. I
endorse the packet's conclusion: **B(iv) cannot come from fibre topology
alone.**

### 3.3 Counterexample search — negative

A counterexample would need a polynomial `q` on `A^1` with `q'` vanishing
somewhere yet `q' = lambda kappa` constant; impossible. The standing controls
agree: `(x,y+x^N)` and the five T1 pairs are positive; `F_m = (x,xy^m+y)` and
`G_N = (xy,y^N)` (`J = N y^N`, `Q|_{x=0} = y^N`, `d_C = N`) break the
conclusion but also the hypothesis; the Kummer pairs and `(H^3,H^5)` are
outside the quantifier (rational, resp. `J = 0`). **No counterexample exists.**

### 3.4 Repository checks redone

* `grep -n "blocked_inferences" docs/proof-graph.yaml` -> **8811**, not 7642 as
  the packet's 5.4 states (file has 9316 lines). I listed every blocked id from
  8811 to EOF. **The packet's conclusion is nonetheless correct**: none concerns
  AMS rectification, `A^1` fibre components or `deg(Q|_C)`.
  `kaliman_s_irreducible_fibre_reduction_changes_target` is respected (only
  Corollary D uses Kaliman, and says so);
  `polynomial_primitive_implies_unramified_projection` (REFUTED) is a different
  statement — about the generic `x`-projection, not `Q|_C`.
* `grep -nEi "affine line component|A\^1 component" docs/proof-graph.yaml` is
  empty: the packet's "not in the registry" claim holds.

## 4. The two scope repairs (downstream of Theorem A)

**S1 — Corollary C must not cite JEL93-T15 for `h^nu iso A^1`.** The registered
statement (`docs/literature-statements.yaml` line 19–27) is: "*S is empty or a
**uniruled** hypersurface of degree at most ...*". Uniruled, for a curve, gives
*rational* — `h^nu` is an open subset of `P^1` — **not** one place at infinity.
If `h^nu` were `C^*`, `u|_h` would be a nonconstant Laurent polynomial and could
**miss a value** (e.g. `u = t` on `C^*` misses `0`), which is precisely the
value `c` the argument needs to hit. So "nonconstant => surjective" does not
follow from JEL93-T15 as registered.
*Repair:* delete the JEL93 step. CHAU04-T1, already imported, supplies a
**polynomial** parametrisation `xi in C |-> (A xi^{md} + lower, ...)` of each
component, so `u|_h` is an honest one-variable polynomial of degree `md >= 1`,
hence surjective. Corollary C survives unchanged with this substitution; the
unaffected conclusion should be restated as "modulo CHAU04-T1 alone".

**S2 — B(iv) rests on an implicit `A != 0`.** The quoted CHAU04-T1 says the
component is parametrised by `xi -> (A xi^{md} + lower, B xi^{me} + lower)`.
The exclusion of case (b) uses *only* that the first coordinate is nonconstant,
which needs `A != 0`; with `A = 0` the parametrisation permits exactly the
vertical component `{u=c}` that (b) describes. The registry's `our_notation`
field does assert the degrees are *exactly* `(mr, ms)` (so `A,B != 0`), and the
entry is `read: primary-text`, `QUOTED-CHECKED` — but the load-bearing clause is
in the paraphrase, not in the quoted statement. *Repair:* B(iv), C, C', D must
carry "CHAU04-T1 **with `A != 0`**" explicitly, and that clause should be
spot-checked against Chau's text before any promotion. This is the single point
on which the whole reducible-fibre content of the packet turns; the `F_2`
control in 5.3 shows it is not free.

Two notes, not repairs. (a) The case `n = 1` of Corollary C needs no Chau: if
the whole fibre is `A^1`, rectify to get `P - c = xG` with `V(xG) = V(x)` and
`x` not dividing `G`, so `G in C^*`, `P` is a coordinate and `mu = 1`. Only
`n >= 2` carries Chau-dependent content. (b) Section 5.2's "no mate for
`x(1+xy)`" leans on Heitmann's `K >= 16`, unverified here; the bounded linear
solve stands alone and is correctly labelled bounded.

## 5. Novelty note

The packet says "short, possibly classical / presumed folklore, priority not
verified". **I downgrade it further.** The framework handed to the author
already states as classical (line 17) that `Q|_C` is unramified on every fibre
component; Theorem A is then the two-line corollary that an unramified
polynomial self-map of `A^1` has degree 1. It is a *free structural fact* in
the KAL93-NOMULT drawer, as the packet recommends — but the AMS apparatus gives
it an unearned appearance of depth and leaves it conditional on an unread
paper. Nothing in the blocked-inference list, the ledger or the registry states
it, so it is a legitimate passport gap-filler; it is not a mechanism, and says
nothing about the `chi(C) <= 0` components where a counterexample would live.

Worth keeping: **Lemma B3** (`mu = n + sum_j e_j f_j` over a line whose preimage
splits into `A^1`s) and the **`F_2` control** of 5.3, which pins down what a
Keller-only proof of B(iv) must use. Corollary D is prior art in strictly
stronger form (Friedland 1999 Cor. 5.2), as the packet itself states.

**Files.** This report; my scripts `V-INV-B-fibres-1-replication.py`,
`V-INV-B-fibres-1-shortcut.py`.
