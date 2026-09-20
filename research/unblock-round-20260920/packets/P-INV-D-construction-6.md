# P-INV-D-construction-6 — one-puncture fibre components carry no escape

**Author route.** Opus executor for idea `INV-D-construction-6`, 20 September 2026.
Framework: `00-framework.md` (coordinator, same day). Repository `/home/ert/proj/jc2`
read-only; nothing in it was edited.

**Status.**
- Theorem A, Theorem B, Proposition C, Corollary D: **PROVED-HERE** (complete proofs below).
- Corollary E (`a = 1` case of the fibre corollary): **PROVED-HERE**, with
  Abhyankar–Moh–Suzuki imported as a named classical theorem.
- Corollary F (`a >= 2` fibre corollary, `mu = a`): **CONJECTURE**, conditional on the
  unreviewed identity `(ESC)`.
- Scans and controls: **EXACT-COMPUTATION** (three scripts, commands and outputs pasted).

**What is new.** The idea file claimed `C ~= A^1 => d_C = 1 => E_C = 0` and proposed to
route the general case through `(FIB)`. This packet (i) gives the five-line proof of that
claim from the two named Keller facts alone, with no Riemann–Hurwitz input at all, and
(ii) *strengthens* the second step: the hypothesis "rational with one puncture" is not
needed — **every** component of **every** fibre of a Keller `P` that has exactly one place
at infinity is automatically of genus `0`, hence `~= A^1`, hence has `d_C = 1` and
`E_C = 0`. The genus is an output, not an input. In particular no fibre component of a
Keller map has `(g, n_inf) = (g >= 1, 1)`; this re-proves, in a different sector, the
genus-one differential mechanism of
`research/r30-general-polar-rules/frontier-survivor-gluing-20260919/187-irreducible-fiber-genus-filter/`
and extends it there from `g = 1` to all `g >= 1`.

**What it does NOT claim.** No progress on JC2. No bound on `mu`. No exclusion of any
counterexample passport: the result is vacuous exactly when every fibre component has
`n_inf >= 2`, and Briançon's polynomial (scanned below) shows that critical-point-free
plane polynomials with no `A^1` component and no one-puncture component exist. The fibre
corollary `mu = a` is conditional on `(ESC)`, which is an **unreviewed (F) identity**
owned by S02/S05 and is not established here. Nothing here is a detector-free mechanism
in the sense of the framework: it is a *constraint on the fibre half of the passport*.

## 1. Setting and definitions

`P, Q in C[x,y]` with `J(P,Q) = P_x Q_y - P_y Q_x = J in C^*` (Keller; over `C` a nowhere
vanishing Jacobian is constant). `F = (P,Q) : A^2 -> A^2`.

Fix `c in C`. `P^{-1}(c)` is the closed subscheme `V(P - c) subset A^2`. Let `C` be an
irreducible component of it, taken with its reduced structure (Lemma 1 below shows the
scheme is already reduced). `C` is a smooth affine irreducible curve over `C`; let
`Cbar` be its smooth projective model, `g = g(Cbar)` its genus, and
`Sigma_inf = Cbar \ C` the set of punctures, `n_inf = |Sigma_inf| >= 1`.

`q := Q|_C in O(C)`. Since `Q` is regular on `A^2`, `q` is regular on `C` and extends to a
morphism `qbar : Cbar -> P^1`. Set

    d_C := deg(qbar : Cbar -> P^1)        (0 if q is constant),
    E_C := sum over p in Sigma_inf with qbar(p) != infinity, of e_p,

where `e_p` is the ramification index of `qbar` at `p`. `E_C` is the framework's *escape
multiplicity*: the punctures counted are exactly the places of `C` at which both `P` (which
is the constant `c`) and `Q` stay finite, i.e. the places at which the fibre branch leaves
`X = A^2` without leaving the target — the points of the missing divisors of
`Y = Spec Cbar_A` lying over `(c, q(p))`.

`chi(C) = 2 - 2g - n_inf`.

**Lemma 1 (Keller fact 1).** `dP` is nowhere zero on `A^2`, every fibre of `P` is a smooth
reduced affine curve, its irreducible components are pairwise disjoint, and for every
`p in C` the tangent line is `T_p C = ker(d_p P)`.
*Proof.* `dP ^ dQ = J dx ^ dy` with `J != 0`, so `dP` cannot vanish at any point. Hence
`V(P - c)` is smooth of pure dimension 1 everywhere, so reduced, and a smooth scheme has
disjoint connected components; each component is irreducible because it is smooth and
connected. The tangent space of the smooth hypersurface `P = c` is the kernel of `d_pP`. []

