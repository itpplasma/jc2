# Independent W12 mechanism audit: R1 straight-arm

2026-09-21. Fresh review of the author packet
`R1-straight-arm/` at frozen source revision `89ac5e079c1633a4a70150f39694b52d54e2c4f7`.
The checkout subsequently advanced to `8037da93d26272159931f4acec7217f89bbd418d`;
the packet blobs below are unchanged between those revisions.  Only this new
review directory was written.  Existing dirty files in `scripts/` and the
unrelated untracked research file were not touched.

## Verdict

**VERDICT: FAIL WITH SCOPE** for the packet's universal producer implications;
the exact countercontrols pass, and the chamber rule is a sound conditional
topological lemma, but the finite chamber computations are numerical evidence,
not an exact all-curve theorem.  The nine-type closure is a valid clean-member
certificate conditional on W2 Theorem T, which remains author-level.

Component verdicts:

| component | verdict | scope |
| --- | --- | --- |
| N37/N49 dirty straight-arm bases | PASS | Direct braid replay plus independent FGA index test. |
| N411s2 dirty far chamber | PASS-WITH-SCOPE | Frozen braid data plus independent FGA; wedge geometry independently reconstructed. A fresh Sirocco run reached the same critical-value/margin data but aborted before writing a braid. |
| Theorem C topological wall rule | PASS-WITH-SCOPE | The isotopy/Hurwitz argument is correct with labelled critical values and full transport braid retained; block perturbation and marked source adapter remain conditional standard inputs. |
| `chambers.py` “complete exact enumeration” | FAIL WITH SCOPE | It uses rounded floating critical values, `TOL=1e-7`, and a finite radius with no separation/error certificate. Treat its chamber totals as discovery/evidence, not exact proof. |
| N310s5 `(3,10)` member | PASS | Exact polynomial membership and clean chain were independently replayed; FGA gives index one. |
| all of `U_(3,10)` / nine-type closure | CONDITIONAL | Follows only through W2 Theorem T and W1 5.2--5.3 at their stated author/review scopes. |

## Frozen inputs

The packet worktree was clean at review time. Relevant Git blob ids are:

```text
README.md                         8b1007232a9d15e348f2c99c72a9434925bae988
01-target-and-bridge.md           4aa0e2ed77853ee306a5bcffdb869ab53586f83f
02-result.md                      0964716d4f08529cef4f62f42d648374499b8bc5
receipt.txt                       1e5f5a33fbb3d3586fcd163ff2563d0069a443d0
sa_basis.sage                     6721dc1a952ada7b5541947b87298f1c14eb4299
sa_chain.py                       1dab207490090e44fcb98ef6d026a88a468c3ac7
chambers.py                       35c5fbdc8f38ee3c11f986df1f5e2f01185f5ed5
validate_transport.sage           df19973626bee5cbc7aa016a2e26ee2e62b729b5
fga_replay.py                     a892f623e525bad4070cda51e19dca98555d237f
data/N37_dirtyA_words.py          13545af2d01e2ba45bce67ac2b72a58b5c65bc99
data/N49_dirtyA_words.py          30d77080b9f55cdcde59d054922d3c605a7d58c6
data/N411s2_wedgefar_words.py     3c55394a3380db6dc2e9ee448e5c0e4ebc249f80
data/N310s5_lean_in_words.py      31397ab747aee5ad20afb6ad51dcdb6a85edccfa
data/N411s2_crit.json              d25927e2653150eb0fb6b32c700c662c0e945e35
data/N310s5_crit.json              11164711a3cce8030e7842374b9531764cba20d0

R1-clean-chain/02-result.md       bcbb119abed58b70f4a4e16678a48406e4de4077
R1-clean-chain/chain.py            ddae5529ec2c103e39b4fbdc9f199a80ec1f6fbe
R1-clean-chain/freegrp.py          48fddf7712a1f167e0f1c00cb356e8b18680c929
R1-clean-chain/check_generic.py    c82872a57b8874595c03bf307b7eb0d0d49f0aa8
```

The review-side oracle is `independent_oracle.py`; its Git blob id after this
write is recorded by the coordinator when integrating the packet.

## 1. Dirty straight-arm controls

I regenerated N37 and N49 in fresh temporary directories with the packet's
`sa_basis.sage`, using the exact displayed polynomial maps and Gaussian-rational
base values.  For each regenerated record, every field other than the cosmetic
`name`/`x0` string matched the frozen `*_words.py` record: critical values,
spacing, margin, epsilon, braid words, local pieces, exponent sums, and the
total-braid conjugacy flag.  This is a replay of the same Sirocco generator, not
an independent braid implementation; the independent check is the FGA replay
below.

The exact membership checks also return `member of U_(n,s) = True` for N37
`(3,7)`, N49 `(4,9)`, and N411s2 `(4,11)`.  The resulting chain/FGA checks are:

```text
N37_dirtyA       j0=1,3  chain=None  FGA rank=3  FGA index=infinity
N49_dirtyA       j0=1,4  chain=None  FGA rank=4  FGA index=infinity
N411s2_wedgefar  j0=1,4  chain=None  FGA rank=4  FGA index=infinity
N37_far          j0=1,3  chain=1     FGA rank=3  FGA index=1
N49_far          j0=1,4  chain=1     FGA rank=4  FGA index=1
N310s5_lean_in   j0=1,3  chain=1     FGA rank=3  FGA index=1
```

The FGA run used the Sage-bundled GAP 4.14 interface and the independent
`fga` package; it did not use the packet's generated `fga_replay.g` file.  The
full four-tag replay, together with the wedge and `(3,10)` checks, is in the
review-side oracle and passes.

For N37 the independent slope extraction gives the two cusp slopes
`(1,-2),(1,1)`, determinant `3`; the far control has determinant `1`.  Thus
the dirty result is not a stale finite-index convention: the chain subgroup is
proper of infinite index, while the nearby clean control is index one.  This
refutes the universal STRAIGHT-ARM statement exactly at its base-value
quantifier.  It does not refute the existence of another clean basis.

## 2. The unbounded N411s2 far chamber

The frozen critical-value JSON was regenerated independently from the displayed
N411s2 polynomial by `crit_values.sage`; all 15 values and cusp/node labels
match.  Direct Sirocco transport at `2000+5i` then failed in this environment
with repeated `libsirocco could not guarantee one step` errors before a braid
record was written.  I therefore do not claim a second braid computation for
this large example.  The frozen record is nevertheless independently checked
at the subgroup level by FGA, and its geometry is independently certified as
follows.

For `x_0=2000+5i`, over all ordered critical-value pairs:

```text
minimum distance of a critical value to another straight arm = 0.0049376446621
minimum critical-value spacing                          = 0.195702185883
margin/spacing                                         = 0.0252304011823
wall-ray intersections with Im(z)=5 and Re(z)>=2000    = none
upper wedge slope from the rightmost real node          = 0.00483361542636
```

The point satisfies `0 < 5 < 0.00483361542636*(2000-496.2407515770675)`.
The horizontal path `2000+t+5i`, `t>=0`, meets no wall ray, so it lies in an
unbounded component of the wall complement.  FGA then gives infinite index for
both endpoint base sheets.  This is enough to refute FAR-ARM, subject only to
the frozen braid record being accepted as the source of the local factors; it
does not rely on a label-only permutation calculation.

## 3. Theorem C and pure-braid direction

The topological mechanism survives the hostile controls in the following
scope.  In a chamber, the labelled star of straight arms is an isotopy of
embedded stars relative to its critical-value tips.  Isotopy extension gives a
change of geometric basis; the fibre transport is the full braid `tau`, and
the local factors/cluster data are carried by the induced Artin automorphism.
At a wall, the arm to the nearer critical value is fixed while the farther
arm sweeps across it.  Preserving the large-boundary product forces the
directional Hurwitz move, so the farther factor is conjugated by the nearer
one.  Perturbing a collinear block and composing adjacent moves gives the
block reversal.  This retains pure braids and the actual direction; it never
replaces the braid by its permutation.

Fresh exact validations give:

```text
T34_colA -> T34_colB, move 0:+1:  B = tau^-1 A tau
T34_colA -> T34_colB, move 0:-1:  no conjugation relation
T34_far -> T34_in, no wall move:   B = tau^-1 A tau
N38s1_col_0, four prescribed moves: B = tau^-1 A tau
```

The wrong direction is therefore a real failure, not a convention choice.  A
fresh `chambers.py` run reaches all 43 N37 chambers and reports 41 clean and 2
dirty; every sampled independent Sirocco basis agrees with the walk's chain
profile.  This supports Theorem C and the N37 mechanism.

The exact scope boundary is important.  `chambers.py` stores critical values as
double-precision floats, rounds line parameters to nine decimals, uses
`TOL=1e-7`, and takes a finite sampling radius `3*max(|c_i|)+3`.  It has no
root-separation or arrangement-vertex bound proving that every face/chamber is
represented.  Redundant BFS edges compare only chain-index profiles, not full
factorizations.  Consequently the reported totals (and the claim “complete
exact chamber enumeration”) are evidence for the displayed members, not a
universal exact theorem.  An exact per-curve promotion needs algebraic critical
values or certified interval separation, plus a proof that the chosen radius
contains all finite arrangement vertices.

