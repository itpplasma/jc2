# JC2 dashboard

The unrestricted two-dimensional Jacobian Conjecture over C is **OPEN**. No
polynomial plane Keller counterexample has been found either - which is not a
claim that none exists. Nothing on `main` is a proof of JC2; presence of a note
promotes nothing.

This file is the only live dashboard. It is rewritten, never appended to: at
most one status line per lane in flight, and an ended chunk leaves none.
History belongs to git, to `docs/route-ledger.md` and to the packets.

## Orientation

1. **This file** - what is proved, what is open, what to do next.
2. `docs/route-ledger.md` - every route already tried, the control that killed
   each dead one, and the standing hostile controls a new argument must
   survive. Reopening a retired route means rerunning its control first.
3. `docs/literature.md` - DOI-verified bibliography, what each work does *not*
   give, the open applicability questions, the prior-art collisions paid for.
4. `docs/proof-graph.yaml` - dependency graph, node statuses, and the
   authoritative `blocked_inferences` list.
5. `AGENTS.md` - the working contract; `docs/target.md` - the terminal contract.
6. `docs/critical-review-20260917.md` - the current critical assessment: what to
   reopen, what is futile, what was never tried, and the working ansatz.

## Terminal target

For every `P,Q in C[x,y]` with `J(P,Q)=kappa in C*`, prove `(P,Q)` is a
polynomial automorphism and construct `A,B in C[U,V]` with

    A(P,Q)=x,  B(P,Q)=y,  P(A,B)=U,  Q(A,B)=V.

The alternative outcome is an explicit characteristic-zero polynomial Keller
pair with an independently verified collision or generic degree above one.

## What is proved, and at what scope

| Result | Scope | Status |
|---|---|---|
| U1 quadratic classification | every Keller pair with `P=A(x)y^2+B(x)y+C(x)`; `A` constant, `B^2-4AC` linear, all mates classified, all four inverse identities; unrestricted mate degree | AUTHOR-PROOF |
| U2 cubic classification | every `deg_y(P)=3` Keller pair is an automorphism; unrestricted mate degree | AUTHOR-PROOF |
| U5/C0 reduction to RNS | a degree-minimal nontriangular nondivisible hypothetical counterexample reduces by legal moves to the RNS equation below | INDEPENDENT-PASS |
| All-row RNS recurrence | `L_j=u a T_j'-(su-j)a'T_j=0` for `1<=j<N`, endpoint `r a^(r-1)L_N=kappa`; arbitrary coprime `r,s` | INDEPENDENT-PASS |
| Half-divisibility | `a^r \| p_1^2` at every root; for `r=2`, `a \| p_1` | INDEPENDENT-PASS |
| Constant-row classifier, two-edge coupling | endpoint ODE forces simple zeros and, using both edges, a monomial short edge | INDEPENDENT-PASS |
| Shared signed face | first signed forms are `H_E^r`, `H_E^s` in the original ring (principle classical, Lang 1991; native adapter proved here) | INDEPENDENT-PASS |
| Normal-cofactor rigidity | `J(U,V)` and `J(U+H^r,V+H^s)` are never both nonzero constants, so `J(U,V)` is always nonconstant | INDEPENDENT-PASS |
| Conductor identities | `Cnd(B,A)=H A`, `H=Res_z(DP,DQ)`; degree one iff `H` is a unit | INDEPENDENT-PASS |
| MC family exclusion | `P=yF(yL(xy))+D(x)` has no polynomial Keller mate, all multiplicities | AUTHOR-PROOF |
| Rational-mate classification | `P=x+f(x)y^d` has a rational mate iff `f=c(x-a)^(kd+1)`; explicit producer | AUTHOR-PROOF |
| Degree one => four identities | consumer: degree one gives all four identities | CONDITIONAL-REVIEWED |
| Slope-one RNS sector | no polynomial Keller solution, all multiplicities | INDEPENDENT-PASS |

**Open**, in dependency order: `RNS_RECTANGULAR_RESIDUAL` ->
`ORIGINAL_DEGREE_ONE` -> `INVERSE_THEOREM`. The arbitrary-rank last row and the
Poisson counterexample search are independent attempts at the same two nodes.

## Primary frontier - RNS and the one remaining bridge

After the reviewed U5 reduction a survivor must satisfy, in the original plane,

    H=x^u*y^v,  u,v>0,  u!=v,  1<r<s,  gcd(r,s)=1,  beta,kappa!=0,
    P=H^r+U,  Q=beta*H^s+V,

    H^(r-1) J(H, rV-beta*s*H^(s-r)U) + J(U,V) = kappa,

with `U,V` in the closed exponent rectangles minus only the northeast corners;
all edge and axis rows are retained. Excluding this closes the positive route;
one solution is a genuine nondivisible-degree counterexample.

