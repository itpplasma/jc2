# Independent audit: H_C paired-affine-carrier augmentation

Date: 2026-09-21. Review mode: clean-room exact replay and source-adapter
audit. No candidate, PLAN, proof-graph, or route-ledger file was edited.

## Frozen inputs

The shared checkout was on `main` at

```text
373150500162856733f217bf215f7583f6412998
```

The worker packet is untracked in that checkout. The following hashes were
read before this review's files were added:

```text
research/numerics-20260921/hc-carrier/README.md
b803c267ec899f43c7d8c8623700a87d4e6e029bfde431143319ad87b3e2a25e
research/numerics-20260921/hc-carrier/passport.json
3b1a779c423a4f002cd2f2501525ee5437ad2cb3109e368fa020aa03c2093fff
research/numerics-20260921/hc-carrier/receipt.json
510ea7c95c32b7d7518da3add64f1daa64bdf3b22163c3c9edbe71304bda6a88
research/numerics-20260921/hc-carrier/check_pairing.py
c7de9c1adbd85c46ad3876b3e7ffdf4691906c11b606ad42a6b3d4e19dc41385
research/numerics-20260921/hc-carrier/independent_oracle.py
1d9e605f4e68cfc21c3815603bb1647848e5d46f24cf39d0643b978b0b539209
research/numerics-20260921/hc-carrier/requirements.txt
25f9f1fb1988b230147a1d3092d34e09c069eb7a6c6d6df46b3973b9f2d36efc
```

The fixed base passport receipt and its prior independent review were frozen
as follows:

```text
research/numerics-20260921/hc-cycle-joint/receipt.json
8a950c40f8af3469449b838f5a4ec2ef80c0dadf52b2000fc7dec4d32cf4b420
research/numerics-20260921/hc-cycle-joint/review-independent-20260921-293d91bc/review.md
4e1371e32fc9a322e640f4cd2050d236982590b7635044c25f18b6c7cce81f69
research/numerics-20260921/hc-cycle-joint/review-independent-20260921-293d91bc/independent_oracle.py
af5169316305bf6dfaa73e6f3910595b92b97f12ceb0fb955b974deded59eb5e
```

For orientation, the live control files read for this audit had hashes:

```text
AGENTS.md                        2172d1cc91c0e903932c67d24385c9f6d06d118fa23181242a4e0a635a2ef381
PLAN.md                          982efc97fa66d02079a02d32fd9f33bb87535977a46afdbb2871af8920f32ceb
docs/agent/research-workflow.md 71b34aae7952628cde98b0925cd2cfa0ec1326e3fedd23d70c7ee45b8b725ecd
docs/proof-graph.yaml            ea40b8cdd14738596382b5992f221b208e2b5df21fb58ab3c11556a45bd41381
docs/route-ledger.md             bc327c0340b64e2fcc4de193eaff4e20d638bc1b6f2476aff36759be34a69ea5
```

The source receipt hash is the reviewed passport pin. The current source
README is not used as a mathematical premise; its text changed after the
earlier review, while the receipt and earlier clean-room review remain the
frozen finite source.

## Verdict

**REPAIR.** The literal affine arrangement and fixed finite passport are
correctly checked. The terminology and consumer boundary need one precise
scope repair: this is an explicit affine \(A^2\) arrangement datum, not an
actual source-faithful H_C carrier datum attached to the degree-seven passport.

### Reviewed scope

1. Reconstruct the four affine lines, their \(A^1\) normalizations, the paired
   affine intersection matrix \(M\), all claimed transverse points, and the
   same-family controls.
2. Reconstruct the fixed \(\mu=7,r=0\) passport, including permutations,
   commutators, joint orbit, retained sets, and leak.
3. Replay the equation, label, and retained-label mutations.
4. Audit whether the added matrix is coupled to the passport's based
   complement words or monodromy action.

### First bad bridge

The first unsupported implication is

```text
explicit affine lines C with M(C)=I_2
  + an independently supplied finite passport Pi
  => C is an actual carrier for Pi, so M constrains Pi's monodromy/leak.
```