**Lemma 2 (Keller fact 2).** `dq` is nowhere zero on `C`; in particular `q` is nonconstant.
*Proof.* At `p in C`, `d_pP ^ d_pQ != 0` means `d_pP, d_pQ` are linearly independent in the
cotangent space `T_p^*A^2`. Hence `d_pQ` does not annihilate the line
`ker(d_pP) = T_pC`, i.e. `d_p(Q|_C) != 0`. A constant `q` would have `dq = 0` everywhere. []

Lemmas 1 and 2 are the *only* uses of the Keller hypothesis in sections 2–4. They are the
two named Keller inputs of the framework's filter item (b): `dP != 0` and `dP ^ dQ != 0`.

## 2. Theorem A — the five-line proof (PROVED-HERE)

**Theorem A.** Let `C` be a component of a fibre of a Keller `P` and suppose `C ~= A^1`.
Then `Q|_C : C -> A^1` is an isomorphism; in particular `d_C = 1` and `E_C = 0`.

*Proof.* (1) By Lemma 2, `dq` is nowhere zero on `C`. (2) Fix an isomorphism `C ~= A^1`
with coordinate `t`, so `O(C) = C[t]` and `q = q(t) in C[t]`; the differential condition
says the polynomial `q'(t)` has no zero in `C`. (3) `q' = 0` identically is excluded
(it would vanish at every point), so `q'` is a nonzero polynomial with no complex root,
hence by the fundamental theorem of algebra `q' = a in C^*` and `q(t) = a t + b`, an
isomorphism `C -> A^1`; therefore `d_C = deg(qbar) = 1`. (4) `Cbar = P^1` has the single
puncture `t = infinity`, and there `qbar(infinity) = infinity` because `deg q = 1 >= 1`.
(5) So no puncture of `C` carries a finite value of `Q`, the sum defining `E_C` is empty,
and `E_C = 0`. []

**Remark A1.** The proof uses no Riemann–Hurwitz, no Euler characteristic and no
`(FIB)`: only Lemma 2 and the fundamental theorem of algebra. `(FIB)` is therefore a
*consistency check* here and not an input: `d_C = chi(C) + E_C` reads `1 = 1 + 0`.

**Remark A2 (where the Keller hypothesis enters).** Step (1) is the sole place. Dropping
it breaks the conclusion immediately: `P = x`, `Q = y^2` has every fibre `~= A^1` but
`q = t^2`, `q'(0) = 0`, `d_C = 2` (negative control, section 6).

## 3. Theorem B — one puncture, genus not assumed (PROVED-HERE)

The task asked for the rational one-puncture case. That case is formally the same
statement, because a smooth affine curve with `g = 0` and `n_inf = 1` *is* `A^1`
(`Cbar ~= P^1` since a genus-zero curve over `C` has a rational point; removing one point
gives `A^1`), so Theorem A applies verbatim. The following is strictly stronger: the
genus hypothesis can be dropped, because one puncture already forces `g = 0`.

**Theorem B.** Let `C` be a component of a fibre of a Keller `P` with exactly one place at
infinity, `n_inf = 1`. Then `g(Cbar) = 0`, `C ~= A^1`, `q = Q|_C` has a simple pole at the
puncture, `d_C = 1`, `E_C = 0`, and `chi(C) = 1`.

*Proof.* Write `p` for the unique puncture and `ord_p` for the valuation of the local ring
of `Cbar` at `p`.
(1) `q in O(C)` is nonconstant (Lemma 2) and its only possible pole on `Cbar` is `p`;
if it had no pole it would lie in `H^0(Cbar, O) = C`. So `ord_p(q) = -e` with `e >= 1`.
(2) In characteristic `0`, `ord_p(dq) = ord_p(q) - 1 = -e - 1` whenever `ord_p(q) != 0`.
(3) By Lemma 2 the rational 1-form `omega := dq` is regular and nowhere vanishing on `C`,
so its divisor on `Cbar` is supported at `p`: `div(omega) = (-e-1) p`.
(4) The degree of a canonical divisor is `2g - 2`, so `2g - 2 = -e - 1`, i.e.
`2g = 1 - e <= 0`. Hence `g = 0` and `e = 1`.
(5) `g = 0`, `n_inf = 1` gives `C ~= A^1`; `q` has a single simple pole on
`Cbar ~= P^1`, so `d_C = 1`; the only puncture carries `q = infinity`, so `E_C = 0`. []

**Remark B1.** The only extra classical input over Theorem A is `deg(K_Cbar) = 2g - 2`.
No `(FIB)`, no Riemann–Hurwitz for `qbar`, no Euler-characteristic identity.

**Proposition C (corollary of step (4)).** No component of any fibre of a Keller `P` has
`n_inf = 1` and `g >= 1`. In particular there is no genus-one, one-puncture fibre
component. (Immediate: `2g = 1 - e <= 0`.)

### 3.1 Exactly where the argument stops for `n_inf >= 2`

Two independent ingredients fail, and the *conclusion itself* is false, not merely
unproved.

