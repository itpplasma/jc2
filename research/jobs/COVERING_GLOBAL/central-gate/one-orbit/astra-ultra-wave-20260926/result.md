# Central action: exact marking-period obstruction

Worker packet, 26 September 2026. **AUTHOR-PROOF / GENUINE NARROWING;
independent Luna review required.** Consumer: `COVERING_ROW8C_GATE`.
No source admission, consumer, or ancestor is promoted.

## Frozen frontier

- Base commit: `fee96b67c543684cac7a329bba8dca8c3d714fb7`.
- Historical evidence is read only at archive
  `c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7`.
- Terminal obligation: for each actual marked Seifert piece consumed by
  the historical gate, prove its central-fibre permutation has order one,
  with the same original Keller source and all its support.
- First gap: piece-centrality does not give a global centralizer element;
  even a global element need not preserve the complete retained marking.
- Forbidden inference: total transitivity, central-subgroup transitivity,
  and triviality of the central permutation are three different properties.
- Check: exact group/lattice proofs, a full-support affine étale control,
  and two independent proofs of the actual-source repaired criterion.

## 1. The historical `o` is an orbit length

Archive `w9r2-jsj-source-torus-compression/proof.md`, section 2, says that
on a connected lift of a Seifert piece the fibre is central in the *piece*
group. Its image acts semiregularly on that piece's sheets, with common
orbit length `o`. It does not say there is one orbit. Archive
`w9r3-jsj-missing-slope-chart/proof.md`, section 2, supplies the actual
`f=1` chart and the following complete peripheral lattice:

```
eta = u^k w^e,
Lambda = <l + k m, e m> subset Z l + Z m,
Omega_T = (Z l + Z m)/Lambda = Z/e,
h = -l,   rho(h)(a) = a+k mod e.
```

Consequently

```
central orbit length o = e/gcd(e,k),
number of central orbits = gcd(e,k),
historical o=1 <=> e divides k <=> rho(h)=identity.
```

The whole peripheral group is transitive because `m` acts by `a -> a+1`.
Central-subgroup transitivity instead says `gcd(e,k)=1`; for `e>1` it gives
`o=e>1`, opposite to the gate. For general normalized slope
`h=l+beta*m`, replace `k` by `k-beta` in the gcd.
Retained tori can have lattice `<m,t*l>`: their meridian is the identity
while the fibre has order `t`. Fixed meridian labels therefore need not
be fixed fibre labels. These statements preserve every label in the torus;
no fixed sheet is reclassified as retained.

This is a correction of the dispatched terminology, not a new proof of
the already archived lattice formula. The formula's `f=1` chart admission
is not extended to arbitrary R6 pieces or higher residue degree.

## 2. Uniform repaired theorem on the actual original source

Fix an actual Keller pair with the immutable notation

```
R=C[P,Q] subset S=C[x,y], K=Frac(R), L=Frac(S), mu=[L:K],
A=integral closure of R in L, Y=Spec(A), X=Spec(S),
M=Y\X, D=(pi(M))_red, V=A2\D.
```

Keep **all** components `D_i` of `D`, including inactive ones, every prime
over them, all local analytic branches, and all their infinity places.
The affine-open/no-isolated-omission input identifies `M` as the union of
the actual missing prime divisors. Let `Omega` be the fibre over one
basepoint of `V`, `G` its transitive monodromy image, and

```
C = Centralizer_Sym(Omega)(G).
```

For every `D_i`, choose the actual generic normal tube, and use one fixed
connector to transport its actual retained sheet subset `R_i` to `Omega`.
Retained means that its limiting point lies in the original `X`.
An index-one missing sheet is not in `R_i`.

**Theorem (trivial stabilizer of the complete retained marking).**

```
H = {c in C : c(R_i)=R_i for every component D_i} = {identity}.
```

In particular, let `z in C` have order `o`, and let `p_i` be the least
positive integer with `z^(p_i)(R_i)=R_i`. Then

```
p_i divides o, and lcm_i(p_i)=o.                      (MP)
```

For empty `D`, the empty least common multiple is one and the theorem
gives the trivial deck group as usual. For nonempty `D`, `(MP)` says that
the *complete* marking has full period under any centralizer element.
Thus a source proof of any shorter simultaneous marking period forces
the corresponding power of `z` to be the identity. To force `o=1`, it
suffices to establish period one for every actual `R_i` on the same source.

### Proof A: normalization, the original open source, and its free action

The connected finite étale cover above `V` identifies its deck group with
`C` (choice of action convention may replace it by the opposite group).
A deck transformation induces a `K`-automorphism of `L`. It preserves `A`,
since integrality over `R` is invariant under a `K`-automorphism, and its
inverse does too. Thus it extends uniquely to an automorphism of the
actual `Y` over `Spec(R)`.

