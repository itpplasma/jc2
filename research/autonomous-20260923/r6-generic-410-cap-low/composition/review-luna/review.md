# Independent Luna review: full generic `(4,10)`, `I=1`, `j=1` sector

**VERDICT: INDEPENDENT-PASS-WITH-SCOPE.** The composition excludes the stated actual-source sector at every normal index. Its argument is exhaustive: the degree-free `I=1` source entrance either gives a finite cusp of type `(2,2e-1)` or the source is in the separately reviewed all-unibranch case; the reviewed `(4,10)` cusp ceiling bounds the first case by `e<=9`; the reviewed low-index theorem excludes `e<=4`; and the frozen marked-cap theorem excludes `e=5,...,9` at the exact `j=1` end. I find no scope or exponent mismatch in these transfers.

## Frozen inputs

The review target is base commit `98bc6dc2197fc0f0b75e731c8288b781e6f709aa`, with exact composition patch SHA-256 `a38fcc120fb320621d515c00ba006311c77860b579640135716c2b53da65ef26`, recomputed from `composition/candidate.patch`. The composition proof SHA-256 is `268db971a196132245ad8d16b9f1bf56f34c50d5810f1accb436eb3bd4fb3ad5`; `inputs.json` SHA-256 is `d4241bae823b07978bad0abbebce7760e9ff91253b74a76dbeb2993ecd52a09d`. I checked all nine manifest input hashes against the present files; all match. The frozen cap proof and its Luna review have the hashes listed in that manifest.

The composition is a pure theorem composition. It introduces no new covering calculation and does not promote the historical author-status headers of its dependencies. I use their named independent reviews at the exact scopes below.

## Source and infinity-frame match

The carrier is the original plane Keller map, its complete reduced nonproper divisor `D`, and the actual finite normalizer specified in the composition. The degree frame refers to the birational polynomial normalization `t -> (p(t),q(t))` of this same `D`, with `deg p=4`, `deg q=10`, and `C(p,q)=C(t)`. Thus C410's polynomial-curve hypotheses apply to the actual target divisor, not to a model or to the Keller coordinates `P,Q`.

The reviewed source entrance `01-source-extension.md`, sections 0--3, together with its Luna review, applies to a complete irreducible `A1`-normalized divisor with intrinsic `I=1` and a finite multibranch point; it has no coprime-degree restriction. It gives `e>=2`, `mu=2e`, one residue-one missing `A1` of index `e`, and an isolated finite cusp of type `(2,2e-1)`. This is the only source-to-cusp bridge needed here. In the absence of a finite multibranch point, every finite point is unibranch, and the separate node-free theorem applies under precisely the composition's complete irreducible `A1`-normalization hypotheses.

For the infinity level, the composition's `u=q^(-1/10)` gives `p=u^(-4) sum_i a_i u^i`. With this literal root, the first odd exponent `j` is the same exponent used by both C410 and CAP-SI; changing the tenth root only rescales coefficients and preserves their vanishing. Therefore `j=1` gives CAP-SI parameter `a=2*2*5-j=19`, equivalently `a2=20-j=19`, and the cable parameter in the marked-cap proof is `B=12`. There is no shift between `j=1` and the cap theorem's generic end. The composition also keeps the finite cusp exponent `2e-1` distinct from the cap proof's cable degree notation.

## Exhaustion of the multibranch case

C410's independently reviewed statement bounds every finite branch of type `(2,n)` on a birational polynomial curve of exact degrees `(4,10)` by `n<=17`; the generic `j=1` level requires no stronger refinement. Applying it to the source cusp gives

`2e-1 <= 17`, hence `2 <= e <= 9`.

The all-level low-index exclusion in section 3 of the reviewed `bb3-r6b-lemma-w-all-types` review covers the actual complete irreducible `(4,10)`, `I=1` source at every odd end parameter `a2` from 1 through 19 and every `e<=4`. Its repair R1 supplies positivity of that parameter; its CAP-SI transfer uses the same `m'=2,(r,s)=(2,5)` literal end. In particular it contains `a2=19`. The high-index marked-cap proof and its Luna review then exclude exactly the same actual finite-multibranch source for `e=5,6,7,8,9` and `a2=19`. The two index ranges meet without a gap or an unstated upper-index cap assumption.

The alternatives are exhaustive. If there is no finite multibranch point, use the node-free exclusion. If there is one, the source entrance yields the cusp and the complete interval above; the low-index and cap results exclude every integer in it. Multiple finite multibranch points are not a loophole: the source entrance's `I=1` conclusion already identifies the isolated multiplicity-two cusp and the source data used by the cap theorem.

## Verdict boundary

**First bad bridge: none.** The composition is valid for an actual plane Keller source with complete irreducible nonempty nonproper divisor, birational `A1` normalization of exact coordinate degrees `(4,10)`, intrinsic `I=1`, and literal first odd exponent `j=1` (equivalently the actual `a2=19` CAP-SI end). No upper bound on `e` is assumed. It does not close other infinity levels, other degree profiles, `I>=2`, reducible support, or unrestricted JC2. Its plane-specific cap input retains the actual source `S^3`; no dimension-free inference is made.
