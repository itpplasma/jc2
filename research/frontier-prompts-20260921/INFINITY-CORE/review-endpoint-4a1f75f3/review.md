# Independent endpoint audit: U21-01

Date: 2026-09-21. This is a clean-room review of the committed endpoint
argument. It does not edit or promote the candidate, `PLAN.md`, the proof
graph, or the route ledger.

## Review freeze

The review was frozen after `git fetch origin main` at

```text
HEAD = origin/main = aacfe482930f6eed9ccd50fc5ebf7b4ecf9e7181
```

The two requested committed inputs are:

| path | Git blob | SHA-256 |
|---|---|---|
| `INFINITY-CORE/session-b169331c-noncyclic-complex/all-but-four.md` | `cddb8cba58dec44d4db275cc2925175abfde664c` | `c79124900f30906377fe151d4f687d15c841a3e8499ca039abbfc88799e770bf` |
| `INFINITY-CORE/session-b169331c-noncyclic-complex/proof.md` | `0ef18efb37b0299ddb1bd6caf3b0a0de57e77a28` | `2da46417f5b7936a913884552c82362e482596108fb2fb606948695b69af5a72` |

The exact checker blob is `6e025ba8618bda0dc7f58e8c364b187873058e39`,
SHA-256 `78b98b4b314418af9d42d7586fe22f74f0b8d8400d8cd2eb265fa5b79dc18748`.
The checker receipt says 47 exact algebraic assertions passed; it explicitly
does not certify the endpoint topology. (The SHA-256 above is the committed
checker digest recorded by the packet.)

The source/review inputs read at their committed revisions were C/251,
C/252, C/284, C/285, C/300, and the earlier cyclic-hub packet
`INFINITY-CORE/proof.md`. Their SHA-256 digests are, respectively,
`f7144910a60e6990cdf05723b988bc4602f47fb31f15dffc52f308da5c551cbf`,
`765b30fae0595f2f066436375896cdd878bbf28a0d47bfec9df8da0e751f555c`,
`0b8fd3a76e5f10bb5c67e5be6bcb7afd6270934c3f7b97477d3bfcddeadef2b7`,
`8b660150b97f41c134d3faba158238cc0a92088de52894d516062d6362848bc5`,
`0ac4f9f64f38858784c3efbd00e738bfe0764b9a3cae01a5a5f552b119365187`,
and `02ff2cc3c0b2463d4e54c41e1659bd64ce46593fb8d363ac3f7cd392e9a79411`.
The C/252 and C/285 reviews pass only their exact actual-source/common-
normal-tube consumer scopes; neither supplies endpoint generation.

## EXACT TARGET

For

```text
P=s^4-s^6,
Q_delta=Q0+delta*(s^3-2s),
```

and every complex `delta` outside the four algebraically computed collision
values `E`, prove that the image cannot be the complete reduced nonproper
divisor of an actual polynomial Keller map of field degree `mu>1`. The
load-bearing geometric implication is the same-frame generation

```text
pi_1(C^2-C_delta) = <K0,K+,K->,
```

where `K0,K+,K-` use the actual normal-tube connectors needed by the reviewed
source-Euler consumer.

## FIRST UNSUPPORTED BRIDGE

The first bad bridge is `all-but-four.md` section 3, immediately after the
valid interval disk-transport lemma (lines 158--172):

```text
same enclosed labels  =>  endpoint boundary can be adjusted to prescribed
pair-disks with the required one-puncture overlaps.
```

Section 5 (lines 252--266) invokes exactly this refinement to alter the final
transported central disk, choose endpoint stems, and assert that the resulting
stems and source connectors lie in one usable frame. Equal labels preserve
the finite permutation of punctures, but do not determine the based/free
homotopy class of a transported boundary or stem after a pure braid.

## Independent exact control

Use the free group `F(a,b,c)` and the convention stated in U21-01:

```text
sigma_2(a)=a,
sigma_2(b)=b*c*b^-1,
sigma_2(c)=b.
```

