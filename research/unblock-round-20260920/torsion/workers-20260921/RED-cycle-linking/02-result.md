# Cycle linking (W5): signed-subset-sum criterion, exact countercontrols, residual

21 September 2026. Fable/Claude, reducible cycle lane. Scratch evidence;
computation = evidence only; author-level statements are marked
AUTHOR-PROOF. Notation and hypotheses as in `01-target-and-bridge.md`
(immersed `D = C_1 u C_2`, mutual ordinary nodes `y_1, y_2`, `A_{y_j} =
{p_j}`, Kummer local model at every missing point over the nodes).

## 1. What the reviewed local structure forces on `nu(Gamma)` (question (a))

Fix the component `Gamma` of `Gamma_1 = F^{-1}(C_1)` through `p_1` and its
closure `Gamma^Y` in `Y`. Let `d_Gamma := deg(Gamma^Y -> C_1)`.

**Lemma 1 (fibres of `Gamma^Y` over the mutual nodes; AUTHOR-PROOF).**
The fibre of `Y -> A2` over `y_1` is `{p_1} u {q'_{Z'} : Z' over C_1} u
{q_Z : Z over C_2}`, one point on each missing prime, with `Y -> A2` of
local degree `a_Z` at `q_Z` (Kummer). Near `q'_{Z'}` the divisor
`F_Y^{-1}(C_1)` is `a_{Z'} Z'` alone, so no retained component of
`Gamma_1` passes through `q'_{Z'}`; near `q_Z` the divisor `F_Y^{-1}(C_1)`
is the smooth curve `{v = c(u^{a_Z})}` (graph over the Kummer coordinate
`u`), through which exactly one component of `Gamma_1` passes, with
`(F|_{Gamma_1^Y})^*(y_1)` of multiplicity `a_Z` there; at `p_1` the
multiplicity is one (F etale, `C_1` smooth at `y_1`). Since `C_1` is
smooth at `y_1, y_2`, the degree of the finite map `Gamma^Y -> C_1` equals
the fibre length over each of them:

    d_Gamma = 1 + S_1 = [p_2 in Gamma] + S_2,
    S_j := sum_{Z in Lambda_j} a_Z,  Lambda_j := {Z over C_2 : q_Z^{(j)} in Gamma^Y}.  (1)

Proof. The fibre description is C/31 + C/126 (L) + C/291 (K) at the node
(`D'` = the other branch, whose meridian acts trivially on each missing
orbit by (L)); `Z -> C_2` is a finite birational map of the smooth curve
`Z ~ A1` onto the `A1`-normalized `C_2`, hence an isomorphism onto the
normalization, so `Z` has exactly one point over the smooth point `y_j`
of `C_2`. In the Kummer chart `(u,v) -> (x,y) = (u^{a_Z}, v)` with
`C_2 = {x = 0}` and `C_1 = {y = c(x)}` transverse, `F_Y^{-1}(C_1) =
{v = c(u^{a_Z})}` is smooth and maps to `C_1` with multiplicity `a_Z` at
`u = 0`. A finite morphism from an integral curve to a curve regular at
`y` has fibre length over `y` equal to its degree. QED

**Theorem S (signed-subset-sum criterion; AUTHOR-PROOF).** Let
`a^{(2)} = (a_Z)_{Z over C_2}` and `Sigma(a^{(2)}) := { sum_Z eps_Z a_Z :
eps_Z in {-1,0,1} }`. If `X_1^E` fails (`p_2 notin Gamma`) then

    1 = S_2 - S_1 = sum_{Z in Lambda_2 \ Lambda_1} a_Z - sum_{Z in Lambda_1 \ Lambda_2} a_Z,

so `1 in Sigma(a^{(2)})`. Consequently `X_1^E` holds whenever
`1 notin Sigma(a^{(2)})`, e.g. whenever `gcd(a^{(2)}) >= 2`, or
`a^{(2)} = (a)` with `a >= 2`, or `a^{(2)} = (2,4)`, `(3,3)`, ...
Symmetrically `X_2^E` holds whenever `1 notin Sigma(a^{(1)})`, with
`a^{(1)} = (a_{Z'})_{Z' over C_1}` and `Gamma'`, `Lambda'_j`, `S'_j`.
Proof: subtract the two expressions in (1). QED

