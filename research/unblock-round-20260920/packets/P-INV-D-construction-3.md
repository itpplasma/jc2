# P-INV-D-construction-3 — Integral torsion test: `H_1` of the cover by Fox calculus

**Author route.** Executor slot for idea `INV-D-construction-3`, 20 September 2026.
Notation from `00-framework.md` (same directory). Repository `/home/ert/proj/jc2`
read only; nothing there was edited.

**Status.** Mixed, stated per item:

| # | Statement | Status |
|---|---|---|
| A | `H^{ab} = H_1(A^2 \ Sigma; Z) ≅ Z^c`, `c = #` irreducible components of `Sigma`, free, meridian basis | **PROVED-HERE** |
| B | Necessary conditions (N1) torsion-freeness and (N2) `rank H^{ab} <= sum_i #Fix(rho(m_i))` | **PROVED-HERE** (from A + framework facts, at (E2) scope) |
| C | If `pi_1(A^2 \ S_F)` is *generated* (not merely normally generated) by the meridians — e.g. abelian, or free on them — then `mu = 1` | **PROVED-HERE** |
| D | For `S_F = {x^a=y^b}`, `gcd(a,b)=1`, `2<=a<b<=61`, and every transitive `rho: G -> S_mu`, `2<=mu<=6`, passing the (E2) support filter: every pair is excluded by (N1) or (N2) | **EXACT-COMPUTATION** (scan pasted below) |
| E | `rank H^{ab} >= #cycles(rho(m))` for an irreducible `S_F` | **CONJECTURE** (0 violations in the scan; no proof) |
| F | Together D+E would give "`S_F` quasi-homogeneous irreducible `=> mu = 1`" for all `mu` | **CONJECTURE**, blocked on E |

**What is new.** The integral (as opposed to Euler-characteristic) refinement of the
passport test is implemented and run. Two things came out that the Betti-number
version of `(E1)` cannot see:

1. Statement C, which subsumes the repository's already-recorded nodal-cubic exclusion
   (`docs/route-ledger.md` "Selected nodal cubic as sole branch component — EXCLUDED",
   and the Y2 note at line 3350) as the special case `G = Z`, and extends it to every
   `S_F` whose complement group is abelian or free on meridians, for every `mu`.
2. Statement D: over the scanned range the *rank* prong (N2) does all the exclusion
   work and the *torsion* prong (N1) is strictly weaker — torsion occurs in only a
   minority of the surviving pairs. The idea's advertised "metacyclic torsion witness"
   is real (it is `H^{ab} = Z + Z/3` on the 2-fold cyclic cover of the trefoil,
   `|Delta(-1)| = det = 3`), but it lies *outside* the (E2) support filter, so it never
   participates in a Keller exclusion. That is a demarcation, and it is negative for the
   original torsion idea.

**What it does NOT claim.**

- No counterexample is constructed and JC2 is not resolved.
- D is a filter on a *candidate list* of `S_F` with closed-form `pi_1`, not a universal
  theorem: `pi_1(A^2 \ S_F)` is unknown for an unknown `S_F`.
- Torsion-freeness of `H^{ab}` is **necessary, not sufficient**; this is an exclusion
  functional on `(S_F, rho)`, never a detector of automorphisms.
- No permutation control below is a polynomial Keller counterexample (see §7).
- E is unproved. The step at which the attempt to make D universal fails is named in §8.

---

## 1. Theorem A — PROVED-HERE

**Theorem A.** Let `(P,Q)` be a Keller pair over `C`, `F = (P,Q): X = A^2 -> T = A^2`,
`S_F` the nonproper set, `Sigma = F^{-1}(S_F)`, `G = pi_1(T \ S_F)`,
`rho: G -> S_mu` the monodromy of the covering `X \ Sigma -> T \ S_F`,
and `H = rho^{-1}(Stab 1)`. Then

>   `H ≅ pi_1(X \ Sigma)` and `H^{ab} ≅ H_1(A^2 \ Sigma; Z) ≅ Z^c`,

free abelian of rank `c = ` the number of irreducible components of `Sigma`, with the
meridians of those components as a basis. In particular `H^{ab}` has **no torsion**.

### 1.1 The two Keller inputs, named

**(K1) Étaleness.** `J(P,Q) = const ≠ 0`, so `F` is étale everywhere. By the definition
of the nonproper set, `F` is proper over `T \ S_F`; proper + étale + finite type =
finite étale of degree `mu = [L:K]`. Hence `X \ Sigma -> T \ S_F` is a connected
`mu`-sheeted covering space, `pi_1(X \ Sigma)` injects onto the index-`mu` subgroup
`H = rho^{-1}(Stab 1)` of `G`, and `H ≅ pi_1(X \ Sigma)`. **Without (K1)** there is no
covering at all and `H` is not `pi_1` of anything. (Note `mu = [L:K]` is a field degree,
not a polynomial degree.)

**(K2) Non-contraction.** No curve is contracted by `F`: if `g = 0` is contracted then
`g | J`, impossible for `J` a nonzero constant. Consequences used: (i) `Sigma` is a
*curve* — it is the zero set of `F^*(f)` for `f` a reduced equation of `S_F`, and
`F^*(f) ≠ 0` because `F` is dominant, so `Sigma` is a pure-codimension-1 closed
subvariety of `A^2`, in particular `c < ∞`; (ii) every irreducible component of `Sigma`
**dominates** exactly one `h_i` (its image is an irreducible curve inside `S_F`, hence
one `h_i`; it cannot be a point). (ii) is what makes the component count `c` computable
from the passport in §2.

