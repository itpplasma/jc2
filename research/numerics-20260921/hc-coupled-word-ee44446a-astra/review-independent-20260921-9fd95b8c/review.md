# Independent audit of the coupled cusp word

Date: 21 September 2026.  Review mode: clean-room mathematical and exact
source audit.  No author file, PLAN entry, proof-graph node, route-ledger
entry, or authoritative status was edited.

## Freeze and scope

I froze the candidate at the controller-supplied base and patch digest:

```text
base commit:  8b4e104bf3ed96a57f30479b6194e21bf9383a4f
patch digest: 9fd95b8c9e1a83f267fd81aedb1cc65454491c84e746336f738a8f79a2c695e8
```

The actual packet blobs read were:

```text
proof.md        7c4a7d040d081cf8be8e0cad1e53e514d80e47c465109583e25358570de5a73c
check_candidate 17f0cf699f1f45219ff4bea1a038709fcd59a1a6ddf38617fe5019997f1e843c
receipt.json    2d9c782d9b328060c81708af79c212de412640343b45c56c4e68e168202a2882
review-task.md b4e8dead3334870a5aa0e2eef22352128de16e6f5f26b972be10c1a0a3da674f
```

The fixed passport receipt was independently frozen at
`8a950c40f8af3469449b838f5a4ec2ef80c0dadf52b2000fc7dec4d32cf4b420`.
The preceding clean-room cycle review and the paired-affine-carrier review
were read.  The latter's warning is material here: an affine arrangement or
finite permutation shadow is not source-to-monodromy coupling.  I also read
the exact C/284 and C/285 common-normal-tube statement and review.  Their
consumer applies to an actual Keller source with prescribed tube connectors;
it does not manufacture those hypotheses for this control.

## Verdicts

| component | verdict | scope |
|---|---|---|
| complete affine presentation | PASS | the displayed complement, with its vertical generator and affine infinity word |
| literal tube/path-groupoid word | PASS after direction annotation | `g` is the positive-to-negative stem comparison; `h=gx^3` is used as the reverse negative-to-positive frame comparison |
| prime/marking obstruction | PASS | this finite normalization has one line prime of degree seven; the selected cusp prime is transported consistently |
| source applicability | FAIL WITH SCOPE / not applicable | the map is not Keller, its divisor contains a forbidden affine line, and no original source ledger is supplied |
| independent computation | PASS | fresh rational polynomial, free-word, permutation, and mutation oracle |

Overall: **PASS WITH SCOPE** for the claimed coupled non-Keller control and
its degree-seven line-prime obstruction.  It is not a source-faithful Keller
argument or a universal fixed-passport exclusion.

The only repair needed in the mathematical exposition is to state the
orientation of the comparison path explicitly.  No inverse correction to the
word is needed when (15) is read as transport from the negative node frame to
the positive node frame.  If the author intends `h` to denote the actual lift
in the opposite, positive-to-negative direction, every set equation must use
`h^{-1}` instead.

## 1. Polynomial map and branch geometry

Write

```text
Q=(-5V^7+21UV^5-35U^2V^3+35U^3V)/16.
```

Multiplying `W=Q` by `-16/5` gives the monic equation

```text
V^7-(21/5)UV^5+7U^2V^3-7U^3V+(16/5)W=0.
```

Thus `C[U,V]` is finite free of rank seven over `C[U,W]`, with basis
`1,V,...,V^6`; its fraction-field degree is seven.  Since `C[U,V]` is
normal and is finite over the target ring with the same fraction field, it is
the integral closure for this control extension.

The independent rational calculation gives

```text
Q_V=(35/16)(U-V^2)^3,       Q(V^2,V)=V^7.
```

The critical locus is therefore `U=V^2` and its image is exactly
`W^2=U^7`.  There is no other finite branch value.  At a smooth point of
that image the transverse order three in `Q_V` gives one ramification point
of index four; the remaining three points of a generic vertical fibre are
simple.  At `U=1`, exact rational factorization gives

```text
16(Q(1,V)+1)=-(V+1)^4(5V^3-20V^2+29V-16),
16(Q(1,V)-1)=-(V-1)^4(5V^3+20V^2+29V+16).
```

