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
 -> SAME-MAP infinity/braid relation for complete branch divisor [PRIMARY OPEN]
 -> global incompatibility / constructive survivor
 -> ORIGINAL_DEGREE_ONE / COUNTEREXAMPLE
```

Read, in order, R24 notes `01`--`02`, R25 terminal-algebraization notes `05`--`15`, `docs/uniform-small-support-monodromy.md`, `docs/same-normalization-infinity-balance.md`, `docs/conductor-companion-intersection.md`, inherited `docs/proof-graph-r25.yaml`, and the overriding supplement `docs/proof-graph-r25-global.yaml`.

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

## What notes 12--15 now rule out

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

### Abstract permutation/support data

The same-map branch locus has at least two irreducible components. The selected cubic alone has

```text
pi_1(A^2-D_i)=Z.
```

If it were the sole branch curve, connectedness of the finite-etale complement cover would make its meridian a `mu`-cycle, contradicting the boundary support bound `w_D<=mu-1`.

More generally the actual sheet monodromy is necessarily nonabelian: generic component meridians normally generate, while

```text
sum_D w_D <= mu-1
```

leaves a common fixed sheet if their images commute.

However even the strengthened node-switch data are abstractly consistent. For every `e>=3`, set `mu=2e` and

```text
a=(1 ... e),
c=(e+1 ... 2e),
b=(e,e+1).
```

Then `<a,b,c>=S_(2e)`, `a,c` are disjoint conjugate selected `e`-cycles, the normal closure of `b` carries their switch relation, and

```text
e+2 <= 2e-1=mu-1.
```

Thus pure support arithmetic, transitivity, conjugacy and nonabelianity do not close the problem.

## Primary producer: special same-map infinity/braid relation

Owner: controller (`main`).
Status (controller, 17 Sep 23:47): prove the exact action of the normal closure of all non-selected branch meridians and feed it into the infinity/braid frontier; in progress.

The first unsaturated layer is now the **specific topology/algebraic geometry of the complete branch divisor arising from the same Keller normalization**.

The selected cubic and every forced additional component are not arbitrary plane curves. They come with:

```text
polynomial normalizations A^1 -> D_i,
prescribed coordinate-degree ratio from the Keller/RNS data,
one point at infinity,
polynomial source-boundary maps E_j=A^1 -> D_j^nu=A^1,
ramification indices e_j and residue degrees f_j,
and the exact global boundary identity mu=1+M+B.
```

The next calculation must use these simultaneously.

### Exact next action

Compute a Zariski--van Kampen / braid-at-infinity relation for the **union** of the selected nodal component with the forced additional same-map branch components, retaining their actual polynomial parametrizations and common infinity structure. Push that relation into the `mu`-sheet monodromy while retaining the selected cycle of length `e=delta-1` and the boundary/residue-cover constraints.

Useful output is one of:

1. a relation impossible in any transitive sheet action satisfying the actual boundary data;
2. an upper bound on `mu`, `e_j`, or `f_j` that conflicts with the selected node;
3. a rigid surviving monodromy/branch configuration that can be reconstructed back into the RNS polynomial equations as a constructive counterexample search.

A calculation that yields only `sum w_D<=mu-1`, pairwise Bezout, the already-balanced logarithmic infinity divisor, local fiber length, or an arbitrary finite `K`-jet has returned to a controlled dead end.

## Literature boundary

The classical Chau/Jelonek/Orevkov-type results supply rational/polynomial normalization and one-place-at-infinity restrictions, but they do not give the required union-complement relation automatically. Recent work on plane-curve complements likewise shows that nodal/fiber-type unions can have nonabelian fundamental groups depending on the global position of singularities; therefore generic abelianity must not be assumed. The missing theorem is special to the same-map branch divisor, if it exists.

## Active branches

The four R22 worker refs remain strict ancestors of `main`. The R16 controller has one stale pre-R24 bookkeeping checkpoint not on `main`; its mathematical evidence was already consumed. Do not merge stale controller dashboards over this frontier.

## Evidence and proof boundary

Author proofs, hostile rechecks, exact controls, finite computations and literature theorems remain separately labelled. The target-curve and permutation controls above are not Keller maps. No repository-wide formal gate or Lean proof is claimed.

Terminal verdict: **OPEN**.
