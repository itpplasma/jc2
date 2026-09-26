# Independent Luna Low audit: T05 common-r quartic composition

## Frozen input

- Base commit: `de4c2a107186eeec260021c83740fa3a409a2290` (`HEAD`).
- Candidate: `result.md`, SHA-256
  `727da6835ed4a1a58d45563e42cf4c0be92c05b70c0fac07a8b6a9a67a8dc715`.
- Freeze manifest SHA-256:
  `e0d3cfdd3424a5ff88acc0bb503d1f7b3a03391e6420536fad8f099987dee308`.
- Recorded worktree patch digest:
  `08a9249a0477bc32a514af4584d701bfbfd381fe8be88f0d12bb59c784f6c364`.
- Candidate and manifest hashes were recomputed and match. The patch digest
  is recorded as supplied by the freeze manifest.

## Verdict

**PASS.** The claimed conditional composition is valid on the intersection
where the S10 survivor satisfies one of the stated reviewed quartic carriers.
No implication from S10's general `r=4` component hypotheses to either
quartic carrier is established or claimed. Thus this packet excludes only
that intersection; it does not exclude the complete common-`r` quartic
union class.

## Reviewed scope

I checked the frozen S10 common-`r` proof and scoped review; the broad
three-even-cusp quartic proof and review; the specialized
`A_(2a)+2A2` quartic proof and review; their freeze manifests and pinned
dependencies; and the source-transfer contract relevant to common frames,
retained/missing marks, and source budgets.

The S10 proof establishes the `r=4` full marked product and, under its
pinned C126/C168--C170 interfaces, a one-active reduction for a complete
original divisor. Its independent review explicitly supplies no quartic
consumer at `r=4`. The broad quartic theorem requires three simple
projection-critical points mapping to distinct isolated cusps
`A_(2a_i)`, only two-smooth-branch contacts elsewhere, and odd
`s >= 2(a_1+a_2+a_3)+9` (minimum 15). The specialized theorem covers only
`A_(2a)+2A2`, `a>=3`, with odd `s >= 2a+3` (minimum 9).

## Composition check

On the stated intersection, the component used by the quartic consumer is
the same original component selected by S10's one-active reduction. The
action is the original transitive action: S10 fills the inactive component
meridians and factors it through the survivor's original complement; it
does not construct a new source or choose new prime labels. Its reviewed
interfaces retain the original connector, peripheral, and
retained/missing-prime data. The quartic consumer allows the admitted
inactive decorations and uses the same original action after its marked
smooth-contact quotient. Its based cusp subgroups and generic meridian
therefore refer to that action and frame.

The inequalities compare the same `mu` and the same generic-meridian
support `w`. For the broad profile the consumer gives
`mu <= w + sum_i delta_i`; the original saturated-source identity gives
`mu - w - sum_i delta_i = 1+u > 0`. The cusp defects are precisely the
active component's three isolated cusp defects. Other intrinsic contacts
have two smooth branches and zero defect; inactive decorations contribute
no active defect, while all index-one omissions remain counted in `u`.
Thus the contradiction is valid on this profile intersection. The same
argument applies to the specialized profile with its stated defects and
bound. No source budget is assigned to an auxiliary translated or nodal
union.

The example `(t^4-2t^2,t^5)` has degrees `(4,5)`, is finite and birational,
and has three simple roots of `p'`. At `t=+/-1`, `q'` is nonzero, so these
critical branches are immersed; only the critical branch at `t=0` has the
listed cusp type `A4`. It therefore witnesses that S10's component-level
degree and birationality conditions do not imply either three-cusp
consumer profile. It is not asserted to be a Keller source or a complete
consumer-carrier example.

## First bad bridge

None within the claimed conditional composition. The unsupported bridge
would be “every possible S10 survivor lies in a reviewed quartic carrier”;
the packet expressly does not make that inference. Its profile table and
component-level witness correctly mark the remaining S10 profiles as
uncovered.

## Conditional suffix and non-claims

The intersection exclusion survives under the stated S10 source interfaces
and the chosen consumer's complete profile and degree hypotheses. No
complete common-`r` quartic union is excluded; no actual Keller source
outside the consumer carriers is exhibited; and no unrestricted JC2
conclusion follows.

## Reopening condition

Reopen the composition if either source contract changes, or if a concrete
defect is found in the S10 one-active action/mark transport, the quartic
same-action source budget, or equality of the cusp defects in the two
ledgers. To enlarge coverage, prove an actual-source admission result for
the remaining quartic profiles or review a consumer covering them.

## Relied-on source hashes

The following primary files were rehashed in the worktree:

- S10 proof: `37012be8aac1e9a784cc537e80b6a4306224def139c3f4884866d355876e1b56`;
  S10 review: `7f3f41ea43d2576176457d0961179e484af7a72ff1b6b0058dd3d01f905d99fc`;
  S10 freeze manifest: `c76ba5309c844df586484dac873119766c9d04b3edeace790c60c26ff417d593`.
- Broad quartic proof: `af8ed03720348af4e548d2b843382986cdf0196a4b9f142ffcdb0b495629f77e`;
  review: `78263577329dabfb3e95f60f8d4ef17a3865600f3931586e95245510690ca65c`;
  freeze manifest: `f22498e8565e2574180d8ba7af2fd20c31f63891870cf983a9570b1edc150537`.
- Specialized quartic proof: `2f0e29e452deccc92393d64604d05b616bfad8820c1120a59a8bec41a3927b0b`;
  review: `1a944f111c097ed5d08c3edd66158f23671d2c84c91fa8eb65a7dacdf09cfea6`;
  freeze manifest: `e9b58e385499a136ff6f23684711dc08c95e33110ac599770a1f4609670e6291`.
- Source-transfer contract: `45efb4961604999e598643a489f5a5a3975209776f2b0badb5ae7e84cf2482fe`.
- Multi-active source-budget proof/review:
  `a69d636543c0633466ed9b95d8bd51c69d27df39edcfd27027b5bdd24766f313` /
  `164bac83509d7e11aefca123b0bb129ab2603732942ae4e69e8e794132cebe49`.
- Quartic contact-source proof/review:
  `ec3c318fbe6d8f4f6a233cbe3a9b3bc06b46e13878fda3567aa2f9a284011b6d` /
  `afa7b63082903bf3f94e78503faf16c50c7ade706ed6ba875876de46fd394a98`.
- C126/C168--C170 source interfaces:
  `6bfe38cca99e767a51f7e40a375e3cc380ac8a3215eed668cca2c63748389065`,
  `36ec1b7ce5fa160c7f6a0a94a2ebeb5a9fd11cbbc4491e4cfc5ca885eec20a4f`,
  `0dfcaff456748fb88667b0c7808bb983f82b553bbb0e3cc1f42630e5dcdf4585`,
  `b5c63a51379828cd3623c87731dbe9cfa8029ba51bfb9422bb56bbb432887374`.

All dependencies listed by the S10 and broad quartic freeze manifests
matched. All ten reviewed dependencies listed by the specialized quartic
manifest matched.