Both residual cubic discriminants are `-980`, and neither residual cubic
vanishes at its corresponding ramification point.  This proves the two
index-four branch cycles without importing a cycle shape from the passport.
The cover restricted to the complement is connected: a generic vertical
source fibre is a complex line with finitely many points removed.

The projective boundary statements also check out.  Homogenizing the cusp
gives `W^2 Z^5=U^7`; on the line `U=Z`, the local equation at
`[0:1:0]` has factor `Z^5`, so the shared infinity contact is five.  On a
nonzero vertical fibre, the degree-seven polynomial in `V` has one point over
`W=infinity`, of index seven.

## 2. Complete based presentation

Over `B=C\{0,1}`, the vertical fibre is
`C_W\{ -U^(7/2),+U^(7/2) }`.  A positive loop around `U=0` changes the
unordered pair by seven positive half twists; a small loop around `U=1` has
trivial braid.  With `x` the negative-puncture meridian and `y` the
positive-puncture meridian, use

```text
beta(x)=xyx^(-1),   beta(y)=x,   c=xy.
```

The bundle semidirect-product presentation is consequently

```text
<x,y,alpha,a |
 alpha^(-1)x alpha=beta^7(x),
 alpha^(-1)y alpha=beta^7(y),
 [a,x]=[a,y]=1>.
```

The `alpha` meridian is killed when the missing target fibre `U=0` is
restored.  This uses a small filling disk around `0` whose stem avoids the
deleted vertical line `U=1`; the constant high `W` section avoids the cusp
there.  It does not use a disk crossing `U=1`.  The generator `a` remains,
because the entire fibre `U=1` is deleted.  This is the one minor geometric
qualification missing from the packet's phrase “over the disk.”

Since `beta^(2k)` is conjugation by `c^k`,
`beta^7(y)=c^3xc^(-3)`.  The `y` relation implies the `x` relation because
`beta` preserves `c=xy`.  The complete affine group is therefore

```text
pi_1(T\D,b)=<x,y,a | (xy)^3 x=y(xy)^3, [a,x]=[a,y]=1>.
```

The relation is the literal seven-letter equality
`xyxyxyx=yxyxyxy`.  There is no affine relation `xy=1`: the boundary word
at fibre infinity is `(xy)^(-1)`, whose cover action is a nontrivial
7-cycle.  Killing it would change the control.  The convention agrees with
the checked bundle/van Kampen presentation in Cohen--Suciu, arXiv
alg-geom/9608001v1, §4.1, and their monomial braid computation in Example
4.5; the cited source is a convention check, not an additional theorem about
this control.

## 3. One simultaneous relabeling

Each finite node meridian has type `(4,1,1,1)`.  Connectedness of the
degree-seven cover makes the two meridians transitive together.  Their moved
supports have size four, their union has size seven, and hence their
intersection is one sheet.  Once that common sheet is labelled `4`, the
successive positive `x` iterates can be labelled `5,2,3`, and the successive
positive `y` iterates `6,0,1`.  This single labelling gives

```text
p=(2 3 4 5),       q=(0 1 4 6),       a=1.
```

No independent conjugation of `p` and `q` is used.  Exact multiplication
gives

```text
c=pq=(0 1 5 2 3 4 6),
h=c^3=(0 2 6 5 4 1 3),
hph^(-1)=q.
```

Thus the complete presentation is genuinely realized by the same polynomial
cover, not merely by an abstract isomorphic cusp group.

## 4. Literal path-groupoid reconstruction

Let `eta_x,eta_y` be fixed stems from the fibre basepoint to the negative
and positive punctures.  A positive half-twist isotopy can be chosen so that

```text
beta(eta_x)=x eta_y,       beta(eta_y)=eta_x.
```

This gives the stated Artin action by conjugating the endpoint meridians.  A
direct induction in the free path groupoid gives

```text
beta^(2k)(eta_y)=c^k y^(-k) eta_y,
beta^(2k+1)(eta_y)=c^k x^(-k) eta_x.
```

For seven half twists the positive endpoint is carried to the negative
endpoint with prefix

```text
g=c^3 x^(-3)=xyxyxy x^(-1)x^(-1)x^(-1).
```

If `delta` is this positive-to-negative endpoint track, its stem comparison
has the groupoid identity `eta_y delta = g eta_x`; hence the local meridians
obey `y=g x g^(-1)`.  This is precisely `beta^7(y)` and is not inferred
from a permutation conjugacy.

