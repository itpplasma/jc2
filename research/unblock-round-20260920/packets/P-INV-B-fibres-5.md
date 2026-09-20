# P-INV-B-fibres-5 — The period obstruction `Ob(C) = [x dy]` on fibre components

**Author route.** Executor (Opus 5), 20 September 2026, idea `INV-B-fibres-5` from
`ideas-INV-B-fibres.md` / `screen-INV-B-fibres.md`. Repository `/home/ert/proj/jc2`
read-only; everything written here lives in the scratchpad.

**Status.** Mixed, per statement:

| # | Statement | Status |
|---|---|---|
| 1 | `H^1` of the polynomial de Rham complex of `C[x,y]` vanishes (explicit polynomial primitive) | PROVED-HERE |
| 2 | `Ob(C) := [x dy] = 0` in `H^1_dR(C)` for every component of every fibre of `P` **and** of `Q`, for every pair with constant nonzero Jacobian | PROVED-HERE |
| 3 | `Ob` refines `R17`: `R17` is the image of `Ob` under the residue map, `n_C-1` of the `2g_C+n_C-1` coordinates | PROVED-HERE |
| 4 | `X dY - delta x dy` exact for every polynomial map with constant Jacobian `delta`; `Ob = 0` is `Aut(A^2)`-invariant, `Ob` itself only up to `delta` | PROVED-HERE (already in the repository as part of `R17_LIOUVILLE_RESIDUE_INVARIANT`) |
| 5 | `C` quasi-homogeneous for weights `(w1,w2)`, `w1+w2 != 0` `=>` `Ob(C)=0` **exactly**: `x dy = (w2/(w1+w2)) d(xy)` on `C` | PROVED-HERE |
| 6 | `C: y^n = f(x)`, `f` squarefree, `n>=2`: `Ob(C)=0` iff `deg f <= 1`. In particular `Ob != 0` for every `y^2=f_3`, `y^2=f_4`, `y^2=f_5` with squarefree `f` | PROVED-HERE + EXACT-COMPUTATION |
| 7 | Genus 1 and genus 2, one place at infinity, `gcd(v(x),v(y))=1`: `Ob(C) != 0`, so such a curve is no fibre component of a Keller pair | PROVED-HERE |
| 8 | Same for `gcd(v(x),v(y)) > 1` | CONDITIONAL on the classical Abhyankar–Moh semigroup theorem (import, NOT verified at theorem level here) |
| 9 | `Ob(C)=0` + one place at infinity `=> g_C = 0` in general | **CONJECTURE**; no counter-curve found in the families searched |

**What is new.** The `2g_C` *period* coordinates of a class that the repository has so far
used only through its `n_C-1` *residue* coordinates (`R17`), together with the first
exclusions the period part alone delivers: the whole superelliptic family in any
`Aut(A^2)` position, and — unconditionally — genus 1 and genus 2 one-place fibre
components whose `gcd(v(x),v(y))=1`, with no import of Kaliman's irreducible-fibre
theorem and no nonvertical-direction choice (contrast route-ledger 3753).

**What this does NOT claim.** It does not close JC2, does not close the genus `>= 2`
case, does not exclude any fibre component with several places at infinity beyond what
`R17` already gives, and does not settle question 4 (§7). `Ob` is a *necessary*
condition, not a detector: `Ob(C)=0` holds for lines, for `{xy^2=1}`, and for every
quasi-homogeneous curve, none of which is a Keller obstruction. Nothing here is a
sufficient criterion for anything.

---

## 0. Notation

`B = C[x,y]`. For an irreducible affine plane curve `C = {G=0}` (`G` irreducible),
`O(C) = B/(G)`, `Omega^1(C) = Omega^1_{O(C)/C}`, and

    H^1_dR(C) := Omega^1(C) / d O(C).

