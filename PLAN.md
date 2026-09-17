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
 -> selected cyclic-kernel image transitive + nonabelian         [AUTHOR-PROOF]
 -> minimal six-sheet S6 / local Artin filters                   [AUTHOR-PROOF-CONDITIONAL]
 -> multiplier-one cubic infinity contact passports             [AUTHOR-PROOF-CONDITIONAL]
 -> SAME-MAP infinity braid in that infinite cyclic cover        [PRIMARY OPEN]
 -> global incompatibility / constructive survivor
 -> ORIGINAL_DEGREE_ONE / COUNTEREXAMPLE
```

Read, in order, R24 notes `01`--`02`, R25 terminal-algebraization notes `05`--`19`, `docs/uniform-small-support-monodromy.md`, `docs/same-normalization-infinity-balance.md`, `docs/conductor-companion-intersection.md`, inherited `docs/proof-graph-r25.yaml`, overriding `docs/proof-graph-r25-global.yaml`, and the conditional six-sheet supplement `docs/proof-graph-r25-six-sheet.yaml`.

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

## What notes 12--19 now rule out or force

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

### Selected-linking cyclic kernel

The same-map branch locus has at least two irreducible components and

```text
pi_1(A^2-D_i)=Z.
```

Let

```text
q: pi_1(A^2-Delta) -> pi_1(A^2-D_i)=Z
```

be obtained by **filling the non-selected target components**, and put

```text
N_other = rho(ker q).
```

Then

```text
boxed: N_other is transitive and nonabelian on all mu sheets.
```

Transitivity: `G/N_other` is generated by the selected meridian; its support is at most `mu-1`, so it fixes a sheet; the induced cyclic action on the set of `N_other`-orbits is transitive and fixes one orbit, hence has only one orbit.

Nonabelianity: a transitive abelian permutation group is semiregular, whereas every non-selected generic inertia is nonidentity and has support at most `mu-1`, hence fixes a sheet.

Geometrically the Keller cover therefore stays connected after pullback to the **infinite cyclic cover** classified by the selected linking number, and after every finite selected-component cyclic base change. In field form,

```text
C(x,y) intersect C(P,Q)(d_i^(1/k)) = C(P,Q),  k>=2.
```

Two cautions are binding:

1. `ker q` is **not** the quotient obtained by setting the selected meridian to one.
2. The deck conjugates `m_0^k m_a m_0^(-k)` are genuine kernel elements but, before a complete van Kampen presentation is known, they are **not proved to generate the whole kernel**. Kernel conjugators can supply additional generators. The affine-disjoint target fibration control explicitly exhibits such extra kernel topology.
3. Do not extract a global `e`-th root of `d_i` from local boundary ramification. Retained etale preimage primes have valuation one and block that Kummer descent.

The abstract symmetric control still survives: for `mu=2e`, the bridge transposition has normal closure `S_(2e)`, which is transitive and nonabelian. Thus pure permutation theory still does not close JC2.

### Minimal six-sheet stress test

The first numerical stress test is now

```text
e=3,
mu=6.
```

The boundary budget collapses completely:

```text
E_0: (e,f)=(3,1),
E_1: (e,f)=(2,1),
M=5,
B=0,
```

with exactly two target branch components `D_0,D_1`. The selected node is isolated from `D_1` and omitted by the original map. The selected-linking kernel image is generated normally by transpositions and is transitive, hence

```text
N_other=S_6,
G=S_6.
```

There is a unique retained degree-three companion over `D_0`. It is totally ramified at the two normalization points over the selected node. At a smooth affine `D_0-D_1` contact of multiplicity `m`, its local branch equation is `u^2=h(w)` with `ord h=m`, so it ramifies exactly for odd `m`.

Note 18 adds the sheet-level Artin filter. With selected inertia a 3-cycle and non-selected inertia a transposition:

```text
selected/companion bridge at a D_0-D_1 contact => 4 | m;
odd m => the transposition lies entirely on the fixed/companion triple;
one-vertex edge move at a D_1 self-contact => 3 | m.
```

Thus finite companion ramification and finite selected/companion bridging lie in different congruence classes.

### Chau-multiplier-one infinity collapse

For the unique `D_1`, first isolate the Chau multiplier-one subcase, where its normalization coordinate degrees are `(2,3)`. Note 19 proves:

```text
D_1 is a second rational nodal cubic;
its node is disjoint from D_0;
all affine D_0-D_1 intersections are smooth-smooth contacts;
q_inf:=I_inf(D_0,D_1) in {4,5,6,7,8,9};
I_aff(D_0,D_1)=9-q_inf <=5;
deg K=I_aff<=5.
```

At the common infinity point the three smooth branches `L_inf,D_0,D_1` have contact data

```text
I(L_inf,D_0)=3,
I(L_inf,D_1)=3,
I(D_0,D_1)=q_inf.
```

Combining this with the Artin filter gives a finite bridge classification:

```text
q_inf>=6: no affine selected/companion bridge is possible;
q_inf=5: the only bridge passport is one contact [4];
q_inf=4: the only bridge passport is [4,1].
```

The unique `D_1` self-node is transverse, so it cannot make a one-vertex transposition edge move. In the `q_inf=4` bridge case the degree-three companion additionally satisfies

```text
R_int=1,
R_inf=1,
g_C=1.
```

For `q_inf=5` with a bridge, `R_int=0` and `(R_inf,g_C)` is `(0,0)` or `(2,1)`.

This is a conditional subcase only. Chau multiplier `m>1` remains open and must not inherit the cubic bound.

## Primary producer: infinity braid in the selected cyclic cover

The first unsaturated layer remains the **specific topology/algebraic geometry of the complete same-map branch divisor after passage to the selected-linking infinite cyclic cover**. The six-sheet multiplier-one subcase has reduced the first infinity computation to finitely many splice types.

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

Attack the multiplier-one six-sheet infinity cases first. Compute the projective/local van Kampen or splice relation for the three smooth branches

```text
L_inf, D_0, D_1
```

with contact triple

```text
(3,3,q_inf),  q_inf=6,7,8,9.
```

These four cases have **no possible affine selected/companion bridge**, so the first bridge required by `N_other=S_6` must be supplied by the common-infinity relation. Push that relation to the six-sheet action with `rho(m_0)` a 3-cycle and `rho(m_1)` a transposition, and then perform Reidemeister--Schreier for the selected linking map without assuming the raw deck conjugates generate the whole kernel.

If `q_inf=6,7,8,9` all fail, test the only two finite-bridge passports:

```text
q_inf=5: [4],
q_inf=4: [4,1],
```

simultaneously with the degree-three companion branch-cycle/Riemann-Hurwitz data. Only after this finite multiplier-one problem is exhausted should the infinity calculation be generalized to Chau multiplier `m>1`.

The success test is exact:

```text
if the cyclic-kernel image is forced intransitive or abelian,
R25_OTHER_COMPONENT_NORMAL_CLOSURE_TRANSITIVE gives an immediate contradiction;