The packet contains no map from the four Γ labels to
\(a_1,b_1,a_2,b_2\), no based connector paths, no complement words or
van Kampen relation, no degree-seven finite normalization, and no source map
whose retained sheets are \(A_1=\{6\}\), \(A_2=\{5\}\). The two singleton
retained labels are therefore assigned after the fact. The affine matrix is
real, but it is independent of the permutation shadow.

## Clean-room replay

The reviewer oracle in this directory imports no packet module and uses only
the Python standard library. It was run with:

```text
python3 -B research/numerics-20260921/hc-carrier/review-independent-20260921-hc-audit/independent_oracle.py
```

Environment: Python 3.14.6. The author checker was also rerun with `uv`
0.11.25 and SymPy 1.14.0:

```text
uv run --with 'sympy==1.14.0' python research/numerics-20260921/hc-carrier/check_pairing.py
python3 -B research/numerics-20260921/hc-carrier/independent_oracle.py
```

The author output has result digest
`6480d17cbce5762ef224044c7bde14e9828ce3792fef70524500f8b81b46a409`; the
packet clean-room output has digest
`04ba9dbe216c2375447d6beee3d5f5ae25fd83466c34475e9d812f748b7707b6`; and the
reviewer's independent replay has digest
`5edaf1b04ab947c6b05530c2eb511a446386ecc4f4faef2f93fcc699350a7764`.
All three report \(M=I_2\), \(\mu=7\), \(r=0\), and leak \(1\).

## Carrier reconstruction

Write a line as \(Ax+By+C=0\). The four equations are

```text
Gamma_(1,1): y=0       Gamma_(1,2): x=0
Gamma_(2,1): x=1       Gamma_(2,2): y=1.
```

Their explicit \(A^1\) parametrizations are respectively

```text
t -> (t,0),   t -> (0,t),   t -> (1,t),   t -> (t,1).
```

Thus each displayed curve is smooth, reduced, and has an \(A^1\)
normalization. For two affine lines the determinant

```text
J_lines = A_1 B_2 - A_2 B_1
```

is nonzero exactly at a unique affine intersection, and its absolute value is
the local intersection multiplicity in this case. The cross-family results
are

```text
M_kl = I_A2(Gamma_(1,k), Gamma_(2,l)) = [[1,0],[0,1]],

(1,1): (x,y)=(1,0),  J_lines=-1,
(2,2): (x,y)=(0,1),  J_lines=+1.
```

The zero entries are genuinely absent from \(A^2\), not missed finite roots.
The same-family intersections, which the packet calls incidental controls,
are also simple and transverse:

```text
Gamma_(1,1) intersect Gamma_(1,2) = (0,0),  J_lines=-1,
Gamma_(2,1) intersect Gamma_(2,2) = (1,1),  J_lines=+1.
```

There is a relevant boundary limitation. After projective completion, the
zero cross-family entries meet at infinity:

```text
(Gamma_(1,1),Gamma_(2,2)): [1:0:0],
(Gamma_(1,2),Gamma_(2,1)): [0:1:0].
```

Consequently \(M\) is exactly an **affine** intersection matrix. It is not a
full projective/source-boundary incidence record. A source-faithful carrier
adapter must retain these infinity points and their branches, or prove why
they are irrelevant in the chosen compactification.

## Passport reconstruction

From the frozen JSON, independently recomputing complements in
\(\{0,\ldots,6\}\) gives

```text
mu=7, r=0, n=1,
E1={0},       E2={1,2,3,4,5},       A1={6},
E1'={2},      E2'={0,1,3,4,6},      A2={5},
leak = n - |A1 intersect A2| = 1 > 0 = r.
```

The ledger and signed-incidence checks are exact:

```text
sum(p1)+sum(p2)+r = 1+5+0 = 6 = mu-1,
n = 1+r,
1 in {signed sums of (1)},
1 in {signed sums of (1,4)}.
```

The four permutations are bijections with cycle types

```text
a1, a2: (1,1,1,1,1,1,1),
b1, b2: (1,1,1,4).
```