For `C` **smooth** affine with smooth projective model `Cbar` of genus `g_C` and
`n_C := #(Cbar \ C)` punctures, `dim_C H^1_dR(C) = 2 g_C + n_C - 1` (classical; it is the
algebraic de Rham cohomology of a smooth affine curve, and equals Betti `H^1` by
Grothendieck's comparison theorem — used only for the *interpretation* of the
coordinates, never inside a proof below).

`v` is minus the order of vanishing (= pole order) at a place; `a := v(x)`, `b := v(y)`
at the place at infinity when there is only one.

---

## 1. Exactness of the polynomial de Rham complex (question 1)

**Lemma 1 (PROVED-HERE).** Let `A, B in C[x,y]` with `A_y = B_x`. Then there is
`F in C[x,y]` with `F_x = A`, `F_y = B`. Hence `H^1` of the complex
`C[x,y] -> Omega^1_{C[x,y]/C} -> Omega^2` vanishes.

*Proof.* Define, purely formally (integration of a polynomial over `Q` is the linear map
`t^k |-> t^(k+1)/(k+1)`, which stays inside `C[t]`; `char C = 0` is used here and only
here):

    F(x,y) := int_0^x A(t,0) dt + int_0^y B(x,u) du .

Both summands are polynomials, so `F in C[x,y]`. Then `F_y = B` by construction, and

    F_x = A(x,0) + int_0^y B_x(x,u) du = A(x,0) + int_0^y A_y(x,u) du
        = A(x,0) + A(x,y) - A(x,0) = A(x,y).                                  []

This is the step the screen note left open: the primitive must be *polynomial*, and
contractibility of `A^2` would only give a holomorphic/`C^infty` one. The proof gives it
by explicit formula. Verified on every control in
`P-INV-B-fibres-5-exactness.py` (§8, positive and negative controls).

---

## 2. The obstruction and its vanishing on fibre components (question 2)

**Definition.** For an irreducible affine plane curve `C subset A^2` put

    Ob(C) := [ x dy ]  in  H^1_dR(C).

Since `d(xy) = x dy + y dx` is exact, `Ob(C) = -[y dx] = (1/2)[x dy - y dx]`.

**Theorem A (PROVED-HERE).** Let `P,Q in C[x,y]` with `J(P,Q) = lambda in C^*`. Then for
every `c in C` and every irreducible component `C` of `{P=c}` or of `{Q=c}`:
`Ob(C) = 0`.

*Proof.* `d(Q dP) = dQ ^ dP = -lambda dx ^ dy` and `d(lambda x dy) = lambda dx ^ dy`, so
`omega := Q dP + lambda x dy` is closed; by Lemma 1, `omega = dR` with `R in C[x,y]`.
Because `J(P,Q)` is a nonzero constant, `dP` vanishes nowhere, so `{P=c}` is a smooth
(hence reduced) affine scheme and each component `C` is a smooth irreducible affine
curve with `O(C) = C[x,y]/(G)`, `G` irreducible, `G | P-c`. Restriction
`Omega^1_{C[x,y]} -> Omega^1(C)` is surjective and commutes with `d`. On `C` the function
`P` is constant, so `dP|_C = 0`, hence

    lambda (x dy)|_C = (dR)|_C - (Q dP)|_C = d(R|_C),   R|_C in O(C),

so `Ob(C) = 0`. For `Q`: `Q dP = d(PQ) - P dQ`, hence
`P dQ + lambda x dy = d(R - PQ)`, and `dQ|_C = 0` on a component of `{Q=c}` gives the
same conclusion. []

**Scope remark (important for the consumers).** The hypothesis used is only
"`P` has a polynomial Jacobian mate". So Theorem A is a necessary condition on
*every* polynomial that occurs in any Keller pair, applied fibre-component by
fibre-component, for all `c` (not just generic `c`).

**Controls.** `P-INV-B-fibres-5-controls.py` re-derives `Ob=0` from scratch, by the
linear-algebra criterion of §6, on all three fibres tested of the Keller pair
`P = x + (y+x^3)^2, Q = y + x^3` (output in §8), and gets `Ob != 0` on the elliptic
fibre of the mateless `P = y^2-x^3-x-1`.

