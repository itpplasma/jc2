# Independent Luna audit: signed-incidence connector obstruction

Date: 2026-09-21. Review of the committed Astra packet at `4502b212`
(`5c7bb2c6c5610db9088ec23e2fb86b358fc14862` is both `HEAD` and
`origin/main` after refresh). The unrelated dirty files in the checkout were
preserved. Reviewed candidate hashes:

* `proof.md`:
  `a197aaade70b056a2b91c367250ef3596a42be399858a0d4c2c0a47d21f0bd76`;
* `check_boundary_balance.py`:
  `e20b1c46fd34788b54d809651e61da402b97c1b0f9f5fb758525f6f4d48c62ff`;
* `README.md`:
  `66d74168ce8749b8fd8e17b8fb15c6e63889973afe3b3bf529f9339e6f426b3b`.

I read the signed-incidence packet in full, the parallel
`RED-cycle-linking` packet and its `RED-two-point-cycle` and
`RED-cycle-bridge-X` predecessors, and C/201--202, C/284--285, C/287--288,
C/299 and C/300 at their exact stated scopes. I did not treat author or
parallel-worker agreement as evidence of correctness.

The dependency hashes match the frozen packet: C/201
`1894446186b2eb2d`, C/202 `ae6dd997fc7d5bbb`, C/284
`0b8fd3a76e5f10bb`, C/285 `8b660150b97f41c1`, C/287
`ec5748361dc1cc66`, C/288 `f4c1140baaa8bc2f`, C/299
`4425574b50598d59`, and C/300 `0ac4f9f64f388587`. The predecessor packet
hashes were also recomputed; no listed source changed during this review.

## Verdict

**VERDICT: PASS-WITH-SCOPE** (proof-audit `PASS` for the bounded
signed-incidence theorem and the stated sign/quantifier repairs).

**REVIEWED SCOPE:** the finite actual-source curve adapter in `proof.md`
§§1--3; the affine-intersection/linking convention and failure quantifiers in
§4; and the exact scope of controls A and B in §6. The volume/infinity
constraints in §5 were checked as conditional bookkeeping, not promoted as a
new obstruction.

**FIRST BAD BRIDGE:** none inside the reviewed theorem. The first genuinely
open implication remains exactly the one declared by the packet: excluding
simultaneous weighted unit flows, the four retained classes, and the actual
volume/infinity data in one original plane-source completion (§5, lines
289--294). This is not proved here and is not needed for the bounded-sum
subclass.

## Independent reconstruction

At each selected mutual node the two target branches are smooth and
transverse. The reviewed ledger therefore has `Delta_{y_1}=Delta_{y_2}=0`,
and with `r=sum_{z notin {y_1,y_2}} Delta_z` gives

    n_{y_1}=n_{y_2}=mu-e_1-e_2=1+r.

For fixed `i`, let `j=3-i`. For every actual missing prime `Z` over `C_j`,
let `a_Z` be its normal ramification index and `f_Z` its residue degree over
`C_j^nu=A1`. Generic degree conservation is

    e_j = sum_Z a_Z f_Z,

including primes with `a_Z=1`. At either selected node, the local source
model supplied by the reviewed C/126/C/299 interface is

    (u,v) |-> (u^a_Z,v),   Z={u=0},

with `C_j={first coordinate=0}` and `C_i={second coordinate=0}`. Thus each
of the `f_Z` points of `Z` over the node contributes multiplicity `a_Z` to
the finite map of exactly one retained `C_i` component; a source point
contributes multiplicity one; a missing prime over `C_i` contributes no
retained `C_i` branch there.

If `Gamma_alpha` ranges over irreducible components of
`F^{-1}(C_i)` in the original affine source, closure in the finite
normalization followed by normalization is finite over `C_i^nu`. Writing
`n_(alpha,k)` for source points over `y_k` and `m_(alpha,Z,k)` for points of
`Z` lying on that closure gives, at both endpoints,

    d_alpha = n_(alpha,k) + sum_Z a_Z m_(alpha,Z,k),
    sum_alpha m_(alpha,Z,k) = f_Z.                         (A)