1. **Theorem A, step (3)** used `O(C)^* = C^*` in the guise of the fundamental theorem of
   algebra. `O(C)^* = C^*` holds automatically when `n_inf = 1` (a unit has divisor
   `a p` of degree `0`, so `a = 0` and the unit is constant). For `n_inf = n >= 2` the unit
   group has rank up to `n - 1` (Rosenlicht), and `dq` nowhere zero only gives
   `dq = u * omega` with `u in O(C)^*` and `omega` a generator of `Omega^1_C` when that
   sheaf is free. A nonconstant `u` is then allowed and `q` need not be a coordinate.
2. **Theorem B, step (3)** used that `div(omega)` is concentrated at the single puncture,
   which turned the global degree `2g - 2` into one equation in one unknown `e`. With
   `n_inf >= 2` one only gets `sum_i m_i = 2g - 2` over the punctures, with the individual
   `m_i in Z` unconstrained; no contradiction follows.

**The conclusion fails at `n_inf = 2`.** Take `C = C^* = Spec C[z, 1/z]` (`g = 0`,
`n_inf = 2`). Let `q in C[z,1/z]` satisfy the Lemma-2 condition, i.e. `q'` has no zero in
`C^*`. Write `q' = z^j h(z)` with `h in C[z]`, `h(0) != 0`; `h` has no root in `C^*` and
none at `0`, so `h` is a nonzero constant and `q' = a' z^j`, a unit. `j = -1` is impossible
(`a' log z` is not a Laurent polynomial), so with `k := j + 1 != 0`

    q = a z^k + b,   a = a'/k in C^*,  k in Z \ {0},  b in C.

Then `d_C = |k|`, `chi(C) = 0`, and the puncture `z = 0` (if `k > 0`) or `z = infinity`
(if `k < 0`) carries the finite value `b` with ramification index `|k|`, so

    E_C = |k| >= 1 > 0.

So one-puncture-ness, not smoothness or rationality, is what kills the escape.

## 4. The `C^*` case belongs to S12-unit-fibre (stated, not developed)

The computation just made is exactly the statement the idea file assigned to the
unit-fibre / D0-18 seed: **if a component `C` of a Keller fibre is isomorphic to `C^*`,
then in a coordinate `z` with `O(C) = C[z,1/z]` one has `Q|_C = a z^k + b` with
`a != 0`, `k != 0`, and `d_C = E_C = |k|`, `chi(C) = 0`, so `(FIB)` reads `|k| = 0 + |k|`.**
This is recorded here only as a boundary marker for Theorem B; per the task it is **not
developed**. Owner: `P-S12-unit-fibre.md` (S12-unit-fibre lane).

*One correction to the idea file.* The idea file states the `C^*` normal form as
`Q|_C = c z^k`. The unramifiedness condition alone does not remove the additive constant
`b`: `q = a z^k + b` is equally admissible. The escape count `E_C = |k|` and `d_C = |k|`
are unaffected, so the seed's arithmetic survives; only the normal form needs the constant.

## 5. The fibre corollary

**Corollary D (PROVED-HERE, unconditional).** For every `c` and every fibre `P^{-1}(c)`,
the escape multiplicity is carried entirely by components with at least two places at
infinity:

    E(c) = sum over components C of P^{-1}(c) of E_C
         = sum over the components with n_inf(C) >= 2 of E_C.

*Proof.* Theorem B gives `E_C = 0` for every component with `n_inf(C) = 1`. []

Equivalently, using `chi(C) = 2 - 2g - n_inf`: the components that can escape are exactly
those with `chi(C) <= 0`, since `n_inf >= 2` gives `chi <= 2 - 0 - 2 = 0`. (The idea
file's slogan "all escape lives on components with `chi(C) <= 0`" is thus correct, and
Theorem B shows the sharper statement that the relevant invariant is `n_inf`, not `chi`.)

**Corollary E (PROVED-HERE, with Abhyankar–Moh–Suzuki imported).** If for some `c_0` the
fibre `P^{-1}(c_0)` is irreducible and isomorphic to `A^1` (the `a = 1` case), then
`F = (P,Q)` is a polynomial automorphism, i.e. `mu = 1`.

*Proof.* By Lemma 1 the fibre is reduced and smooth, so `V(P - c_0)` is a closed embedded
copy of `A^1` in `A^2`. By Abhyankar–Moh–Suzuki (Abhyankar–Moh, *J. reine angew. Math.*
276 (1975), 148–166; Suzuki 1974) every such embedded line is a coordinate line: there is
`phi in Aut(A^2)` with `phi(V(P-c_0)) = V(x)`. Replacing `(P,Q)` by `(P,Q) o phi^{-1}`
(which changes neither the Keller property nor `mu`), `V(P - c_0) = V(x)`, so
`P - c_0 = x g` with `g in C[x,y]`; `V(xg) = V(x)` forces `g` to have no zero, hence
`g in C[x,y]^* = C^*`. So `P = c_0 + lambda x` is a coordinate. Then
`J(P,Q) = lambda Q_y in C^*` gives `Q = mu y + h(x)` with `mu in C^*`, and `(P,Q)` is an
automorphism. []

