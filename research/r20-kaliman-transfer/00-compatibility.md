# Kaliman's target automorphism against the RNS normalization

17 September 2026. Status: **REFUTED** (the compatibility claim, if asserted,
is false in general; an explicit mechanism is given). First unsupported step:
see "Verdict" below. Read in the primary text of `literature/kaliman-1993.pdf`
(pp. 45-50, Kaliman, Proc. AMS 117 (1993) 45-51), independent of
`docs/literature-statements.yaml` KAL93-T1 / KAL93-NOMULT, which record only
the theorem statement, not the construction.

## 1. What the reduction actually builds (read from the primary source)

Kaliman's proof of "WJC implies JC" is constructive, not existential. Given a
Keller pair `p,q` with `J(p,q)=1`:

1. (p. 50, opening paragraph) **Using an affine (linear) automorphism of the
   target `C^2` if necessary**, replace `(p,q)` by `(a p+b q, c p+d q)` for an
   invertible matrix `(a,b;c,d)`, chosen only so that a fixed line `{v=1}`
   becomes "`Gamma`-proper" relative to the branch curve `Gamma` of the
   resulting map (a finite algebraic curve intrinsic to the pair, built in
   Lemmas 1-7). This step is linear and generic.
2. (Lemma 8, p. 49) Apply the shear `A_g(u,v) = (u+g(v), v)` for a
   **one-variable polynomial `g in C[v]`**, built from finitely many tangency
   and incidence conditions on `Gamma`'s dual curve (points `w_i`, `z_j` in
   finite sets `S`, `V` intrinsic to `Gamma`). Remark 2 (p. 49, Lemma 8's
   proof) states `g(v) = c(v-1)*htilde(v)` with `deg(htilde)` fixed by the
   size of a finite set `V` intrinsic to `Gamma`, and `c` an **arbitrarily
   large scalar**, not a degree parameter.
3. (p. 50, concluding paragraph) The final coordinate with guaranteed
   irreducible fibres is `p_1 + b q_1` where `(p_1,q_1) = A_g(p,q)`, i.e.
   `p_1 = p + g(q)` (after the linear step) and `b` is a further generic
   scalar. Writing `h(T) := g(T) + bT`, **the whole construction, in the
   clean case where the linear step is already trivial (the common case for
   an application to a fixed `(P,Q)`), is the shear**

       alpha(P,Q) = (P + h(Q), Q),   h in C[T] a SINGLE one-variable polynomial.

`Q` is **literally unchanged**. `deg(h)` is guaranteed to exist but is
**never bounded above in terms of `deg P`, `deg Q`, or any RNS data** - it
depends only on the intrinsic geometry of `Gamma`, a curve nobody here has
computed for the RNS survivor.

## 2. What survives, computed exactly

Let RNS hold for `(P,Q)`: `deg P = r g`, `deg Q = s g`, `gcd(r,s)=1`,
ordinary leading form `alpha H^r`, `beta H^s`, `H = x^u y^v`, `deg H = g =
u+v`. Set `P_new = P + h(Q)`, `Q_new = Q`.

- **`Q` survives trivially** (same polynomial, same degree, same leading
  form `beta H^s`) - not a real transfer fact, just bookkeeping.
- **`h(Q)`'s leading form is again a power of `H`.** `Q`'s leading form is
  `beta H^s`, a power of the RNS corner monomial; any polynomial in `Q`
  therefore has every term's leading part a power of `H` too. Consequence:
  whatever happens to `P_new`'s leading form, its *direction* `u:v` cannot
  change - only its *exponent* can.
- **No cancellation is possible between `P`'s and `h(Q)`'s top-degree
  terms**, because `deg P = rg` and `deg h(Q) = deg(h)*s*g` coincide only if
  `s | r`, excluded by `gcd(r,s)=1` with `s>1`. So exactly one of two
  regimes holds, and the construction gives no control over which:

  **(A) `deg(h)*s < r`.** `P_new` keeps `deg P_new = rg` and leading form
  `alpha H^r` exactly. This looks safe, but it is not: `delta_r` is defined
  by matching *every* coefficient of `P` down to `y`-degree `v(r-1)+1`
  (`AM73-APPROXROOT-DEF`), not just the leading form. Adding `h(Q)` (lower
  degree but otherwise arbitrary) generically perturbs that entire lower
  tail, so `D_new := delta_r(P_new) != D := delta_r(P)` whenever `h` is
  non-constant. The leading form survives; `D` itself does not.

  **(B) `deg(h)*s > r`.** (Structurally the expected case: `h` must clear
  finitely many *fixed* geometric obstructions regardless of how large `r,s`
  happen to be, and nothing bounds `deg h` from above.) `P_new`'s leading
  form becomes a scalar multiple of `H^{deg(h)*s}`, so

      gcd(deg P_new, deg Q) = gcd(deg(h) s g, s g) = s g   exactly,

  giving new exponents `(r_new, s_new) = (deg h, 1)`. **`s_new = 1`, always,
  regardless of `deg h`.** This is precisely the classically-degenerate,
  forbidden analogue of `r=1` that the mandatory control rules out reasoning
  about - now landed on by construction, not by mistake.

`check_transfer.py` verifies the arithmetic identity `gcd(k*s*g, s*g) = s*g`
underlying regime (B) symbolically for a spread of `(k,s,g)`, and verifies
regime (A)/(B) are exhaustive and mutually exclusive under `gcd(r,s)=1, s>1`.

## 3. Verdict

**Nothing needed for the transfer survives.** `Q` survives as a polynomial
but that is vacuous. `P`'s leading-form *direction* `H` survives, but its
role does not: generically (regime B) the transformed pair is no longer
RNS-shaped at all - it is driven into the `s=1` degenerate regime - and even
in the non-generic safe case (regime A) the object `D = delta_r(P)` itself is
not preserved, because approximate-root extraction is sensitive to the full
polynomial, not its leading term.

**First unsupported step:** there is no control, anywhere in the imported
literature or in this repository, on `deg(h)` relative to `r,s,g`. Absent
such a bound (and nothing in Kaliman's construction supplies one - `h` is
built from the intrinsic geometry of `Gamma`, which is not RNS data), the
polynomial Kaliman hands you with guaranteed-irreducible fibres is
**provably not `P`** whenever the hypothesis was doing any work at all, and
its approximate root is not `D`. Importing "`P`-fibres irreducible, for
free" into an RNS-normalized argument therefore owes exactly this bridge,
confirming and sharpening (with an explicit mechanism, not just a warning)
the blocked inference already recorded against `R18_KALIMAN_IRREDUCIBLE_FIBRES`
in `docs/proof-graph.yaml` and the caveat on `KAL93-T1` in
`docs/literature-statements.yaml`.

**Consequence for task 2.** Even a hypothetical proof of "irreducible
`P`-fibres imply `D` not composite" (task 2's target) could not be invoked on
the RNS survivor via Kaliman's reduction: it would have to be established for
`P` itself, in place, never via the transformed pair. This is an independent
obstruction to task 2, on top of whatever task 2 finds directly.