### 1.2 Proof of `H_1(A^2 \ D; Z) ≅ Z^c`

Let `D ⊂ C^2` be any algebraic curve with irreducible components `D_1,...,D_c`, and
`U = C^2 \ D`. `U` is a smooth affine variety, so it has the homotopy type of a finite
CW complex and all its homology is finitely generated.

Write `H_*^{BM}` for Borel–Moore homology. Poincaré duality on the oriented
`4`-manifolds `C^2` and `U` gives `H_k^{BM}(C^2) ≅ H^{4-k}(C^2)` and
`H_k^{BM}(U) ≅ H^{4-k}(U)`. Use the localisation long exact sequence of the closed
subset `D ⊂ C^2` with open complement `U`:

    ... -> H_k^{BM}(D) -> H_k^{BM}(C^2) -> H_k^{BM}(U) -> H_{k-1}^{BM}(D) -> ...

`H_k^{BM}(C^2) = H^{4-k}(C^2) = 0` for `k ≠ 4` (and `= Z` for `k = 4`).

*Step 1 (free rank).* At `k = 3`: `0 -> H_3^{BM}(U) -> H_2^{BM}(D) -> 0`, so
`H^1(U;Z) ≅ H_3^{BM}(U) ≅ H_2^{BM}(D)`. For a complex variety of pure dimension 1 the
top Borel–Moore homology is free on the fundamental classes of the irreducible
components: `H_2^{BM}(D) ≅ Z^c`. Hence `H^1(U;Z) ≅ Z^c`.

*Step 2 (no torsion).* At `k = 2`: `0 -> H_2^{BM}(U) -> H_1^{BM}(D) -> 0`, so
`H^2(U;Z) ≅ H_1^{BM}(D)`. Let `Sing(D)` be the (finite) singular set and
`D_sm = D \ Sing(D)` its smooth part, a smooth affine curve. Localisation for
`Sing(D) ⊂ D` gives

    H_1^{BM}(Sing D) = 0 -> H_1^{BM}(D) -> H_1^{BM}(D_sm) ≅ H^1(D_sm; Z),

and `H^1` of a smooth affine curve is free abelian of finite rank. A subgroup of a
finitely generated free abelian group is free abelian, so `H_1^{BM}(D)` is free, i.e.
`H^2(U;Z)` is torsion free. By the universal coefficient theorem

    0 -> Ext^1(H_1(U;Z), Z) -> H^2(U;Z) -> Hom(H_2(U;Z), Z) -> 0,

and `Ext^1(H_1(U),Z)` is the torsion subgroup of `H_1(U)` (finitely generated), which
therefore vanishes. So `H_1(U;Z)` is free abelian, and by Step 1 plus UCT in degree 1
(`H^1(U;Z) ≅ Hom(H_1(U;Z),Z)` since `H_0` is free) its rank is `c`.

*Step 3 (meridian basis).* Let `gamma_i` be a meridian of `D_i` at a smooth point of
`D` on `D_i`. The composite `Z^c -> H_1(U;Z) -> Hom(H^1(U;Z), Z) = Hom(H_2^{BM}(D), Z)`,
`e_i ↦ [gamma_i] ↦ (intersection pairing with the fundamental classes)`, is the
identity matrix, because a meridian of `D_i` links `D_i` once and no other component.
So `Z^c -> H_1(U;Z)` is split injective; `H_1(U;Z) ≅ Z^c ⊕ coker` with `H_1(U;Z) ≅ Z^c`
forces `coker = 0`. Hence the meridians are a basis. ∎

Applying this with `D = Sigma` (a curve by (K2)) and `U = A^2 \ Sigma`, and using
`H ≅ pi_1(U)` from (K1), gives Theorem A. ∎

*Remark (what the source being `A^2` buys).* Only `H_k^{BM}(C^2) = 0` for `k < 4` and
`pi_1(C^2) = 1` were used. For a general smooth affine surface `X_0` in place of `A^2`
the same sequences give `H_1(X_0 \ D)` with rank `c + b_1(X_0) - (rank of the class map)`
and a possible torsion contribution from `H^2(X_0)`. So this is exactly the place where
`X = A^2` is consumed, and it is the integral sharpening of the `chi(X) = 1` term that
the hostile screen asked `(E1)` to carry as a free symbol.

---

## 2. The two necessary conditions — PROVED-HERE (at (E2) scope)

Fix a hypothetical Keller counterexample with passport `k`, `m_i`, `d_i = mu - m_i` and
monodromy `rho: G -> S_mu`, `G = pi_1(T \ S_F)`, `m_1,...,m_k` meridians of the
components `h_1,...,h_k` of `S_F`. Write `Fix(p)` for the fixed points and `supp(p)` for
the support of a permutation `p`.

**(N0) admissibility filter.** `rho` is transitive (`X \ Sigma` is connected, being
`A^2` minus a curve) and, by `(E2)` at its recorded scope
(`R30_Y2_GLOBAL_MISSING_SHEET_EULER_IDENTITY`: `E_j` disjoint smooth affine lines,
`h_i^nu = A^1`),

    sum_{i=1}^{k} |supp rho(m_i)|  <=  sum_{i=1}^{k} m_i  <=  mu - 1.