The topological Theorem C itself is not the source adapter.  The reviewed W1
tube review (`344af172`) gives 5.2--5.3 PASS-WITH-SCOPE for finite
`x`-projection, full ZvK relators, and tube paths that are lifts of products of
geometric-basis loops; its re-rooting lemma 3.3 is separately failed with
scope and is not needed by 5.2.  Generic `U_(n,s)` members satisfy the finite
projection/no-fold hypotheses, so a clean fibre chain can feed that adapter.
The adapter produces actual tube-whiskered groups in the original source
action; it is not a claim that a target-only braid model realizes a Keller
source.  This distinction should remain explicit in any promotion.

## 4. One representative nine-type closure: N310s5

For

```text
p=t^3-t^2+t,
q=540t^10-40t^9+360t^8+540t^7+180t^6+864t^5
  -945t^4+1980t^3-1350t^2+1080t,
x0=127/1000 + i/125,
```

an independent exact SymPy reconstruction gives `gcd(3,10)=1`, no-fold,
U1, U2, U3 and U4 all true.  Fresh Sirocco regeneration matches all stored
critical values, braid words, pieces, exponent sums and total-braid conjugacy
fields.  The chain subgroup has rank 3 and FGA index 1 for each base sheet.
This is a valid clean-member certificate for the literal `(3,10)` member.

It does not by itself prove all of `U_(3,10)`.  That suffix is exactly W2
Theorem T: path-connected transport in the generic stratum, with a fixed
far base and the marked fibre/action carried along the path.  The theorem is
still author-level; its hypotheses and the W1 tube adapter must be retained as
dependencies.  The same logic applies to the other eight listed types, but no
new universal statement follows from the finite clean-member runs.

There is also a precise base-point adapter to repair in Theorem T before this
corollary can be promoted.  The proof chooses a new `x_0` outside all critical
values along the parameter path, whereas the displayed clean N310 member is
certified at `127/1000+i/125` (inside the critical-value hull).  It does not
show that the known clean basis can be transported to that newly chosen far
base without crossing an x-plane wall, and cleanliness is explicitly not
wall-invariant.  A repair must either formulate the theorem at the given
basepoint and choose a parameter path avoiding its discriminant incidence, or
prove a joint marked path in parameter/basepoint space from the certified
basis to the far-base construction.  The parameter path alone is not such an
adapter.

## 5. Surviving producers and non-claims

* **EXISTS-CHAMBER** — “every generic no-fold curve has at least one clean
  straight-arm chamber” is the strongest surviving mechanism-level candidate.
  It is observed for the 31 curves in W2 plus this packet, but no proof or
  all-degree source adapter is present.  It is not a promoted producer.
* **CUSP-ARM** — all 200 classified cusp-adjacent chambers in the ten
  enumerated curves are clean; N411s2 and N413s8 were not classified in that
  adjacency run.  The short-cusp intuition is plausible, but no wall or
  source argument proves it.  This is an open producer target, not a theorem.
* **FAR-ARM** is false by N411s2 at `2000+5i`; STRAIGHT-ARM is false already
  for N37 and N49.  “Far” cannot replace the missing existential argument.
* The exact consumer remains: one clean member plus W2 Theorem T, then W1
  5.2--5.3 and the reviewed source consumer.  No statement here closes the
  residual ONE-PER-TYPE, non-generic strata, fold class, or JC2.

## Required repair / reopening condition

Retire STRAIGHT-ARM and FAR-ARM as universal assignments.  Keep Theorem C as
`PASS-WITH-SCOPE` with the full braid and wall direction explicit.  Promote a
per-curve chamber result only after certified arrangement separation, or cite
it as numerical evidence.  To promote EXISTS-CHAMBER or CUSP-ARM, supply a
source-faithful all-degree proof that survives the N37 node--cusp sign control
and the N411 unbounded-wedge control, then compose it with the reviewed W1
tube adapter and W2 transport theorem.

## Output contract

```text
VERDICT: FAIL WITH SCOPE
REVIEWED SCOPE: dirty countercontrols; N411 wedge; Theorem C mechanism;
                 N310 representative clean member
FIRST BAD BRIDGE: numerical chamber totals called exact, and any universal
                  EXISTS-CHAMBER/CUSP-ARM conclusion
EVIDENCE: independent_oracle.py PASS; fresh N37/N49/N310 braid replays;
          exact wall-direction validations; independent GAP/FGA indices
REPLACEMENT ARGUMENT: use Theorem C only as a conditional labelled-braid
                      lemma and keep per-curve computations evidence until
                      certified separation is supplied
CONDITIONAL SUFFIX THAT SURVIVES: one clean member -> W2 Theorem T -> W1
                                  tube/source consumer at their scopes
UNNECESSARY DEPENDENCIES: W1 re-rooting lemma 3.3 is not needed for 5.2;
                          pure-braid permutations alone are insufficient
NON-CLAIMS: no universal chamber producer; no FAR-ARM; no JC2 conclusion
REOPENING CONDITION: certified arrangement geometry plus an all-degree
                     source-faithful proof of EXISTS-CHAMBER or CUSP-ARM
```
