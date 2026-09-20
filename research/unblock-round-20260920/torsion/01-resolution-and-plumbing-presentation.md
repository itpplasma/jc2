# Embedded resolution and plumbing presentation for the Chau m'=1 nonproper set

Author route: Claude (Opus 5), torsion lane, 20 September 2026.
Repository `itpplasma/jc2`, head `f0ead91f` at the start of the work.
Status: **EXACT-COMPUTATION**. This is handover section 5.3, steps (i) and (ii).
Script: `plumbing_presentation.py` in this directory.

## What is claimed

Let `S_F` be an irreducible affine plane curve, the image of a polynomial map
`xi -> (p(xi), q(xi))` with `deg p = r`, `deg q = s`, `gcd(r,s) = 1`,
`1 <= r < s` (Chau type with `m' = 1`), having exactly `delta` ordinary nodes
and no other singularity, and one place at infinity at `O = [0:1:0]`. Let
`D = closure(S_F) u L` in `P^2`, where `L = {t = 0}` is the line at infinity.

This note gives:

* the embedded resolution of `D`, with the self-intersection, the genus and
  the multiplicities in the total transforms of `L` and of `closure(S_F)` for
  every component of the final normal-crossing divisor `D'`, and the complete
  dual graph `Gamma` including the double edges produced by the node
  blow-ups;
* the standard plumbing presentation of `pi_1(M(Gamma))`, where
  `M(Gamma) = dW` is the boundary of a regular neighbourhood of `D`;
* the meridian dictionary: the words representing the meridian `m` of `S_F`,
  the meridian `lambda` of `L`, the meridian of every exceptional curve, and
  the two branch meridians at each node;
* the surjectivity of `pi_1(M(Gamma)) -> pi_1(P^2 - D)`;
* `H_1(M(Gamma))` computed twice by independent routes, together with the
  control `S_F` empty.

## What is not claimed

Nothing about the covers, about the monodromy `rho`, or about torsion of
`H_1(dW~)` for `mu >= 2`: that is the next agent's job and this note
deliberately stops short of it. Nothing about whether any passport is
realizable by an actual polynomial map. Items I could not verify are marked
**UNVERIFIED** where they occur and collected again in the last section.

---

## 1. The branch at O

`S_F` is the image of `xi -> (p(xi), q(xi))` with `deg p = r < s = deg q`.
In `P^2` with homogeneous coordinates `[u : v : t]`, the affine chart `t = 1`
has `u = P`, `v = Q`, so the parametrised point is `[p(xi) : q(xi) : 1]`.
Dividing through by `q(xi)`,

    [p(xi) : q(xi) : 1]  =  [p/q : 1 : 1/q]  ->  [0 : 1 : 0]  =  O

as `xi -> infinity`, because `deg p < deg q`. This is the point `O` of the
statement, the direction of the `Q`-axis.

Work in the chart `v = 1` with coordinates `(u', t) = (u/v, t/v)`, so that
`u' = P/Q` and `t = 1/Q`, and `L = {t = 0}`. Write `zeta = 1/xi`,
`q(xi) = c_s xi^s (1 + O(1/xi))` and `p(xi) = c_r xi^r (1 + O(1/xi))` with
`c_r, c_s` nonzero. Then

    t  = 1/q = c_s^{-1} zeta^s (1 + O(zeta)),
    u' = p/q = (c_r/c_s) zeta^{s-r} (1 + O(zeta)).

