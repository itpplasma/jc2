# Uniform tail-rank dichotomy and simultaneous polynomial pencils

22 September 2026. Astra author continuation of CI-04d. **AUTHOR-PROOF;
fresh independent reconstruction required.** No Keller pair is asserted.

## Claim and source contract

Fix any allowed choice of the fifteen common smooth centres in CI-04d:
the seven initial choices and the eight distinct `a_i` centres. The six
prescribed node blowups are unchanged. Then the following hold.

1. The common system has **exactly eleven sections**, for every such
   marked cluster.
2. For either set of sixteen tail parameters, the final degree-99 system
   has dimension **one or two**. In dimension one its entire boundary
   divisor is fixed. In dimension two its complete linear system is a
   base-point-free pencil with the prescribed exact polar divisor.
3. The good first-tail positions form an affine six-dimensional subspace
   of the eight-dimensional position space. Over each good first-position
   tuple, the good second-tail slopes form an affine three-dimensional
   subspace of their eight-dimensional space. Thus the pencil locus has
   codimension seven in the sixteen tail parameters. These are exact
   affine linear conditions after fixing the first positions, not an
   expected-dimension calculation.
4. Two good tail systems can always be chosen with distinct P/Q first
   centres on every `a_i`. Consequently every common cluster admits a
   simultaneous realization of both prescribed polar divisors by
   degree-99 polynomials. Their product map has degree sixteen.

The last conclusion stops before the constant-Jacobian condition. It
shows that polynomial-pencil realizability alone cannot exclude this
numerical fixture. The next consumer is the literal joint coframe or
interior-critical-divisor condition on these polynomial pairs.

Frozen source: `ba8be04fe02046117b5ac98f8463cfd2102e8ee7`, CI-04d
`02-result.md` and its independently passed reduction. The relevant graph
entry is `CI_20260922_MARKED_CLUSTER_PENCIL_REDUCTION`. This continuation
uses only its marked blowup ledger, line-bundle calculation, and
section-to-polynomial equivalence. It does not import the later working
edits to that review. The original Keller notation remains
`R=C[P,Q]` inside `S=C[x,y]`; the present construction supplies polynomial
functions but does not establish that this inclusion is Keller.

## 1. Three uniform cohomology calculations

Work first on the essential common surface `S0`: retain `v1,v9`, perform
the thirteen initial blowups, then the eight `a_i` blowups, and omit the
88 zero-multiplicity blowups. CI-04d proves that this preserves all the
section spaces in question. Put `C=v8`, `A=sum_i a_i`, and `T=T0`.

Here is the full coefficient table needed below. A zero is literal; all
columns describe effective boundary divisors on this same surface.

| Component | Square | `T` | `U` | `V` |
|---|---:|---:|---:|---:|
| v1 | -1 | 99 | 33 | 66 |
| v2 | -4 | 27 | 9 | 18 |
| v3 | -2 | 3 | 1 | 2 |
| v4 | -2 | 6 | 2 | 4 |
| v5 | -4 | 9 | 3 | 6 |
| v6 | -2 | 1 | 0 | 0 |
| v7 | -2 | 2 | 0 | 1 |
| v8 | -9 | 3 | 1 | 2 |
| v9 | -2 | 72 | 24 | 48 |
| v10 | -2 | 45 | 15 | 30 |
| v11 | -3 | 18 | 6 | 12 |
| v12 | -3 | 0 | 0 | 0 |
| v13 | -2 | 9 | 3 | 6 |
| v14 | -1 | 0 | 0 | 0 |
| each a_i | -1 | 2 | 1 | 2 |

The central paths on `S0` are

```text
v3--v4--v5--v2--v1--v9--v10--v11--v13--v14--v12,
v5--v8--v7--v6,
v8--a_i  (i=0,...,7).
```

Two elementary exact-sequence certificates are useful. If `D.E<0` for
a boundary component `E`, every section of `O(D)` contains `E`; hence
`H0(D)=H0(D-E)`. Conversely, if a sequence starts at zero and adds one
rational boundary component `E` at a time with `(D+E).E>=-1`, then

```text
0 -> O(D) -> O(D+E) -> O_E(D+E) -> 0
```

proves `H1(D+E)=0` inductively. All effective divisors on this rational
surface have `H2=0`, since `H0(K-D)` is contained in `H0(K)=0`.

`check_cohomology.py` supplies the complete finite certificates, using
the displayed graph and an independent total-transform reconstruction.
The rule is to take the first eligible vertex in the displayed order;
there is no search cutoff. Each step is checked at its actual integer
intersection. The resulting certificates are:

| Input | Forced-component removals | Residual | Vanishing additions | `chi` of residual |
|---|---:|---|---:|---:|
| `T` | 0 | `T` | 310 | 11 |
| `T-A` | 197 | `U` | 105 | 4 |
| `T-2A` | 294 | 0 | 0 | 1 |
| `T-C` | 98 | `V` | 211 | 10 |
| `T-a_0` | 99 | `V-a_0` | 210 | 9 |
| `U-C` | 104 | 0 | 0 | 1 |

The `a_i`-symmetry gives the fifth row for every `i`. In particular,

```text
h0(T)=11,  h0(T-A)=4,  h0(T-2A)=1,
h0(T-C)=10,  h0(T-a_i)=9,  h0(U)=4,  h0(U-C)=1.       (1)
```

These certificates depend only on intersections of the named smooth
rational components. They are valid for every allowed centre position;
no genericity or vanishing theorem for unspecified fat points is used.

For additional checks, `U^2=2`, `K.U=-4`, `V^2=10`, `K.V=-8`,
`V=2U+v7`, and `T=3U+v6+2v7-A`. Restriction of `U` to `C` has degree
two. Equation (1) therefore proves that

```text
H0(U) -> H0(C,O_C(2))
```

is surjective, with one-dimensional kernel. Also `U.a_i=0`.

## 2. The first eight conditions: an affine six-space

Let `W0=H0(S0,O(T))`. The divisor `T` has degree zero on every positive
boundary component except the `a_i`, where it has degree one. Those
degree-zero components form a connected tree containing `C`.

Choose a nonzero trivialization of `O(T)|C`. The restriction to `C`
is a scalar functional `alpha:W0->C`, which is surjective by (1).
For each `a_i`, choose an affine coordinate `z_i` with its old node
`a_i intersect C` at infinity. Compatible frames identify a restriction
to `a_i` with

```text
s|a_i = alpha(s) z_i + beta_i(s).                       (2)
```

This formula means equality in the standard degree-one frame on the
affine chart; the value in the frame at infinity is `alpha(s)`.
The image

```text
W = image[W0 -> C^9, s |-> (alpha(s), beta_0(s),...,beta_7(s))]
```

has dimension seven, since its kernel is `H0(T-A)` of dimension four.
Indeed, vanishing on all `a_i` also forces vanishing on `C`, because
`O(T)|C` has degree zero and its value at every attachment is zero.

Let `t_i` be the selected first-tail point in the `z_i` chart. The eight
first conditions are

```text
alpha(s) t_i + beta_i(s)=0.                            (3)
```

If `alpha(s)=0`, (3) puts `s` in `H0(T-A)`. If `alpha(s)!=0`, scale
to `alpha(s)=1`; existence is equivalent to the exact condition

```text
(1,-t_0,...,-t_7) belongs to W.                        (4)
```

Because `alpha:W->C` is onto, (4) is a nonempty affine six-space
`L1` in `C^8`. Outside `L1`, the first-condition kernel has dimension
four. On `L1`, it has dimension five.

No coordinate `t_i` is constant on `L1`. By (1), restriction of `W0`
to `O(T)|a_i=O(1)` has rank two. Thus `beta_i` is not a scalar multiple
of `alpha`, and varying a vector in `ker(alpha)` changes `t_i`.

## 3. The second eight conditions retain the transverse direction

Near `(a_i,t_i)` use smooth coordinates `(u_i,z_i-t_i)`, with `a_i`
given by `u_i=0`. Blow up in the chart

```text
z_i-t_i = u_i w_i.
```

The old-node direction is `w_i=infinity`. Hence every allowed second
centre has a finite coordinate `w_i=c_i`. After the first order-one
condition, the next weak-transform condition is precisely

```text
J_i(s):= partial_u_i s(0,t_i) + c_i partial_z_i s(0,t_i)=0.  (5)
```

This keeps the actual infinitely-near point. Replacing (5) by a second
ordinary point condition, or forgetting its slope, changes the problem.

Put `K1=H0(T-A)`. Its fixed-component certificate in section 1 gives
`K1=s_(T-U) H0(U)`. The fixed factor `T-U` contains each `a_i` once,
and its remaining restriction to `a_i` is supported only at its node
with `C`. Thus, at every finite `t_i`, the first normal derivative on
`K1` is a nonzero scalar times the value of the corresponding `U`
section on `a_i`.