The first inequality is **Lemma 2.1** below. All candidate curves used here have
`h_i^nu = A^1`; the `E_j` hypothesis is assumed, not verified, and is flagged in §8.

**Lemma 2.1 (retained sheets are fixed points).** `|supp rho(m_i)| <= m_i`, and
`d_i <= #Fix(rho(m_i))`.

*Proof.* Let `q` be a generic point of `h_i`, `D` a small analytic disc in `T` meeting
`S_F` transversally at `q` only, `D* = D \ {q}`. By (K1) `F^{-1}(D) ∩ X -> D` is étale,
so each connected component of `F^{-1}(D) ∩ X` that contains a point of `F^{-1}(q)` maps
isomorphically to `D`; there are exactly `d_i` such points of `F^{-1}(q)` (the fibre of
`pi: Y -> T` over `q` has length `mu`, of which `sum_{j over i} e_j f_j = m_i` lies on
the missing divisors, and étaleness makes the remaining `d_i = mu - m_i` points
distinct and unramified). Each of these `d_i` components is a disc, so the corresponding
sheet of `F^{-1}(D*)` is monodromy-invariant: it is a **fixed point** of `rho(m_i)`.
Every sheet moved by `rho(m_i)` therefore fails to extend over `q`, i.e. is missing, so
`|supp rho(m_i)| <= m_i`, and `d_i <= mu - |supp rho(m_i)| = #Fix(rho(m_i))`.
(The inequality can be strict: a missing divisor with `e_j = 1` contributes to `m_i`
and is also a fixed point of `rho(m_i)`.) ∎

**(N1) Integrality / torsion-freeness.** By Theorem A,

>   `H^{ab}` computed from `(G, rho)` by Reidemeister–Schreier must be **torsion free**.

**(N2) Rank bound.** By Theorem A the rank of `H^{ab}` is `c`. By (K2)(ii) each
component of `Sigma` dominates exactly one `h_i`, and `Sigma_i := F^{-1}(h_i)` is
generically `d_i`-to-1 over `h_i`, so it has at most `d_i` components. Hence
`c = sum_i c_i <= sum_i d_i`, and with Lemma 2.1

>   `rank H^{ab}  <=  sum_{i=1}^{k} d_i  =  k·mu - sum_i m_i  <=  sum_{i=1}^{k} #Fix(rho(m_i))`.

Both (N1) and (N2) are purely group-theoretic once `(G, rho)` is fixed: **no further
passport datum is needed**. They are exclusion functionals, never detectors: the output
is always "this `(S_F, rho)` cannot occur", never "`F` is an automorphism".

---

## 3. Lemma C — PROVED-HERE

**Lemma C.** Suppose `G = pi_1(A^2 \ S_F)` is *generated* by the meridians
`rho(m_1),...,rho(m_k)` of its components (not merely normally generated). Then under
(N0), `mu = 1`.

*Proof.* Put `mu >= 2` and let `P_i = rho(m_i)`, so `rho(G) = <P_1,...,P_k>` acts
transitively on `{1,...,mu}`. Form the graph `Gamma` on the vertex set `{1,...,mu}` with
edge set `{ {p, p^{P_i}} : i, p ∈ supp P_i }`. Transitivity of `<P_1,...,P_k>` makes
`Gamma` connected, so `Gamma` has at least `mu - 1` edges spanning all `mu` vertices.
Let `s_i = |supp P_i|` and let `t_i` be the number of non-trivial cycles of `P_i`. The
edges contributed by `P_i` form `t_i` cycle graphs covering `s_i` vertices, so adding
them to a graph reduces its number of connected components by at most `s_i - t_i`.
Starting from `mu` isolated vertices, connectivity requires
`sum_i (s_i - t_i) >= mu - 1`. Since `mu >= 2` and the group is transitive, some
`s_i >= 2`, hence some `t_i >= 1`, hence `sum_i t_i >= 1` and

    sum_i s_i  >=  mu - 1 + sum_i t_i  >=  mu  >  mu - 1,

contradicting (N0). ∎

**Instances.** `G` abelian (a transitive abelian group is regular, so each non-trivial
`P_i` is fixed-point-free — the same conclusion follows directly); `G` free on the
meridians. Concretely:

- `S_F` = irreducible with abelian complement group (`G = Z`): `mu = 1`. This recovers
  and generalises the repository's `docs/route-ledger.md` entry *"Selected nodal cubic
  as sole branch component — EXCLUDED, AUTHOR-PROOF and hostile-rechecked"* and the
  Y2 note (`route-ledger.md` ≈ line 3350) for `q^2 = p(p-1)^2`. Their argument is the
  `k = 1`, `G = Z` case; Lemma C removes the irreducibility and the cyclicity.
- `S_F = {xy = 0}` (`G = Z^2`) and `S_F = {y(y-1) = 0}` (`G = F_2` free on the two
  meridians): `mu = 1` for both.

Note what Lemma C does **not** cover: torus-knot groups `<u,v | u^a = v^b>` are only
*normally* generated by a meridian, and there the conjugates supply many more
generators, so the graph count fails. That is exactly the case the computation of §5
has to handle.