It permutes the primes above each `D_i`. A retained prime has normal index
one because `F|X` is étale. Its full generic tube block consists of
retained labels. A missing prime's block has no retained labels, including
when its normal index is one. Preservation of `R_i`, in both directions,
therefore preserves the retained/missing status of every prime over `D_i`.
Primes over curves outside `D` cannot be missing. Since `M` is exactly the
union of missing primes, every element of `H` preserves `M` and hence `X`.
This is the step that would fail if isolated omissions were permitted.

The resulting action of `H` on `X` is free. Indeed, a deck automorphism
fixing `x in X` is the identity on a neighborhood of `x`, because `F` is
an analytic local isomorphism there. It is then the identity on the
connected cover and on `Y`. A finite free action gives a finite covering
`X -> X/H`; Euler multiplicativity yields

```
1 = chi(X) = |H| chi(X/H).
```

The Euler characteristic is integral, so `|H|=1`.

### Proof B: complete source Euler stratification

Any nonidentity element of `C` fixes no label: if it fixes `a`, it fixes
`g(a)` for every `g in G`, hence all of the transitive `Omega`. Thus `H`
acts freely on `Omega`, and on every invariant subset. In particular
`|H|` divides `mu` and every `d_i=|R_i|`.

At every singular point `q` of the complete `D`, the exact local-retention
formula is

```
n_q = |Fix(rho(G_q)) intersect intersection_b g_b(R_i(b))|,
```

where `b` runs over *every* analytic branch and `g_b` is its actual
transport in the same connector frame. Elements of `H` commute with
these transports and with the local monodromy. They preserve each
displayed intersection and act freely on it. Thus `|H|` divides every
`n_q`. The complete source identity from C/31 gives

```
1 = mu chi(A2\D) + sum_i d_i chi(D_i\Sing(D)) + sum_q n_q.
```

Every summand is divisible by `|H|`; hence `H=1`, independently of Proof A's
quotient argument. This proof explicitly retains all analytic branches.
It does not replace a full source identity by a per-piece budget.

Finally, each set stabilizer inside `<z>` is a subgroup, so its positive
period `p_i` divides `o`. Their common stabilizer consists of powers
divisible by `lcm_i p_i`; the theorem makes that stabilizer trivial.
Therefore `lcm_i p_i=o`. QED.

## 3. Two failed mechanisms, with exact falsifiers

### Variant 1: total connectedness and centrality force the needed orbit

The smallest transitive action with a nontrivial central element having
more than one orbit has four sheets. On
`Omega=(Z/2)^2`, take `a(s,t)=(s+1,t)`, `b(s,t)=(s,t+1)`.
The group `<a,b>` is transitive and abelian, but `<a>` has two orbits,
each of length two. It is minimal: a nontrivial semiregular permutation
with multiple orbits requires both its length and orbit count at least two.
It is realized by the connected finite étale torus cover
`(s,t) -> (s^2,t^2)` on `(C*)^2`, so connectedness of an actual cover
does not repair the implication. This is not a plane Keller source.

Even strengthening to one central orbit does not give the gate. The
two-sheet lattice cover `eta=u*w^2`, with `e=2,k=1`, has one central
orbit and `o=2`. The cap-compatible archived `e=3,k=4+3b` example has
one central orbit and `o=3` as well. The full peripheral action is
transitive in both. The correct conclusion to seek is central triviality.

Normal generation cannot repair restriction transitivity. In the natural
three-sheet action of `S3`, the normal closure of `(12)` is all of `S3`,
but `<(12)>` has orbits `{1,2}` and `{3}`. No ordinary generation statement
for the actual complement or a piece is supplied by a normal-generation
statement. None of these surrogates receives chosen retained labels.

### Variant 2: add the full Euler value one and fixed inactive meridians

This substantial repair still fails without the actual marking condition.
There is an explicit connected smooth affine étale source with all of
these weaker properties. Set

```
a(x)=x(x-1),
Y0=A2_(x,y),       F0(x,y)=(u=x,v=y^2),
L0={y=0},         N+={y=a(x)},         N-={y=-a(x)},
X0=Y0\(L0 union N+),
B0={v=0},         C0={v=a(u)^2},      D0=B0 union C0.
```

Here `Y0` is exactly the normalization of `C[u,v]` in `C(x,y)`; the
generic degree is two. The restriction `F0|X0` is étale since its
Jacobian `2y` is a unit on `X0`. The source is smooth, affine, and
connected. All missing primes are exactly `L0,N+`; there are no missing
isolated points. `D0` is the complete nonproper support for this source.

The actual prime ledger is:

| Target component | Normalizer prime | Index | Residue degree | Mark |
|---|---|---:|---:|---|
| `B0` | `L0` | 2 | 1 | missing |
| `C0` | `N+` | 1 | 1 | missing |
| `C0` | `N-` | 1 | 1 | retained generically |

Every listed prime is retained in the calculation. Over `C0`, its
meridian fixes both sheets, but only the `N-` sheet belongs to the actual
generic retained set. Over `B0`, the meridian is a transposition and the
retained set is empty. The global monodromy is `C2`, and the involution
`z:(x,y)->(x,-y)` centralizes it. It interchanges `N+` and `N-` and
therefore does not preserve `X0` or its complete marking.