As `U.a_i=0`, that value equals its value at the attachment
`r_i=a_i intersect C`. The eight `r_i` are distinct. Surjectivity onto
`H0(C,O(2))` from (1) now shows that

```text
J(K1) = diagonal(nonzero scalars)
          * { (q(r_0),...,q(r_7)) : q in H0(P1,O(2)) }    (6)
```

has dimension three. It is independent of the `c_i`: a section in
`K1` vanishes identically along every `a_i`, so its tangential derivative
in (5) vanishes. The kernel in (6) has dimension one and is the canonical
boundary section `s_infinity`, by `h0(T-2A)=1`.

If `t` is outside `L1`, equations (5) therefore leave only
`C s_infinity`. If `t` lies in `L1`, choose a solution `s_t` of (3)
with `alpha(s_t)=1`. The first-condition space is
`K1 + C s_t`. On each `a_i`, `s_t` has one simple zero at `t_i`, so
`partial_z_i s_t(0,t_i)` is nonzero. Consequently the vector `J(s_t)`
is an affine function of `c=(c_0,...,c_7)` with invertible diagonal
linear part. The exact second condition is

```text
J(s_t) belongs to J(K1).                               (7)
```

It cuts out a nonempty affine three-space `L2(t)` in `C^8`, independent
of the choice of `s_t`. On (7), the final kernel has dimension two;
off (7), it has dimension one.

Thus the sixteen tail rows have rank nine on the good locus and rank
ten elsewhere. In the original 5050-dimensional plane-form space, the
complete condition matrices have ranks 5048 and 5049, respectively.

## 4. Fixed components and simultaneous realization

On the good locus, a surviving section with `alpha=1` is nonzero on
`C`. The final polar divisor `F_P` has degree zero on every component
of its positive support, and that support is connected. Restriction
along the tree propagates nonvanishing from `C` to every component:
a degree-zero section on `P1` that is nonzero at one node is nowhere
zero. Therefore this section shares no component with `F_P`.

CI-04d's square-zero argument then makes the complete two-dimensional
system base-point free, with exact polar divisor `F_P`. In dimension
one, the only section is `s_infinity`, so the fixed divisor is exactly
`F_P`. The Q argument is identical. There is no intermediate fixed-part
case concealed by a dimension estimate.

For simultaneous construction, choose `t^P,t^Q` in `L1` with
`t_i^P!=t_i^Q` for all eight indices. Such pairs exist: for each `i`,
the equality is a proper hyperplane in `L1 x L1`, and a finite union
of proper hyperplanes cannot cover this affine space over C. Choose
any `c^P in L2(t^P)` and `c^Q in L2(t^Q)`. All second points are
smooth finite points in their respective blowup charts, and the
first-point distinction makes the two sets of tail operations disjoint.

The two resulting pencils lie on the same marked surface. Restoring the
88 pullback-only blowups and descending the two reviewed contractions
preserves their section spaces and their morphisms. Their ratios with
`Z^99` are polynomials on the literal retained affine plane, of degree
99 because their polar coefficient on the original infinity line is
99. Their generic degree is `F_P.F_Q=16` as in the reviewed reduction.

For a fixed common cluster the good single-tail locus has dimension
nine in dimension sixteen. The simultaneous good locus with distinct
first points is a nonempty open subset of the product of two such
loci, hence has dimension eighteen in dimension thirty-two. Locally
over the fifteen-dimensional common-centre space, the full good locus
has dimension thirty-three in the forty-seven marked slots. These
counts are before coordinate equivalences.

## Remaining source implication and review boundary

The numerical fixture has actual simultaneous polynomial-pencil
realizations. Generic choices of tails fail, but the exact exceptional
stratum is nonempty over every common cluster. Thus a source exclusion
cannot follow merely by asserting that the sixteen tail conditions
outnumber the eleven common sections.

An actual Keller realization must select the simultaneous good stratum
and must additionally satisfy `P_x Q_y-P_y Q_x in C*`. No implication
from the stratum to that identity is proved. In particular, a generically
finite degree-sixteen polynomial map is not a counterexample to JC2. The next
distinct calculation is the Jacobian on this section-parametrized
family, retaining the common cluster and both pencils.

The companion script validates the exact boundary certificates and
tests the rank dichotomy on an independently specified jet model with
positive, negative and altered-slope controls. It does not numerically
instantiate the degree-99 polynomials, audit source applicability, or
replace independent proof review. No authoritative file, commit, push,
repository gate, or Lean result is produced by this author packet.
