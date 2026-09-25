# R6 depth source-adapter audit for SP1/SP3

**Disposition: narrowed; no new SP1/SP3 adapter for the full R6-depth source class.** The recursive depth route is conditional on the literal smooth, one-missing-prime, residue-one marked-cap contract. A reviewed producer supplies that contract for the exact `I=1`, irreducible, `A1`-normalized support class at every infinity type. It does not supply it for the remaining `I>=2` or reducible-source cases. The reviewed finite-normalizer results add boundary/projection data, but do not close those source predicates on an R6-depth carrier.

## 1. What the depth route actually consumes

Use the project notation: an actual Keller pair gives `R=C[P,Q] subset S=C[x,y]`, the full integral closure `A` of `R` in `L=Frac(S)`, `Y=Spec(A)`, the source open immersion `j:X=Spec(S)->Y`, and `M=Y\j(X)`. The finite map is `pi:Y->Spec(R)`.

The archived R6-depth descent (`c63b7036…:research/coord-20260922/bb1-r6-depth-descent-bypass/proof.md`, setting and sections 1–3) assumes, before it constructs the rooted tree of Seifert pieces, the **literal SP1/SP3 marked-cap contract** on this same source:

- **SP1:** `Y` is smooth and its entire omitted locus is one smooth reduced prime `M ~= A1`; `j(X)=Y\M`, with no isolated omissions.
- **SP3:** that sole missing prime has residue degree `f=1` over its image and normal ramification index `a=e>=2`.
- The imported cap contract also carries the actual-source `C/201–202` and `C/126` interfaces, the complete irreducible target curve with birational `A1` normalization, and the plane source boundary used to identify the source `S3` and marked meridians.

The recursive-end review passes Theorem E and the source-lift identity (S) only **conditional on SP1+SP3**. Theorem E recognizes one primitive analytic end and its iterated cable markings; (S) is a lattice identity after the cap contract is granted. The depth candidate itself has no `g>=2` exclusion: its first consumer gap is the level-one subtree inequality already at `g=2`, and its `B_g!=0` branch is unchecked. Thus there are two independent outstanding tasks: source admission to SP1/SP3 where not already proved, and an all-depth consumer.

The source-admission check must not identify the intrinsic finite excess `I` with end depth `g`. The reviewed `I=1` producer can apply to a depth-`g>=2` source if that same source meets its hypotheses; no result here says every depth-`g>=2` source has `I>=2` or has irreducible support.

## 2. Exact SP1/SP3 coverage and residual hypotheses

The independently reviewed producer at `c63b7036…:research/coord-20260922/bb1-r6-sp-producers/proof.md` and `.../bb2-r6-sp-composition-review/review.md` proves SP1 and SP3 from one actual Keller source when all of these hold: `mu>1`; the **complete reduced nonproper divisor** `C` is irreducible; its finite normalization is `A1`; and its intrinsic excess is `I=1`. It is infinity-type independent. Its conclusion includes `mu=2e`, one missing prime with `f=1` and `a=e>=2`, smooth `Y`, `M=A1`, and no other omitted points. Therefore the SP admission gap is already closed for an R6-depth source that supplies this exact same-source bundle, even if its end depth is at least two.

The uncovered SP-admission cases are the remaining actual depth sources for which that bundle has not been established: in particular `I>=2` with special infinity, and reducible `C`; more generally, there is no source-derived proof here that the full normalizer is smooth, has exactly one omitted prime, and has `f=1` for every deeper source. The exact I=2 route-kill control, independently reviewed at `c63b7036…:research/autonomous-20260923/r6-i2-sp-producer-low/`, shows why the I=1 count cannot simply be extended: its necessary scalar ledger permits two missing primes `(a,f)=(2,1),(2,1)` with total missing degree `e=4`, `c=sum f=2`, `J=2`, `L=0`, and `mu=9`. The Luna review explicitly says this is not a global cover or actual Keller map; it refutes only the proposed numerical forcing of `c=1`, not actual-source SP1/SP3. This I=2 sector can overlap R6(c) only when the independent protected-rigid and nonprimitive predicates also hold; it neither defines nor closes R6(c).

An additional hostile end-only control is the A8 action in `c63b7036…:research/coord-20260922/w8r3-r6a-cable-end-residue-one/proof.md`: end-group and plane-centrality consequences allow a missing orbit with `(e,f)=(3,2)`. It is not shown to factor through an actual curve complement or finite normalizer, so it does not refute SP3 for actual Keller sources. It blocks an end-only proof of `f=1` and identifies the missing source input: a same-curve group action that rules out this orbit behavior (or forces the cable fibre to commute with the companion image).