The second equality is literal point partitioning, not a permutation
passport. It also handles `a_Z=1`; an unramified omitted prime remains an
actual missing point and is counted once.

The only connectivity input needed is the pathwise C/284 transport in the
same normal tube. After deleting the finitely many points above the target
singular locus, the normalization of an irreducible `Gamma_alpha` remains
connected. Hence a common retained sheet for a tube connector exists iff one
`Gamma_alpha` contains a source point over each of `y_1,y_2`. This uses the
actual source and the same connector for local groups and sheet sets; it does
not rewhisker an unrelated generating tuple.

Assume no connector has `epsilon_i <= r`. The predecessor identity then says
there is no common retained sheet, so no `Gamma_alpha` meets both source
fibres. Let `W` be the components meeting the first fibre. Summing (A) over
`W` gives

    n = sum_Z a_Z c_Z,
    c_Z = sum_(alpha in W)(m_(alpha,Z,2)-m_(alpha,Z,1)).     (B)

Each endpoint sum in `c_Z` lies in `[0,f_Z]`, since each actual missing point
belongs to one retained component. Therefore `|c_Z|<=f_Z`. With

    B_j = {sum_Z a_Z c_Z : c_Z in Z, |c_Z|<=f_Z},

`n=1+r notin B_j` contradicts (B), and a common source sheet gives
`epsilon_i <= n-1=r`. The theorem is therefore correct at its stated
actual-source scope.

This also verifies the packet's no-double-charging warning: a prime meeting
`W` at both endpoints contributes to the signed difference and cancels to the
extent of the repeated incidence. It cannot be charged once positively in
the endpoint difference and again as a second `e_j` reserve.

For the immersed sector, the reviewed C/299 extension gives `f_Z=1`,
`r=0`, and a unique source point `p_k` at each selected node. The set becomes

    {sum_Z a_Z c_Z : c_Z in {-1,0,1}}.

Thus common divisor (>1), a single index (>1), and bounded holes such as
`(2,5)` force the corresponding existential connector, while `(2,3)` does
not. This is exactly Fable's predecessor Theorem S when every `f_Z=1`, and
Astra's result is its genuine residue-degree-bounded extension. There is no
discrepancy to average between the packets.

The incidence multigraph formulation is also correct. Directing the edge for
`Z` from its component at `y_1` to its component at `y_2`, equation (A) gives

    outdeg_a(alpha)-indeg_a(alpha)
      = [p_2 in Gamma_alpha]-[p_1 in Gamma_alpha].

If the connector fails, the marked vertices are distinct. A bridge separating
them must have weight one; if every index is (>1), they must remain in one
connected component after bridge deletion. This graph is an actual retained/
dicritical incidence graph, not the boundary dual tree and not a complement
presentation.

## Linking sign and failure quantifier

For the chosen smooth completion, the full boundary components generate
`Pic(S)` because `Pic(A2)=0`; a relation would be a rational function whose
restriction to `A2` is a unit, hence constant. Since `S` is a rational
blow-up of `P2`, the intersection form is unimodular. If
`nu(Gamma)_v=Gamma_bar . E_v`, then the class coefficient vector is
`Q^{-1}nu(Gamma)`, and after separating boundary germs,

    (Gamma . Gamma')_A2 = nu(Gamma)^T Q^{-1} nu(Gamma').

The sign is **positive** for the complex-oriented linking in the large source
sphere. The plumbing boundary of a tubular neighborhood of the boundary has
the opposite orientation. The independent oracle below reconstructs the
packet's seven-vertex blow-up matrix and obtains the cross-intersection matrix
`I_2`; the `-Q^{-1}` mutation fails. The `P2` calibration `Q=[1]` with two
transverse affine lines gives the same positive sign.

For the retained components through `p_1`, let `delta_i` indicate whether the
corresponding component also contains `p_2`. The only finite intersections
are the transverse points over `y_1` and, when both indicators are one, over
`y_2`, so

    lk = 1 + delta_1 delta_2.