**Corollary P (at most one missing prime per component).** If exactly one
missing prime lies over each `C_i` (`a^{(1)} = (a_1)`, `a^{(2)} = (a_2)`,
`a_1 + a_2 = mu - 1`), then `X_1^E` or `X_2^E` holds. Proof. `X_1^E`-failure
forces `Lambda_1 = empty`, `Lambda_2 = {Z_2}`, `a_2 = 1`; `X_2^E`-failure
forces `a_1 = 1`. Both together make `Y -> A2` etale in codimension one
(Kummer with index one along both primes, etale on `X`) with `Y` smooth,
hence etale by purity of the branch locus (the step already used in C/299),
hence trivial over the simply connected `A2`, contradicting `mu > 1`. QED

More generally the consumer's shared sheet (section 4) exists unless
`1 in Sigma(a^{(1)})` AND `1 in Sigma(a^{(2)})`; by purity not all indices
are one. The smallest surviving profiles are `mu = 5`, `(a^{(1)}, a^{(2)})
= ((1),(2,1))` or `((2,1),(1))`; at `mu = 4` every profile is closed
(`(1),(1,1)` and `(1,1),(1)` are all-ones).

The far places of `Gamma` (over the common point at infinity of `D`)
enter no reviewed constraint beyond `sum_l e_l = d_Gamma` (places of the
normalization over infinity) and `Gamma-bar . phi^*L = d_Gamma n_1`;
Riemann--Hurwitz for `Gamma^Y -> C_1` only expresses the genus through
these data (W4 Lemma C). Theorem S is therefore the complete content of
the local structure at the nodes for this question.

## 2. Exact countercontrols for the boundary-tree mechanism (questions (b),(c))

`check_countercontrol.py` (part 1), `check_countercontrol2.py` (part 2),
`check_countercontrol3.py` (part 3); every claim below is checked exactly
with sympy except the meridian monodromies (numerical continuation, marked).

Control I (`mu = 4`). `F = G2 o tau o G1`, `G1 = G2 = (x, xy^2 - y)`,
`tau(u,v) = (u - w^2 + 1, w)`, `w = (4v - u - 1)/2` (a triangular
automorphism). `deg F = (6, 12)`. Complete nonproper divisor
`D = C_1 u C'`, `C_1 = {U = 0}`, `C'` the smooth rational affine quartic
`U^4 - 2U^3 + 2U^2 V + U^2 - 2UV + U + V^2 - 1 = 0`, meeting `C_1`
transversally exactly at `y_1 = (0,-1)`, `y_2 = (0,1)`. Exact facts:
`F^{-1}(y_1) = {p_1 = (0,-3/4)}`, `F^{-1}(y_2) = {p_2 = (0,1/4)}`, `F`
etale at both; `Gamma_1 = A u B` with `A, B` rational, `A ni p_2`,
`B ni p_1`, each of degree one over `C_1` and unramified onto `C_1`
(`F_2 o A(t) = F_2 o B(t) = -t`); `Gamma' = {x = 0}` is a component of
`F^{-1}(C')` of degree one containing `p_1` and `p_2`; `(B . Gamma')_{A2}
= 1` (only `p_1`, transverse), `(A . Gamma')_{A2} = 1`. Fibre counts:
`d_1 = 2`, `d_2 = 3`, so `e_1 = 2`, `e_2 = 1`, `e_1 + e_2 = mu - 1`.
Meridian monodromy (numerical): `a^{(1)} = (1,1)`, `a^{(2)} = (1)`. Hence

    lk_infinity(B, Gamma') = (B . Gamma')_{A2} = 1:  X_1^E fails, X_2^E holds.

Theorem S bookkeeping is satisfied on the nose: `d_B = 1 = 1 + 0 =
[p_2 in B] + a_Z` forces `[p_2 in B] = 0`, `a_Z = 1`.

Control II (`mu = 6`, a missing index `>= 2`). `F'' = H o tau o G1` with
`H(u,v) = (u, uv^3 - v)`. Same `F_1` (up to the factor `-1/4`), hence the
same `A, B, p_1, p_2`; `D = C_1 u C''`, `C''` a rational affine quintic
with exactly two intrinsic ordinary nodes (`V = 0`, `U^2 - U + 1 = 0`),
meeting `C_1` transversally at `y_1, y_2` only; `F''^{-1}(y_j) = {p_j}`,
etale; `Gamma' = {x=0}` again over `C''` with `p_1, p_2`; `d_1 = 2`,
`d_2 = 5`, `e_1 = 4`, `e_2 = 1`, ledger `5 = mu - 1`; monodromy (numerical)
`a^{(1)} = (2,2)`, `a^{(2)} = (1)`. Again `lk(B, Gamma') = 1`. Theorem S
predicts `X_2^E` from `1 notin Sigma((2,2))`, and it holds (`Gamma' ni
p_1, p_2`); `1 in Sigma((1))` permits the realized `X_1^E`-failure.