Now append three positive normal-circle turns at the negative endpoint.  If
`ell_x` is the endpoint loop represented by `x`, the one path
`delta ell_x^3` has comparison word

```text
h=g x^3=c^3.
```

The turns are in the same normal tube and are not independent rewhiskerings.
They preserve the first-node sets because `p` preserves `E2` and fixes `E1`
and `A1` pointwise.  Therefore

```text
h(E1)=E1',       h(E2)=E2',       h(A1)=A2.
```

The orientation point is important: `delta` itself is described from the
positive node to the negative node, whereas the based comparison `h` in the
last display conjugates the negative local group to the positive one.  The
reverse comparison is `h^(-1)` and gives the inverse set equations.  With
this annotation, the packet's equations (15)--(17) use one connector for
the groups and all sets.  A statement that calls `h` the positive-to-negative
lift would be backwards, but the word `h` itself is correct.

The selected unramified cusp prime is also transported literally:

```text
p(1)=1,       h(1)=3,       q(3)=3.
```

The reverse equation `h^(-1)(3)=1` is the same prime viewed in the opposite
direction.  All of `E1,E2,A1` and their primed counterparts are transported
by this same `h`; no retained set is left in the pencil frame while a group
is moved to the tube frame.  In the tube frame the two groups are both
`<p>`, with orbit sizes `4,1,1,1`; in the original frame `<p,q>` is
transitive.  Thus the leak changes from one to zero exactly because the
frame changes.

## 5. Cusp pullback, marking, and line-prime obstruction

The exact cusp pullback is

```text
256(Q^2-U^7)=-(U-V^2)^4
 (256U^3-201U^2V^2+110UV^4-25V^6).
```

After writing `z=U/V^2`, the residual cubic is
`256z^3-201z^2+110z-25`; its discriminant is `-245000000`, its constant
term is nonzero, and its value at `z=1` is nonzero.  Thus the reduced
pullback has one index-four parabola and three distinct index-one parabolas.
Each residual component maps to the cusp normalization with residue degree
one.  The three fixed letters of `p` are exactly the three residual primes
at the negative node.  Selecting letter `1` and transporting by `h` gives
letter `3` at the positive node, as required.  The order-one prime remains
part of the marking even though its local meridian is fixed.

For the line component, scheme-theoretically

```text
pi^(-1)(C1)=V(U-1) = Spec C[V].
```

It is one prime, with normal index one.  Its restriction is the degree-seven
polynomial `Q(1,V)`, so
`[C(V):C(Q(1,V))]=7`.  Equivalently, after removing the two intersection
values, the preimage of `C1^o` is a connected punctured affine line; its
monodromy is the one orbit of `<p,q>`.  The component-orbit criterion says
that a deleted union of primes contributes a sum of whole monodromy-orbit
degrees.  Here the only choices are degree zero and degree seven, so the
requested `e1=1` cannot be obtained in this normalization.

This is the actual inclusion needed by the orbit criterion: `C1^o` is
offset to `U=1+epsilon` with the same stems, its two puncture meridians map
to `x,y`, and the normal meridian maps to `a`.  The fixed-set shortcut
`Fix(p)={0,1,6}`, `Fix(q)={2,3,5}`, with empty intersection, is only the
degree-one shadow of this full orbit statement.

The criterion is valid here at its stated unramified scope.  In the general
normal-tube form reviewed in C/284--285, a prime with normal index `a_Z` and
residue degree `f_Z` contributes its whole orbit of size `a_Z f_Z`; this
packet uses only `a_Z=1` above `C1`.

## 6. Defect, infinity, and source non-claims

The four cusp pullback parabolas all pass through `(0,0)`, the unique point
above the cusp, and the Jacobian vanishes there.  Deleting the index-four
parabola and one selected index-one parabola gives the formal cusp defect

```text
Delta_(0,0)=mu-e2-r=7-5-0=2,
```

not the frozen `r=0`.  The deleted two-parabola union has Euler characteristic
one (two affine lines/parabolas meeting at one point), so its complement in
`A^2` has Euler characteristic zero, not the source value one.  These are
control diagnostics, not an attempted source-ledger proof.

