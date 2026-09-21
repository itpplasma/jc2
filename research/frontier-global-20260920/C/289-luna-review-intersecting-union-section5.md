# Luna hostile review: intersecting-union packet, §5 only

Date: 2026-09-21

## Frozen inputs

The reviewed final packet is

`astra-intersecting-union-source-core-budget.md`

with SHA-256

`ec5748361dc1cc66558ca64043289bf564d46aa13a6c20b2f1565b91b468652f`.

The earlier `e519d037...` draft is obsolete and was not reviewed as the
final input.  This review covers only §5 (final lines 182--237), not the
new §4.1 producer, §6 control, or §7 boundary.

Consumed source/interface hashes:

* C126 review: `6bfe38cca99e767a51f7e40a375e3cc380ac8a3215eed668cca2c63748389065`;
* C201 source interface: `1894446186b2eb2de07599a12f03140c36812f53e221f84ab314a8a125e409be`;
* C202 review: `ae6dd997fc7d5bbb31089c180ebe8ea44fa075c15ccb6de70f799d93dafb7236`;
* C31 local retention/Euler: `426f1de9af3536a9cdb5ea81b90515ef72b4646d1503dcea19cd3b425bc6e5f0`.

## VERDICT

`REPAIR`.

The residue-degree mechanism is mathematically sound under the actual-source
hypotheses, but the packet silently inserts a nontrivial local analytic
extension lemma between C126's orbit/retained-label assertion and its model
(4).  C126 does not itself prove purity, extension across the other branches,
or uniqueness of the normal analytic extension.  Those facts are standard
and give an exact repair; they must be stated as a separate lemma before §5
can be promoted.  There is also one scope ambiguity: “no retained prime over
beta” is valid only in the chosen local orbit/component, not as a global
claim at the target point.

## FIRST BAD BRIDGE

The first unsupported implication is §5, lines 190--198:

```text
C126: other branch meridians act trivially on O_z
  => filling those branches gives a connected finite Z-cover
  => its normal finite extension is exactly (u,v) |-> (u^e,v).
```

C126 supplies the first premise (after observing that `O_z` is invariant,
so triviality of each other branch meridian implies triviality of its normal
closure).  It does **not** supply the displayed extension statement.  In
particular, the text needs to justify:

1. the kernel of
   `pi_1(B minus D) -> pi_1(B minus beta)` is the normal closure of the
   other branch meridians;
2. the orbit cover extends across the other branches without hidden
   codimension-two ramification; and
3. the resulting normal extension over the ball is the standard cyclic
   Kummer cover, including residue degree one along `beta`.

These are not consequences of C126 merely by naming “filling.”  They are,
however, a local theorem under the packet's actual normal finite-cover and
smooth-branch hypotheses.

## EXACT REPAIR

Add the following local lemma and cite it at the first use of (4).

**Local cyclic-extension lemma.** Let `B` be a sufficiently small analytic
polydisc, let `D=beta union D'` be a reduced analytic divisor, and let `beta`
be a smooth branch, with coordinates `x,y` such that `beta={x=0}`.  Let a
finite normal cover of `B minus D` have a local monodromy orbit `O` which is
transitive, and suppose the normal closure of every meridian of `D'` acts
trivially on `O`.  Then the connected orbit cover factors through the
standard connected degree-`e=|O|` cover of `B minus beta`, and its normal
extension is

```text
Spec C{u,v} -> Spec C{x,y},       x=u^e, y=v.
```

Proof. Analytic van Kampen gives

```text
pi_1(B minus D) / <<meridians of D'>> = pi_1(B minus beta) = Z.
```

The invariant orbit therefore gives a connected finite `Z`-cover; its
monodromy generator is one `e`-cycle.  The standard cover `x=u^e,y=v`
realizes that subgroup of the fundamental group.  The two covers over the
dense open complement have the same meromorphic function-field extension.
Uniqueness of normalization identifies their finite normal extensions over
`B`.  Equivalently, in characteristic zero the extension is tame Kummer at
the smooth divisor; a unit has an analytic `e`-th root after shrinking the
polydisc.  Purity of the branch locus for a finite normal cover of the
regular surface `B` rules out a new branch supported only at the codimension
two intersections with `D'`.

The phrase “no retained prime over `beta`” must then be written as “no
retained prime over `beta` in this orbit component.”  Other orbit components
may contain retained primes over the same target branch; C126 explicitly
allows retained and missing primes over one target branch to occur at the
same target value.  In the selected component, the standard model has only
the one prime `{u=0}` over `beta`, and the selected point is missing by
construction, so there is no retained prime there.

This repair uses C201/C202 to provide a finite normal actual cover and the
regular target ball, and C126 only for the branch-separation/local-orbit
premises.  It does not assume a product decomposition or a global filling
slope.

## GLOBAL CONSEQUENCES AFTER THE REPAIR

With the lemma inserted, the rest of §5 is valid at the stated scope:

* The selected missing prime is smooth at every finite point, and its map to
  the immersed target branch has local residue degree one.
* The lift `M_j -> C_i^nu` exists because `M_j` is normal.  It is finite:
  if `B_i=C[C_i]` and `A_i=C[t]` is the normalization, then `A_i` embeds
  in `C[M_j]`, and finite `B_i`-module generators also generate over `A_i`.
* The local model makes this lifted map locally an isomorphism.  Since
  `C_i^nu ~= A1` and `M_j` is connected, it is a connected finite etale cover
  of complex `A1`, hence degree one and isomorphic to `A1`.
* If every finite branch of every component is smooth, every point of the
  affine normalization is either already in the smooth source `X` or is in
  one of these local model components.  Thus `Y` is smooth on the affine
  normalization.  Distinct missing primes are disjoint by C126.

One further sentence is needed for (6), rather than attributing it only to
(4).  At a target point `y`, C126 partitions the local monodromy orbits into
retained singleton orbits and missing orbits.  In the all-immersed case each
missing orbit has exactly one distinguished smooth branch and is a cycle of
length equal to that prime's ramification index.  Therefore

```text
mu = n_y + sum_{missing orbits over y} |O|,
```

and the second sum is exactly `sum_i b_(i,y)e_i`, because a degree-one
missing prime over `C_i^nu` has one point over every normalization branch at
`y`.  Hence `Delta_y=0` pointwise, and C31's global ledger gives
`sum_j e_j = mu-1`.  This is a short local-orbit counting argument; it is
not automatic from the model equation without the partition sentence.

## CONDITIONAL SUFFIX THAT SURVIVES

After adding the local cyclic-extension lemma and the pointwise orbit-count
sentence, the conclusions (4)--(6) survive under exactly the packet's
actual-source hypotheses: finite normal normalization, smooth affine source,
no isolated omitted points, complete SNC boundary with the C126 rational
homology-sphere condition, and all finite target branches smooth.  No claim
is obtained for cuspidal target branches, abstract labelled covers, or a
universal intersecting-union source generator.

## NON-CLAIMS / REOPENING CONDITIONS

This review does not certify §4.1, §6, the root-of-unity pair, or unrestricted
JC2. Reopen §5 if the local cover is not the finite normal normalization of
an actual source, if the target ball is not regular, if “smooth branch” is
used for a singular analytic branch, or if a consumer treats C126's local
orbit statement as a global product or generation theorem.

No repository files were edited.  This report itself is scratch evidence;
its SHA-256 is recorded after writing.