What the controls satisfy: complete nonproper divisor of the target's exact
type; one etale source point over each mutual node; Kummer structure and
one point per missing prime over the nodes; the fibre-count ledger
`e_1 + e_2 = mu - 1`; the C/201 completion construction (which uses only
that `F` is a polynomial map) gives a completion `S` of `A2` with
unimodular boundary form (boundary `S^3`), dicritical leaves over `C_1`,
`C_2` with `(phi^*L) . E_Z = deg C_j`, `chi(A2) = 1`, and the tautological
linking identity `lk = nu^T Q^{-1} nu'` on any such `S` separating the
closures (the tree itself was not computed here). What they
violate: the Jacobian is not constant (`Jac F = -(2xy - 1) * (degree-9
factor)/2`; `A n B` is two points on `2xy = 1` where `F` is ramified
although each branch maps unramified onto `C_1`), so the ramification
divisor `R = K_S + 3 phi^*L` has finite components, and (Control I) all
missing indices are one, which purity forbids for a Keller source
(Control II repairs this: `a^{(1)} = (2,2)`). Conclusion: no argument
from the divisor geometry, the local node structure, the fibre ledger and
the numerical end data that does not use the vanishing of the FINITE
ramification (equivalently `R` supported on `E`) can prove `lk = 2`;
W4's proposed boundary-tree computation needs that input explicitly.

W3's two-cubic actions with `eps_1 = 2` (degree 12) violate the ledger
(`chi(X) = -e_2`, W4 section 2), so they admit no `A2` source end at all;
nothing further was computed for them.

## 3. The boundary-tree mechanism is circular without a new source input

