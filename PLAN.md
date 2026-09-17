# JC2 dashboard

The unrestricted two-dimensional Jacobian Conjecture over C is **OPEN**. No
polynomial plane Keller counterexample exists either. Nothing on `main` is a
proof of JC2; presence of a note promotes nothing.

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
checked). `deg P=r(u+v)`, `deg Q=s(u+v)`, `gcd = u+v`, so the published bounds
give `u+v >= 16`, composite, `!= 2p`, and `max(r,s)(u+v) >= 125` unless
`(deg P,deg Q)=(72,108)`. Sources read in the primary text; compositeness is
Abhyankar et al 1994 Thm 3.6 and is per-pair, not about the minimum.
Consequences: every CAS-corpus parameter point is excluded for every `(r,s)`;
`(32,48)` is not a possible counterexample shape; `(72,108)` is the unique
surviving shape below max degree 125 and is exactly `(u+v,r,s)=(36,2,3)`.
Heitmann 1990 is now read: our `(u,v)` **is** his upper-right corner `(D,E)`
and `(r,s)=(p,q)`, the 1993 corrigendum touches only his Theorem 2.5, and the
gcd bound needs no minimality bridge. But his corner-to-`(p,q)` list is
submitted *without proof* from a computer search, so the parameter space does
not collapse; it survives as a ranked target list.

**The face is forced, not exceptional.** The shared signed face makes the first
mixed Newton face literally `C(X)^r`, so every nonzero root multiplicity is
divisible by `r` and the RNS shape reproduces itself at the next face. "Exclude
a repeated face" is therefore not a residual case, and no monotone invariant of
that shape can appear. Do not count the first-face simple-root exclusion as an
independent restriction; it is redundant given the shared face.

**The slope-one sector is closed** (`R17_SLOPE_ONE_SECTOR_CLOSED`,
independent-pass). On a Keller pair `dR = Q dP + kappa x dy` with `R` and
`A_F` explicit integrals; on a normalized fibre branch through a nonzero face
root the exact differential has zero residue while `Res(kappa x dy)` does not.
It is individual-place and **survives arbitrary root multiplicity** - the first
mechanism here that handles repeated faces instead of avoiding them. The method
has an exact boundary: for `x = tau^A X`, `y = tau^-B`,
`Res(x dy) = -B [tau^{B-A}] X`, so `A>B` is vacuous, `A=B` is the proved case,
and `A<B` forces a later coefficient of `X` to vanish - the named next target.
`Res(x dy)` is also invariant under every polynomial source automorphism up to
the factor `J(Phi)`, so no hidden source change can manufacture it.

**Two falsifiers define what a closing argument must use.**

1. Rational, all-index: `C=x(1+xy)`, `Z=y/(1+xy)`, `P=C^r`,
   `Q=C^s+Z/(r C^(r-1))` - exact bracket one, monomial boundary roots, every
   edge tower integrable, and genuine finite poles. Any edge-only or row-only
   closure dies here.
2. Polynomial-`Q`: `H=y^2(xy-alpha)`, `P=H^2+1/y`, `Q=H^3+(3/2)y(xy-alpha)`,
   `J=3/2`, all lower corrected channels vanishing, `T_10=-3/[8(z-alpha)]`. So
   "corrected pole implies original pole" is dead; the only failing hypothesis
   is polynomiality of `P`, by one chart monomial against `i<=rd+j`.

**The bridge** (`R17_NATIVE_TO_ORIGINAL_SUPPORT_BRIDGE`): turn native row and
endpoint data into a violation of the original polynomial support wedges of
*both* components at once - equivalently, read the corrected endpoint vector
`W(alpha)-W(beta)=-kappa(alpha-beta)/(rd)` as original affine polar data, or
prove `H=Res_z(DP,DQ)` is a unit. The RNS solver, the log-chart closer and the
conductor lane each stopped exactly here, from different directions.

**Stop test.** The route converges only if the next theorem consumes the
endpoint vector as original polar data, derives a simultaneous two-component
wedge violation, or proves the conductor unit from global hypotheses. If the
next two checkpoints again produce structure that a self-supplied control
neutralizes, record RNS as a normal form for the obstruction rather than a
proof method and look for a theorem about that normal form.

## Secondary frontiers

