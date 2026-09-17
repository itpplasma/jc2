# JC2 — R25 actual terminal frontier after imported degree reset

18 September 2026. **OPEN.** Work directly on `main`. No polynomial inverse and no genuine polynomial Keller counterexample has been obtained.

This file supersedes the 17 September dashboard as the live plan. The detailed six-sheet, target-braid and source-infinity calculations remain in git history and in R25 notes 12--22, but the imported degree theorems show that the formerly live `g=u+v=9` packet cannot be a counterexample. Those calculations are now controls, not the primary frontier.

## Terminal contract

For arbitrary `P,Q in C[x,y]` with `J(P,Q)=kappa in C*`, either produce a polynomial inverse with all four identities or an exact characteristic-zero polynomial Keller counterexample with a rigorous noninvertibility certificate.

## Evidence boundary

Keep the repository evidence classes separate:

- imported primary-text statements remain literature evidence;
- new deductions in R25 are `AUTHOR-PROOF` until independently reviewed;
- exact scripts are regression/oracle checks for their stated arithmetic or finite computation only;
- no repository-wide gate, Lean proof, polynomial inverse, or counterexample is claimed here.

## Canonical chain now

```text
minimal counterexample -> literal RNS
 -> R23 pre-parameter nonsplitting
 -> R24 global polynomial approximate root H_+
 -> terminal (r,s)=(2,3) selected nodal cubic
 -> source generic-line degree/discrepancy budget
 -> imported degree filter
 -> g=u+v = 36  OR  g>=42
 -> five exact g=36 native corner packets
 -> full map-decorated source-boundary packet
 -> exact valuation/incidence incompatibility
      OR exact reconstruction into literal RNS coefficients
 -> ORIGINAL_DEGREE_ONE / COUNTEREXAMPLE
```

Primary proof graph: `docs/proof-graph-r25-source-degree.yaml`.
Primary new derivation: `research/r25-terminal-algebraization/23-imported-degree-filter-reset.md`.
Arithmetic checker: `research/r25-terminal-algebraization/check_degree_filter_reset.py`.

## Banked terminal algebra

In the standing primitive `(1,2)`, maximal-span squarefree, even-`u` terminal sector,

```text
(r,s)=(2,3),
A=W^2,
B=W(beta W^2+b),
g_node=beta W^2+b,
beta*b!=0.
```

The selected target component is the rational nodal cubic

```text
d_i(X,Y)=Y^2-X(beta X+b)^2.
```

The selected boundary maps degree one to its normalization and has divisorial ramification

```text
e = delta-1 = 2v-u-1.
```

The doubled-source/target-membership lane has already established at its recorded scope that the R24 polynomial approximate root `H_+` is not in `C[P,Q]`; its off-diagonal collision class is nonzero. Target-only node geometry, local finite-flat rank, finite isolated-node unit jets, abstract support monodromy and the conditional six-sheet target braid do not close JC2 by themselves.

## Source-degree theorem currently in force

Let

```text
g = u+v.
```

Then the literal ordinary degrees in this terminal sector are

```text
deg P = 2g,
deg Q = 3g,
gcd(deg P,deg Q)=g.
```

The R25 source calculation gives

```text
u > 0 even,
v > u,
v <= 5u-8,
e = 2v-u-1,
2e <= mu <= 3g-10.
```

For a generic target projective line, the literal source-degree identity is

```text
3g
 = sum_{affine dicritical E_j} a_j f_j deg(D_j)
   + sum_{Z -> L_infty} a_Z f_Z.
```

For a divisor `Z` dominating the generic target line at infinity, the Keller discrepancy calculation gives

```text
k_Z-3a_Z = -2e_Z-1,
k_Z >= a_Z,
therefore a_Z >= e_Z+1.
```

These statements remain `AUTHOR-PROOF` pending independent hostile review.

## Imported degree reset — binding

The repository's primary-text-checked literature already supplies two decisive constraints:

1. Heitmann: every noninvertible Keller pair has

```text
gcd(deg P,deg Q) >= 16.
```

2. GGHV 2022: every hypothetical counterexample degree pair with

```text
max(deg P,deg Q) < 125
```

is excluded except `(72,108)` and its reversal.

Specializing to `(deg P,deg Q)=(2g,3g)` gives the exact terminal frontier

```text
                     g=36   or   g>=42.
```

Therefore the former `(u,v)=(4,5)`, `g=9`, `10<=mu<=17` source/infinity packets are not live counterexample candidates. Do not spend new effort eliminating `mu=17,16,15` there. Their calculations remain diagnostic controls.

The imported GGV condition `g != 2p` for prime `p` and the imported compositeness theorem are additional filters on `g>=42`. Heitmann's Theorem 2.25 corner list is explicitly submitted without proof in the primary source and must not be used as a theorem.

## Actual finite low-degree frontier: five packets

At `g=36`, intersecting the native R25 inequalities gives exactly

| `(u,v)` | `e=2v-u-1` | current `mu` interval |
|---|---:|---:|
| `(8,28)`  | 47 | `94 <= mu <= 98` |
| `(10,26)` | 41 | `82 <= mu <= 98` |
| `(12,24)` | 35 | `70 <= mu <= 98` |
| `(14,22)` | 29 | `58 <= mu <= 98` |
| `(16,20)` | 23 | `46 <= mu <= 98` |

This is the live exact search space below max degree 125.