Applying the automorphism twice gives

```text
sigma_2^2(ab) = a*b*c*b*c^-1*b^-1.
```

Both words are freely and cyclically reduced. Their cyclically reduced
lengths are 2 and 6, so they cannot be conjugate in a free group. On the
other hand, the pure square fixes each labelled meridian up to conjugacy:

```text
sigma_2^2(a)=a,
sigma_2^2(b)=(b*c)*b*(b*c)^-1,
sigma_2^2(c)=b*c*b^-1.
```

Thus a pure braid can preserve every label while changing the conjugacy class
of the boundary word for the selected labelled subset. This is the exact
control needed against the endpoint refinement; it is not a Keller source or
a claim that the AB4 family is realizable.

The independently written check is
`check_pure_braid.py` in this directory. Command and result:

```text
Python 3.14.6
python3 check_pure_braid.py
sigma_2^2(ab) = a b c b c^-1 b^-1
cyclic lengths(ab, sigma_2^2(ab)) = 2 6
sigma_2^2 generator cyclic lengths = {1: 1, 2: 1, 3: 1}
PASS: labels are fixed up to conjugacy, but the boundary classes differ
```

Checker SHA-256:
`a2a1649dd379f43eef7a5b2da94b31daea16d6e684e262bf2d30a9cf8b959bac`.
`git diff --check` passed for this review directory.

The first part of section 3, namely ambient disk transport for a continuous
ordered family of distinct points over an interval (and a thin simply
connected collision-free neighborhood), survives. The pure braid is what the
transport records; it is not removed by the transport lemma.

## Downstream audit

| claim/use | audit result |
|---|---|
| `all-but-four.md` section 1 finite birationality | Algebraic argument is independent of U21-01 and survives at its stated scope. |
| section 2 four collision values | Exact fibre calculations and the selected-unibranch classification survive as algebraic controls. They do not themselves exclude a Keller source. |
| section 3 interval disk transport | Survives. It gives a transported disk with its actual braid history, not an arbitrary same-label endpoint disk. |
| section 3 endpoint refinement | **REFUTED as used.** Label equality does not supply the based/free-homotopy or overlap assertion. |
| section 4 four-sheet hub and (4.1) | The group-valued hub lemma survives conditionally on its explicit disk-bundle, collar, and one-unibranch hypotheses. It does not imply the endpoint overlaps. |
| section 5 cap construction and (5.1) | **OPEN/unsupported.** The cap-overlap sentence consumes the false refinement. The subgroup identity is valid if the comparison loop is actually in `K0`; membership is not proved after the arbitrary endpoint adjustment. |
| section 5 (5.2) global generation | Conditional on literal cap overlaps and source-compatible stems; not established by the frozen proof. |
| section 6 (6.1) source-Euler union bound | Survives as a conditional consumer for three selected unibranch points with actual common normal-tube connectors. C/251--252, C/284--285, and C/300 are not retracted. |
| AB4 for all `delta notin E` | **Not proved.** The family exclusion may still be true, but the stated proof has `FAIL WITH SCOPE` at endpoint attachment. |
| section 7 residual statement | The four collision parameters remain the boundary of the selected-unibranch algebraic consumer. They are not an exhaustive residual of a proved family exclusion. |

The exact repair obligation is to track the actual endpoint braid and prove
that each correction is harmless in the acquired subgroup, for example

```text
h_+ in K0*N_G(K+),   h_- in K0*N_G(K-),
```

or to construct the caps and overlaps directly with a source-compatible
based isotopy. Merely preserving labels, endpoint permutations, or unbased
local analytic type is insufficient. No complete repair is supplied here;
Astra owns the braid-growth repair.

## Earlier restricted hub proof

The same U21-01 control does **not** automatically retract the earlier
restricted hub argument in `session-b169.../proof.md` or the preceding cyclic
packet `INFINITY-CORE/proof.md`:

1. The group-valued hub lemma in `session-b169.../proof.md`, equation (3),
   absorbs arbitrary braid history inside the actual hub group `K0`. Its
   marked assembly equation (4) is a valid conditional statement when both
   the fibre stem and the actual tube connector are already paths in
   `E-C`; then the comparison element is in `K0` by hypothesis.
2. The restricted six-sheet construction in `INFINITY-CORE/proof.md`,
   sections 5--6, uses literal real separation chords, local cusp balls,
   and actual normal-tube paths. It does not replace a transported disk by a
   same-label disk after an uncontrolled complex braid. Its cyclic-region
   based-path statement explicitly keeps comparisons inside the acquired
   region.
3. The b169 restricted-domain packet still has author-level geometric
   obligations (the literal cap construction and source applicability); this
   audit does not promote those obligations. It only finds that the specific
   false equal-label endpoint lemma is not a premise of the earlier explicit
   chord construction.

Therefore retain the sound conditional suffix: actual disk/cap overlaps and
actual common-tube connectors imply the reviewed source-Euler fixed-sheet
contradiction when those groups jointly generate. Do not globally retract the
hub lemma, the interval disk transport, C/251--252, C/284--285, C/300, or
the earlier restricted result merely because AB4's all-complex endpoint
extension failed.

## Proof-audit verdict

VERDICT: FAIL WITH SCOPE

REVIEWED SCOPE: Frozen `all-but-four.md` sections 1--8, its use of the
group-valued `proof.md` hub, the endpoint source-Euler composition, and the
earlier explicit restricted hub packets for contamination by the same flaw.

FIRST BAD BRIDGE: The section-3 endpoint refinement from equal labels to a
prescribed one-puncture overlap, consumed in section 5.

EVIDENCE: The exact pure-braid word calculation above; independently replayed
by `check_pure_braid.py`. The interval disk-transport lemma is a separate
valid statement.

REPLACEMENT ARGUMENT: None complete. A conditional replacement is available
only after proving the endpoint correction lies in `K0` (or in
`K0*N_G(K_j)`) by an actual based braid/source-tube calculation.

CONDITIONAL SUFFIX THAT SURVIVES: The group-valued hub lemma; the common-frame
source-Euler/retained-sheet consumer; and any explicitly constructed cap
system whose local groups jointly generate with those same connectors.

UNNECESSARY DEPENDENCIES: No algebraic checker result is needed to establish
the U21-01 control. The source-Euler reviews are not premises of the control
and remain valid at their own exact scopes.

NON-CLAIMS: This is not a Keller counterexample, does not refute the AB4
family exclusion, does not invalidate the earlier restricted hub proof, and
does not close special infinity or JC2.

REOPENING CONDITION: Supply a source-faithful based endpoint construction or
an exact braid-growth theorem proving the required subgroup/normalizer
containment, then independently review that repair against the frozen blobs.

## Worker handoff

```text
LIVE SHA: aacfe482930f6eed9ccd50fc5ebf7b4ecf9e7181
TARGET: Audit U21-01 and the all-but-four endpoint attachment.
STATUS: FAIL WITH SCOPE
NEW RESULT: Exact pure-braid control; initial disk transport and earlier
restricted chord/hub arguments are not thereby retracted.
FIRST OPEN IMPLICATION: Source-faithful endpoint cap/overlap and based braid
correction for Section 5.
DOWNSTREAM CONSUMER: AB4 Section 5 -> Section 6 source-Euler contradiction.
EXACT CONTROLS: sigma_2^2 fixes labels up to conjugacy but maps ab to a
nonconjugate cyclically reduced word of length 6; see the independent script.
RESIDUAL CLASS: The four algebraic collision parameters plus all delta outside
E until endpoint generation is repaired; earlier explicit restricted hub
scope remains conditional and separate.
FILES: review.md, check_pure_braid.py
COMMITS: none (review-only scope)
REVIEW REQUEST: Fresh review of Astra's actual-braid subgroup-growth repair;
do not promote AB4 from this audit.
```