---

## 3. `Ob` versus `R17_LIOUVILLE_RESIDUE_INVARIANT` (question 2, second half)

For `C` smooth affine with `n = n_C` punctures and genus `g = g_C` there is the exact
residue sequence

    0 -> H^1(Cbar,C) -> H^1_dR(C) --Res--> C^n_(sum = 0) -> 0,
    dim:      2g            2g+n-1              n-1

(the residue of a class is well defined because exact forms have zero residues, and the
image is the sum-zero hyperplane by the residue theorem on `Cbar`).

`R17_LIOUVILLE_RESIDUE_INVARIANT` (`docs/proof-graph.yaml:687-697`) is exactly
`Res_gamma(x dy) = 0` for every branch `gamma`, i.e. the image `Res(Ob(C)) = 0`. So:

* `R17` is `n_C - 1` of the `2 g_C + n_C - 1` coordinates of `Ob(C)`;
* the remaining `2 g_C` coordinates (the period part, the class in `H^1(Cbar)`) are a
  strictly stronger consequence of the *same* identity `Q dP + x dy = dR`, and are not
  used anywhere in the repository (`screen-INV-B-fibres.md` §8 grep evidence:
  route-ledger `period|de Rham` hits 2370–2448, 2612, 2958, 3533, 4171 are all
  target-tube / target-complement / at-infinity classes);
* on a component with **one place at infinity** `R17` is *vacuous* (`n-1 = 0`) and the
  entire content of `Ob` is the period part.

---

## 4. Invariance (question 5)

**Theorem B (PROVED-HERE; the same statement is the second half of `R17`).** Let
`Phi = (X,Y): A^2 -> A^2` be a polynomial map with `J(Phi) = delta in C^*` (e.g. any
polynomial automorphism, or any Keller pair). Then `X dY - delta x dy = dS` with
`S in C[x,y]`.

*Proof.* `d(X dY) = dX ^ dY = delta dx ^ dy = d(delta x dy)`; apply Lemma 1. []

**Consequences.**
1. `Ob` is *not* an invariant of the abstract curve: it is an invariant of the pair
   (curve, embedding), scaled by `delta` under a change of source coordinates. For an
   automorphism `Phi` and `C' = Phi^(-1)(C)`, the induced isomorphism identifies
   `Ob(C)` with `delta * Ob(C')`. Hence **the condition `Ob = 0` is invariant under the
   full group `Aut(A^2)`**, while the class is invariant only up to the scalar `delta`
   (strictly invariant on the volume-preserving subgroup `delta = 1`).
2. Different embeddings of the *same* abstract curve can differ: `C^*` embedded as
   `{xy=1}` has `Ob != 0` (`x dy = -dx/x`, residue `-1`), while `C^*` embedded as
   `{xy^2=1}` has `Ob = 0` (`x dy = d(2xy)`; parametrically `x=t^(-2), y=t`,
   `x dy = t^(-2)dt`, both residues `0`, `g=0`). Both computed in
   `P-INV-B-fibres-5-general.py`. So `Ob` is genuinely a source-embedding invariant,
   exactly like `R17`.

---

## 5. A sufficient condition: quasi-homogeneity

**Proposition C (PROVED-HERE).** Let `C = {G=0}` be an irreducible affine plane curve
and suppose there are `w1, w2 in C` with `w1 + w2 != 0` and

    w1 x G_x + w2 y G_y = D G      for some D in C

(`G` quasi-homogeneous of weighted degree `D` for the weights `(w1,w2)`; negative or
zero weights allowed). Then, as forms on the smooth locus of `C`,

    (w1 + w2) x dy = w2 d(xy),     hence  Ob(C) = 0 exactly.