Since `t` is a unit times `zeta^s`, the element
`eta := zeta * (c_s^{-1}(1 + O(zeta)))^{1/s}` is again a local parameter (the
`s`-th root of a unit exists in `C[[zeta]]`), and in terms of it `t = eta^s`
exactly. Rescaling `u'` by a nonzero constant, which is a linear change of the
chart coordinates fixing `L`, gives the normal form asserted in the task:

    (u', t) = (eta^{s-r} + higher order,  eta^s).                        (1)

Three consequences, all read off from (1).

* **Contact with `L`.** `(closure(S_F) . L)_O = ord_eta(t) = s`. By Bezout the
  total intersection of `closure(S_F)` (degree `s`, since a generic line
  `a P + b Q + c = 0` pulls back to a polynomial of degree `max(r,s) = s` in
  `xi`) with `L` is also `s`. Hence `O` is the *only* point of
  `closure(S_F)` on `L`, and the curve has a single place there. This
  re-derives the Jelonek/Chau "one place at infinity" from the
  parametrisation rather than importing it.
* **Multiplicity and tangent cone.** For a generic line `u' = c t` through `O`
  (any line through `O` other than `L`), `ord_eta(u' - c t) = s - r`, because
  `s - r < s`. So the branch has multiplicity `s - r` at `O` and its tangent
  cone is `L` itself: the branch is tangent to the line at infinity. This is
  the `s - r` of the task statement.
* **Topological type.** `gcd(s-r, s) = gcd(r, s) = 1`, so the branch is
  unibranch with the single characteristic Puiseux pair `(s-r ; s)`. Its link
  is the `(s-r, s)` torus knot and its delta-invariant is
  `(s-r-1)(s-1)/2`. The higher-order terms in (1) carry `eta`-exponents
  greater than `s` above the multiplicity `s - r`; since the denominator
  `s - r` is already maximal, they introduce no further characteristic
  exponent and therefore do not change the embedded topological type of the
  pair `(branch, L)`. The resolution below depends only on that type.

## 2. The blow-up algorithm at O

The state carried at the current centre is: local coordinates `(X, Y)`; the
component that is the axis `{X = 0}` (call it `axX`, possibly absent) and the
one that is `{Y = 0}` (`axY`, possibly absent); and the orders
`(alpha, beta) = (ord_eta X, ord_eta Y)` of the strict transform of the branch
of `closure(S_F)`, whose multiplicity at the centre is `m = min(alpha, beta)`.

Initially `axX` is absent (the line `u' = 0` is not a component of `D`),
`axY = L`, and `(alpha, beta) = (s - r, s)` by (1).

One blow-up. If `alpha < beta`, use the chart `(X, Y) = (X_1, X_1 Y_1)`. Then
`E = {X_1 = 0}` is the new exceptional curve, the branch has new orders
`(alpha, beta - alpha)` and still passes through the origin of that chart; the
strict transform of `{Y = 0}` is `{Y_1 = 0}` and passes through that origin
too, while the strict transform of `{X = 0}` meets `E` in the other chart and
is therefore separated from the new centre. So `axX <- E` and `axY` is
unchanged. If `alpha > beta` the transposed chart applies: `axY <- E`, `axX`
unchanged, new orders `(alpha - beta, beta)`.

This is precisely the subtractive Euclidean algorithm on `(s - r, s)`. The
`gcd` is invariant under the subtraction, and `gcd(s-r, s) = 1`, so the case
`alpha = beta` can only occur with `alpha = beta = 1`. There the branch is
smooth and transverse to both axes, but it passes through the triple point
`axX n axY`, so the divisor is not yet normal crossing: one more blow-up sends
the branch to a free point of the new `E`, away from the strict transforms of
both axes. At that stage every point of the total transform lies on at most
two smooth components meeting transversally, so the divisor is normal
crossing, and the algorithm stops.

Bookkeeping at a blow-up with centre `p`:

* the new exceptional curve `E` has `E^2 = -1` and genus `0`;
* every component `Z` through `p` has its self-intersection lowered by
  `mult_p(Z)^2`, which is `1` for an axis and `m` for the branch;
* for `A = L` or `A = closure(S_F)`, the multiplicity of `E` in the total
  transform `pi^* A` is the multiplicity at `p` of the current total
  transform, namely
  `c_E(A) = sum over Z through p of c_Z(A) * mult_p(Z)`,
  where `c_L(L) = 1`, `c_{Sbar'}(closure(S_F)) = 1`, and the two cross terms
  are `0`;
* every pair of components meeting at `p` is separated there, and `E` acquires
  an edge to each component through `p`. For the branch the strict transform
  meets `E` with intersection number `mult_p(Z)`; those meetings are resolved
  by the subsequent blow-ups, so at the end of the algorithm every edge of the
  `O`-part is simple.

This is implemented in `resolve_at_O(r, s)`.

## 3. The case (r, s) = (2, 3) worked out longhand

Here `a = s - r = 1`, `b = s = 3`; the branch `(u', t) = (eta, eta^3)` is
smooth but has contact `3` with `L`.

**Blow-up 1**, at `O`. Curves through `O`: `L` (multiplicity 1) and the branch
(multiplicity 1). `E_1` gets `c_{E_1}(L) = 1` and
`c_{E_1}(closure(S_F)) = 1`. Self-intersections: `L^2 = 1 - 1 = 0`,
`closure(S_F)^2 = 9 - 1 = 8`, `E_1^2 = -1`. Orders `(1, 3)`, so `alpha < beta`
and the new state is `axX = E_1`, `axY = L`, orders `(1, 2)`; the new centre
carries the three curves `E_1, L, Sbar'`.

**Blow-up 2**. `c_{E_2}(L) = c_{E_1}(L) + c_L(L) = 1 + 1 = 2` and
`c_{E_2}(closure(S_F)) = 1 + 0 + 1 = 2`. Self-intersections become
`E_1^2 = -2`, `L^2 = -1`, `Sbar'^2 = 7`. The branch keeps contact `2` with
`L`, so `L` stays at the centre; `E_1` leaves it. New orders `(1, 1)`.

**Blow-up 3**. `c_{E_3}(L) = 2 + 1 = 3`, `c_{E_3}(closure(S_F)) = 2 + 0 + 1 =
3`. Self-intersections `E_2^2 = -2`, `L^2 = -2`, `Sbar'^2 = 6`, `E_3^2 = -1`.
Now `alpha = beta = 1`: after this blow-up `E_3` meets `E_2`, `L` and `Sbar'`
in three distinct points, and the divisor is normal crossing. Stop.

Dual graph at `O`: the chain `E_1(-2) - E_2(-2) - E_3(-1)` with `L(-2)` and
`Sbar'(6)` both attached to `E_3`. Multiplicities
`c_{E_i}(L) = c_{E_i}(closure(S_F)) = i`.

Hand check of the pullback condition, with
`pi^* L = L~ + E_1 + 2E_2 + 3E_3`:

    pi^*L . E_1 = -2 + 2(1)            = 0
    pi^*L . E_2 =  1 + 2(-2) + 3(1)    = 0
    pi^*L . E_3 =  1 + 2(1)  + 3(-1)   = 0     (the 1 is L~ . E_3)
    (pi^*L)^2   = pi^*L . L~ = -2 + 3  = 1 = L^2 in P^2

and with `pi^* closure(S_F) = Sbar' + E_1 + 2E_2 + 3E_3`,

    pi^*Sbar . E_1 = -2 + 2      = 0
    pi^*Sbar . E_2 =  1 - 4 + 3  = 0
    pi^*Sbar . E_3 =  1 + 2 - 3  = 0     (the 1 is Sbar' . E_3)
    (pi^*Sbar)^2   = 6 + 3       = 9 = s^2

These are the cross-checks the task asks for, done by hand on the smallest
case; the script reproduces them for every case below.

## 4. General structure of the resolution at O

The following was verified by the script for every coprime pair
`1 <= r < s <= 39`; the exact command is in the "Commands and output" section.
Let `N` be the number of blow-ups at `O`.

* `N` equals the number of steps of the subtractive Euclidean algorithm on
  `(s - r, s)`, counting the final separating blow-up.
* The `O`-part of the dual graph is a **tree**: a star with centre `E_N`.
  `E_N` is the unique exceptional curve of self-intersection `-1`, it has
  valence `3`, and its three neighbours are `Sbar'`, the head of a chain of
  exceptional curves, and the head of a second chain of exceptional curves
  that terminates at `L~`. Both `Sbar'` and `L~` have valence `1`. All
  components have genus `0`: the exceptional curves and `L~` are rational,
  and `Sbar'` is the normalisation of `closure(S_F)`, which is `P^1` since
  `S_F` is a polynomial curve.
* `c_{E_N}(L) = s` and `c_{E_N}(closure(S_F)) = (s - r) s`.
* `L~^2 = 1 - #{centres lying on L~}`.
* In the special case `r = s - 1` (that is, `s - r = 1`, branch smooth at `O`)
  the `O`-part is the chain
  `E_1(-2) - E_2(-2) - ... - E_{s-1}(-2) - E_s(-1)`, with `L~` of
  self-intersection `-(s-1)` and `Sbar'` both attached to `E_s`, and
  `c_{E_i}(L) = c_{E_i}(closure(S_F)) = i`. The case `(2,3)` of the previous
  section is the first instance.

The weights are the Hirzebruch-Jung data of the pair `(s - r, s)`, as the
task anticipated. I did not verify a closed-form continued-fraction
identification of the two arms in terms of `s/(s-r)`: the two obvious
candidate readings disagree on `(5,7)`, so the naive form is wrong and the
correct one would need a proper Euclidean-chain argument. **UNVERIFIED**, and
not used anywhere below; the script produces the weights directly.

## 5. The node blow-ups

Each ordinary node of `S_F` is an affine point, hence off `L` and off the
`O`-chain, so the node blow-ups do not interact with the resolution at `O`.
Blow up each node once. The exceptional curve `N_i` has genus `0` and
`N_i^2 = -1`; the node has multiplicity `2` on `closure(S_F)` and `0` on `L`,
so

    c_{N_i}(closure(S_F)) = 2,   c_{N_i}(L) = 0,

and `Sbar'^2` drops by `2^2 = 4` per node. The two local branches of the node
are separated by the blow-up and each meets `N_i` transversally at a distinct
point, but they belong to the *same* global component `Sbar'`. The dual graph
therefore gets a **double edge** between `N_i` and `Sbar'`, exactly as the
task states. Consequently

    b_1(Gamma) = |E| - |V| + 1 = delta,

one independent cycle per node, the `O`-part being a tree.

## 6. delta is not free: delta = (r-1)(s-1)/2

The task asked for `delta` in `{1, 2}` for each of the four pairs `(r,s)`.
That is not possible: for a curve of this type `delta` is determined by
`(r,s)`. `closure(S_F)` has degree `s` and arithmetic genus
`(s-1)(s-2)/2`; its geometric genus is `0` because the normalisation is `P^1`;
its only singularities are the one branch at `O`, of delta-invariant
`(s-r-1)(s-1)/2` by section 1, and the `delta` ordinary nodes, of
delta-invariant `1` each. Hence

    (s-1)(s-2)/2  =  (s-r-1)(s-1)/2  +  delta,

    delta = (s-1)[(s-2) - (s-r-1)]/2 = (r-1)(s-1)/2.                     (2)

This is exactly the adjunction cross-check the task asks for. In the form the
script implements it, it is the genus formula over the infinitely near points,

    0 = p_a(closure(S_F)) - sum_i m_i (m_i - 1)/2 - delta,

`m_i` running over the multiplicities of the strict transform at the centres
of the `O`-chain (a node contributing `2*1/2 = 1`). So:

| `(r, s)` | `(2, 3)` | `(2, 5)` | `(3, 4)` | `(3, 5)` |
|---|---|---|---|---|
| forced `delta` | 1 | 2 | 3 | 4 |

`(3,4)` with `delta` in `{1,2}`, and `(3,5)` with `delta` in `{1,2}`, are not
realizable by a curve of this type. The script still builds their graphs, and
they are perfectly consistent plumbing graphs with a well-defined
`H_1`, but `checks()` reports `adjunction_genus_zero = FAIL` for them and
names the forced value. I have kept them in the output table because the
torsion lane may want the plumbing manifolds as controls, but they must not be
fed into the passport enumeration as if they came from a curve.

Two consistency remarks. First, `(2)` gives `delta = 0` exactly when `r = 1`,
and `delta = 0` makes `S_F` homeomorphic to `C`, which Chau 2003 excludes for
a nonproper set; so `r >= 2` for a counterexample follows from `(2)` alone,
matching the handover's "delta >= 1 is forced". Second, `(r-1)(s-1)/2` is
always an integer: `gcd(r,s) = 1` forbids `r` and `s` both even, and in every
remaining case one of `r-1`, `s-1` is even.

## 7. The four explicit cases, at the forced delta

All components have genus `0`. `S` abbreviates `Sbar'`, the strict transform
of `closure(S_F)`; `N_i = S` denotes a double edge.

### (r, s, delta) = (2, 3, 1)

| vertex | self-intersection | mult in `pi^*L` | mult in `pi^*closure(S_F)` |
|---|---|---|---|
| `E1` | -2 | 1 | 1 |
| `E2` | -2 | 2 | 2 |
| `E3` | -1 | 3 | 3 |
| `N1` | -1 | 0 | 2 |
| `L`  | -2 | 1 | 0 |
| `S`  |  2 | 0 | 1 |

Edges: `E1-E2`, `E2-E3`, `E3-L`, `E3-S`, and the double edge `N1 = S`.

### (r, s, delta) = (2, 5, 2)

| vertex | self-intersection | mult in `pi^*L` | mult in `pi^*closure(S_F)` |
|---|---|---|---|
| `E1` | -3 | 1 | 3 |
| `E2` | -3 | 2 | 5 |
| `E3` | -2 | 3 | 9 |
| `E4` | -1 | 5 | 15 |
| `N1`, `N2` | -1 | 0 | 2 |
| `L`  | -1 | 1 | 0 |
| `S`  |  2 | 0 | 1 |

Edges: `E1-E3`, `E3-E4`, `E4-E2`, `E2-L`, `E4-S`, and the double edges
`N1 = S`, `N2 = S`. The star centre is `E4`, with arms `[E3, E1]`,
`[E2, L]` and `[S]`.

### (r, s, delta) = (3, 4, 3)

| vertex | self-intersection | mult in `pi^*L` | mult in `pi^*closure(S_F)` |
|---|---|---|---|
| `E1` | -2 | 1 | 1 |
| `E2` | -2 | 2 | 2 |
| `E3` | -2 | 3 | 3 |
| `E4` | -1 | 4 | 4 |
| `N1`, `N2`, `N3` | -1 | 0 | 2 |
| `L`  | -3 | 1 | 0 |
| `S`  |  0 | 0 | 1 |

Edges: `E1-E2`, `E2-E3`, `E3-E4`, `E4-L`, `E4-S`, and the double edges
`N1 = S`, `N2 = S`, `N3 = S`.

### (r, s, delta) = (3, 5, 4)

| vertex | self-intersection | mult in `pi^*L` | mult in `pi^*closure(S_F)` |
|---|---|---|---|
| `E1` | -2 | 1 | 2 |
| `E2` | -3 | 2 | 4 |
| `E3` | -2 | 3 | 5 |
| `E4` | -1 | 5 | 10 |
| `N1` ... `N4` | -1 | 0 | 2 |
| `L`  | -2 | 1 | 0 |
| `S`  | -1 | 0 | 1 |

Edges: `E1-E2`, `E2-E4`, `E4-E3`, `E3-L`, `E4-S`, and the four double edges
`N_i = S`. The star centre is `E4`, with arms `[E2, E1]`, `[E3, L]`, `[S]`.

### Checks that pass in every case

These are run by `checks()` in the script and reported individually.

* `A_Gamma . c(L) = 0` and `A_Gamma . c(closure(S_F)) = 0` on every
  exceptional row. This is the statement that the total transforms really are
  pullbacks, i.e. that the multiplicity vectors of the tables above are
  correct.
* `(pi^*L)^2 = 1`, which is the cross-check the task names explicitly: the
  intersection matrix of the total transform of `L` is the pullback of a class
  of self-intersection `1`.
* `(pi^*closure(S_F))^2 = s^2` and `pi^*L . pi^*closure(S_F) = s`, the other
  two Bezout numbers in `P^2`.
* `Sbar'^2 = s^2 - sum_O m_i^2 - 4 delta`.
* The delta-invariant at `O` equals `(s-r-1)(s-1)/2`, and adjunction returns
  geometric genus `0` exactly when `delta = (r-1)(s-1)/2`.
* `b_1(Gamma) = delta`.
* `rank A_Gamma = |V| - 1`, together with `|V| = b_2(V) + 1` where `V` is the
  blown-up surface. The components of `D'` are `N + delta + 2` classes in a
  lattice of rank `1 + N + delta`, so there is exactly one relation and
  `A_Gamma` is singular with a one-dimensional kernel. This is not a defect:
  `P^2 - D` is affine with `b_1 = 1`, and the free rank of `H_1(M(Gamma))`
  has to accommodate it. For `(2,3,1)` the kernel is `(-2,-4,-6,2,-3,1)` in
  the vertex order `E1, E2, E3, N1, L, S`, which is the relation

      Sbar' - 3 L~ - 2E_1 - 4E_2 - 6E_3 + 2N_1 = 0   in H_2(V),

  and indeed `closure(S_F) = 3H - e_1 - e_2 - e_3 - 2f`, `L = H - e_1 - e_2 -
  e_3`, `E_1 + 2E_2 + 3E_3 = e_1 + e_2 + e_3`, `N_1 = f` in terms of the
  hyperplane class `H` and the total-transform exceptional classes.

## 8. The plumbing presentation of pi_1(M(Gamma))

`M(Gamma)` is the boundary of a regular neighbourhood `N(D')` of the
normal-crossing divisor `D'`, equivalently the boundary of a regular
neighbourhood of `D`, equivalently `dW` with `W = P^2` minus an open regular
neighbourhood of `D`.

**Convention and references.** I use the standard plumbing description: W. D.
Neumann, *A calculus for plumbing applied to the topology of complex surface
singularities and degenerating complex curves*, Trans. Amer. Math. Soc. **268**
(1981), 299-344, sections 2 and 5; F. Hirzebruch, W. D. Neumann and S. S. Koh,
*Differentiable manifolds and quadratic forms*, Marcel Dekker (1971), section
5; D. Mumford, *The topology of normal singularities of an algebraic surface
and a criterion for simplicity*, Publ. Math. IHES **9** (1961), for the
negative-definite tree case; D. Eisenbud and W. D. Neumann, *Three-dimensional
link theory and invariants of plane curve singularities*, Ann. of Math. Studies
110 (1985), for the Seifert pieces and the splice description. I did not have
the printed sources in this session, so the theorem-level import is
**UNVERIFIED**; the convention is however pinned by two internal
reproductions, the node `Z^2` of section 9 and the cokernel agreement of
section 11, either of which would fail under a wrong sign or gluing matrix.

**The pieces.** For each vertex `v`, let `M_v` be the circle bundle over
`Sigma_v = D_v` minus `d_v` open discs, where `d_v` is the valence of `v`
counted with multiplicity, so that a double edge removes two discs. All
`g_v = 0`. Let `h_v` be the `S^1` fibre and `x_{v,e}` the boundary loop of the
section supplied by the disc bundle of Euler number `e_v = D_v^2`. Then

    pi_1(M_v) = < x_{v,e} (e at v), h_v |
                  h_v central,  prod_{e at v} x_{v,e} = h_v^{-e_v} >.

**The gluing.** Plumbing along an edge `e = {v, w}` identifies the two
boundary tori by the fibre-section swap

    x_{v,e} = h_w,    h_v = x_{w,e},

which is the matrix `[[0,1],[1,0]]` in the bases `(x, h)`; it reverses the
orientation of the torus, which is what makes the two pieces glue to an
oriented manifold.

**The presentation.** Fix a spanning tree `T` of `Gamma`. The edges of `T`
give amalgamated products; the remaining `b_1(Gamma) = delta` edges give HNN
extensions with stable letters `t_e`. Generators:

* `h_v` for every vertex `v`;
* `x_{v,e}` for every edge-end, i.e. two per edge;
* `t_e` for each edge `e` outside `T`.

Relators:

1. `[h_v, x_{v,e}] = 1` for every end (`h_v` is central in `pi_1(M_v)`);
2. `prod_{e at v} x_{v,e} * h_v^{e_v} = 1` for every vertex `v` (the fibre
   relation; the product is taken in a fixed cyclic order of the boundary
   discs);
3. for `e = {v,w}` in `T`: `x_{v,e} = h_w` and `x_{w,e} = h_v`;
4. for `e = {v,w}` outside `T`: `t_e x_{v,e} t_e^{-1} = h_w` and
   `t_e h_v t_e^{-1} = x_{w,e}`.

For `(2,3,1)` this is 19 generators and 30 relators, with spanning tree
`E1-E2, E2-E3, E3-L, E3-S, N1-S` and the single stable letter `t_5` for the
second `N1-S` edge.

## 9. The meridian dictionary

The meridian of the component `D_v`, i.e. the boundary of a small disc
transverse to `D_v`, is the `S^1` fibre `h_v` of the circle bundle over `D_v`.
Hence

* the meridian of `S_F` is `m = h_S`, the fibre of the vertex of the strict
  transform of `closure(S_F)`;
* the meridian of `L` is `lambda = h_L`.

**Exceptional curves.** Immediately after a blow-up with centre `p`, the new
vertex `E` has `e_E = -1`, and relator (2) at `E` reads

    prod_{e at E} x_{E,e} = h_E^{1} = h_E.

The neighbours of `E` at that moment are exactly the strict transforms of the
branches through `p`, joined to `E` by `mult_p(Z)` edges each, and relator (3)
turns each `x_{E,e}` into the meridian of the corresponding neighbour. So

    h_E = prod over Z through p of (meridian of Z)^{mult_p(Z)},           (3)

applied recursively along the blow-up order. Abelianised, (3) says

    h_E = m^{c_E(closure(S_F))} * lambda^{c_E(L)},

with the multiplicities of the tables in section 7. The script asserts this
identity at every step of every case it builds, so the multiplicity columns
and the meridian words are cross-checked against each other.

Worked out for `(2,3,1)`, where the relations at the chain vertices can be
solved directly:

    at E_1 (e = -2):  h_{E_1}^{-2} h_{E_2} = 1            =>  h_{E_2} = h_{E_1}^2
    at E_2 (e = -2):  h_{E_2}^{-2} h_{E_1} h_{E_3} = 1    =>  h_{E_3} = h_{E_1}^3
    at E_3 (e = -1):  h_{E_3}^{-1} h_{E_2} h_L h_S = 1    =>  h_L h_S = h_{E_1}

so `h_{E_1} = lambda m`, `h_{E_2} = (lambda m)^2`, `h_{E_3} = (lambda m)^3`,
matching the multiplicities `(1,1), (2,2), (3,3)` of the table. For `(3,5,4)`
the script returns

    h_{E1} = lambda m^2,
    h_{E2} = (lambda m^2)^2,
    h_{E3} = lambda m^2 lambda m^2 lambda m,
    h_{E4} = h_{E3} h_{E2} m,

with abelianisations `(2,1), (4,2), (5,3), (10,5)` in `(m, lambda)`, again
matching the table.

**UNVERIFIED:** beyond the abelianisation, the *order of the factors* in (3)
depends on the chosen cyclic order of the boundary discs at each vertex, which
is a convention I fixed arbitrarily in the script. The abelianised statement
is what the torsion computation consumes, and it is convention-independent.

**The two branch meridians at a node.** At the node `i`, the vertex `N_i` has
valence `2` through the double edge to `S`. One of the two edges lies in `T`,
the other carries the stable letter `t`. Relator (3) on the tree edge gives
`x_{N_i, e_1} = h_S`; relator (4) on the other gives
`x_{N_i, e_2} = t h_S t^{-1}`; and relator (2) at `N_i`, whose Euler number is
`-1`, gives

    h_{N_i} = x_{N_i,e_1} x_{N_i,e_2} = m_{i,1} m_{i,2},
    m_{i,1} = m,   m_{i,2} = t m t^{-1}.

These two words are the branch meridians at the node: two conjugates of the
meridian of `S_F`, one for each local branch. Relator (1) at `N_i` says
`h_{N_i}` commutes with each `x_{N_i,e_j}`, that is, `m_{i,1} m_{i,2}`
commutes with `m_{i,1}`, hence

    [m_{i,1}, m_{i,2}] = 1.

This is the expected local `Z^2` at an ordinary node of a plane curve, and it
is *produced* by the plumbing presentation rather than imposed on it, which is
one of the two checks pinning the convention of section 8. Abelianised,
`h_{N_i} = m^2`, matching `c_{N_i}(closure(S_F)) = 2` and `c_{N_i}(L) = 0`.

## 12. Commands and exact output

Environment: Python 3, sympy 1.14.0, `smith_normal_form` over `ZZ`.
Repository head `f0ead91f` when the work started.

    cd research/unblock-round-20260920/torsion
    python3 plumbing_presentation.py

The full output follows verbatim.

    === (r, s, delta) = (2, 3, 1)   [forced delta = 1] ===
    branch at O: (u',t) = (eta^1, eta^3) + h.o.t.;  (Sbar.L)_O = 3
    
    vertices (all genus 0):
      name  self^2  mult in pi*L  mult in pi*Sbar
      E1       -2             1                1
      E2       -2             2                2
      E3       -1             3                3
      N1       -1             0                2
      L        -2             1                0
      S         2             0                1
    
    edges (double edge N_i = Sbar' at each node):
      E2-E1, E3-E2, E3-L, E3-S, N1-S, N1-S
    
    intersection matrix A_Gamma (order ['E1', 'E2', 'E3', 'N1', 'L', 'S']):
    Matrix([[-2, 1, 0, 0, 0, 0], [1, -2, 1, 0, 0, 0], [0, 1, -1, 0, 1, 1], [0, 0, 0, -1, 0, 2], [0, 0, 1, 0, -2, 0], [0, 0, 1, 2, 0, 2]])
    
    geometric checks:
      pullback_L_orthogonal_to_exceptional       OK   [0, 0, 0, 0]
      pullback_S_orthogonal_to_exceptional       OK   [0, 0, 0, 0]
      pullback_L_selfint_is_1                    OK   1
      pullback_S_selfint_is_s^2                  OK   9
      pullback_L_dot_S_is_s                      OK   3
      delta_invariant_at_O                       OK   0
      adjunction_genus_zero                      OK   {'p_a': 1, 'delta_O': 0, 'delta': 1, 'forced_delta': 1}
      strict_transform_selfint                   OK   2
      rank_deficient                             OK   {'rank': 5, 'n': 6, 'b2': 5}
      b1_equals_delta                            OK   1
    
    plumbing presentation: 19 generators, 30 relators
      spanning tree      : [('E2', 'E1'), ('E3', 'E2'), ('E3', 'L'), ('E3', 'S'), ('N1', 'S')]
      HNN stable letters : ['t_5']
    
    meridian dictionary:
      m          = h_S
      lambda     = h_L
      E1         = h_L h_S
      E2         = h_L h_S h_L h_S
      E3         = h_L h_S h_L h_S h_L h_S
      N1         = h_S t_5 h_S t_5^-1
      branch meridians at node 1: h_S  and  t_5 h_S t_5^-1   (they commute)
    
    H_1(M(Gamma)) cross-check:
      from presentation (Smith form)  : Z^2
      from coker(A_Gamma) + Z^b1(Gamma): Z^2
      agree: True   b_1(Gamma) = 1 = delta
      (C5) at mu=1, rank 2c - chi(S_F) = 1 + delta: {'rank': 2, 'predicted': 2, 'torsion': [], 'ok': True}
      control, S_F empty (D = L, M = S^3): H_1 = 0
    
    sweep over the requested cases (r, s, delta):
      (2,3,1) H_1 = Z^2      agree=True  adjunction=OK
      (2,3,2) H_1 = Z^3      agree=True  adjunction=FAIL  (delta must be 1)
      (2,5,1) H_1 = Z^2      agree=True  adjunction=FAIL  (delta must be 2)
      (2,5,2) H_1 = Z^3      agree=True  adjunction=OK
      (3,4,1) H_1 = Z^2      agree=True  adjunction=FAIL  (delta must be 3)
      (3,4,2) H_1 = Z^3      agree=True  adjunction=FAIL  (delta must be 3)
      (3,4,3) H_1 = Z^4      agree=True  adjunction=OK
      (3,5,1) H_1 = Z^2      agree=True  adjunction=FAIL  (delta must be 4)
      (3,5,2) H_1 = Z^3      agree=True  adjunction=FAIL  (delta must be 4)
      (3,5,4) H_1 = Z^5      agree=True  adjunction=OK

The sweep behind the "general result" of section 11 and the structural claims
of section 4:

    python3 -c "import sys; sys.path.insert(0,'.'); import plumbing_presentation as p; \
      from math import gcd; c=[(r,s) for s in range(2,16) for r in range(2,s) if gcd(r,s)==1]; \
      print(len(c), [x for x in c if p.h1_report(x[0],x[1],p.forced_delta(*x))['presentation'] \
        != (1+p.forced_delta(*x),[]) or not p.c5_rank_check(x[0],x[1],p.forced_delta(*x))['ok']])"
    # -> 57 []

    python3 -c "import sys; sys.path.insert(0,'.'); import plumbing_presentation as p; \
      from math import gcd; bad=[]
    for s in range(2,40):
      for r in range(1,s):
        if gcd(r,s)!=1: continue
        c,e,st=p.resolve_at_O(r,s); N=len(st); EN='E%d'%N
        deg={}
        for u,v in e: deg[u]=deg.get(u,0)+1; deg[v]=deg.get(v,0)+1
        m1=[k for k in c if k.startswith('E') and c[k]['selfint']==-1]
        ok=(m1==[EN] and deg[EN]==3 and deg['S']==1 and deg['L']==1
            and len(e)==len(c)-1 and all(deg[k]<=2 for k in c if k!=EN)
            and any(set(x)=={'S',EN} for x in e)
            and c[EN]['multL']==s and c[EN]['multS']==(s-r)*s)
        if not ok: bad.append((r,s))
    print('shape deviations:',bad)"
    # -> shape deviations: []

## 13. Open and unverified

* The Neumann / Hirzebruch-Neumann-Koh plumbing presentation of section 8 was
  not checked against the printed sources in this session. It is pinned
  internally by two independent reproductions: the node `Z^2` of section 9 and
  the cokernel agreement of section 11. A referee with the papers to hand
  should confirm the sign in relator (2) and the gluing matrix.
* The order of the factors in the meridian words (3), beyond the
  abelianisation, is fixed by an arbitrary choice of cyclic order of boundary
  discs (section 9). The abelianised form is convention-independent and is
  what the torsion computation needs.
* No closed-form continued-fraction identification of the two arms of the
  `O`-star (section 4). The weights are computed directly, so nothing depends
  on it, but a clean Hirzebruch-Jung statement would make the symbolic
  torsion computation of the next stage much easier.
* Out of scope here, and therefore untouched: `m' > 1` (a second Puiseux level
  at `O`), `k >= 2` components through the common point `O`, and every
  question about the covers `dW~`, the monodromy `rho`, and torsion for
  `mu >= 2`.
* `checks()` reports `rank_deficient` as a property, not as a pathology; a
  reader who wants `A_Gamma` nondegenerate should note that this graph is not
  the resolution graph of a singularity but the boundary graph of an affine
  complement, and the one-dimensional kernel is the class of the ample divisor
  direction.
