# Cross-model independent review — R30_Q3_TWO_TWO_ONE_ONE_G56_RANKDROP

Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field.

19 September 2026.

## Frozen inputs

```text
research/r30-general-polar-rules/27-q3-two-two-one-one-g56-rankdrop.md
  sha256: 92a962b61890b548f6db26dc5cc3c52bcfcb3b3b033c34b28105883b7ad3e3fa
```

matches the Luna-recorded digest exactly. The checker digest recorded by
Luna is `27dd4e4a8b75282db7a77f3ae0b49c78f98de604d19eb1b54ad8f689109a2210`;
the current file hashes to
`7f3e3448ecddbe4921af5c7f4d8256ae5be22c1e34f432ba0abe118ce531b329`. As with
the sibling checkers, `git log -p` shows the only change (commit
`6d6e57ec`) is the SageMath 10.9 invocation repair (`sage -python -` ->
`sage <tempfile>`); the `SAGE_WORKER` payload is unchanged.

## Replay

`timeout 300 python3 research/r30-general-polar-rules/check_q3_two-two-one-one_g56_rankdrop.py`
→ **PASS** in ~1s, output identical to the frozen transcript at both
positions: `a=0` and `a=-1` g5-only systems return non-unit `[1, 4, -1, []]`
(OPEN), and the g5+g6 systems both return the unit certificate `[-1]`.

## Independent derivation

`review_20260919_sonnet_g56_rankdrop.py` (this folder), own code, two
independent legs.

**(A) Direct re-expansion of every Bézout identity.** The note's "exact
algebraic port" claim is kernel-checked in Lean by `ring`, but I did not
take that on trust: I extracted all 26 relevant polynomial definitions
directly from `JC2Formal/R30/Q3TwoTwoOneOneRankDrop.lean` by regex (not by
hand, to rule out transcription error) and independently re-expanded, in
sympy:

- `q51-q50 = 16*p^3*hZero`, `qm51-qm50 = 16*p^3*hMinusOne`
  (`zero_g5_difference` / `minus_one_g5_difference`);
- `g61-g60 = -8*p^3*kZero`, `gm61-gm60 = 8*p^3*kMinusOne`
  (`zero_g6_difference` / `minus_one_g6_difference`);
- the two large Bézout identities
  `54 = va*Q5 + vh*h + vc*g6 + vk*k + v0*(z*D-1)` at both `a=0` and `a=-1`.

All expand to their claimed values exactly (task requirement "verify the
Bézout certificates by direct expansion" — done). This confirms the
certificate logic: `q50=q51=0` and `p!=0` force `hZero=0`; `g60=g61=0`
force `kZero=0`; with the legal-divisor localization `z*D-1=0`, the Bézout
identity forces `54=0` in characteristic zero — a genuine contradiction.
This is exactly the polynomial reconstruction of `msolve`'s unit-ideal
output `[-1]` for the finite system `{Q5_a=Q5_(a+1)=g6_a=g6_(a+1)=z*D-1=0}`
in note 27's system (3).

**(B) Fidelity of the Lean data to the actual computation.** The Lean
docstring says the g5/g6 numerators are "an exact algebraic port of the
certificate packet generated for research commit `eb0f30a2`" — but the
note itself only prints *fingerprints* (degree/term-count/multidegree), not
the full polynomials, so this claim was previously unverifiable against
the note text alone. I re-ran the checker's own `SAGE_WORKER` (a private
copy with two added `print(str(...))` statements dumping the full `g5`/`g6`
polynomials, not just their fingerprints) via `sage <file>`, and compared
the output term-for-term against the Lean `q50,q51,qm50,qm51,g60,g61,gm60,
gm61` definitions. **Result: all 8 are exactly identical**, not just
fingerprint-matched. This is a genuinely new check beyond the note/Luna
review, which never compared Lean's actual numbers to a live re-run.

Both legs **PASS**. No gap, illegal division, or scope drift found.

## Verdict: PASS

Agreement with the Luna review: full agreement on the position-honest
packet at `a=0,-1`, the legal factors `b,p,1-4p,lambda`, the rank-3
`J2/J3` system with free parameter `r=C1`, the g5-only OPEN result, and the
g5+g6 unit-ideal exclusion at both positions. I go beyond the Luna review
by (i) re-deriving the Bézout identities by direct expansion rather than
auditing the checker's logic, and (ii) checking Lean-vs-computation value
fidelity, which neither the note nor the Luna review addresses (Luna's
audit is of the *research* checker only, not the *Lean* file). No gap,
illegal division, omitted stratum, or quantifier drift found. No scoped-
wording repair needed.

Exact scope confirmed unchanged: this excludes simultaneous `g5=g6=0` at
both marked double roots, separately at the two legal `S=1` positions
`a=0` and `a=-1`, under the packet/root-separation/leakage hypotheses
inherited from notes 22-24 (the last resting on the inherited CONDITIONAL
`R27_Q3_SMALLEST_POLAR_BUDGET`). It does **not** close the g5-only locus,
asymmetric later-contact allocations beyond g6, generic `S!=1`, other
partitions, or unrestricted JC2, matching the note's stated boundary.

## Lean scope comparison

`JC2Formal/R30/Q3TwoTwoOneOneRankDrop.lean` (`zero_rankdrop_g56_impossible`,
`minus_one_rankdrop_g56_impossible`) is a faithful, and in fact
value-verified (leg B above), transcription of the exact finite contact
system: it takes `q50=q51=g60=g61=localizingZero=0` (resp. the `MinusOne`
mirror) and `p!=0` as hypotheses and derives `False` purely by `ring`-level
polynomial algebra plus the two difference/Bézout identities, all of which
I independently re-expanded. The file is honestly narrower than the note in
the documented way: the packet-to-`(p,r,T)` reduction, the Hensel/Euler
local-jet derivation producing these specific numerators, and the
correspondence between `localizingZero=0` and "the legal divisor `D` is
invertible" all remain outside Lean (supplied as the literal displayed
data and as the hypothesis `hloc`, not derived from a formalized local
contact-order calculus). No scope inflation found: Lean does not assert
anything about the g5-only locus, later contacts beyond g6, or generic
`S!=1`.