The first packet `(8,28,47)` is highest leverage because the local lower bound and global source-degree upper bound leave only

```text
94 <= mu <= 98.
```

The generic target-line budget is exactly

```text
108
 = sum_{affine dicritical E_j} a_j f_j deg(D_j)
   + sum_{Z -> L_infty} a_Z f_Z.
```

## Hostile-review result: retire pair-only source trees

The old proposed contradiction from coexistence of source discrepancy pairs is false at the `(a,k)` level.

Starting from the first exceptional divisor `(1,1)`, repeated blowups at its moving intersection with the strict source line produce

```text
(2,2),(3,3),...,(18,18),
```

and a free blowup then gives `(18,19)`. Independently, a free-point chain from another smooth point of the first `(1,1)` divisor gives `(1,m)` for arbitrary `m`. Thus the old affine candidate `(1,e_1+2)` and infinity candidate `(18,19)` can coexist in one point-blowup tree.

Conclusion: undecorated `(a,k)` data discard too much information and are not a closing object.

## Primary producer now: map-decorated source boundary

For every relevant source divisor `E`, retain at least

```text
(a_E,
 k_E,
 nu_E(P),
 nu_E(Q),
 f_E,
 center/incidence data).
```

The next contradiction must use that these data arise from the **same literal RNS polynomials**, not merely from some abstract blowup tree.

### Exact next action

For `(u,v,e)=(8,28,47)` and each `mu=94,...,98`:

1. compile every affine dicritical and generic-infinity divisor allowed by the exact degree identity `108=...`;
2. attach `nu_E(P),nu_E(Q)` and the actual center/incidence constraints forced by the RNS support;
3. impose the Keller discrepancy identities simultaneously, not componentwise;
4. reject a packet only by an exact incompatibility;
5. if a packet survives, reconstruct it into the literal RNS coefficient equations and test the Keller system exactly.

The desired reusable output is a symbolic identity or valuation/incidence obstruction that then propagates through the remaining four `g=36` packets. A finite search without such a mechanism is not enough.

## Ranked tactics

1. **First:** `(8,28,47)`, `94<=mu<=98`, full decorated boundary packet. This is the narrowest live sector.
2. **Second:** propagate any exact obstruction through `(10,26)`, `(12,24)`, `(14,22)`, `(16,20)`.
3. **Third:** if all five survive topology, translate the surviving decorated packets directly into native RNS coefficient equations; use the R17 compiler and sparse/mixed-row obstructions, not new generic small-parameter sweeps.
4. **Fourth:** only after `g=36` is exhausted, move to `g>=42`, applying imported gcd/compositeness filters before any coefficient work.
5. **Constructive symmetry:** a packet that survives every necessary condition is not to be hand-waved away. Reconstruct it and attempt an explicit Keller candidate; exact failure becomes the next obstruction.

## Controlled or dead routes not to repeat

- `g=9`, `(u,v)=(4,5)` as a live counterexample sector: excluded by imported degree theorems.
- `e=3`, `mu=6` as a live terminal sector: already excluded by the source-degree budget and in any case far below the imported gcd bound.
- pair-only `(a,k)` source-resolution coexistence: explicitly too weak.
- target-only Bezout/node geometry: controlled by explicit compatible examples.
- local finite-flat rank surplus: none; it gives only `mu>=2e`.
- finite isolated-node unit jets: arbitrary compatible jets exist after the common-value condition.
- pure permutation theory or the conditional `S_6` braid table: useful controls, not a global contradiction.
- global extraction of an `e`-th root of `d_i` from local ramification: blocked by retained etale primes.
- unsupported generation of the selected-linking kernel by a few raw deck conjugates: forbidden without a full presentation.
- Heitmann 2.25 as a theorem: forbidden; the source says the list is submitted without proof.
- broad finite CAS escalation before deriving a discriminating invariant: low leverage.

## R17 assets to reuse when a decorated packet reaches coefficients

The native compiler keeps the full rectangle edges, prescribed units, mixed bracket and primitive resonance modes. The R17 packet also supplies:

- the unbounded theorem excluding any component with a northeast monomial and at most three nonconstant lower monomials;
- exact polynomial left-kernel certificates for several one-parameter mixed components;
- the warning that axis-strip resonance propagation has a two-dimensional kernel and is not unique;
- the still-open arbitrary-support problem: coupled mixed rows and simultaneous realization of the same cofactor `W`.

Do not rerun small sparse controls as if they addressed `g=36`; use them only after a surviving source packet determines concrete native support.

## Literature strategy

The strongest safe imported facts are already recorded in `docs/literature-statements.yaml` and R18 notes. The highest-value literature use now is not another generic JC survey but a theorem that constrains **map-decorated boundary valuations or exact regular-corner chains for the exceptional `(72,108)` pair**. Any such result must be checked in the primary source and translated explicitly to `(u,v;r,s)` before entering the proof graph.

Kaliman's irreducible-fibre reduction is potentially powerful but changes target coordinates; it cannot be combined with a fixed RNS degree sector until that compatibility bridge is proved.

## Stop condition

Stop only for one of:

```text
PROOF:
A(P,Q)=x, B(P,Q)=y, P(A,B)=U, Q(A,B)=V
with A,B polynomial and all implications justified;

COUNTEREXAMPLE:
explicit P,Q in characteristic zero,
J(P,Q)=constant nonzero exactly,
and rigorous independently checkable noninvertibility.
```

Everything else is progress on an OPEN problem.