There are precisely two finite target singular points, `(u,v)=(0,0)`
and `(1,0)`. At each, `B0` and `C0` are two smooth analytic branches of
contact order two. Both local source fibres are empty. The normalization
of each support component has one infinity place; in the standard
projective target compactification these are `[1:0:0]` for `B0` and
`[0:1:0]` for `C0`. The omitted primes also each have one infinity place,
`[1:0:0]` for `L0` and `[0:1:0]` for `N+` in the source compactification.
The retained `N-` has one infinity place `[0:1:0]`, which is kept too.

Direct additivity on the source gives

```
chi(X0)=1-chi(L0 union N+)=1-(1+1-2)=1.
```

Independently, `chi(D0)=1+1-2=0`,
`chi(A2\D0)=1`, and each punctured component has Euler value `-1`.
With `mu=2,d_B=0,d_C=1,n_0=n_1=0`, the complete source identity gives

```
1 = 2*1 + 0*(-1) + 1*(-1) + 0 + 0.
```

Thus the full Euler equation is compatible with the nontrivial central
permutation. Its obstruction is visible exactly as `p_B=1,p_C=2`, so
the complete marking period equals `o=2`, as theorem `(MP)` predicts.
The inactive term of degree one prevents divisibility of every summand.

This control is **not** a counterexample to JC2 or an admitted R6/R7
source: its source ring is a localization of `C[x,y]`, its standard
Jacobian is not constant, and its missing curves intersect. Indeed the
unit `y` on `X0` is nonconstant, proving `X0` is not `A2`. It refutes
only the attempt to deduce global central triviality from smooth affine
étaleness, connectedness, complete support, Euler value one, and fixed
inactive meridians. No claim transfers this control to the original source.

After these two distinct failed mechanisms, the surviving conditional
suffix is precisely the theorem of section 2. No further cosmetic orbit
variant is pursued.

## 4. Exact boundary and next producer

For the actual R6 piece, the first obligation remains extending its
piece-central fibre permutation into `C`, or producing a legitimate
per-piece substitute for the complete source Euler identity. Transitivity
of the full cover does not make the piece subgroup transitive on all
sheets. This packet supplies neither extension nor per-piece Euler budget.

For a sole-active R7 source where the archive's factorization and end
surjection really give `z in C`, the first obligation is the complete
marking period. The active tube can give `p_active=1`; every inactive
component is still present, and their periods must have lcm `o`. A source
argument forcing this lcm to be one would close this exact fibre gate.
It must derive the markings from the original prime decomposition, not
identify meridian fixed sets with retained sets.

The useful next distinct test is to compute the action of the actual
global `z` on every index-one omitted prime and retained prime over each
inactive component, using the same connectors. Equivalently, prove that
the full prime marking is invariant. All nontrivial powers must be
tested: `(MP)` requires a faithful period, not merely one failed first-step
invariance test. If `z` has prime order, at least one inactive marking
must have that full prime period whenever the active marking is fixed.

No assertion identifies this historical gate with the literal `m=7/m=9`
chart, admits all R4/R6/R7 sources, or proves that actual Keller facts force
the missing invariance. The result is a source-valid sufficient criterion
and a sharper necessary marking-period obstruction, not a universal
one-orbit or `o=1` theorem.

## 5. Evidence and review handoff

Exact archive files read at the pinned revision:

- `research/final-assembly-20260921/12-coverage-refresh-20260923e.md`,
  central-gate and sole-active scope clauses.
- `research/coord-20260922/w9r2-jsj-source-torus-compression/proof.md`,
  sections 1--4, especially the definition of `o` and the local/global gap.
- `research/coord-20260922/w9r3-jsj-missing-slope-chart/proof.md`,
  sections 1--3, including retained `t=o=3`.
- `research/frontier-global-20260920/C/31-local-retention-and-source-euler.md`,
  local retention proof and full source Euler formula.
- `research/coord-20260922/w9r2-r7-sole-active-stein-trace/proof.md`,
  sections 0--2, actual centrality and retained/missing exchange gap.
- `research/coord-20260922/w9r3-central-deck-campbell/proof.md`,
  sections 1--5, normalization extension and source-preservation gap.
- `research/connector-20260923/y-normalizer-constraints/central_fibre_residue.md`,
  sections 1--3, irreducible full-Euler comparison; its source admission
  is not extended here.
- `research/coord-20260922/bb1-r8c-graph-manifold-covers/proof.md`,
  the scoped topological cover no-go, not used as an actual-source witness.

`certificate.py` checks explicit finite actions, peripheral orbit types,
the control's exact fibres/factorization, and positive/negative/mutated
controls. Its bounded lattice replay is evidence for the hand proof, not
a bound on source degree. `freeze.json` records source hashes and the
exact candidate patch digest. Independent review should audit both proofs
of section 2, all control prime markings and branch counts, and the
distinction between orbit count and historical orbit length.