if it remains transitive nonabelian,
record the exact surviving S_6 braid/passport and reconstruct its required
source/target multiplicity data back into the RNS equations.
```

A calculation that yields only `sum w_D<=mu-1`, pairwise Bezout, the already-balanced logarithmic infinity divisor, local fiber length, arbitrary finite `K`-jets, selected-component Kummer root extraction, or the unsupported 'three raw deck conjugates generate the kernel' shortcut has returned to a controlled dead end.

## Literature boundary

The classical Chau/Jelonek/Orevkov-type results supply polynomial normalization, common degree ratio and one-place-at-infinity restrictions, but they do not supply the required infinite-cyclic kernel action automatically. Generic nodal/fiber-type unions can have nonabelian complement groups, so generic abelianity is not available. The multiplier-one reduction uses Chau only at its imported scope: coordinate degrees `(2,3)`, the common one-point-at-infinity coefficient, and the existing same-map six-sheet data. The needed terminal relation must use the complete same-map infinity/boundary data, not merely the target curve type.

## Active branches

The four R22 worker refs remain strict ancestors of `main`. The R16 controller has one stale pre-R24 bookkeeping checkpoint not on `main`; its mathematical evidence was already consumed. Do not merge stale controller dashboards over this frontier.

## Evidence and proof boundary

Author proofs, hostile rechecks, exact controls, finite computations and literature theorems remain separately labelled. The R25 cyclic-kernel theorem, six-sheet reduction, local Artin filter and multiplier-one infinity collapse are **AUTHOR-PROOF** or **AUTHOR-PROOF-CONDITIONAL** pending independent review. The target-curve and permutation controls are not Keller maps. No repository-wide gate or Lean proof is claimed.

Terminal verdict: **OPEN**.