Corollary E is the `a = 1` instance of the conjectural fibre corollary below, proved
**without** `(ESC)`. It is a genuine consistency control for the conjecture: at `a = 1`
the predicted `mu = a = 1` is a theorem.

**Corollary F (CONJECTURE, conditional on `(ESC)`).** Assume the unreviewed identity
`(ESC)` of `00-framework.md` section 3, i.e. `mu = chi(F_c) + E(c)` for every `c`.
If some fibre `P^{-1}(c_0)` is a disjoint union of `a` copies of `A^1`, then
`E(c_0) = 0` (Corollary D, unconditional) and hence

    mu = chi(F_{c_0}) + E(c_0) = a * chi(A^1) + 0 = a.

Consequently, under `(ESC)`, a counterexample (`mu >= 2`) has no fibre that is a disjoint
union of fewer than `mu` lines, and the number of `A^1` components of any fibre is at most
`mu`.

**Status and owners.** `(ESC)` is an `(F)` item of the framework: *unreviewed*. It is not
proved, tested or used as an input anywhere in sections 2–4 of this packet; the only
statement that depends on it is Corollary F, which is marked CONJECTURE. Owners for
`(ESC)`: **S02** (`P-S02-escape-identity-fib.py`, `-loc.py`, `-split.py`, escape identity
per fibre) and **S05** (`P-S05-kaliman-escape-bound-thmA.py`, `-glob.py`, the Kaliman
escape bound). As of this packet neither lane has a completed `.md` packet in the
scratchpad, so `(ESC)` must be treated as open. The `E(c_0) = 0` half of Corollary F is
unconditional; only the passage to `mu` needs `(ESC)`.

## 6. Controls (EXACT-COMPUTATION)

Script: `P-INV-D-construction-6-controls.py`. Exact command:

    cd /tmp/claude-1000/-home-ert-proj-jc2/0466a1d3-54e7-4ee4-9ce9-043f3321fdf2/scratchpad/unblock
    python3 P-INV-D-construction-6-controls.py

sympy 1.14.0 (`python3 -c "import sympy; print(sympy.__version__)"` -> `1.14.0`).
Exit status 0. Full output is in `P-INV-D-construction-6-controls.out` (66 lines);
**the paste below is truncated** — the four shear/`C^*` repetitions with `N = 3, 7` and
`k = 2, 5` are omitted and marked `[...]`.

```
=== 1. POSITIVE CONTROL  F = (x, y)  =============================
  J(P,Q) = 1   Keller: True
  fibre P = c is the line x = c, parametrised t -> (c,t), inverse y;
  so C ~= A^1 with coordinate t and Q|_C = t.
  [x=c] model A^1, Q|_C = t
    d(Q|_C)/dt = 1   zeros on C: []   unramified: True
    d_C = 1   chi(C) = 1   finite-Q punctures: []   E_C = 0
    (FIB) d_C == chi + E_C ?  1 == 1 + 0  ->  True
  every fibre is one A^1 component: a = 1, and mu = 1 (identity map).
  fibre corollary mu = a : 1 == 1  -> True

=== 2. POSITIVE CONTROL  shear F = (x, y + x^N) ==================
  N=1: J = 1; fibre x=5/3, Q|_C = t + 5/3
  [shear N=1] model A^1, Q|_C = t + 5/3
    d(Q|_C)/dt = 1   zeros on C: []   unramified: True
    d_C = 1   chi(C) = 1   finite-Q punctures: []   E_C = 0
    (FIB) d_C == chi + E_C ?  1 == 1 + 0  ->  True
[...]
=== 3. NEGATIVE CONTROL  F = (x, y^2)  (non-Keller, ramified) ====
  J(P,Q) = 2*y   Keller: False  (vanishes on y = 0)
  [x=c, Q=y^2] model A^1, Q|_C = t**2
    d(Q|_C)/dt = 2*t   zeros on C: [0]   unramified: False
    d_C = 2   chi(C) = 1   finite-Q punctures: []   E_C = 0
    (FIB) d_C == chi + E_C ?  2 == 1 + 0  ->  False
  VERDICT: unramifiedness test REJECTS it, d_C = 2 != 1, and (FIB) FAILS
           (2 != chi + E_C = 1 + 0): the ramification sits at the
           interior point t = 0, which no puncture sum can see.

=== 4. MUTATION CONTROL  C = C*, Q = z + 1/z  (ramified) =========
  [C*, Q=z+1/z] model C*, Q|_C = z + 1/z   exponents -1..1
    d(Q|_C)/dz = 1 - 1/z**2   zeros on C*: [-1, 1]   unramified: False
    d_C = 2   chi(C) = 0   finite-Q punctures: []   E_C = 0
    (FIB) d_C == chi + E_C ?  2 == 0 + 0  ->  False
  VERDICT: REJECTED by the unramifiedness test (dQ/dz = 0 at z = +-1),
           and (FIB) FAILS (2 != 0 + 0). Required behaviour.

=== 5. S12 LANE (stated, not developed): C = C*, Q = a z^k + b ===
  [C*, k=1] model C*, Q|_C = 3*z/2 - 7/5   exponents 0..1
    d(Q|_C)/dz = 3/2   zeros on C*: []   unramified: True
    d_C = 1   chi(C) = 0   finite-Q punctures: ['z=0 (Q=-7/5, e=1)']   E_C = 1
    (FIB) d_C == chi + E_C ?  1 == 0 + 1  ->  True
[...]
  [C*, k=-3] model C*, Q|_C = -7/5 + 3/(2*z**3)   exponents -3..0
    d(Q|_C)/dz = -9/(2*z**4)   zeros on C*: []   unramified: True
    d_C = 3   chi(C) = 0   finite-Q punctures: ['z=inf (Q=-7/5, e=3)']   E_C = 3
    (FIB) d_C == chi + E_C ?  3 == 0 + 3  ->  True
  every unramified Q on C* is a*z^k + b (units of C[z,1/z]); E_C = |k| > 0.

ALL CONTROL ASSERTIONS PASSED
```

