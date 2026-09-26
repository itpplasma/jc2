# chi/ramification closure attempt: audit of (E),(U) and a scoped no-go

26 September 2026. **AUTHOR-LEVEL; independent review required.**
Consumer `W16_SCOPE_ASSEMBLY`, mode producer. Outcome: **(E) and (U) pass
audit (with the precise hypotheses below); the opposite inequality is NOT
obtained; scoped no-go**: every count available on `C_l` (Riemann-Hurwitz,
adjunction at infinity, Bezout/infinity identity) and the global Euler count
on `X` is one identity, and the full inequality system is satisfiable by
integers with `r>0` (`witness.py`). No proof of W16.

Notation: `../all-prime-degree-upper-bound/result.md`,
`docs/agent/mathematical-contract.md`. `Y` normalization of target in `L`,
`Ybar` over `P2`, `pi: Ybar -> P2` finite of degree `mu`.

## 1. Audit of (E)

Hypotheses actually used, all satisfied by a generic line `l`:
1. `X = C^2` is an open subscheme of `Y` (ZMT: `X -> A2` quasi-finite, `X`
   normal), `Y \ X = (union M_i) cup (finite set)`; no contracted curves
   since `pi` is finite.
2. `D_l = pi^*(l)`: the pulled-back system is base-point free with 2-dim
   image, so Bertini gives `D_l` irreducible, smooth off `Sing(Ybar)`, and
   `l` avoids the finite set `Sing(Ybar) cup pi(isolated points of Y\X)`
   `cup Sing(Gamma) cup (Gamma_i cap Gamma_j) cup (Gammabar cap Linf)`
   and is transverse to each `Gamma_i`. So `l cap Gamma_i` is `deg Gamma_i`
   affine points.
3. Local form at a generic point of `M_i`: `Ybar` smooth, `pi` tame cyclic
   `(u,v) -> (u^(a_i), v)` (purity + Abhyankar lemma, char 0); a transverse
   `l` pulls back to a curve meeting `M_i` transversally, local degree `a_i`.
   Over a generic point of `Gamma_i` there are `f_i` points of `M_i` (sum
   over all M's lying over the same Gamma if several).
4. `C_l = D_l cap X = {aP+bQ=c}`, smooth (grad nonzero by Keller), `C_l -> l`
   etale, so all ramification of `D_l -> lbar` sits at punctures.

Proof in fibre form: for each `t in lbar`, with `c_t = #(C_l over t)`,
`chi(C_l) = mu*chi(lbar) - sum_t (mu - c_t)` (RH plus punctures: over `t`
the contribution `(mu - n_t) + k_t = mu - c_t`). `t = l cap Linf` gives `mu`;
`t in l cap Gamma_i` gives `a_i f_i`. So `chi(C_l) = mu - sum a_i f_i deg Gamma_i`.
**(E) correct.** Controls (`controls.py`): four toy etale quasi-finite maps
and automorphisms, exact.

## 2. Audit of (U)

`C_l` is a nonempty open of the irreducible `D_l`, hence connected, and
noncompact, so `chi = 2-2g-s <= 1` with equality iff `C_l = A1`. Then AMS:
the closed embedding `A1 = {g=c} -> C^2` (`g=aP+bQ`, `g-c` reduced and
irreducible, so it generates the ideal) is rectifiable; `g-c = lambda X'`
after an automorphism; `(X', Q')` Keller forces `Q'_Y` constant, so `F` is an
automorphism and `r=0` (reviewed step 2). **(U) correct**, equivalently
`r>0 => chi(C_l) <= 0`.

## 3. Additional exact identities (author-level)

(A) Adjunction at infinity. On `C_l` the form `omega = dx/g_y` is
nowhere zero on `C_l` and `dP|C_l = const*omega` (Jacobian), so
`omega ~ dtau` (tau affine coordinate on l). With `c_p >= 0` the conductor
degree of the branch `p` of the projective degree-`d` closure:

    a_i - 1 = (d-3) q_i - c_p   (p over M_i),
    -(E_j+1) = (d-3) m_j - c_p  (p over W_j),
    sum_p c_p = d(d-3) + chi(C_l) + s,  s = sum f_i deg Gamma_i + sum F_j.

Checked on `(X,Y+X^n)`, n=2..7: `sum c = 2 delta = (n-1)(n-2)`, `ord omega = -2`.
Consequence: `a_i <= (d-3) q_i + 1` (upper bound, but in source degree units).

(G) Global Euler count on `X` (stratify target by `C^2\Gamma`, `Gamma_i\S`,
finite `S`, fibre counts constant on strata):

    mu - 1 = sum_i a_i f_i chi(Gamma_i \ S) + sum_{s in S} (mu - c_s),

with `mu - c_s >= 1`. By Jelonek/BGV (`M_i = A1`) each `Gamma_i` has
normalization `A1`, so `chi(Gamma_i\S) = 1 - n_i`, `n_i` = preimages of `S`.
Controls exact (`control-output.txt`; `chi(X)` in place of 1 for toys).

## 4. Opposite direction: why it does not close (scoped no-go)

(a) **Tautology.** Substituting (A) into `sum_p ord_p(omega) = 2g-2` gives
exactly RH for `D_l -> lbar`, i.e. (E); the infinity identity is the pole count
of `x` on the same places. So on a single `C_l`, (E), (A) and
`d = sum q_i f_i deg Gamma_i + sum F_j m_j` are one relation plus the
definitions of `c_p`. Suzuki's formula for the pencil `g` (no critical points,
`chi_gen = 1 - sum lambda_c`, `lambda_c > 0`) re-computes `chi(X)=1` through the
special lines of the parallel pencil and is (G) again.