The map has nonconstant Jacobian and the target divisor contains the affine
line `U=1`; by the packet's quoted affine-line-component exclusion it is not
an admissible complete nonproper Keller divisor.  No map from the original
`X=A^2` with a Keller Jacobian, no source boundary deletion, and no
no-isolated-omission argument is supplied.  Consequently C/284--285 and
C/287--288 may be used only as precisely scoped comparison principles, not
as hypotheses of this control.  The packet proves neither a universal
fixed-passport exclusion nor a JC2 counterexample.

## 7. Independent behavioral oracle

`independent_oracle.py` is a fresh standard-library implementation.  It
uses `fractions.Fraction` for all displayed polynomial identities, a direct
finite permutation implementation, and a free-word/path-stem calculation.
It imports none of the author packet's Python modules and does not compare
repository state.  It checks:

* the monic rank-seven equation, Jacobian, critical value, node factors, both
  residual discriminants, cusp pullback, and residual cusp cubic;
* the one simultaneous `S_7` relabeling, complete seven-letter word, fibre
  infinity 7-cycle, and transitivity change in the tube frame;
* the literal stem prefix `g`, the endpoint-turn identity `g x^3=h`, the
  `1 -> 3` prime transport, and every `E/A` set transport;
* the line-prime degree/orbit criterion and cusp defect; and
* hostile mutations: cusp exponent five, one changed polynomial coefficient,
  a dropped infinity relation, and the incomplete one-generator control.

Commands actually run:

```text
python3 -B research/numerics-20260921/hc-coupled-word-ee44446a-astra/review-independent-20260921-9fd95b8c/independent_oracle.py
python3 -m py_compile research/numerics-20260921/hc-coupled-word-ee44446a-astra/review-independent-20260921-9fd95b8c/independent_oracle.py
uv run --with 'sympy==1.14.0' python -B research/numerics-20260921/hc-coupled-word-ee44446a-astra/check_candidate.py
```

The clean-room run returned `PASS scoped independent reconstruction`, with
Python `3.14.6`; the author run returned exit code zero under uv `0.11.25`
and SymPy `1.14.0`.  The clean-room output records

```text
g=(2,3,0,1,4,6,5),   h=(2,3,6,0,1,4,5),
g-word=(1,2,1,2,1,2,-1,-1,-1),
line missing degrees=[0,7],   cusp defect=2,
pencil orbit={0,...,6},      tube orbits={4,1,1,1}.
```

No repository gate, Lean run, source applicability, or promotion is claimed.

## Audit output

```text
VERDICT: PASS WITH SCOPE
REVIEWED SCOPE: finite map; complete based complement presentation; one
  simultaneous relabeling; literal Artin/path-groupoid comparison; all
  endpoint-set and cusp-prime transports; line-prime orbit obstruction;
  defect/infinity checks; independent exact oracle and mutations.
FIRST BAD BRIDGE: none inside the explicitly disclaimed control.  If the
  packet is read as an actual Keller-source producer, the first bad bridge is
  “this non-Keller normalization supplies the original Keller source ledger”.
EVIDENCE: independent rational polynomial/free-word/permutation replay;
  actual U=1 component restriction; residue degree seven; h(1)=3; complete
  and incomplete-word controls.
REPLACEMENT ARGUMENT: orientation repair only — say that h is the reverse
  frame comparison (negative to positive), while g comes from the tracked
  positive-to-negative stem.  Use h^(-1) for the opposite direction.
CONDITIONAL SUFFIX THAT SURVIVES: on this normalization, deleted primes over
  C1 have orbit-sum degrees 0 or 7; the coupled cusp word and frame-dependent
  leak are exact.
UNNECESSARY DEPENDENCIES: no new permutation search, intersection matrix,
  Euler theorem, or Keller theorem is needed for the scoped control; C/284--285
  is comparison/provenance only.
NON-CLAIMS: no Keller map, source-ledger realization, universal passport
  exclusion, universal carrier theorem, JC2 counterexample, Lean proof, or
  repository gate.
REOPENING CONDITION: for a live source application, provide an actual Keller
  source and complete divisor with the same component inclusion, all boundary
  data, no isolated omissions, and the same based connectors; state the tube
  orientation before transporting groups or markings.
```