**Reading of the controls.**
- *Positive* (`(x,y)`, shears `(x, y+x^N)`): Keller, every fibre one `A^1`, `d_C = 1`,
  `E_C = 0`, `mu = a = 1`. Theorem A is confirmed and `(FIB)` is consistent.
- *Negative* (`(x, y^2)`, non-Keller): the unramifiedness test of Lemma 2 rejects the
  component, and `(FIB)` genuinely fails (`2 != 1 + 0`). This shows the Keller hypothesis
  is load-bearing in Theorem A and that the interior ramification point is invisible to
  any puncture-only count.
- *Mutation* (`C = C^*`, `Q = z + 1/z`, a ramified restriction on the right kind of
  curve): rejected by the unramifiedness test, as required, and `(FIB)` fails
  (`2 != 0 + 0`). The mutation is the sharp one: it keeps `C` legal and only breaks the
  `dP ^ dQ != 0` consequence.

## 7. Scans (EXACT-COMPUTATION)

### 7.1 `P = x + y^d`, mate `Q = y`

Script `P-INV-D-construction-6-scan-xyd.py`. Exact command:

    cd /tmp/claude-1000/-home-ert-proj-jc2/0466a1d3-54e7-4ee4-9ce9-043f3321fdf2/scratchpad/unblock
    python3 P-INV-D-construction-6-scan-xyd.py

Exit status 0; full output in `P-INV-D-construction-6-scan-xyd.out` (168 lines).
**The paste below is truncated**: the five values of `c` are shown only for `d = 2`, and
`d = 3,4,5,9` are collapsed to their summary lines.

Method: each component is certified by an explicit polynomial parametrisation `phi` plus an
explicit regular function on `C` pulling back to the parameter (so `phi` is an isomorphism
onto `C` and `O(C) = C[t]`); `C^*` components are certified by exhibiting a nonconstant
unit. No black-box genus routine is used. Smoothness of all fibres is checked by the
Gröbner basis of `(P - c, P_x, P_y)` in `C[x,y,c]`.

```
=== SCAN 1:  P = x + y^d,  Q = y  ================================
-- d = 2:  J(P,Q) = 1  (Keller: True);  all fibres smooth: True
   fibre polynomial -c + x + y**2 has deg_x = 1 -> absolutely irreducible for every c
   c = 0: component phi(t) = (-t**2, t), inverse y -> C ~= A^1
      Q|_C in the A^1 coordinate: t
      dQ|_C/dt = 1, zeros on C: [], unramified=True
      d_C=1  chi=1  E_C=0   (FIB) 1==1+0 -> True
   c = 1: component phi(t) = (1 - t**2, t), inverse y -> C ~= A^1
      d_C=1  chi=1  E_C=0   (FIB) 1==1+0 -> True
   c = -16/9, 7/3, I : same, d_C=1 chi=1 E_C=0
   => every fibre of x+y^2 is ONE A^1 component: a = 1, E(c) = 0;
      (ESC) would give mu = chi(F_c) + E(c) = 1 + 0 = 1, and indeed
      (x+y^2, y) is an automorphism with inverse (x - y^2, y): mu = 1.
-- d = 3, 4, 5, 9: J = 1, all fibres smooth, every fibre one A^1 component,
   d_C = 1, chi = 1, E_C = 0, (FIB) 1 == 1 + 0 -> True for all five values of c.

=== SCANNER CONTROL:  P = x*y (non-Keller) =======================
   J(P,Q) = y  (Keller: False);  all fibres smooth: False
   c = 0: fibre x*y = 0 = {x=0} U {y=0}, TWO components, both A^1:
     component x=0: phi(t) = (0, t), inverse y
      d_C=1  chi=1  E_C=0   (FIB) 1==1+0 -> True
     component y=0: phi(t) = (t, 0), inverse x
      Q|_C = 0 is CONSTANT: dQ|_C = 0 vanishes identically,
      so the unramifiedness test REJECTS this component (as it must:
      P = xy is not Keller and F contracts the line y = 0).
   c != 0: fibre x*y = c is C*, NOT A^1 -- certificate: x is a nonconstant
           unit on C, since x * (y/c) = 1 there.  Scanner reports C*, not A^1.
           check x*(y/c)|_{xy=c} = 1  ->  True

SCAN 1 ASSERTIONS PASSED
```