Consequently `lk=2` means **both** existential connector statements hold,
whereas `lk=1` means **at least one** fails. A scalar `lk=1` does not prove
simultaneous failure and does not refute the consumer's desired
`X_1^E OR X_2^E`. Under simultaneous failure, the four distinct retained
components have cross-pairing matrix `I_2`, together with the two unit-flow
incidence equations. This is a residual record, not a theorem excluding the
residual.

## Controls and independent replay

The author checker was replayed exactly:

    python3 .../session-2438a849-astra/check_boundary_balance.py
    PASS: author exact controls only; 163 assertions

I also wrote and ran the independent oracle
`oracle_signed_incidence.py` in this review directory:

    python3 .../review-signed-incidence-4502b212/oracle_signed_incidence.py
    PASS: independent signed-incidence, orientation, and curve controls

The independent oracle rebuilt the displayed boundary matrix from its graph,
checked the positive `Q^{-1}` cross-pairing and the `(delta_1,delta_2)`
quantifier, enumerated bounded endpoint incidences, and rederived the exact
degree-three rational-curve control. These are arithmetic/finite-curve
oracles only; neither script verifies Keller realizability or the universal
cycle implication.

Control A is correctly scoped. The four explicit affine curves

    A_1={x=0}, A_2={x=1}, B_1={(x-1)y=1}, B_2={xy=1}

have cross-intersection matrix `I_2`; the stated six blowups give the claimed
boundary matrix and pairings. This is an actual `A2` end and decisively shows
that the undecorated source boundary plus the matrix does not force a
contradiction. It is not a Keller control: it supplies no finite
normalization, missing-prime indices, or the canonical/volume data
(notably the displayed leaf coefficients are `-1`, not `a_Z-1>=0`).

Control B is also correctly scoped. The map
`t(z)=4z^3/(27(z-1))` has fibres `3[0]` and `2[3/2]+[-3]`; deleting the
triple and double points and adjoining the reflected disjoint copy realizes
the `(2,3)` signed unit balance in smooth affine plane curves. It does not
assemble the two disjoint covers, both missing-prime families, retained
components, and a finite smooth normalization of a Keller source. Thus it
refutes no actual Keller statement and supports only the finite-curve
interface residual.

## Scope handoff

**CONDITIONAL SUFFIX THAT SURVIVES:** the bounded signed-incidence theorem,
the immersed `f_Z=1` specialization, the actual incidence-graph residual,
and the corrected positive-sign/one-versus-both linking statements. A
connector supplies one common source sheet only. To consume it in
C/287--288/C/300, a source-faithful joint-generation proof (or a
same-frame no-common-fixed-sheet certificate) is still required. C/300's
forest theorem is not silently extended to this cycle.

**UNNECESSARY DEPENDENCIES:** predecessor low-index scans, BP21 support
claims, and any guessed Seifert filling are not premises of the finite theorem
or of the sign calibration. The boundary-tree/volume discussion is needed
only for the explicitly open residual prohibition.

**NON-CLAIMS:** no universal connector theorem; no same-frame generation
theorem; no arbitrary-connector rewhiskering; no source-faithful Keller
counterexample; no theorem that the incidence graph is a forest; no
reconstruction from a lattice; no unrestricted JC2 conclusion.

**MINOR EXPOSITION REPAIRS (not verdict-changing):** define
`epsilon_i(tau)` explicitly before invoking the predecessor identity; state
`Delta_{y_1}=Delta_{y_2}=0` and derive `n=1+r` in the target setup; and keep
the generic retained degree `d_i` visibly distinct from the component degree
`d_alpha`. Section 5's assertion `supp(h)=B` is conditional on the selected
completion having removed all finite exceptional tails, as the packet says;
it is not used in the signed-incidence proof.

**REOPENING CONDITION:** reopen if a selected node is not smooth/transverse,
if isolated omissions or non-finite component closures are admitted, if
C/284 is used outside its same normal-tube frame, if an order-one missing
prime is dropped, or if the linking matrix is used to infer generation or a
connector without the finite-incidence hypotheses.