---

## 4. Method and its verification

All scripts sit next to this packet.

| script | role |
|---|---|
| `P-INV-D-construction-3-rs.py` | library: Reidemeister–Schreier rewriting of `H = rho^{-1}(Stab 0)`, abelianisation of the RS presentation (= Fox derivative matrix of the relators evaluated in the permutation module `Z[G/H]`), `sympy.matrices.normalforms.smith_normal_form` over `Z` |
| `P-INV-D-construction-3-selftest.py` | positive / negative / mutation controls on the library |
| `P-INV-D-construction-3-enum.py` | the candidate list of §5, full per-`rho` report, `mu <= 6` |
| `P-INV-D-construction-3-scan.py` | wide scan, `S_F = {x^a=y^b}`, `2<=a<b<=61`, `mu <= 6` |
| `P-INV-D-construction-3-controls.py` | geometric controls `(x,y^2)` and `(x,y^3+xy)` |

`python3 -c "import sympy; print(sympy.__version__)"` → `1.14.0`.

**Why this is Fox calculus.** The abelianised Reidemeister–Schreier relation matrix of
`H` *is* the matrix of `(∂r_j/∂g_i)` pushed through `ZG -> End(Z[G/H])`: for the
presentation 2-complex `Y` of `G` and its `mu`-fold cover `Ỹ` (with `pi_1 Ỹ = H`), the
cellular chain complex is
`Z[G/H]^k --∂_2--> Z[G/H]^n --∂_1--> Z[G/H]` with `∂_2` given by the Fox derivatives, and
`H^{ab} = H_1(Ỹ) = coker` of the RS relation matrix on the `n·mu - (mu-1)` non-tree
Schreier generators. The code builds a Schreier tree by BFS, indexes the
`n·mu - (mu-1)` non-tree generators, rewrites each `t_p r_j t_p^{-1}`, and asserts that
each rewritten relator closes up (a guard against a non-homomorphism `rho`). Nothing is
guessed — which is precisely the point of the blocked inference
`do_not_assume_that_whole_cyclic_kernel` (§7).

**Independent behavioural oracle.** For a cyclic `rho: G -> Z/n`, `H^{ab}` of the
torus-knot group is `Z ⊕ H_1(Sigma_n(K))` with
`|H_1(Sigma_n(K))| = |Res(Delta_{a,b}(t), t^n - 1)|` when the resultant is nonzero,
where `Delta_{a,b}(t) = (t^{ab}-1)(t-1)/((t^a-1)(t^b-1))` is the torus-knot Alexander
polynomial. The order predicted by the Alexander polynomial is computed with
`sympy.resultant` — a completely separate code path from RS/Fox/SNF — and compared
against the SNF torsion. 30 cases, all agree.

**Command.**

```
$ cd <scratchpad>/unblock && python3 P-INV-D-construction-3-selftest.py
```

**Output (complete, 74 lines, nothing truncated):**