Verdict: `E_C = 0` on every `A^1` component found, for `d in {2,3,4,5,6,9}` and
`c in {0, 1, -16/9, 7/3, i}`. Positive scan. The `P = xy` scanner control shows that the
same routine does report a non-`A^1` component (`C^*`) when there is one, and that it
rejects the contracted line `y = 0`, so the `E_C = 0` verdicts are not vacuous defaults.

### 7.2 Briançon's critical-point-free polynomial

Script `P-INV-D-construction-6-briancon.py`. Exact command:

    cd /tmp/claude-1000/-home-ert-proj-jc2/0466a1d3-54e7-4ee4-9ce9-043f3321fdf2/scratchpad/unblock
    python3 P-INV-D-construction-6-briancon.py

Exit status 0; full output in `P-INV-D-construction-6-briancon.out` (76 lines).
**The paste below is truncated**: four of the six scanned values of `c` are collapsed
(their output is character-identical up to the rational unit).

`B` is taken verbatim from the repository banks
`research/r29-q3-submersion-search/selftest.py` line 33 and
`research/counterexample-target-20260910/literature/check_witnesses.py` lines 161–165:
`B = x^2 w^4 + 3 x w^3 + (3 - (8/3)x) w^2 - 4 w + y`, `w = 1 + xy`.

Two independent exclusions are applied to every `Q`-irreducible factor of `B - c`:
(I) the number of distinct points at infinity (roots of the binary top form), which must
be `1` for an `A^1` component, since `A^1` has one place at infinity; (II) the
Abhyankar–Moh–Suzuki divisibility `deg_x | deg_y` or `deg_y | deg_x` of the component's
equation, which holds for every embedded line.

```
B = x**6*y**4 + 4*x**5*y**3 + 3*x**4*y**3 + 6*x**4*y**2 + 19*x**3*y**2/3 + 4*x**3*y
    + 3*x**2*y**2 + 11*x**2*y/3 + x**2 + 2*x*y + x/3 + y - 1
total degree      : 10
deg_x, deg_y      : 6 4
top form          : x**6*y**4
(B_x,B_y) Groebner: [1]  -> critical-point-free: True
(B-c,B_x,B_y)     : [1]  -> every fibre smooth: True

=== Briancon fibres (c = the two atypical values and generic ones) ===
-- Briancon: c = 0
   factorisation over Q: unit 1/3, 1 factor(s), multiplicities [1]
   factor deg 10 (deg_x=6, deg_y=4), top form 3*x**6*y**4
     (I)  distinct points at infinity = 2  -> n_inf >= 2;  A^1 needs 1: EXCLUDED
     (II) AMS divisibility deg_x|deg_y or deg_y|deg_x: False  -> A^1 EXCLUDED
   A^1 components found: 0
-- Briancon: c = -16/9   [identical verdict]
-- Briancon: c = 1, -1, 5/7, 3   [identical verdict]
TOTAL A^1 components found over the scanned values: 0

=== scanner sanity: the same routine on P = x + y^3 (all A^1) ======
-- x+y^3: c = 0
   factor deg 3 (deg_x=1, deg_y=3), top form y**3
     (I)  distinct points at infinity = 1  -> n_inf >= 1;  A^1 needs 1: POSSIBLE
     (II) AMS divisibility deg_x|deg_y or deg_y|deg_x: True  -> A^1 POSSIBLE
   A^1 components found: 1
-- x+y^3: c = 5/7   [identical verdict, 1 component]

=== scanner sanity: P = x*y, c = 0 (two lines) and c = 1 (C*) ======
-- x*y: c = 0
   factorisation over Q: unit 1, 2 factor(s), multiplicities [1, 1]
   factor deg 1 (deg_x=1, deg_y=0), top form x   -> A^1 POSSIBLE (both tests)
   factor deg 1 (deg_x=0, deg_y=1), top form y   -> A^1 POSSIBLE (both tests)
   A^1 components found: 2
-- x*y: c = 1
   factor deg 2 (deg_x=1, deg_y=1), top form x*y
     (I)  distinct points at infinity = 2  -> n_inf >= 2;  A^1 needs 1: EXCLUDED
     (II) AMS divisibility deg_x|deg_y or deg_y|deg_x: True  -> A^1 POSSIBLE
   A^1 components found: 0
```