Direct composition gives \([a_1,b_1]=[a_2,b_2]=1\). The union of the two
four-cycle supports is connected through sheet 4, so the orbit of all four
permutations is all seven sheets. Thus the fixed finite passport itself is
reconstructed, not inferred from the stored leak field.

## Mutations

The clean-room replay independently confirms all three hostile controls:

1. Replacing the second-family equations by \(x=1,x=2\) gives
   `[[1,1],[0,0]]`, not \(I_2\).
2. Swapping the second-family labels gives the anti-diagonal
   `[[0,1],[1,0]]`, not the prescribed pairing.
3. Replacing \(A_2\) by \(A_1\) gives leak \(0\), so it is no longer the frozen
   passport hit.

These controls validate the literal matrix/passport implementation. They do
not test the missing source-to-monodromy adapter.

## Coupling audit and strongest exact result

At the literal data level the strongest valid statement is:

> There exists an explicit four-line arrangement in \(A^2_{\mathbb C}\) with
> \(A^1\) components, transverse paired affine matrix \(I_2\), and the listed
> transverse same-family controls; independently, the frozen finite passport
> satisfies all encoded ledger, commutator, transitivity, signed-incidence,
> and retained-set conditions while having \(A_1\cap A_2=\varnothing\) and
> leak \(1>r=0\).

Equivalently, the conjunction of the finite passport conditions with the
existence of an **unattached** affine arrangement having \(M=I_2\) does not
force `leak <= r`. This is an exact countercontrol to the isolated numerical
implication. It is not an actual degree-seven finite normalization, an actual
Keller map, a coupled curve complement, a source Euler/defect realization, or
a JC2 counterexample.

The arrangement's equations constrain its own line labels only. Since no
representation of its based complement group into the displayed \(S_7\) action
is supplied, they cannot constrain the passport permutations. In particular,
the same-family crossings and the two omitted infinity intersections cannot be
silently discarded when one later claims a common complement frame.

Therefore the packet **does not advance the missing adapter**. It gives a
useful falsification of “the paired affine matrix alone kills the finite
passport,” but its source-faithful content is a precise restatement of the
missing coupling condition. The phrase “actual-carrier datum” is defensible
only in the weak sense “an actual arrangement in the affine source plane.”
For the H_C consumer it should be repaired to “explicit affine arrangement
datum” or “uncoupled affine carrier control.”

## Replacement and next admissible datum

No new proof bridge is available from this packet. The exact repair is a
scope/nomenclature repair, not a theorem promotion: retain the matrix and the
finite countercontrol, but do not call it a source-faithful carrier of the
passport.

The smallest admissible next datum is a **source-derived complete based
complement word** for these labelled curves, together with the map of each
labelled meridian (including same-family and infinity events) to the displayed
\(S_7\) permutations. Equivalently, provide a single finite normalization and
source map of degree 7 whose carrier equations, retained labels, connector
paths, all boundary/infinity incidences, and monodromy representation produce
the passport in one frame. Merely assigning \(A_1,A_2\) or the four
permutations after constructing the lines is not sufficient.

## Audit output

```text
VERDICT: REPAIR
REVIEWED SCOPE: literal affine arrangement, fixed finite passport, mutations,
                and source-to-monodromy coupling claim
FIRST BAD BRIDGE: unlinked affine arrangement + finite passport => one
                   source-faithful H_C carrier/monodromy datum
EVIDENCE: clean-room exact replay; M=I2; transverse points and controls pass;
          no normalization, connectors, complement words, or coupling map
REPLACEMENT ARGUMENT: none; narrow the label to an uncoupled affine control
CONDITIONAL SUFFIX THAT SURVIVES: all displayed affine and finite-passport
                                  computations, including leak=1>r
UNNECESSARY DEPENDENCIES: SymPy and the prior search enumeration are not
                          needed for the fixed replay; no source theorem follows
NON-CLAIMS: no Keller map, degree-seven normalization, coupled complement,
            H_C exclusion, JC2 proof, or JC2 counterexample
REOPENING CONDITION: a source-derived based complement word or equivalent
                     degree-seven normalization/monodromy adapter with all
                     infinity data and retained labels
```

No promotion, commit, or authoritative status change is claimed.