**The survivor is numerically constrained** (`R18_LITERATURE_DEGREE_CONSTRAINTS`,
checked). `gcd = u+v` must be `>= 16`, composite and `!= 2p`, and
`max(r,s)(u+v) >= 125` unless `(deg P,deg Q)=(72,108)`, i.e.
`(u+v,r,s)=(36,2,3)`, the unique surviving shape below degree 125. Every
CAS-corpus parameter point dies for every `(r,s)`; `(32,48)` is not a possible
shape.
Heitmann 1990 is read: our `(u,v)` is his upper-right corner `(D,E)`, the
corrigendum touches only Theorem 2.5, and his corner list is submitted
*without proof* - a target list, not a constraint.

**The face is forced, not exceptional.** The shared signed face makes the first
mixed Newton face literally `C(X)^r`, so every nonzero root multiplicity is
divisible by `r` and the RNS shape reproduces itself at the next face. "Exclude
a repeated face" is therefore not a residual case, and no monotone invariant of
that shape can appear. Do not count the first-face simple-root exclusion as an
independent restriction; it is redundant given the shared face.

**The slope-one sector is closed** (`R17_SLOPE_ONE_SECTOR_CLOSED`,
independent-pass). On a Keller pair `dR = Q dP + kappa x dy`; on a normalized
fibre branch through a nonzero face root the exact differential has zero residue
while `Res(kappa x dy)` does not. Individual-place, and it **survives arbitrary
root multiplicity** - the first mechanism here that handles repeated faces. Its
boundary is exact: `Res(x dy) = -B[tau^{B-A}]X`, so `A>B` is vacuous, `A=B` is
the proved case, `A<B` leaves one later coefficient. `Res(x dy)` is invariant
under polynomial source automorphisms up to `J(Phi)`. Prior-art audit: not found
in 22 papers and five search passes; nearest hit Heitmann Lemma 2.1.

**Falsifiers a closing argument must survive** are collected in
`docs/route-ledger.md` section 3, now twelve of them: the rational bracket-one
control with finite poles, the polynomial-`Q` corrected-pole control, the
`D`-adic carry witness, the composite-approximate-root automorphism, and the
rest.

**The bridge** (`R17_NATIVE_TO_ORIGINAL_SUPPORT_BRIDGE`): turn native row and
endpoint data into a violation of the original support wedges of *both*
components at once - equivalently read the corrected endpoint vector as
original affine polar data, or prove `H=Res_z(DP,DQ)` is a unit. Three lanes
stopped exactly here from different directions.

**Stop test.** The route converges only if the next theorem consumes the
endpoint vector as original polar data, derives a simultaneous two-component
wedge violation, or proves the conductor unit from global hypotheses. If the
next two checkpoints again produce structure that a self-supplied control
neutralizes, record RNS as a normal form for the obstruction rather than a
proof method and look for a theorem about that normal form.

## Secondary frontiers

**Arbitrary-rank last row** (`ARBITRARY_DEGREE_LAST_ROW`). Generalize the
rank<=3 original-field connection and trace-dual denominator removal to
arbitrary rank. R17 adds the original-fibre determinant identities, the MC
family theorem and a falsifier of the criticality extension. Missing:
polynomiality does not force the index to be a unit - degree one again. Fund as
a sector-theorem factory.

**Poisson / Danielewski search** (`POISSON_BRACKET_ONE`). `{F,G}=1` on
`B_n=C[q,w,r]/(q^n r-w(w-1))` decodes to a plane counterexample. A long list of
families is excluded (`docs/route-ledger.md`); a survivor is two-sided of chart
degree >=3; none found. Keep bounded.

**Original-source residue and boundary** (`P1_*`, `P2_*`): interpretation only.


**Legacy H9/H10.** A fallback; contact-only, finite-row, scalar-different,
automatic-descent and finite-jet arguments are refuted as standalone closers.

## Review status

R14-C0, R15-C0 and R16-C0 are the referee waves; a label holds only at the
scope it names. Checkpoints 10-13 passed the R17 all-row identity, constant-row
classifier, two-edge short edge, half-divisibility, shared signed face,
normal-cofactor rigidity, lower-critical curve, conductor identities and the
slope-one closure. The late U1/U2 results have never had hostile review. Every
review here is a model review; no human referee has read this material.

## Exact next work

Owner: chris (controller).
Status (chris, 17 Sep 23:15): R20 wave - prior-art audit returned, the slope-one
residue closure is NOT FOUND in 22 papers and five search passes, nearest hit
Heitmann Lemma 2.1 (same mechanism, different form, global genus use). Two
workers were redirected mid-flight after review falsified their premises; four
still running. Follow-through below. Map: `research/r20/README.md`.

Ranked. Items 1 and 2 are single finite questions; do them first.

