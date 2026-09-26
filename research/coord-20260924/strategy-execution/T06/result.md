# T06: subgroup normal form does not close the composite stabilizer

Base checked: `de4c2a107186eeec260021c83740fa3a409a2290`.

## MODE / RESULT

FALSIFY / OPEN. The marked-shear theorem added at this base settles one
high-shear subgroup, but it does not settle the full polynomial stabilizer.
An exact swap-conjugate shear is not a counterword: it fails the marked
valuation. No nonlinear composite counterword or full-stabilizer restriction
was obtained.

## CLAIM AND SCOPE

For the literal chart `t=xy, B=x^3y^2, E:B=1+ts, M_i:s=i+tw`, the new
`research/connector-20260924/marked-shear-normal-form/proof.md` is an
AUTHOR-PROOF pending independent review. It proves that the source
automorphism `(x,y) -> (x+h(y),y)`, for `h in y^N0 C[y]`, preserves the
displayed chart residues and specified finite jets. Its division step gives
a unique representative in each coset of this subgroup. It removes the
degree-at-least-N0 tail of the quotient of the x^(d-1) coefficient by
`d*a_d`.

This is a subgroup normal form, not a normal form over the full marked
stabilizer. It gives no rule for alternating Jung–van der Kulk factors whose
intermediate coordinate frames change the four markings. The proof itself
leaves alternating normalization and composite-gcd descent unresolved.

The separate S18 review bytes are present. At their exact scope, they classify
the affine stabilizer as `(x+b*y,y)`; they explicitly do not classify
nonlinear polynomial automorphisms. These affine elements and the high
shears are all upper shears, so their compositions remain in that subgroup.
The affine swap fails the ordered E-valuation.

## EXACT ORACLE

`oracle.py` uses direct substitutions into D0, E, M0, and M1 and exact
t-adic orders. It checks inverse composition and a full-J example, then
checks N=1,2,5. A separate support-only polynomial has capacity 1 before
a degree-6 shear and 0 after it; this is not a Keller source. The output was:

| N | E order of s'-s | M0,M1 orders of w'-w |
|---:|---:|---:|
| 1 | 4 | 3, 3 |
| 2 | 7 | 6, 6 |
| 5 | 16 | 15, 15 |

These agree with 3N+1 and 3N. The swap sends
`(v_E(x),v_E(y))=(-2,3)` to `(3,-2)`. Its conjugate of `(x+y^N,y)` is
`(x,y+x^N)`, for which `v_E(y+x^N)=-2N`; it therefore does not preserve E.
The checked polynomial pair is an automorphism and is only a composition
calibration, not a split Keller source. This finite check is falsification
evidence, not a completeness result.

## CAPACITY TRANSPORT

The subgroup normal form does not automatically preserve the strict
capacity hypothesis used by the S16 polar consumer. For
`T_h=T(x+h(y),y)` with `h(0)=0`, direct support bookkeeping gives the exact
identity:

`C(T_h)=n_plus(T)-n_minus(T_h)-deg(T(x,0))-deg_y(T(h(y),y))`,

where `n_plus(T_h)=n_plus(T)` and `deg(T_h(x,0))=deg(T(x,0))`. Thus
capacity can be transported for a specific normalizing h, but it must be
computed from the transformed support; it is not an orbit invariant.

For a single sufficiently high shear of degree H>deg_y(T), with
d=deg_x(T)>0 and r=deg(p_d(y)), the exact specialization is

`n_minus(T_h)=-dH-r`, `deg(T_h(0,y))=dH+r`, and
`C(T_h)=n_plus(T)-deg(T(x,0))=C(T)+n_minus(T)+deg(T(0,y))`.

The last correction is nonpositive because the y-axis support is part of
the full support. For an actual split source, the reviewed positive-prime
capacity identity still gives `C(P_h)>=4`, since the two marked primes and
their positive t-orders survive. It does not give `C(P_h)>4`. S16 requires
both `W(P_h)<=11` and `C(P_h)>4`; neither follows from the subgroup normal
form. The exact capacity for a chosen normalizing h must be checked from
both complete output supports.

## EVIDENCE AND SOURCE PIN

- S14 and S16 were read at the strategy-round freeze
  `0993a6938316401812e1a04fd3f74966e276080c`; their scopes are listed in
  `research/coord-20260924/strategy-round/source-index.md`. S16's reviewed
  negative-sector consumer requires the entire-width and strict-capacity
  hypotheses above.
- S17's exact conditional shear theorem and separate Luna review are pinned
  by its freeze: candidate-patch SHA-256
  `2b1215ab5b66f6495878c771623ece45e2e9937b9c7a25fe151d870a486b1737`.
  Its reviewed packet also has the exact checker and stored output.
- S18's review is used only at its stated affine/orbit scope. Its review
  names candidate-patch SHA-256
  `4e540b04ae05a0ffb7c94acc7451eb4d5fefb5e03c27f2949011de9831c42ed1`;
  the separate review-file SHA-256 is
  `e3566faa199dbb0ad565594a85b71bbf524548ecad7aff58792fd021c2757951`.
- The new unreviewed proof's SHA-256 at this base is
  `604d7458464c9153faccfdf975bd80f1d80b74c9e517991b41db908f552224ec`.
  It contains an embedded SymPy replay but no separate checker or output
  file. `oracle.py` is a separate exact finite replay run under
  `timeout 120`; it exits zero. The capacity control is support-only. Its
  SHA-256 is
  `93417529f5fbecda479e6092d6417ae63bcad39ff84c10230035ff8721b7992c`.

## FIRST GAP

The first unsupported bridge is from a subgroup coset normal form to a
statement about every polynomial automorphism preserving the ordered
D0/E/M0/M1 valuations and residue parameters. A nonlinear conjugate could
leave the markings at intermediate factors and restore them in the
composite. The swap control only excludes that particular conjugate; it
does not exclude all such words.

## SURVIVING CONDITIONAL SUFFIX

If an actual split Keller source exists, every high-tail shear preserves
its full J, fixed target, finite-normalizer identification over that target,
and the selected prime markings at the displayed charts. The reviewed
capacity identity still gives `C(P_h)>=4`. The subgroup coefficient normal
form is available after choosing its jet cutoff.

## NON-CLAIMS

No full composite stabilizer classification, nonlinear counterword, reduced
width bound, strict-capacity transport, actual split Keller source, row-8c
exclusion, or JC2 proof/counterexample is established.

## NEXT DISTINCT ACTION

Find or rule out a nonlinear reduced word in source automorphisms whose
composite fixes all four marked valuations and residue parameters. The
first useful theorem would show that every such composite belongs to the
upper-shear subgroup, or provide one exact counterword. Then test its action
on both complete output supports and the strict S16 capacity margin.