(b) **Satisfiable system.** The full set
`{(E), (U), (A) with c_p>=0, (G) with mu-c_s>=1, infinity identity,`
`m_j >= E_j+1, sum E_jF_j = mu, g>=0}` has the integer solution
`mu=2, r=1, Gamma` a line, `a=2, f=1, q=1; one W with E=2, F=1, m=3; d=4`,
`chi(C_l)=0` (`C_l = C^*`), `c_M=0, c_W=6=2*delta_max(quartic)`, `S` one point
with `mu-c_s=1`, `n=1` (`witness.py`, `witness-output.txt`). Hence no contradiction
follows from these counts alone: **any closure must use an input not in this list.**

(c) Two coordinate pencils together: `P` and `Q` are members of the same
line pencil with special direction; genericity only drops, the counts become
the same identities with extra special-line corrections. No new inequality.

(d) `q_i`-vs-`a_i`: the only relation is (A), `a_i = (d-3)q_i + 1 - c_p`, an
upper bound. `sum a_i f_i deg Gamma_i < mu` would need `d` (or `q_i`, `c_p`)
bounded in terms of `mu`; an effective bound `d <= h(mu)` of this strength is
itself an open JC-equivalent statement. It also cannot hold on the witness pattern.

## 5. First precise obstruction

The missing input is a **lower bound on the conductor `c_p` at an M-place**
(equivalently an upper bound on `a_i` in target units), of the form
`c_p >= (d-3) q_i + 1 - (something < mu/(f_i deg Gamma_i))`, i.e. a statement
about the singularity at infinity of the generic member `aP+bQ=c` over a
missing boundary. Nothing reviewed provides it; the witness shows it is not
a consequence of topology. Candidate sources: Orevkov's/Domrina's
classification of Keller-map pencils at infinity (generic fibre genus and
places), which could forbid `chi(C_l) <= 0` configurations with `c_M` small;
I did not verify those claims here.

## Status

- (E), (U): audited, correct under the listed genericity; (A), (G): new,
  author-level, exact on controls.
- Opposite inequality: not proved; scoped no-go for all Euler/RH/adjunction
  /Bezout counts (they are one identity, and satisfiable with `r>0`).
- Files: `controls.py`, `control-output.txt`, `witness.py`, `witness-output.txt`.
