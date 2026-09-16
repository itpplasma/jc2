# R11-21: ONE line missing the non-properness set closes JC2

2026-09-16. Claude Fable 5.1, lane `worker/r11-gordian-knot-universal-20260916-fable`.
**AUTHOR PROOF; independent review pending.** No project status is promoted.
This does not prove JC2; it reduces it to a statement about ONE plane curve.

Inputs: `01` Lemma 3.2 (the dense open `W` of unramified values), `18`
Lemma 2d.1 and Theorem 2e.1 (every member of the pencil is smooth and every
`f_c=Q-cP` is a submersion), and Abhyankar-Moh-Suzuki, QUOTED in the form:
*a smooth affine plane curve isomorphic to `A^1` is a coordinate line.*

## 1. The theorem

**Theorem 1.1.** Let `(P,Q)` be a polynomial Keller pair, `S_Phi` its
non-properness set, and `a in W` a value over which `Phi` is a finite etale
covering of degree `mu` (`01` Lemma 3.2), so `a notin S_Phi`. Suppose there is
an affine LINE `L` through `a` with
```
L cap S_Phi = empty.                                                   (1)
```
Then `mu = 1` and `(P,Q)` is a polynomial automorphism; all four inverse
identities hold.

*Proof.* Translate the target so `a=(0,0)`; then `L = L_c := {q = c p}` for some
`c in P^1`, and `Phi^{-1}(L_c) = {Q - c P = 0} =: C_c` (with `C_infinity =
{P=0}`). By (1), `Phi` is proper over `L_c`, and it is etale, so
`Phi: C_c -> L_c` is a finite etale covering of degree `mu`. `L_c` is isomorphic
to `C`, which is simply connected, so the covering is trivial:
```
C_c = C_1 tiltsqcup ... tiltsqcup C_mu,  each C_i mapped isomorphically to L_c,
hence each C_i is a smooth closed curve in C^2 isomorphic to A^1.       (2)
```
By Abhyankar-Moh-Suzuki there are coordinates `(X,Y)` on `C^2` with
`C_1 = {X=0}`. For `i>=2`, `C_i` is disjoint from `C_1`, so `X` restricted to
`C_i` is a nowhere-vanishing regular function on `C_i ~= A^1`, hence a nonzero
constant `a_i`; as `C_i` is an irreducible closed curve contained in the line
`{X=a_i}`, it equals it. So
```
C_c = union_{i=1}^{mu} { X = a_i },   the a_i distinct, a_1=0.          (3)
```
`Q-cP` is reduced, because a repeated factor would make its gradient vanish
along that factor, contradicting `18` Theorem 2e.1. A reduced polynomial whose
zero set is (3) is `Q - cP = gamma prod_{i=1}^{mu} (X - a_i)` for some
`gamma in C^*`. But then
```
grad(Q-cP) = gamma * (d/dX) prod_i (X-a_i) * grad X,
```
and `grad X` never vanishes while `(d/dX)prod_i(X-a_i)` is a polynomial in `X` of
degree `mu-1`, which has a root as soon as `mu>=2`. At a point with that value
of `X` the gradient of `Q-cP` vanishes, contradicting `18` Theorem 2e.1 again.
Hence `mu=1`, and then `Phi` is birational and etale, so an isomorphism
(`04` Theorem 5.1.4). QED

**Remark 1.2.** The proof uses the submersion property TWICE, and both uses are
essential: once to know `Q-cP` is reduced, once to kill `mu>=2`. It uses AMS
once. It does not use any chart, corner, or resolution.

## 2. The criterion

For `a in C^2` let `psi_a: C^2 minus {a} -> P^1` be the projection from `a`,
`psi_a(z) = [z-a]`. The lines through `a` missing `S_Phi` correspond exactly to
the points of `P^1 minus psi_a(S_Phi)`.

**Corollary 2.1.** For a polynomial Keller pair,
```
JC2 (for that pair)  <=>  psi_a(S_Phi) != P^1  for some a in W,
                     <=>  S_Phi = empty.                                (4)
```
*Proof.* If `psi_a(S_Phi) != P^1` for some `a in W`, pick `c` outside the image;
the line `L_c` through `a` misses `S_Phi` and Theorem 1.1 applies. Conversely an
automorphism has `S_Phi = empty`, and then `psi_a(S_Phi) = empty != P^1`. QED

**Corollary 2.2 (what a counterexample must look like).** A plane Keller
counterexample has a non-properness curve `S_Phi != empty` such that
```
from EVERY point a of the dense open set W, EVERY direction meets S_Phi
inside C^2:   psi_a(S_Phi) = P^1  for every a in W.                     (5)
```
Equivalently, no affine line meets `S_Phi` only at infinity, through any point
of `W`.

## 3. Is (5) possible? A control, and the exact remaining question

(5) is NOT vacuous: there are affine plane curves every affine line meets. The
parabola `Gamma = {q = p^2 + 1}` is one: a line `q = alpha p + beta` meets it
where `p^2 - alpha p + (1-beta) = 0`, always solvable over `C`, and a vertical
line `p=p_0` meets it at `(p_0, p_0^2+1)`. So `psi_a(Gamma) = P^1` for every
`a notin Gamma`, and Theorem 1.1 cannot be applied to such a `Gamma`.

Conversely a line `L` meets `Gammabar` only at infinity exactly when
`L cap Gammabar` is the single point `x = L cap L_infinity` with intersection
multiplicity `deg Gammabar` there. So such an `L` exists iff `Gammabar` has ONE
place at infinity AND its tangent there is an affine line (not `L_infinity`
itself). The parabola fails the second condition: its tangent at infinity IS
`L_infinity`.

**The exact remaining question is therefore:**
> **(LINE)** Must the non-properness set of a plane Keller map admit an affine
> line meeting it only at infinity, through a point of `W`?

By `08` Theorem 2.1 every component of `S_Phi` is a rational curve, and by `18`
Corollary 2b.3 the components that can carry the deficit `mu-1` are the ones
with one place at infinity. (LINE) asks for the tangent line at that place to be
affine. That is a concrete question about one rational curve.

## First gap

(LINE). Nothing here proves it, and the parabola control shows it is not true
for arbitrary curves; it must use that `S_Phi` is the non-properness set of a
KELLER map.

## Controls

- Automorphisms: `S_Phi = empty`, (4) holds trivially.
- The parabola control above shows Theorem 1.1's hypothesis can fail for a
  general curve, so the theorem is not vacuous in the wrong direction.
- `f = x - x^2 y` is a submersion whose zero set is `A^1 sqcup C^*`: not all
  components are `A^1`, so (2) genuinely uses properness over `L_c`.
- `f = X(X-a)` has zero set two disjoint copies of `A^1` but is NOT a
  submersion, which is exactly the contradiction exploited in the proof.

## Checker

`check_r11_missing_line.py`: verifies the final gradient computation of
Theorem 1.1 symbolically for `mu = 2,3,4,5`; verifies the two controls
(`x - x^2 y` is a submersion with zero set `A^1 sqcup C^*`, and `X(X-a)` is not
a submersion); verifies that every affine line meets the parabola `q=p^2+1`; and
verifies the automorphism controls.