```
=== T1 positive: free group F_n, Nielsen-Schreier rank n*mu-mu+1 ===
  F_1 mu=1 : H^ab=Z          expected Z^1  OK
  F_1 mu=2 : H^ab=Z          expected Z^1  OK
  F_1 mu=3 : H^ab=Z          expected Z^1  OK
  F_1 mu=4 : H^ab=Z          expected Z^1  OK
  F_1 mu=5 : H^ab=Z          expected Z^1  OK
  F_2 mu=1 : H^ab=Z^2        expected Z^2  OK
  F_2 mu=2 : H^ab=Z^3        expected Z^3  OK
  F_2 mu=3 : H^ab=Z^4        expected Z^4  OK
  F_2 mu=4 : H^ab=Z^5        expected Z^5  OK
  F_2 mu=5 : H^ab=Z^6        expected Z^6  OK
  F_3 mu=1 : H^ab=Z^3        expected Z^3  OK
  F_3 mu=2 : H^ab=Z^5        expected Z^5  OK
  F_3 mu=3 : H^ab=Z^7        expected Z^7  OK
  F_3 mu=4 : H^ab=Z^9        expected Z^9  OK
  F_3 mu=5 : H^ab=Z^11       expected Z^11  OK
=== T2 positive: Z^2, every finite-index subgroup is Z^2 ===
  mu=1 : H^ab=Z^2      expected Z^2  OK
  mu=2 : H^ab=Z^2      expected Z^2  OK
  mu=3 : H^ab=Z^2      expected Z^2  OK
  mu=4 : H^ab=Z^2      expected Z^2  OK
  mu=5 : H^ab=Z^2      expected Z^2  OK
  mu=6 : H^ab=Z^2      expected Z^2  OK
=== T3 positive: mu=1 (rho trivial) gives H^ab = G^ab ===
  <u,v|u^2=v^3> mu=1 : H^ab=Z        expected Z (gcd=1)  OK
  <u,v|u^2=v^5> mu=1 : H^ab=Z        expected Z (gcd=1)  OK
  <u,v|u^3=v^4> mu=1 : H^ab=Z        expected Z (gcd=1)  OK
  <u,v|u^3=v^5> mu=1 : H^ab=Z        expected Z (gcd=1)  OK
  Z^2 mu=1 : H^ab=Z^2      expected Z^2  OK
=== T4 INDEPENDENT ORACLE: cyclic covers of torus knot complements ===
    H_1(X_n) = Z + H_1(Sigma_n), |H_1(Sigma_n)| = |Res(Delta_{a,b}, t^n-1)| when nonzero
  T(2,3) n=2 : H^ab=Z + Z/3            |Res|=3      prod(tors)=3      OK
  T(2,3) n=3 : H^ab=Z + Z/2 + Z/2      |Res|=4      prod(tors)=4      OK
  T(2,3) n=4 : H^ab=Z + Z/3            |Res|=3      prod(tors)=3      OK
  T(2,3) n=5 : H^ab=Z                  |Res|=1      prod(tors)=1      OK
  T(2,3) n=6 : H^ab=Z^3                |Res|=0 (Delta shares a root: free rank must exceed 1) OK
  T(2,3) n=7 : H^ab=Z                  |Res|=1      prod(tors)=1      OK
  T(2,5) n=2 : H^ab=Z + Z/5            |Res|=5      prod(tors)=5      OK
  T(2,5) n=3 : H^ab=Z                  |Res|=1      prod(tors)=1      OK
  T(2,5) n=4 : H^ab=Z + Z/5            |Res|=5      prod(tors)=5      OK
  T(2,5) n=5 : H^ab=Z + Z/2 + Z/2 + Z/2 + Z/2 |Res|=16     prod(tors)=16     OK
  T(2,5) n=6 : H^ab=Z + Z/5            |Res|=5      prod(tors)=5      OK
  T(2,5) n=7 : H^ab=Z                  |Res|=1      prod(tors)=1      OK
  T(3,4) n=2 : H^ab=Z + Z/3            |Res|=3      prod(tors)=3      OK
  T(3,4) n=3 : H^ab=Z + Z/4 + Z/4      |Res|=16     prod(tors)=16     OK
  T(3,4) n=4 : H^ab=Z + Z/3 + Z/3 + Z/3 |Res|=27     prod(tors)=27     OK
  T(3,4) n=5 : H^ab=Z                  |Res|=1      prod(tors)=1      OK
  T(3,4) n=6 : H^ab=Z^3 + Z/2 + Z/2    |Res|=0 (Delta shares a root: free rank must exceed 1) OK
  T(3,4) n=7 : H^ab=Z                  |Res|=1      prod(tors)=1      OK
  T(3,5) n=2 : H^ab=Z                  |Res|=1      prod(tors)=1      OK
  T(3,5) n=3 : H^ab=Z + Z/5 + Z/5      |Res|=25     prod(tors)=25     OK
  T(3,5) n=4 : H^ab=Z                  |Res|=1      prod(tors)=1      OK
  T(3,5) n=5 : H^ab=Z + Z/3 + Z/3 + Z/3 + Z/3 |Res|=81     prod(tors)=81     OK
  T(3,5) n=6 : H^ab=Z + Z/5 + Z/5      |Res|=25     prod(tors)=25     OK
  T(3,5) n=7 : H^ab=Z                  |Res|=1      prod(tors)=1      OK
  T(2,7) n=2 : H^ab=Z + Z/7            |Res|=7      prod(tors)=7      OK
  T(2,7) n=3 : H^ab=Z                  |Res|=1      prod(tors)=1      OK
  T(2,7) n=4 : H^ab=Z + Z/7            |Res|=7      prod(tors)=7      OK
  T(2,7) n=5 : H^ab=Z                  |Res|=1      prod(tors)=1      OK
  T(2,7) n=6 : H^ab=Z + Z/7            |Res|=7      prod(tors)=7      OK
  T(2,7) n=7 : H^ab=Z + Z/2 + Z/2 + Z/2 + Z/2 + Z/2 + Z/2 |Res|=64     prod(tors)=64     OK
=== T5 mutation: presentation independence B_3 = <x,y|xyx=yxy> vs <u,v|u^2=v^3> ===
  tested 63 transitive braid reps (mu<=4), mismatches = 0  OK
=== T6 negative: non-transitive rho must be rejected ===
  rejected as required: ValueError(rho is not transitive: cannot build a Schreier tree)
  rejected as required: ValueError(rho is not transitive: cannot build a Schreier tree)
=== T7 mutation: closure guard and under-relating ===
  true  n=3 cyclic T(2,3): Z + Z/2 + Z/2 (oracle: Z + Z/2 + Z/2)
  mutated relator u^2=v^2 rejected by the closure guard: AssertionError(relator does not close up: rho is not a homomorphism)
  only 1 of 3 RS relator rows kept -> H^ab = Z^3 (must differ from the true value)
=== T8 mutation: sign flip in the Fox rewriting, scored on the whole T4 oracle ===
  sign bug changes the answer or trips the guard in 0 of 30 oracle cases
  (it is NOT detected on the cyclic T(2,3) covers alone: a single case is not a mutation control)
  left/right action convention: 8 of 8 meridian words agree (abelian images, as expected)
```

**Reading of the mutation controls.**

- T6 (negative): a non-transitive `rho` is rejected by the transitivity filter, as
  required by the task — the Schreier tree cannot be completed and the code raises.
- T7: a relator mutated to `u^2 = v^2` is caught by the closure guard; deleting 2 of the
  3 RS relator rows changes `Z + Z/2 + Z/2` into `Z^3`, so the relator rows are load
  bearing.
