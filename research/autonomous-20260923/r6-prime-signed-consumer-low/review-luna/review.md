# Independent Luna review: signed prime-companion consumer

23 September 2026. Fresh review of `../freeze.json` at base
`1073459e7022bdc998d67676587638ee3ccc27ea`, candidate-patch SHA-256
`311784aa920262756c285e7379333779cb1958cc57974d5217d7a68bada5190e`.
The shared branch advanced during the review; the frozen proof, inputs, and
patch hashes were checked against the manifest and remain exact.

## Verdict

**FAIL WITH SCOPE for Theorem C as an exclusion of actual Keller sources.**
Theorem P passes conditionally under its stated literal smooth one-prime
residue-one marked-cap contract. The new all-index signed companion argument
is valid in that contract. The actual-source composition has one unsupported
bridge: the reviewed contact-unrestricted source extension does not establish
that its output has the full marked-cap compactification/marked-end contract,
and its own Luna review explicitly leaves that interface separate. The packet
asserts that the extension supplies “exactly the source contract used above”
without a new actual-source adapter or review closing that gap.

Thus this review establishes a useful conditional exclusion and confirms the
specific curve controls, but it does not independently pass the claimed
unconditional (4,2s), `I=1` source exclusion. The first repair is to prove the
source-to-CAP-SI interface at this degree profile, or state Theorem C
conditionally on that contract.

## Frozen inputs and checks

The candidate patch digest matches `freeze.json`; each listed packet file and
each imported source/review hash in `inputs.json` also matches. The author's
`python3 check.py` exits successfully and reports the two named curve controls,
161 bounded direct-orbifold records, and the `s=7,q=4,r=3` control. These finite
checks corroborate the displayed claims; they are not used for the all-index
proof.

I independently checked the two controls by solving directly in the literal
parameter `u=q(t)^(-1/14)`, instead of the author's `p`-root expansion. The
separate script `oracle.py` returns first odd exponents `15` and `19`, with
nonzero coefficients `144/7` and `-32/5`. It also gives
`gcd(p',q')=t+1`, the cusp-fibre gcd `(t+1)^2`, and nonzero ordinary-cusp
determinants `-32640` and `-18816`. Birationality follows independently:
the generic parametrization degree divides both 4 and 14, so if it were
nontrivial it would be 2; a degree-two right component would have the form
`h=t^2+bt+c`, but the absent cubic term in `p=t^4+4t` forces `b=0`, after
which `p` cannot be a polynomial in `h`. Each example therefore has the
claimed birational `(4,14)` normalization. Other finite multiple fibres,
if present, have only smooth normalization branches and contribute zero to
the stated intrinsic excess `I`; the cusp fibre has only its single
multiplicity-two branch. These controls establish nonempty polynomial-curve
data, not a Keller source.

## Conditional Theorem P reconstruction

The signed peripheral substitution is consistent. With `B=a-2s+3`,
`G=gcd(e,B)>0`, `N=e/G`, and signed `A=B/G`, the primitive cable fibre is
`h*=A m_M-N lambda`; filling adds a cone of order `|A|` exactly when
`|A|>1`. Since `a,s` are odd, `B` is even. Negative `A` changes the signed
slope but not its distance or cone order. The regular `A=±1` cases add no
cone.

For the cable block, covering Euler characteristic gives
`4b+2(t-1)+v=G-k`. The source piece embeds in the same filled `S^3`. Its
integral homology is free of rank equal to its number of torus boundaries:
for a connected embedded piece with `t` torus boundaries, Mayer–Vietoris
identifies `H1` of that piece plus its complement with `H1` of the `t`
boundary tori; each side has first Betti number at least its number of
boundary tori, forcing rank `t`. Applied to the Seifert presentation this
forces `b=0`, `v<=1`, and `v=0` when the cap order is even and greater than
one.

The tree decomposition retains all companion sheets. Restoring each
purely retained cable leaf gives a one-boundary companion submanifold in
the same `S^3`; its fibre/base degrees yield
`D_i=n_i(q_i+r_i)`, `sum L_i=N(G+k)`, and `sum D_i=2e`. For prime `s`, only
cone orders 2 and `s` occur, and the embedded homology presentation permits
at most one of each. Multiplicativity of orbifold Euler characteristic gives
`(s+2)r=(s-2)q+E`, with `E` in `{2s,s,2,2-s}`.

The two uniform integral deductions are correct. If `r>=q`, writing
`r=q+z` forces `E=4q+(s+2)z`, impossible for every odd prime `s>=5`;
therefore `D<2L`. If `q=3r>0`, then
`E=-2(s-4)r`; for `s=5` this would require `2r=3`, and for `s>=7` even
`r=1` overshoots `s-2`. For `r=0`, orbifold multiplicativity makes the
base degree one, so the fibre is a full `D`-cycle; `x^2=h0` excludes even
`D` by permutation sign.

For `G=1`, even nonzero `B` gives an even cap cone, hence `v=0`; the Euler
equation forces `(k,t)=(1,1)`, and the only ordinary companion has degree
`2e`, impossible. For `G=2`, the exhaustive records are
`(k,t,v)=(2,1,0),(1,1,1),(0,2,0)`, with the middle record possibly absent
when the cap cone is even. The first again gives an even ordinary cover;
the middle has `q=3r`; the last contradicts `sum D_i<2 sum L_i`. This handles
both regular signed caps and all normal indices. The s=7 record
`(q,r)=(4,3)` satisfies the actual Euler equation and has ratio `7/4`, so
the hostile control correctly shows why no stronger `5/3` bound is being
used.

## First unsupported bridge in Theorem C

The composition says that, when there is a finite multibranch point, the
reviewed R1 contact-unrestricted source extension supplies the complete
actual CAP-SI/Bridge-B source contract. The frozen review of that source
extension (`research/frontier-prompts-20260921/R1-TUBE/slack-one-445e31a3-astra/review-luna-full-8037da93/review.md`)
passes its source-to-normalizer result under its C/126/C/287 hypotheses but
states that the marked-cap review does **not** promote the parent/source
interface; its final I<=1 composition fails because the source extension
does not carry every Section-0 marked compactification/end premise. This is
also the boundary recorded for `C_20260921_R1_SMOOTH_PRIME_CAP` and
`C_20260922_SI_CHART_TRACE_IDENTITY`: they consume the literal actual cap
contract and do not construct it for an arbitrary special-infinity source.

The current packet has no additional producer or review for that interface.
The fact that the pole degrees factor as `(4,2s)=2(2,s)`, and that the
literal index is odd, suffices for the CAP-SI cable end once the marked
contract is available; it does not by itself establish the marked source
compactification, common collar, and actual `S^3` cap attachment required by
Bridge B. Theorem P remains valid as a conditional statement. No invalid
step was found in its signed cap, Euler, or sheet-count arithmetic.

## Scope

This review does not challenge the previously reviewed exact `(4,10)`
sectors. It finds no global Keller pair or counterexample among the two
polynomial controls, and it does not address other degree types, composite
companion indices, `I>=2`, or unrestricted JC2.