**Verdict on Briançon.** Zero `A^1` components, at the two atypical values `0` and
`-16/9` and at four further values. Both exclusions fire independently. Since every
fibre is irreducible (imported: Artal Bartolo–Cassou-Noguès–Luengo 1993, *Exemples de
polynômes dont toutes les fibres sont lisses et irréductibles*, pp. 11–15 and p. 16,
corroborated by Dimca–Sticlaru arXiv:2406.19795v4 (1.5), Thm 1.7, Rem. 3.1; recorded at
`research/hodge-boundary-extension-20260909.md` lines 162–166 — **verify at theorem
level**), exclusion (I) applies to the whole fibre and gives `n_inf >= 2` for every fibre
of `B`. So **Theorem B is vacuous on Briançon**: it excludes nothing there. This is the
expected and honest outcome — the framework's filter records that `P`-only inferences are
killed by Briançon, and Theorem B is a `P`-and-`Q` statement whose hypothesis simply never
holds for `B`. `E_C` is not even defined for `B`, because `B` has no known Keller mate.

Two honest notes. (a) The repository's banked `B` has `(deg_x, deg_y) = (6,4)` and top
form `x^6 y^4`; the literature entry `docs/literature.md:47` quotes the top form as
`x^4 y^6`. These are the same polynomial with `x` and `y` interchanged; nothing in the
scan depends on the convention. (b) The factorisations are computed over `Q`.
Exclusion (I) and (II) are only *rigorous* on `C`-irreducible components; for the
Briançon fibres this is supplied by the imported absolute irreducibility above, and for
`x + y^d` and `x*y` by the fact that the factors found are linear in `x` resp. linear,
hence absolutely irreducible. The scanner's `POSSIBLE` verdicts are *necessary
conditions only*, never a certificate of `A^1`; every `A^1` claim used in this packet is
backed by the explicit isomorphism certificates of section 7.1.

## 8. Comparison with `187-irreducible-fiber-genus-filter`

Read at repository HEAD `05274c1a0d025e72f4be21c1df5066841853cd7f`:
`research/r30-general-polar-rules/frontier-survivor-gluing-20260919/187-irreducible-fiber-genus-filter/187-irreducible-fiber-genus-filter.md`
(sha256 prefix `85789a44dc3aa27f42d43d8a`, matching the hash frozen in its Luna review)
and its review `...-luna-review.md` (PASS WITH SCOPE).

**What 187 proves.** Under the *imported* Kaliman hypothesis that every closed fibre of
`P` is irreducible: on the generic fibre `U_eta` over the non-closed field
`k = C(P)`, `Omega^1_{U_eta/k} = O(U_eta) dQ` because `dP ^ dQ` is a nonzero constant
multiple of `dx ^ dy`; hence the smooth completion of the generic fibre cannot have
genus one, because a nowhere-zero holomorphic `omega` would make `dQ/omega` a unit, hence
in `k^*`, so `dQ` would extend holomorphically across infinity while `Q` has a pole there.
If the generic fibre has genus zero, a separately reviewed generic-fibre Picard identity
gives `N + n_inf - 1 = 0`, hence `N = 0` and `mu = 1`. First unsupported bridge recorded
there: the genus `>= 2` irreducible-fibre case, plus the imported Kaliman theorem.

**What this packet proves.** No irreducibility hypothesis, no generic fibre, no Picard
identity. For **every** closed `c` and **every** component `C` of `P^{-1}(c)` with
`n_inf(C) = 1`: `g(C) = 0`, `C ~= A^1`, `d_C = 1`, `E_C = 0` (Theorem B, Proposition C).

**Verdict: independent.** Neither statement implies the other.
- 187 does not imply Theorem B: 187 speaks only about the generic fibre, only under
  Kaliman irreducibility, and its genus exclusion is `g != 1`, not `g >= 1`. It says
  nothing about a one-puncture component of a special, possibly reducible fibre, and
  nothing about `E_C`.
- Theorem B does not imply 187: Theorem B is silent whenever `n_inf >= 2`, and the
  generic fibre of a hypothetical counterexample is expected to have `n_inf >= 2`
  (`(E2)` and the Chau data force several missing sheets). Theorem B never reaches
  `mu = 1`; 187's genus-zero branch does, using the Picard identity that this packet does
  not have.