- T8 (**honest negative result about a control**): the sign-flip mutation in the Fox
  rewriting is *not* detected by any of the 30 cyclic oracle cases — abelian images plus
  a single relator `u^a v^{-b}` are too symmetric. Re-scored on nonabelian images the
  same mutation is detected in **194 of 206** transitive `B_3` representations
  (`mu = 3,4,5`) and **32 of 50** transitive `Z^2` representations (`mu = 3,4`)
  (run inline, command and output in §6.5). A single oracle family is not a mutation
  control; this one needed the nonabelian cases.

---

## 5. The candidate list and the enumeration — EXACT-COMPUTATION

### 5.1 The list and the group presentations used

| `S_F` | `pi_1(A^2 \ S_F)` | meridian | source of the presentation |
|---|---|---|---|
| `{x^a = y^b}`, `gcd(a,b)=1` | `<u,v \| u^a = v^b>` | `m = u^α v^β`, `bα + aβ = 1` | the curve is invariant under `t·(x,y) = (t^b x, t^a y)`, so `C^2 \ S_F` deformation-retracts onto `S^3 \ T(a,b)`; classical (Zariski) |
| the cusp `{x^2 = y^3}` | `B_3 = <x,y \| xyx = yxy>` | `x` | same, `(a,b) = (2,3)`; the isomorphism is `u = xyx`, `v = xy`, and `v^{-1}u = x` |
| nodal cubic `{q^2 = p(p-1)^2}` | `Z` | generator | `docs/route-ledger.md` ≈ line 3350, "affine complement fundamental group `Z`" |
| `{y(y-1) = 0}` (two parallel lines, one common point at infinity) | `F_2` free on the two meridians | `m_1, m_2` | `C^2 \ S_F = (C \ {0,1}) × C` |
| `{xy = 0}` (two crossing lines) | `Z^2` | `m_1, m_2` | `C^2 \ S_F = C^* × C^*` |

The meridian identification for `(a,b) = (2,3)` is **verified in code** (self-test T5
asserts `v^{-1}u = x` as a permutation identity for all 63 transitive `B_3`
representations with `mu <= 4`, and checks that the two presentations give the same
`H^{ab}`). For general `(a,b)` the formula `m = u^α v^β`, `bα + aβ = 1`, is the standard
torus-knot meridian; it is the unique class (mod the centre `z = u^a = v^b`) mapping to
`1` under `G^{ab} = Z`. Marked *verify at theorem level* — see §8.

The reducible entries are deliberately two contrasting cases: `{y(y-1)=0}` respects
Chau's "one common point at infinity" constraint, `{xy = 0}` violates it (the two axes
meet `P^2 \ A^2` at `[1:0:0]` and `[0:1:0]`). Both are excluded anyway, by Lemma C.

### 5.2 Command

```
$ cd <scratchpad>/unblock && python3 P-INV-D-construction-3-enum.py
```

**Aggregate over the whole run** (`P-INV-D-construction-3-enum.out`, 457 lines):

```
transitive rho up to simultaneous conjugacy, all 18 candidate groups, mu = 1..6 : 175
   of which mu = 1 (positive control, H = G, H^ab = G^ab)                        :  18
   of which mu >= 2 and passing the (E2) support filter                          : 157
       excluded by (N2)  rank H^ab > sum_i #Fix(rho(m_i))                        : 157   (all)
       additionally excluded by (N1)  H^ab has torsion                           : 102
       not excluded                                                              :   0
(counts reproduced by: grep -c "EXCLUDED by (N2)"  -> 157
                       grep -c "EXCLUDED by (N1)"  -> 102
                       grep -c "OK ; rank .* OK"   ->  18 )
```

**Output, section A, first candidate blocks (lines 1–45 of 457; the remaining `(a,b)`
blocks in section A are omitted here and are in the `.out` file):**

