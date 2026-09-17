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
independent-pass). `dR = Q dP + kappa x dy`, so on a normalized fibre branch the
exact differential has zero residue while `Res(kappa x dy)` does not.
Individual-place, **surviving arbitrary root multiplicity**. Exact boundary:
`Res(x dy) = -B[tau^{B-A}]X`, so `A>B` is vacuous, `A=B` proved, `A<B` leaves
one coefficient. Invariant under source automorphisms up to `J(Phi)`. Prior-art
audit: not found in 22 papers; nearest hit Heitmann Lemma 2.1.

**Falsifiers a closing argument must survive**: `docs/route-ledger.md`
section 3, now thirteen.

**The bridge** (`R17_NATIVE_TO_ORIGINAL_SUPPORT_BRIDGE`): turn native row and
endpoint data into a violation of the original support wedges of *both*
components. Three lanes stopped here.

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

**Reverse non-proper-set reconstruction.** Promoted only as a bounded
counterexample lane: start from the simplest currently admissible `A_f` shape
allowed by Chau/Jelonek and solve the lowest resultant compatibility equations
for an RNS pair. One exact reconstruction is terminal; failure of finitely many
`R_0`, `M` or degree shapes is scoped evidence only. See
`docs/unorthodox-ideas.md` B.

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
Status (chris, 18 Sep 00:40): R20 wave complete, all six packets integrated and
frozen. Four theorems, three refutations - two against earlier controller
claims - and one unconditional negative. The unorthodox list has now also been
hostile-reviewed: only reverse `A_f` reconstruction is promoted to bounded
mathematical work; published-failure cataloguing is maintenance; the other
angles are killed or deferred with exact reopen conditions in
`docs/unorthodox-ideas.md`.

Ranked. The order rewards strict shrinkage of the surviving class rather than
production of further necessary identities.

1. **Drop hypothesis (H-gen)** (`R20_HGEN_GAP`). The repeated first mixed face
   is already excluded whenever its branch is TOTALLY RAMIFIED: `P` is held
   exactly to `p`, `Q` converges to a polynomial `q_0(p)`, and the image is the
   graph `{(p,q_0(p))}`, which `DERIVED-NOGRAPH` forbids for `r>=2`. This is the
   strongest R20 movement because it removes a universal subclass using a
   global polynomial object. The single gap is a repeated cluster that SPLITS
   into smaller-index branches, which occurs in an explicit control. Redo the
   graph construction branch-by-branch without (H-gen), keeping the finite
   target limit and proper parameterization honest.
2. **Close the `A<B` relation with the COUPLED system**
   (`R20_RESIDUE_AB_RELATION`). At a simple root `alpha` of the edge factor with
   `p_1(alpha)!=0`, Lagrange inversion gives
   `Res(x dy) = -B[p_1(alpha)C''-p_1'C'](alpha)/(2C'(alpha)^3)`, so residue
   vanishing forces `Delta := p_1 C'' - p_1' C' = 0` at `alpha`. This is an
   instance-varying relation, but not yet a contradiction: `p_1=lambda C'`
   satisfies it identically. Only `P` has been used. Determine whether the
   coupled `P,Q` all-row recurrence and inhomogeneous endpoint force
   `Delta!=0`, or classify the actual coupled survivor when `Delta=0`.
3. **Extend the carry-safe canonical channel past `r=2`, `v<=3`**
   (`R20_CARRY_SAFE_CHANNEL`). No raw term reaches index `r+s-1`; in the proved
   uncontaminated range that channel receives only
   `carry(r J(D,E_{s-1}))`, so `J(P,Q)=kappa` forces
   `deg_y J(D,E_{s-1}) < v`, not vanishing. For `r>=3`, `v>=4` one competing
   family may reach the same channel. Classify that collision in the canonical
   D-adic/Faber basis. A constant `E_{s-1}` remains untouched; no descent may
   be claimed until the Tschirnhausen/next-channel step is real.
4. **Count branches and `Q`-poles, not points.** Chau requires at least two
   BRANCHES of `{P=0}` at infinity with `Q -> infinity`; the leading form gives
   two POINTS, and several branches may lie over one. Compute the normalized
   branch count and actual pole behavior from the two edge towers.
   `R19_FIBRE_AT_INFINITY`.
5. **Bounded reverse `A_f` reconstruction — counterexample lane.** Take the
   smallest currently admissible `(g,r,s)` and simplest allowed resultant
   leading form, derive the first nontrivial coefficient compatibility with a
   full RNS pair, and stop if it merely reproduces known corner data. A hit is
   potentially terminal; a no-hit is only a scoped exclusion. Do not escalate
   to a giant resultant elimination without a new symbolic pattern.
6. **Composite approximate root inside RNS — secondary discriminator.** Kaliman
   is closed as an RNS input. The surviving internal question is whether
   `D=phi(h)` with mixed monomial leading form (`u',v'>0`) can satisfy the
   repaired channel conditions and complete to an RNS `P`. Work this only after
   item 3 identifies the true general channel; do not revive the refuted
   irreducible-fibre transfer.
7. **Literature follow-through before more native algebra.** Read GGV
   arXiv:1605.09430 in full - it restricts the lower side of `H(P)` and removes
   corners/families from Heitmann's unproved target list - then
   Makar-Limanov arXiv:2106.06869 for the geometric-degree/Euler interface.
   Re-acquire the bad Oka scan and confirm Lang's positive-slope equivalence in
   the primary text. Add verified published failures to the route ledger as
   maintenance, not as a separate research lane.
8. **Standing.** Conductor is an interface; the CAS corpus is an oracle only;
   one bounded Poisson counterexample lane; no generic H9/H10; no new edge or
   row identities (`AGENTS.md`, uniformity filter). The residue-pairing rank
   route is dead (`R20_RESIDUE_RANK_DEAD`); Kaliman-to-RNS is refuted. Of the
   ten parked unorthodox ideas, Keller-variety connectivity, finite-field
   counting, Weyl transport, MHS-as-posed, tropicalization, `Spec Z`
   degeneration and Berkovich are killed as current JC2 routes; formalized
   fixed-degree decision is infrastructure only. Exact reasons and reopen
   conditions are in `docs/unorthodox-ideas.md`.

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

`main` carries every integrated packet through R20 at the scopes recorded
above. Live worker branches are temporary execution lanes; inspect current refs
before starting work rather than trusting a stale branch list here. Branches
idle beyond their chunk are deleted after merge; merged heads remain in git
history.

The last recorded controller gate exits 0 with the frozen current entries,
runs the drift check and rebuilds the proof map. REFUTED nodes with checkers are
also gated, so falsifier witnesses cannot silently rot.