*Proof.* On `C`, `G_x dx + G_y dy = 0`, so with the nowhere-zero form
`w0 := dx/G_y = -dy/G_x` one has `dx = G_y w0`, `dy = -G_x w0`, hence
`x dy = -x G_x w0` and `y dx = y G_y w0`. Therefore
`-w1 (x dy) + w2 (y dx) = (w1 x G_x + w2 y G_y) w0 = D G w0 = 0` on `C`. Substituting
`y dx = d(xy) - x dy` gives `(w1+w2) x dy = w2 d(xy)`. []

Examples (all verified in `P-INV-B-fibres-5-general.py`): `y = x^2` (`w=(1,2)`,
`D=2`); `x y^2 = 1` (`w=(2,-1)`, `D=0`, the `C^*` example of §4); `x^2 y^3 = 1`;
`y^2 = x^3` (singular). Note Proposition C is *sufficient*, not necessary as stated,
and every **smooth** curve it produces in the tests below has genus `0`: for positive
weights, smoothness at the origin forces (after `gcd(w1,w2)=1`) `G = c1 x + c2 y^k`,
i.e. `C ~ A^1`; for mixed signs one gets the orbit closures `x^p y^q = c`, again
genus `0`. This is the structural reason behind the conjecture in §7.

---

## 6. The superelliptic family, and `y^2 = f_3, f_4, f_5` (question 3)

**Theorem D (PROVED-HERE).** Let `n >= 2`, `f in C[x]` squarefree of degree `m`, and
`C: y^n = f(x)` (smooth affine, irreducible when `gcd(n,m)` allows; the argument is
per component). Then

    Ob(C) = 0   <=>   exists v in C[x] with  v' f + (1/n) v f' = f
                <=>   f = c (x - x0)^m
                <=>   m <= 1   (by squarefreeness)   <=>   g_C = 0, C ~ A^1 or a union of lines.

*Proof.* `O(C) = ⊕_(j<n) C[x] y^j` and `Omega^1(C) = O(C) . w0`, `w0 = dx/(n y^(n-1))`;
write forms as `psi . (dx/y^(n-1))`. From `n y^(n-1) dy = f' dx`:

    d(u(x) y^j) = [ u' y^(j+n-1) + (j/n) u f' y^(j-1) ] (dx / y^(n-1)),

and `y^(j+n-1) = f y^(j-1)` for `j >= 1`. So `d(u y^j)` lies in the `y`-graded piece
`j-1` for `j >= 1`, and in piece `n-1` for `j = 0`. Now
`y dx = y^n (dx/y^(n-1)) = f (dx/y^(n-1))` sits in piece `0`, and `Ob = -[y dx]`, so for
`n >= 2` exactness of `y dx` is equivalent to solvability, in piece `0`, of

    v' f + (1/n) v f' = f ,    v in C[x].                                     (*)

Degrees: if `deg v = k` the left side has leading coefficient
`(k + m/n) v_k a_m x^(k+m-1)`, and `k + m/n > 0`, so `k + m - 1 = m`, i.e. `k = 1`
(`v = 0` is impossible since `f != 0`). Write `v = alpha(x - x0)`. Then (*) reads
`(alpha - 1) f = -(alpha/n)(x-x0) f'`; comparing leading coefficients gives
`alpha(1 + m/n) = 1`, i.e. `alpha = n/(n+m)`, and then
`f'/f = m/(x - x0)`, i.e. `f = c (x-x0)^m`. Conversely that `f` solves (*). Squarefree
forces `m <= 1`. []

**Corollary D1.** No smooth affine curve `y^n = f(x)` with `f` squarefree of degree
`>= 2` — in particular no elliptic curve in Weierstrass position `y^2 = f_3(x)`, no
`y^2 = f_4(x)`, no genus-2 `y^2 = f_5(x)` — is a component of any fibre of any
polynomial that has a Jacobian mate. By Theorem B the same holds for the image of such a
curve under **any** polynomial automorphism of `A^2`.