```
=== A. irreducible quasi-homogeneous S_F = {x^a = y^b}, gcd(a,b)=1 ===
    G = <u,v | u^a = v^b> (torus knot group); meridian m = u^alpha v^beta, b*alpha+a*beta=1
### S_F = {x^2 = y^3},  G = <u,v | u^2 = v^3>
  mu=1 rho=[(0,), (0,)] meridian cycle types [(1,)] sum|supp|=0 sumFix=1
        H^ab = Z                         torsion-free OK ; rank 1 <= 1 OK
  mu=2 : NO transitive rho passes the support filter sum|supp m_i| <= mu-1
  mu=3 rho=[(0, 2, 1), (1, 2, 0)] meridian cycle types [(2, 1)] sum|supp|=2 sumFix=1
        H^ab = Z^2                       torsion-free OK ; rank 2 > 1 -> EXCLUDED by (N2)
  mu=4 rho=[(1, 0, 3, 2), (0, 2, 3, 1)] meridian cycle types [(3, 1)] sum|supp|=3 sumFix=1
        H^ab = Z^2                       torsion-free OK ; rank 2 > 1 -> EXCLUDED by (N2)
  mu=5 : NO transitive rho passes the support filter sum|supp m_i| <= mu-1
  mu=6 rho=[(0, 1, 3, 2, 5, 4), (1, 2, 0, 4, 5, 3)] meridian cycle types [(5, 1)] sum|supp|=5 sumFix=1
        H^ab = Z^2 + Z/2                 TORSION -> EXCLUDED by (N1) ; rank 2 > 1 -> EXCLUDED by (N2)
  mu=6 rho=[(1, 0, 3, 2, 5, 4), (1, 2, 0, 4, 5, 3)] meridian cycle types [(4, 1, 1)] sum|supp|=4 sumFix=2
        H^ab = Z^3                       torsion-free OK ; rank 3 > 2 -> EXCLUDED by (N2)

### S_F = {x^2 = y^5},  G = <u,v | u^2 = v^5>
  mu=1 rho=[(0,), (0,)] meridian cycle types [(1,)] sum|supp|=0 sumFix=1
        H^ab = Z                         torsion-free OK ; rank 1 <= 1 OK
  mu=2 : NO transitive rho passes the support filter sum|supp m_i| <= mu-1
  mu=3 : NO transitive rho passes the support filter sum|supp m_i| <= mu-1
  mu=4 : NO transitive rho passes the support filter sum|supp m_i| <= mu-1
  mu=5 rho=[(0, 1, 2, 4, 3), (1, 3, 4, 2, 0)] meridian cycle types [(4, 1)] sum|supp|=4 sumFix=1
        H^ab = Z^2 + Z/2 + Z/2           TORSION -> EXCLUDED by (N1) ; rank 2 > 1 -> EXCLUDED by (N2)
  mu=5 rho=[(0, 2, 1, 4, 3), (1, 3, 0, 4, 2)] meridian cycle types [(2, 2, 1)] sum|supp|=4 sumFix=1
        H^ab = Z^3                       torsion-free OK ; rank 3 > 1 -> EXCLUDED by (N2)
  mu=5 rho=[(0, 2, 1, 4, 3), (1, 3, 4, 2, 0)] meridian cycle types [(3, 1, 1)] sum|supp|=3 sumFix=2
        H^ab = Z^3                       torsion-free OK ; rank 3 > 2 -> EXCLUDED by (N2)
  mu=6 rho=[(0, 1, 3, 2, 5, 4), (1, 2, 4, 0, 3, 5)] meridian cycle types [(5, 1)] sum|supp|=5 sumFix=1
        H^ab = Z^2 + Z/2                 TORSION -> EXCLUDED by (N1) ; rank 2 > 1 -> EXCLUDED by (N2)
  mu=6 rho=[(0, 1, 3, 2, 5, 4), (2, 3, 1, 4, 0, 5)] meridian cycle types [(5, 1)] sum|supp|=5 sumFix=1
        H^ab = Z^2 + Z/2                 TORSION -> EXCLUDED by (N1) ; rank 2 > 1 -> EXCLUDED by (N2)
  mu=6 rho=[(0, 1, 3, 2, 5, 4), (2, 4, 1, 0, 3, 5)] meridian cycle types [(5, 1)] sum|supp|=5 sumFix=1
        H^ab = Z^2 + Z/2                 TORSION -> EXCLUDED by (N1) ; rank 2 > 1 -> EXCLUDED by (N2)
  mu=6 rho=[(1, 0, 3, 2, 5, 4), (0, 2, 4, 1, 5, 3)] meridian cycle types [(3, 2, 1)] sum|supp|=5 sumFix=1
        H^ab = Z^3                       torsion-free OK ; rank 3 > 1 -> EXCLUDED by (N2)
  mu=6 rho=[(1, 0, 3, 2, 5, 4), (0, 2, 4, 5, 3, 1)] meridian cycle types [(4, 1, 1)] sum|supp|=4 sumFix=2
        H^ab = Z^3                       torsion-free OK ; rank 3 > 2 -> EXCLUDED by (N2)

### S_F = {x^2 = y^7},  G = <u,v | u^2 = v^7>
  mu=1 rho=[(0,), (0,)] meridian cycle types [(1,)] sum|supp|=0 sumFix=1
        H^ab = Z                         torsion-free OK ; rank 1 <= 1 OK
  mu=2 : NO transitive rho passes the support filter sum|supp m_i| <= mu-1
  mu=3 : NO transitive rho passes the support filter sum|supp m_i| <= mu-1
  mu=4 : NO transitive rho passes the support filter sum|supp m_i| <= mu-1
```

**Output, sections B, C, D (complete, lines 414–457):**