**Arbitrary-rank last row** (`ARBITRARY_DEGREE_LAST_ROW`). Generalize the
rank<=3 original-field connection, trace-dual denominator removal and
highest-`p` termination to arbitrary rank. R17 adds the original-fibre
determinant identities, the MC family theorem and a falsifier of the
criticality extension. Missing: polynomiality does not force the index to be a
unit - which is degree one again, so fund this as a sector-theorem factory.

**Poisson / Danielewski search** (`POISSON_BRACKET_ONE`). For even `n`,
`B_n=C[q,w,r]/(q^n r-w(w-1))` with a decoder: `{F,G}=1` gives `J=1` and a
collision.
Excluded so far, without mate-degree bounds where stated: fixed `q/r`, one-
sided weights, weighted-homogeneous coordinates, broad and monomial affine `r`,
separated-potential and shear families, `F=a r^m+q^k`, every LND Hamiltonian
pencil, chart-degree <=2 first coordinates, a constant-`wr` cubic family and
multiplicity-four `(4,6)` bottoms. A survivor is two-sided of chart degree >=3.
None found. Keep bounded. Full list: `docs/route-ledger.md`.

**Original-source residue and boundary** (`P1_*`, `P2_*`): interpretation only;
scope and counterfamilies in `docs/route-ledger.md`.

**U4 weighted Jung** is circular with the Poisson lane; **D1**'s local implication is false.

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
Status (chris, 17 Sep 21:00): literature ingested and cited, slope-one sector
closed, orphaned gate entries retired, worktrees and dead branches removed; the
ranking below is rewritten to match what the reading actually established.

Ranked. Items 1 and 2 are single finite questions; do them first.

1. **Does the Jacobian condition force `E_{s-1}=0`?** In the approximate-root
   frame `D=delta_r(P)`, Abhyankar-Moh's G-adic expansion gives a unique
   `Q = sum_{i<=s} E_i D^i` with `deg_y E_i < v` and `E_s = beta` constant. So
   the pair is a finite list - `D`, monic of `y`-degree `v`, plus `s`
   coefficients below that degree - all in the original ring. `E_{s-1}=0` is
   the last step between this frame and a genuine descent, and it is the single
   most actionable item on the board. `R19_APPROXIMATE_ROOT_FRAME`.
2. **Kill the `A<B` coefficient.** The residue identity gives
   `Res(x dy) = -B[tau^{B-A}]X` and `Res_gamma(x dy)=0` on every branch, which
   closed slope one outright. For `A<B` it forces `[tau^{B-A}]X` to vanish; the
   first signed face does not determine that coefficient, the native rows
   beyond it should. `R17_RESIDUE_METHOD_BOUNDARY`.
3. **Compute the two axis branches.** Chau 1999 Theorem A needs at least two
   branches at infinity of `{P=0}` carrying `Q -> infinity`, and the monomial
   leading form gives exactly the two axis directions - Abhyankar and
   Makar-Limanov independently cap it at two. Decide from the edge towers
   whether both really carry a `Q`-pole. `R19_FIBRE_AT_INFINITY`.
4. **Use the multiplicity condition.** Chau 2004 forces a component of `A_f` to
   have parameterization degrees `(m r, m s)`, so a limit curve from a face of
   multiplicity `k` needs `r | k`. Construct that limit curve at a repeated
   face - the named first gap - and every face multiplicity not divisible by
   `r` dies. `R19_DEGREE_RATIO_OBSTRUCTION`.
5. **Settle the Kaliman bridge.** Every fibre of `P` may be assumed irreducible,
   for free, but the reduction changes degrees and so is not yet compatible
   with the RNS normalization. Prove the bridge or bound what it costs.
   `R18_KALIMAN_IRREDUCIBLE_FIBRES`.
6. **Standing.** Conductor stays an interface. The CAS corpus is an oracle for
   proposed all-support identities, never a discovery lane - its parameter
   region is excluded. One bounded counterexample lane in the surviving Poisson
   and RNS classes. Do not reopen generic H9/H10. Do not add edge or row
   identities: two falsifiers already refute edge-only and row-only closure.

Before starting any item, read `docs/route-ledger.md` section 2 and the graph's
`blocked_inferences`; before citing any published statement, check it against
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
structural drift check and rebuilds the proof map. The 116 orphaned pre-R14
entries were digest-verified and retired on 17 September; two of them had
drifted and are named in `docs/route-ledger.md` section 4b. No stale worktrees
remain.
