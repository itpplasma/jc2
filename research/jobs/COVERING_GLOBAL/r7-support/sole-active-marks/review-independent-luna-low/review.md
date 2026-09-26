# Independent Luna Low review: single-cycle sole-active R7 marks

## Frozen input and integrity

**VERDICT: PASS WITH SCOPE.** I found no unsupported bridge in the stated
same-source generic inertia adapter or root-capacity implication. The
result is a source-derived narrowing only; it does not close the R7
consumer.

I checked `freeze.json` against `result.md`, `candidate.patch`, and each
available listed input. The result hash is
`3936c9b09e027e4f87798e8c421236aa321f070bd5714e6d17a124e7f798a584`,
the patch hash is
`e013e607363ce7f91b9b0d63d329bac82ed5ba11b3e91f8ee43a0d892a37c844`,
and the listed AGENTS, agent rules/contract, target, root-prime and
multi-prime inputs, active-support input, and higher-projection input hashes
match. The current checkout is based at `6f8ca69e26999ebcb016c442c5de96afbaf3fb96`,
not the recorded candidate base `6c4dfbdfcd75a21ccd19b882005b4906bbb1ccf5`;
I therefore relied on the frozen source hashes and the exact archive pins,
not an ancestry claim. The one frozen input whose current worktree hash
has since changed, `docs/proof-graph.yaml`, reproduces exactly at commit
`0a966e38` with SHA-256
`151b7d4797cc228d82938bd96a6a9dd9455634d8ee6886a3f842319a84ecd7a1`.
The result's stated base commit remains
`6c4dfbdfcd75a21ccd19b882005b4906bbb1ccf5`; this source snapshot does not
change that base. All four archive file hashes at
`c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7` match their freeze entries.

## Mathematical audit

At a generic smooth point of the reduced target divisor, the finite map is
locally a disjoint union of extensions of DVRs. A prime divisor `Z` above
`W` contributes `f_Z` cycles of length `e_Z` to the generic meridian.
Consequently the number of nontrivial cycles is exactly
`c=sum_{Z over W,e_Z>1} f_Z`. Since every residue degree is a positive
integer, `c=1` forces exactly one ramified prime, with `f_*=1`; its
ramification index is some `e>=2`. This inference uses the generic
meridian of the actual finite normalizer and makes no assumption about a
based frame.

The degree formula `mu=sum_{Z over W}e_Z f_Z` then leaves exactly `mu-e`
fixed letters. Every other prime above `W` has index one, so its entire
residue contribution is fixed. The packet correctly keeps those primes
attached to their actual components rather than identifying their labels
or discarding their contribution. Under the stated sole-active predicate,
ramified missing primes over each inactive `C_i` are excluded, while
index-one missing primes remain in the inventory and their meridians act
trivially. Keeping all `C_i` in the reduced support and end-link is
therefore required and is correctly done.

The root-capacity step is the reviewed Theorem R interface: distinct
nonzero roots of the leading coefficient on one original toric D0 chart
produce distinct ramified missing primes of this same normalizer. Sole
active support puts their images over `W`, hence their number is at most
`c=1`. The cited archived independent review passes this implication with
scope. The implication does not produce the roots. In particular, the
GI-visible face is separately imposed on the same original chart, with its
pole, order, and nondivisibility conditions; only under that additional
predicate does the reviewed primitive-root argument supply a second root.
The text does not infer GI visibility from sole activity or from one cycle.
That is the correct boundary of this root route.

The source predicate also supplies no actual end-link, connector paths,
conjugating words, or prime-by-prime fixed-label matching at singular
values. The result preserves this gap. Its references to the active-support
capacity and higher-projection frame are bounded to their reviewed
hypotheses and do not transfer those statements to this arbitrary carrier.
No based generating frame, concrete source witness, Row8c closure, or JC2
claim is asserted.

## First unsupported step / reopening condition

There is no bad bridge within the stated implications. The first missing
root-route hypothesis is admission of this same source to the GI-visible
original-D0 face. For the global marked-action route, the first missing
input is the actual complete divisor with its based connector system. A
same-source certificate of either kind would be needed to advance this
branch; the compatible abstract data mentioned in the result do not suffice.