**Explicit coordinates of `Ob`.** For `n = 2`, `Ob(C) = -[y dx] = -[f(x) dx/y]`
(because `y dx = (y^2/y)dx = f dx/y`). Reducing in the standard basis
`{x^i dx/y : 0 <= i <= m-2}` of `H^1_dR(C)` (`dim = m-1 = 2g+n_C-1`) gives the table
below. Command and output (`P-INV-B-fibres-5-hyperell.py`, sympy 1.14.0):

```
$ python3 P-INV-B-fibres-5-hyperell.py
=== symbolic Ob for y^2 = f_d(x) ===
--- d = 2, f = a0 + a1*x + a2*x**2
    g = 0, n = 2, dim H^1_dR = 1
       coeff of x^0 dx/y : -a0/2 + a1**2/(8*a2)
--- d = 3, f = a0 + a1*x + a2*x**2 + a3*x**3
    g = 1, n = 1, dim H^1_dR = 2
       coeff of x^0 dx/y : (-9*a0*a3 + a1*a2)/(15*a3)
       coeff of x^1 dx/y : 2*(-3*a1*a3 + a2**2)/(15*a3)
--- d = 4, f = a0 + a1*x + a2*x**2 + a3*x**3 + a4*x**4
    g = 1, n = 2, dim H^1_dR = 3
       coeff of x^0 dx/y : (-16*a0*a4 + a1*a3)/(24*a4)
       coeff of x^1 dx/y : -a1/2 + a2*a3/(12*a4)
       coeff of x^2 dx/y : -a2/3 + a3**2/(8*a4)
--- d = 5, f = a0 + ... + a5*x**5
    g = 2, n = 1, dim H^1_dR = 4
       coeff of x^0 dx/y : (-25*a0*a5 + a1*a4)/(35*a5)
       coeff of x^1 dx/y : 2*(-10*a1*a5 + a2*a4)/(35*a5)
       coeff of x^2 dx/y : 3*(-5*a2*a5 + a3*a4)/(35*a5)
       coeff of x^3 dx/y : 2*(-5*a3*a5 + 2*a4**2)/(35*a5)

=== converse: solve Ob = 0 for the coefficients of f ===
  d=2: {a0: a1**2/(4*a2)}            ->  f = (a1 + 2*a2*x)**2/(4*a2)
  d=3: {a0: a2**3/(27*a3**2), a1: a2**2/(3*a3)}   ->  f = (a2 + 3*a3*x)**3/(27*a3**2)
  d=4: {a0: a3**4/(256*a4**3), a1: a3**3/(16*a4**2), a2: 3*a3**2/(8*a4)}
                                     ->  f = (a3 + 4*a4*x)**4/(256*a4**3)
  d=5: {a0: a4**5/(3125*a5**4), a1: a4**4/(125*a5**3), a2: 2*a4**3/(25*a5**2),
        a3: 2*a4**2/(5*a5)}          ->  f = (a4 + 5*a5*x)**5/(3125*a5**4)
     f - a_d*(x-x0)^d with x0=-a_(d-1)/(d a_d):  0     [all four d]
```
(output abridged: the `v' f + v f'/2 = f` check, printing `0` for `d=2,3,4,5`, and the
repeated `f - a_d (x-x0)^d = 0` lines are in `P-INV-B-fibres-5-hyperell.out`; nothing
else was cut.)

**Report for question 3.** For `y^2 = f_d(x)` with `f_d` squarefree,
`Ob = 0` never happens for `d in {2,3,4,5}`: the unique solution locus of `Ob = 0` is
`f = a_d (x-x0)^d`, which is squarefree only for `d = 1`. The `d=3` line reproduces the
screener's `[x dy] = -(2a/5)[x dx/y] - (3b/5)[dx/y]` for `f = x^3+ax+b`
(`a2 = 0, a3 = 1`: coefficients `-9b/15 = -3b/5` and `-6a/15 = -2a/5`), which is an
independent replay of that computation by a different reduction route.
