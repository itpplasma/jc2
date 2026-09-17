# JC2 — R25 global same-map monodromy frontier

17 September 2026. **OPEN.** Work directly on `main`. No polynomial inverse or genuine polynomial Keller counterexample has been obtained.

## Terminal contract

For arbitrary `P,Q in C[x,y]` with `J(P,Q)=kappa in C*`, either produce a polynomial inverse with all four identities or an exact characteristic-zero polynomial Keller counterexample with a rigorous noninvertibility certificate.

## Canonical chain

```text
minimal counterexample -> literal RNS
 -> R23 pre-parameter nonsplitting
 -> R24 global polynomial approximate root H_+
 -> raw first native boundary/cokernel                           [CLOSED]
 -> Keller flatness + Wang field intersection                   [LITERATURE-PROVED]
 -> doubled-source etale diagonal/off-diagonal split            [PROVED]
 -> H_+ target membership in strongest R24 sector               [REFUTED]
 -> nonzero off-diagonal H_+ collision class                    [AUTHOR-PROOF]
 -> terminal (2,3) nodal normalization defect                  [AUTHOR-PROOF]
 -> selected component pullback, conductor K, endpoint residue  [AUTHOR-PROOF]
 -> first transverse scalar/residue layer                       [CLOSED-COMPATIBLE]
 -> target-only node meeting / pairwise projective geometry      [CONTROLLED]
 -> local finite-flat node fiber rank/contact                    [CONTROLLED]
 -> selected nodal cubic cannot be sole branch component         [AUTHOR-PROOF]
 -> isolated-node finite unit-companion jets                     [CONTROLLED]
 -> abstract support/conjugacy monodromy                         [CONTROLLED]
 -> non-selected branch normal closure is transitive             [AUTHOR-PROOF]
 -> SAME-MAP infinity/braid relation after killing selected loop [PRIMARY OPEN]
 -> global incompatibility / constructive survivor
 -> ORIGINAL_DEGREE_ONE / COUNTEREXAMPLE
```

Read, in order, R24 notes `01`--`02`, R25 terminal-algebraization notes `05`--`16`, `docs/uniform-small-support-monodromy.md`, `docs/same-normalization-infinity-balance.md`, `docs/conductor-companion-intersection.md`, inherited `docs/proof-graph-r25.yaml`, and the overriding supplement `docs/proof-graph-r25-global.yaml`.

## Standing strongest sector

The active terminal analysis is in the primitive `(1,2)`, maximal-span squarefree, even-`u` sector. At the terminal `(r,s)=(2,3)` normalization write

```text
A=W^2,
B=W(beta W^2+b),
g=beta W^2+b,
beta*b!=0,
n=delta-1.
```

The selected target component is

```text
d_i(X,Y)=Y^2-X(beta X+b)^2,
```

a rational nodal cubic. Its two nodal normalization points satisfy `g(+omega)=g(-omega)=0` and have the same target image.

The selected boundary maps degree one to this normalization and has exact divisorial ramification index

```text
e=n=delta-1.
```

The first transverse pullback and endpoint scalar are already fixed:

```text
d_i(P,Q)=-[kappa/(n alpha)] g(W)t^n+O(t^(n+1)).
```

The first conductor/residue layer is internally compatible and is not to be reopened as a scalar-mismatch search.

## Banked exact algebraic facts

For `A=C[P,Q]`, `B=C[x,y]`, Keller flatness plus Wang give, for polynomial `h`,

```text
h in C(P,Q) iff h in C[P,Q] iff Delta_h=0 in B tensor_A B.
```

The divided-difference determinant gives an explicit etale diagonal idempotent and the off-diagonal algebra

```text
C_off=C[x1,y1,x2,y2]/(Delta_P,Delta_Q,D).
```

R24's polynomial approximate root `H_+` is **not** in `C[P,Q]` in the strongest sector: membership would make the terminal normalization an affine-line embedding, contradicting Abhyankar-Moh degree divisibility for coprime `1<r<s`. Hence its off-diagonal class is genuinely nonzero. This is collision data, not a finite-etale contradiction.

## What notes 12--16 now rule out or force

### Target geometry alone

There are explicit pairs of rational nodal `(2,3)` cubics showing both behaviors compatible with the standard target restrictions:

- another component can meet the selected node on both normalization branches while satisfying projective Bezout and the full target conductor count;
- another component can be affine-disjoint from the selected cubic, with all pairwise projective intersection concentrated at the common point at infinity.

Therefore existence of another branch component does not determine whether the selected node is a meeting point.

### Local finite-flat rank/contact

The completed local cyclic models

```text
C[[r,s]][t]/(t^e-ell(r,s))
```

realize arbitrary smooth target branch germs with prescribed positive ramification index. Their fiber lengths are exactly those indices, and retained companion contacts are exactly the target branch-intersection multiplicities. For the selected node the two local summands cost `2e`, giving only