**Shared mechanism, different sector — and a strengthening inside that sector.** Both
arguments are the *same* differential observation: `dP ^ dQ != 0` makes `dQ` a nowhere
vanishing section of `Omega^1` on the fibre, so `Omega^1` is trivial, and then the degree
of the canonical divisor is pinned by the pole order of `Q` at infinity. 187 runs it over
`k = C(P)` with a global-unit argument and concludes `g != 1`. Section 3 runs it over `C`
on a single component with a one-point divisor argument and concludes, for `n_inf = 1`,
`2g - 2 = -e - 1` with `e >= 1`, hence `g = 0` *and* `e = 1` — i.e. in the one-puncture
sector it re-proves 187's genus-one exclusion and strengthens it to all `g >= 1`, and it
additionally pins the degree `d_C = 1`. So the recorded verdict is:
**independent; re-proves 187's core differential mechanism in the special-fibre
component sector, where it is strictly stronger (`g >= 1` excluded, not just `g = 1`);
does not subsume 187's generic-fibre `mu = 1` consumer, and is not subsumed by it.**

No claim is made that this packet affects 187's first unsupported bridge (the genus `>= 2`
irreducible-fibre case). It does not: a genus `>= 2` fibre has `n_inf >= 1`, and Theorem B
only rules out `n_inf = 1` there, which by Proposition C was never available anyway.

## 9. Admissibility, ledger and literature

**Filter of `00-framework.md` section 4.**
(a) The conclusion is not equivalent to JC2: Theorem B constrains which components can
escape; it is compatible with `mu` arbitrarily large (Briançon-type fibres with all
`n_inf >= 2` are unconstrained). (b) The Keller hypothesis is used in exactly two named
places, Lemma 1 (`dP != 0`) and Lemma 2 (`dP ^ dQ != 0`). (c) Finite decisive tests: run
above. (d) Ledger: `grep -n -i "A^1 component|line component|escape multiplicity"` over
`docs/route-ledger.md` returns no hit; `blocked_inferences` in `docs/proof-graph.yaml`
contains no entry attaching escape multiplicity to component type (the nearest entries,
`irreducible_fibres_of_P_imply_noncomposite_approximate_root` and
`kaliman_irreducibility_is_free_inside_rns`, are about Kaliman irreducibility inside the
RNS frame and are not used here). The D0 unit-power lane concerns the `C^*` case, which
this packet explicitly hands back to S12 without developing.

**Literature.**
- Abhyankar–Moh (1975) / Suzuki (1974), the embedding-line theorem, is imported by name
  in Corollary E and in the scan exclusion (II). **Memory-based citation: verify at
  theorem level** before any downstream use. It is *not* used in Theorems A, B or
  Proposition C.
- `deg K_Cbar = 2g - 2` (Riemann–Roch / residue theorem for curves) is the only classical
  input of Theorem B.
- Artal Bartolo–Cassou-Noguès–Luengo 1993 and Dimca–Sticlaru 2024 supply the absolute
  irreducibility and smoothness of the Briançon fibres; imported from
  `research/hodge-boundary-extension-20260909.md` lines 162–166. **Verify at theorem
  level.**
- Theorem A is, in isolation, close to folklore ("a submersion from `A^1` to `A^1` is an
  isomorphism"); the packet claims novelty only for the `n_inf = 1` form (Theorem B /
  Proposition C) and for its placement in the escape budget (Corollary D). Priority for
  Theorem B is **unverified**; it may well be known in the Jelonek/Chau literature on
  nonproper sets.

## 10. First unsupported step

Sections 2–4 and Corollaries D, E contain no unsupported step: they are complete proofs
from Lemmas 1–2, the fundamental theorem of algebra, `deg K = 2g - 2`, and (for
Corollary E only) Abhyankar–Moh–Suzuki.

**The first unsupported step in the packet is the passage from `E(c_0) = 0` to `mu = a` in
Corollary F.** It uses `(ESC)` (`mu = chi(F_c) + E(c)`), which is an unreviewed `(F)`
identity of the framework, owned by S02 and S05, with no completed packet at the time of
writing. Corollary F is therefore marked CONJECTURE and nothing downstream may treat it as
available.

**Surviving lemmas if `(ESC)` fails.** Lemma 1, Lemma 2, Theorem A, Theorem B,
Proposition C, Corollary D and Corollary E are all independent of `(ESC)` and survive
unchanged.

**Honest limitation.** Theorem B is a *necessary condition on the fibre passport*, not a
mechanism against JC2. It vanishes into a tautology as soon as every fibre component has
two or more places at infinity, which is exactly what is expected of a counterexample: by
`(E2)` a counterexample has missing sheets, and the Briançon scan shows that
critical-point-free plane polynomials with no one-puncture fibre component exist. The
result closes no case and reduces no search space by itself; its value is that it moves
the whole escape budget onto `n_inf >= 2` components, so any future fibre-structure
theorem for `P` converts directly into a statement about `E(c)`.