On the C/201 completion `S` (`Pic(S) = (+)_i Z E_i`, `Q` unimodular) the
class of the closure of an affine curve `{g = 0}` is `[bar{g = 0}] =
-m^g := -(ord_{E_i} g)_i`, the negative of the valuation vector of its
polynomial equation along the boundary. Hence, whenever the closures meet
`E` in distinct points,

    lk_infinity(Gamma, Gamma') = (Gamma . Gamma')_{A2} = (m^{g_Gamma})^T Q m^{g_Gamma'},   (2)

where `c_1 o F = prod_k g_{Gamma^{(k)}}` and `m^{c_1 o F} = sum_k
m^{g_Gamma^{(k)}}` is the only vector the tree determines (it equals
`-(a^{(1)} on the E_{Z'}) - (orders on E_infinity)` and satisfies
`-(Q m^{c_1 o F})_{E_Z} = 2` for every `Z` over `C_2`: the pole order of
`c_1 o F` along the neighbour of each `E_Z` is exactly two). The unknown
in (2) is the SPLITTING of `m^{c_1 o F}` into the valuation vectors of the
irreducible factors, i.e. which far places belong to `Gamma`; this is
exactly as unknown as `X_1^E` itself. Local projection at the common
point at infinity `oo_D` cancels `[p_2 in Gamma]` identically:
`(bar Gamma . phi^*bar C_2)_{over oo_D} = d_Gamma (C_1 . C_2)_{oo_D}` holds
in both cases. Numerical adjunction (`R = K_S + 3 phi^*L` supported on `E`,
`r_i = d_i - 1` on horizontal components, `a_Z - 1` on `E_Z`, `>= 1` on
contracted ones) constrains the pair (tree, pole-order vector `d`) but not
the splitting; the arithmetic genus of `bar Gamma` only re-expresses the
free self-intersection `bar Gamma^2`.

`scan_boundary_trees.py` enumerates all boundary trees of `<= 9` point
blowups of `P2` over the source line (142458 trees), all choices of two
dicritical leaves `Z_1, Z_2` and all horizontal sets, and solves the
numerical Keller constraints for `d` (validated on the automorphism
`(x, y + x^2)`: tree `Lt - E_2 - E_1`, `E_3` on `E_2`, `d = (2,1,2,1)`,
`mu = 1`). Result: NO numerically admissible two-dicritical source end with
`<= 9` blowups exists (both with `d_i >= 1` and with contracted components
of order zero admitted). So the smallest numerical source ends of the
target type are large (consistent with Orevkov-type data), and the linking
scan on them could not be run at this size. This is a bounded negative
about small trees only; it does not bear on `X`.

## 4. SCOPE / CONSUMER / MUTATION CONTROLS / RESIDUAL / NON-CLAIMS

SCOPE. Theorem S closes an infinite structural subclass by an explicit
numerical condition on the missing indices: `X_1^E` for every immersed
two-node source with `1 notin Sigma(a^{(2)})`, `X_2^E` for
`1 notin Sigma(a^{(1)})`; Corollary P closes every source with at most one
missing prime per component, and every profile at `mu <= 4`. The linking
target `lk = 2` (both `X_i^E`) is NOT proved; the boundary-tree mechanism
is refuted as a self-contained route (section 2--3).

CONSUMER. C/287 section 4 with `T = {y_1,y_2}` and W3's identity: in the
`C_i`-tube frame of a connector with `eps_i = 0` the transported local
groups `K_{y_1}, K'_{y_2}` share the sheet `p_1`; `X_i^E` for ONE `i`
supplies such a connector. The composition then requires P3 joint
generation in that same frame (C/300 section 3), which is not addressed
here. If Theorem S's condition holds for `i = 1` or `i = 2`, C/287 (3)'s
repeated cost `e_j` for the two-point cycle becomes unnecessary.

MUTATION CONTROLS. (i) Drop the Kummer multiplicity (`a_Z` replaced by 1
in (1)): the criterion degenerates to `|Lambda_2| - |Lambda_1| = 1`, always
satisfiable; Control I is exactly this situation (`a = (1,1),(1)`) and
`X_1^E` fails there. (ii) Drop `A_{y_j} = {p_j}` (`n_{y_j} = 1 + r` with
`r > 0`): (1) becomes `d_Gamma = n^{(1)}_Gamma + S_1 = n^{(2)}_Gamma + S_2`
with `0 <= n^{(j)}_Gamma <= 1 + r`, and `gcd >= 2` no longer forces a
source point of `Gamma` over `y_2`. (iii) Two missing primes over `C_2`
with `a = (2,3)`: `3 - 2 = 1 in Sigma`, the criterion is silent (the
residual class). (iv) Control II's `a^{(1)} = (2,2)`: `X_2^E` forced and
observed; replacing `H` by `G2` (Control I, `a^{(1)} = (1,1)`) removes the
forcing while `X_2^E` still happens to hold. (v) Non-Keller finite
ramification (both controls): `lk = 1` with every local hypothesis at the
nodes intact.

RESIDUAL. Immersed two-node sources with `1 in Sigma(a^{(1)})` and
`1 in Sigma(a^{(2)})`, not all indices one; for each such source,
`X_1^E`-failure means concretely `S_2 - S_1 = 1` for the component through
`p_1` (a signed partition of the `C_2`-indices differing by one), and
symmetrically for `X_2^E`. Smallest profiles: `mu = 5`,
`(a^{(1)}, a^{(2)}) in {((1),(2,1)), ((2,1),(1))}`.

NON-CLAIMS. No proof of `lk = 2`, of `X_1^E & X_2^E`, or of either `X_i^E`
outside Theorem S's numerical condition; no boundary tree of Control I/II
was computed; the meridian monodromies `a^{(1)}, a^{(2)}` of the controls
are numerical continuation, not exact (the sympy facts do not depend on
them except through the reading of Theorem S); the tree scan is complete
only to 9 blowups and models neither the common point at infinity nor
Chau's slope condition; nothing is asserted for cycles of length `> 2`,
non-immersed mutual points, or the P3 generation step.

## 5. First open implication after this note (strictly smaller bridge)

    For an immersed two-node Keller source with 1 in Sigma(a^{(1)}) and
    1 in Sigma(a^{(2)}): the component Gamma of F^{-1}(C_1) through p_1
    satisfies S_2 - S_1 = 0 (equivalently contains p_2), OR the analogous
    statement holds for Gamma' over C_2.

The input that a proof must add (the controls show it cannot be avoided):
the vanishing of the finite ramification divisor of `F`, used GLOBALLY,
i.e. a statement about the splitting of `c_1 o F` into irreducible factors
whose valuation vectors at infinity are constrained by `R = K_S + 3 phi^*L
>= 0` supported on `E` together with the Kummer data at the nodes. A
candidate exact form: the monodromy of `Gamma_1^Y -> C_1` around the
place at infinity of `C_1` (its cycle type is the far-place profile) is
determined by the Keller end data; if that monodromy together with the
node monodromies `sigma_{y_1}, sigma_{y_2}` of cycle type `(1, a^{(2)})`
is forced to be transitive on `1 + e_2` sheets, `Gamma = Gamma_1` and `X_1^E`
follows. No such determination is known.