1. **Compute the TRUE highest canonical `D`-adic channel.** My earlier reading,
   that the top equation is `J(D,E_{s-1})=0`, is **refuted by carry**
   (`R19_DADIC_CARRY_FALSIFIER`): a total-degree comparison does not identify
   the top channel of the *reduced* expansion. So write
   `R = sum A_i D^i`, `S = sum E_j D^j` with every `deg_y` below `deg_y D`,
   reduce modulo `D` first, and only then read the highest coefficient - it
   mixes `J(D,E_{s-1})`, `J(R,D)`, `J(R,S)` and lower `E_j` through carries.
   The referee's Faber channels `c_m` are canonical scalars and may be the
   safer basis (`R19_FABER_CHANNEL_EQUIVALENCE`). Only after that channel is
   in hand does any centralizer or compositeness question become well posed -
   and note that the Kaliman transfer to compositeness is itself refuted
   (`R19_KALIMAN_TRANSFER_FALSIFIER`), surviving only under nondivisibility.
   The frame algebra is NOT by itself an RNS descent.
2. **Kill the `A<B` coefficient.** `Res_gamma(x dy)=0` on every branch, and
   `Res(x dy) = -B[tau^{B-A}]X`, closed slope one outright. For `A<B` it forces
   `[tau^{B-A}]X` to vanish - one later Puiseux coefficient, which the first
   signed face does not determine. `R17_RESIDUE_METHOD_BOUNDARY`.
3. **Count branches, not points.** Chau needs two BRANCHES at infinity of
   `{P=0}` with `Q -> infinity`; the leading form gives two POINTS, and several
   branches can lie over one. Compute the count and the pole behaviour from the
   edge towers. `R19_FIBRE_AT_INFINITY`.
4. **Build the dicritical component.** Chau forces `A_f` components to have
   parameterization degrees `(m r, m s)`, so a limit curve from a face of
   multiplicity `k` needs `r | k`. Construct it from a repeated signed face.
   `R19_DEGREE_RATIO_OBSTRUCTION`.
5. **Kaliman bridge.** Irreducible fibres are free but change degrees, so not
   yet compatible with the RNS normalization; they already bought constructive
   denominator removal (`R19_KALIMAN_DENOMINATOR_REMOVAL`) and item 1 needs
   them again. Prove the bridge or bound its cost.
6. **Follow-through, now queued.** Read GGV arXiv:1605.09430 in full - it
   restricts the LOWER SIDE of `H(P)` for a standard minimal pair and discards
   corners and infinite families of Heitmann's Theorem 2.25, so it both narrows
   our target list and is the likeliest published collision with the slope-one
   closure. Then Makar-Limanov arXiv:2106.06869, whose sharper geometric-degree
   estimate feeds `R19_EULER_ARITHMETIC` directly. Re-acquire
   `oka-1983-boundary.pdf`, a bad OCR scan. Confirm Lang's positive-slope
   equivalence in the primary text rather than the abstract.
7. **Standing.** Conductor is an interface; the CAS corpus is an oracle only;
   one bounded counterexample lane; no generic H9/H10; no new edge or row
   identities - refuted, and weight-homogeneous so they cannot separate
   instances at all (`AGENTS.md`, the uniformity filter).
8. **Unorthodox angles** are parked with verdicts and kill-experiments in
   `docs/unorthodox-ideas.md`: connectivity of the Keller variety, reconstructing
   a counterexample from its non-proper set, finite-field point counting, the
   Weyl-algebra transport, mixed Hodge structures on the fibres, tropicalizing
   the resultant, arithmetic degeneration over Spec Z, formalizing the decision
   procedure, cataloguing the published failures, Berkovich branches. Read it
   before proposing anything new; several were already considered and priced.

Before starting, read `docs/route-ledger.md` section 2 and the graph's
`blocked_inferences`; before citing a published statement check
`docs/literature-statements.yaml`, where Lang's equivalence records that this
target is not a sub-problem of JC2 but one of its equivalent forms.

## Promotion policy

Keep `PROVED-HERE`, `INDEPENDENT-PASS`, `AUTHOR-PROOF`, `EXACT-COMPUTATION`,
`CONDITIONAL`, `NEGATIVE-CONTROL/REFUTED` and `OPEN` separate. Promotion to
PROVED-HERE happens on `main` only, with a frozen candidate, a checker with an
independent oracle, and a written review by someone other than the author. No
completion percentage is maintained. Finite computation proves only the system
it computes.

## Branch and gate state

`main` carries every merged packet through R17. Live worker branches:
`r17-repeated-face-global-closer` and `r17-slope-one-support-wedge` (same head),
`r16-c0-terminal-referee`, `r17-rns-cas-union`. Branches idle beyond their
chunk are deleted after merge; the merged heads are in the git log, not here.

`python3 scripts/gate.py` exits 0 with fourteen frozen PASS entries, runs the
drift check and rebuilds the proof map. The 116 orphaned pre-R14 entries were
digest-verified and retired on 17 September, two having drifted
(`docs/route-ledger.md` section 4b). No stale worktrees remain.