```text
mu >= 2e.
```

No local rank surplus exists. Another local fiber-length count is not a producer.

### Finite isolated-node unit jets

If no other component passes through the selected node, `d_rest` is a target unit there. In nodal completed coordinates `rs=0`, the normalization restriction is

```text
C[[r,s]]/(rs) -> C[[r]] x C[[s]],
image={(F,G):F(0)=G(0)}.
```

Consequently any pair of finite unit jets on the two branches with the same constant value is the restriction of a polynomial target unit jet. Thus after the already proved equality

```text
K(+omega)=K(-omega),
```

no finite comparison of `K'/K`, higher logarithmic derivatives, or other branchwise companion jets can be a local contradiction without a new global condition on the single polynomial `d_rest`.

### Global monodromy

The same-map branch locus has at least two irreducible components. The selected cubic alone has

```text
pi_1(A^2-D_i)=Z.
```

If it were the sole branch curve, connectedness of the finite-etale complement cover would make its meridian a `mu`-cycle, contradicting the boundary support bound `w_D<=mu-1`.

More generally the actual sheet monodromy is necessarily nonabelian. Even more sharply, let

```text
q:pi_1(A^2-Delta) -> pi_1(A^2-D_i)=Z
```

fill every non-selected component, and let `N_other` be the sheet-monodromy image of `ker q`, equivalently the normal closure of all non-selected component inertia. Then

```text
boxed: N_other is transitive on all mu sheets.
```

Indeed the quotient is generated by the selected meridian; that meridian fixes a sheet because its support is at most `mu-1`; and the induced cyclic action on the set of `N_other`-orbits is transitive and has a fixed orbit, hence only one orbit.

Equivalently, the Keller cover remains connected after pullback to the universal cyclic cover of `A^2-D_i` and to every finite selected-component cyclic base change. In field form,

```text
C(x,y) intersect C(P,Q)(d_i^(1/k)) = C(P,Q),  k>=2.
```

Do **not** try to contradict this by extracting a global `e`-th root from the local boundary ramification: retained etale preimage primes of `D_i` have valuation one and block that Kummer descent.

The abstract symmetric control still survives the stronger theorem. For `mu=2e`, the bridge transposition's normal closure is all of `S_(2e)`. Thus support arithmetic, conjugacy, normal-closure transport and even transitivity of the other-component kernel do not close JC2 by themselves.

## Primary producer: kill the selected loop, then use infinity

The first unsaturated layer is now the **specific topology/algebraic geometry of the complete branch divisor arising from the same Keller normalization**.

The selected cubic and every forced additional component come with:

```text
polynomial normalizations A^1 -> D_i,
prescribed coordinate-degree ratio from the Keller/RNS data,
one point at infinity,
polynomial source-boundary maps E_j=A^1 -> D_j^nu=A^1,
ramification indices e_j and residue degrees f_j,
and the exact global boundary identity mu=1+M+B.
```

### Exact next action

Compute the Zariski--van Kampen / braid-at-infinity relation for the complete same-map branch divisor **after setting the selected meridian to one**. Push that relation into the actual `mu`-sheet action while retaining the polynomial boundary maps and the exact boundary budget.

The clean success test is now binary:

```text
if the resulting other-component image preserves a proper nonempty sheet block,
then R25_OTHER_COMPONENT_NORMAL_CLOSURE_TRANSITIVE gives an immediate contradiction;

if it remains transitive,
record the exact surviving action and reconstruct its required source/target data
back into the RNS equations as a constructive candidate.
```

This is sharper than another raw fundamental-group presentation. A calculation that yields only `sum w_D<=mu-1`, pairwise Bezout, the already-balanced logarithmic infinity divisor, local fiber length, arbitrary finite `K`-jets, or selected-component Kummer root extraction has returned to a controlled dead end.

## Literature boundary

The classical Chau/Jelonek/Orevkov-type results supply polynomial normalization and one-place-at-infinity restrictions, but they do not supply the required same-map kernel action automatically. Generic nodal/fiber-type unions can have nonabelian complement groups, so generic abelianity is not available. The needed extra relation must use the complete same-map infinity/boundary data, not merely the target curve type.

## Active branches

The four R22 worker refs remain strict ancestors of `main`. The R16 controller has one stale pre-R24 bookkeeping checkpoint not on `main`; its mathematical evidence was already consumed. Do not merge stale controller dashboards over this frontier.

## Evidence and proof boundary

Author proofs, hostile rechecks, exact controls, finite computations and literature theorems remain separately labelled. Note 16 and the new graph node are **AUTHOR-PROOF** pending independent review. The target-curve and permutation controls are not Keller maps. No repository-wide gate or Lean proof is claimed.

Terminal verdict: **OPEN**.