```
=== B. the cusp in the braid presentation (cross-check of A, (a,b)=(2,3)) ===
### S_F = cusp {x^2 = y^3},  G = B_3 = <x,y | xyx = yxy>, meridian = x
  mu=1 rho=[(0,), (0,)] meridian cycle types [(1,)] sum|supp|=0 sumFix=1
        H^ab = Z                         torsion-free OK ; rank 1 <= 1 OK
  mu=2 : NO transitive rho passes the support filter sum|supp m_i| <= mu-1
  mu=3 rho=[(0, 2, 1), (1, 0, 2)] meridian cycle types [(2, 1)] sum|supp|=2 sumFix=1
        H^ab = Z^2                       torsion-free OK ; rank 2 > 1 -> EXCLUDED by (N2)
  mu=4 rho=[(0, 2, 3, 1), (1, 3, 2, 0)] meridian cycle types [(3, 1)] sum|supp|=3 sumFix=1
        H^ab = Z^2                       torsion-free OK ; rank 2 > 1 -> EXCLUDED by (N2)
  mu=5 : NO transitive rho passes the support filter sum|supp m_i| <= mu-1
  mu=6 rho=[(0, 1, 3, 4, 5, 2), (2, 4, 1, 3, 0, 5)] meridian cycle types [(4, 1, 1)] sum|supp|=4 sumFix=2
        H^ab = Z^3                       torsion-free OK ; rank 3 > 2 -> EXCLUDED by (N2)
  mu=6 rho=[(0, 2, 3, 4, 5, 1), (1, 4, 2, 0, 5, 3)] meridian cycle types [(5, 1)] sum|supp|=5 sumFix=1
        H^ab = Z^2 + Z/2                 TORSION -> EXCLUDED by (N1) ; rank 2 > 1 -> EXCLUDED by (N2)

=== C. nodal cubic: G = Z = <m> ===
### S_F = nodal cubic,  G = Z
  mu=1 rho=[(0,)] meridian cycle types [(1,)] sum|supp|=0 sumFix=1
        H^ab = Z                         torsion-free OK ; rank 1 <= 1 OK
  mu=2 : NO transitive rho passes the support filter sum|supp m_i| <= mu-1
  mu=3 : NO transitive rho passes the support filter sum|supp m_i| <= mu-1
  mu=4 : NO transitive rho passes the support filter sum|supp m_i| <= mu-1
  mu=5 : NO transitive rho passes the support filter sum|supp m_i| <= mu-1
  mu=6 : NO transitive rho passes the support filter sum|supp m_i| <= mu-1

=== D. reducible two-component cases ===
### S_F = {y(y-1)=0} (two parallel lines), G = F_2 = <m_1,m_2|>
  mu=1 rho=[(0,), (0,)] meridian cycle types [(1,), (1,)] sum|supp|=0 sumFix=2
        H^ab = Z^2                       torsion-free OK ; rank 2 <= 2 OK
  mu=2 : NO transitive rho passes the support filter sum|supp m_i| <= mu-1
  mu=3 : NO transitive rho passes the support filter sum|supp m_i| <= mu-1
  mu=4 : NO transitive rho passes the support filter sum|supp m_i| <= mu-1
  mu=5 : NO transitive rho passes the support filter sum|supp m_i| <= mu-1
  mu=6 : NO transitive rho passes the support filter sum|supp m_i| <= mu-1

### S_F = {xy=0} (two crossing lines), G = Z^2 = <m_1,m_2|[m_1,m_2]>
  mu=1 rho=[(0,), (0,)] meridian cycle types [(1,), (1,)] sum|supp|=0 sumFix=2
        H^ab = Z^2                       torsion-free OK ; rank 2 <= 2 OK
  mu=2 : NO transitive rho passes the support filter sum|supp m_i| <= mu-1
  mu=3 : NO transitive rho passes the support filter sum|supp m_i| <= mu-1
  mu=4 : NO transitive rho passes the support filter sum|supp m_i| <= mu-1
  mu=5 : NO transitive rho passes the support filter sum|supp m_i| <= mu-1
  mu=6 : NO transitive rho passes the support filter sum|supp m_i| <= mu-1

```

### 5.3 Reading of the table — rank and torsion per `(G, rho)`

- **Excluded pairs.** *Every* `(G, rho)` with `mu >= 2` in the list is excluded. For the
  cusp: `mu = 2` and `mu = 5` have no `rho` at all passing (N0); `mu = 3` (meridian a
  transposition, `H^{ab} = Z^2`), `mu = 4` (meridian a 3-cycle, `Z^2`) and both `mu = 6`
  representations (meridian a 5-cycle, `Z^2 + Z/2`; meridian a 4-cycle, `Z^3`) are
  excluded by (N2), the first `mu = 6` one also by (N1).
- **Where the torsion actually is.** Torsion appears in 102 of the 157 filtered pairs,
  with invariant factors `Z/2`, `Z/3`, `Z/4`, `Z/5`, `Z/8`, `Z/2 + Z/8`, ... It is real
  and computable, but it never excludes anything that (N2) does not already exclude in
  this range. **The torsion prong of the idea is therefore weaker than advertised.**
- **Where the rank comes from.** Measured on all 175 entries
  (`P-INV-D-construction-3-cyclecheck.py`, output in §6.4):

  ```
  total (G,rho) entries mu=1..6 : 175
    rank H^ab == sum_i #cycles(rho(m_i))           : 127
    rank <  : 0      rank >  : 48
    with torsion: 102, torsion-free: 73
  ```

  So the regularity is the **inequality** `rank H^{ab} >= sum_i #cycles(rho(m_i))`,
  not an equality (an earlier equality guess of mine was refuted by this very run:
  48 entries are strict). Since `#cycles(p) >= #Fix(p) + 1` for `p ≠ 1`, the inequality
  — *if it were a theorem* — combined with (N2) would force every `rho(m_i) = 1`, hence
  `rho` trivial (`G` is normally generated by its meridians), hence `mu = 1` — i.e. it
  would prove JC2 outright at (E2) scope. That is statement **E, a CONJECTURE**, and by
  the framework's admissibility filter (a) it is therefore *not* an admissible route:
  its conclusion is equivalent to JC2 for the pair. It is recorded as an observation and
  a warning, not as a proposed next step. See §8.