## 3. What the reviewed finite-normalizer evidence proves

The reviewed full-normalization projection in `docs/full-normalization-ruling.md` and `research/coord-20260922/bp1-normalizer-ruling-pilot/review-luna-max/review.md` is on the actual Keller carrier and therefore is a valid same-source input. It proves the full normalizer and source open, and a morphism `tau:Y->P1` with `tau^{-1}(A1)=j(X)` and boundary divisor `tau^*[infinity]=sum_j m_j E_j`, `m_j=-v_{E_j}(t)>0`. This supplies a pure curve complement (so no isolated complement component) and positive **source-coordinate pole orders**. It does not prove that `Y` is smooth, that there is only one `E_j`, or that `E_j ~= A1`. It gives no target residue degree `f_j` or normal ramification index `e_j`: the source pole order `m_j` is a different invariant. The review explicitly allows singular points of the normalizer and says the result provides neither an `A1`-fibration on `Y` nor a regular source coordinate in its coordinate ring.

The other fresh, independently reviewed finite-normalizer calculation, `research/lane-depth/COVERING_GLOBAL/source-geometry-imports/two-output-geometry/`, is a same-carrier **R4** ledger, not an R6-depth adapter. Its conditional actual-source data have `mu=11`, complete support `D union D'`, and two actual missing primes with `(e,f)=(3,2)` and `(2,1)`. It proves directional identities `R_u=12`, `R_v=18` and hence `2g_v+k_v=9`; the independent reviewer confirms the counts and explicitly leaves R6 transfer open. This ledger cannot satisfy SP1/SP3: there are two missing primes, including one with `f=2`, and it does not establish smoothness or an `A1` missing curve. It also supplies no depth marking for this source. It is a useful hostile scope check against inferring a one-prime residue-one contract from generic finite-normalizer ramification data, but it is not evidence about the R6-depth source unless a separate same-source adapter proves that membership.

| Premise needed by the depth route | Full-normalization projection | Reviewed two-output R4 ledger |
|---|---|---|
| Full normalizer and actual source open | yes | yes, for its conditional carrier |
| No isolated omitted component | yes: complement has pure curve support | yes: complete divisor support is specified |
| Smooth normalizer; sole smooth `A1` omitted prime | not established | not established; two primes are recorded |
| SP3: sole prime, `f=1`, `e>=2` | no residue/ramification adapter | no: data are `(3,2)` and `(2,1)` on two primes |
| Same source proved to have R6 end depth `g>=2` | no | no |

## 4. Keep the adjacent routes separate

- **R6 depth:** the candidate recursive-star/bypass route assumes SP1/SP3 and lacks its `g=2` subtree consumer. A proof of those premises would admit that source to the route, not exclude it.
- **R6(c):** protected-rigid, nonprimitive, `I>=2` is a separate source family. Its named instance/sample results are not a uniform SP1/SP3 producer and are not the recursive-depth consumer.
- **SP1/SP3:** these are source predicates. The reviewed `I=1` producer covers only its complete irreducible `A1`-normalized carrier; the I=2 scalar control is not a realized source.
- **Historical Row8c gate:** `o=1` and `e_j | k_j` at the same central fibre is an additional gate on the historical route. The live graph preserves `COVERING_ROW8C_GATE` as one branch and an independent exclusion route as another. Neither the normalizer projection nor SP1/SP3 implies this central-fibre condition, and the R6-depth candidate's tree calculation does not establish it.

## 5. Exact missing input

To extend source admission beyond the reviewed `I=1` class, supply one source-derived adapter for the **same actual** depth-`g>=2` Keller pair. It must identify every component of `M` in `Y`, prove `Y` smooth, prove `M` consists of exactly one smooth reduced `A1` prime with no other omissions, and compute the map from that prime to its image to obtain `f=1` and `e>=2`. It must also match the complete irreducible `C`, its birational `A1` normalization, its primitive depth marking, and the marked-cap interfaces on this same carrier. Finite-normalizer pole orders, an R4 ledger, an abstract permutation action, or Row8c data from another source do not fill this input.

**Consumer status:** even after this admission is supplied, the archived R6-depth bypass still needs the level-`g-1` inequality (first open at `g=2`) and its separate `B_g!=0` branch. The historical central-fibre path still needs its own Row8c transfer or a direct bypass. No R6, R6(c), Row8c, or parent graph status is changed.

**Frozen basis:** current base `1c36e604b4814b49c79f66441e3394ea443f70bf`; source pins and worktree-patch digest are recorded in `freeze.json`.
