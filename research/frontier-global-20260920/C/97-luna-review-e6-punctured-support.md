# Independent Luna proof audit: first-E6 punctured support

VERDICT: PASS, with an explicitly conditional geometric scope.

The finite B5 theorem in the Astra packet is correct. The consecutive-window
argument in Sol's packet is also correct, so the conditional first-E6 Euler
obstruction covers `n=4` and `n>=6`, while the B5 theorem closes `n=5`.
This yields no unconditional E6 exclusion: the source-to-Euler adapter still
requires actual C/31 hypotheses, marked `B_n` factorization, full-centralizer
retained transport, pure-braid transitivity, and the local E6 branch-label
compatibility. Root-map injectivity and degenerate peripheral surjectivity are
not proved or used as premises here.

## Frozen evidence

- Sol packet: `/tmp/sol-degenerate-graph-dual.md`
  - SHA-256 before reading and after audit: `41c6bd81bc8b1e794d9c9eb76d3901d20fcb30aedabf823b55563cba14ea635f`
- Astra packet: `/tmp/astra-e6-b5-support.md`
  - SHA-256: `52fc592b4dafbd2e13d8156fb1bef5eeb38a82e005324bd3582acd9a50249030`
- Checker: `/tmp/astra-e6-b5-support-check.py`
  - SHA-256: `3e8fb2fb6c12757533d3f2854dafece5ccb3665208637316ec680244af1d967f`

## First bad bridge

None in the finite permutation theorem or in the window-count theorem under
their displayed hypotheses. The only geometric bridge that must remain an
assumption is Sol's replacement of the one C/31 E6 branch label by
`R_1 intersect R_2 intersect R_3` (Sol lines 77--90). C/31's finite-
normalization argument supplies this once the three marked slice paths are
the actual local branch transports; marked factorization and centralizer
invariance by themselves do not establish those source-label paths. The
packets correctly record this as local E6 retained-label compatibility, so it
is a conditional applicability obligation rather than an unannounced proof.

## Finite B5 theorem

Let `s(x)` count failed retained tests, `T=sum binom(s(x)-1,2)`, and let
`C123,C234` be the two triple complements of common cardinality `c0`.
Nontrivial transitivity gives `s(x)>=1`: a point in all four retained sets
would be fixed by every standard generator.

For the failed-index set of one point, the number of contained windows
`123,234` is at most `0,0,1,2` for `s=1,2,3,4`, respectively, whereas its
weight is `0,0,1,3`. Hence

    2*c0 <= T.

If `T-c0=1`, then `c0<=1`. The case `c0=0` gives `T=1`, contradicting the
independently reviewed pure-braid support bound `W>=2`, because
`t(x)<=s(x)` implies `W<=T`.

For `c0=1,T=2`, write `C123={x}` and `C234={y}`. They cannot coincide:
that point would fail all four tests and alone contribute `binom(3,2)=3`.
Thus `x` fails exactly `123`, `y` exactly `234`; they consume all of `T`,
so every other point fails at most two tests. Since `W>=2` and `W<=T=2`,
both `x` and `y` are actually moved by all three generators whose tests they
fail. Therefore

    Supp(a) intersect Supp(b) intersect Supp(c)={x},
    x in R4 subset Fix(d).

The singleton lemma contradicts these two facts.

### Singleton-support lemma check

Assume `Supp(a) intersect Supp(b) intersect Supp(c)={x}` and suppose `d`
fixes `x`. In `O=<a,c>.x`, commutation and movement of `x` imply that both
`a` and `c` move every point. Thus `b` fixes `O\{x}`. If `z` is there and
`a(z)!=x`, the relation `aba=bab` gives `a^2(z)=a(z)`, impossible; hence
injectivity forces `O={x,z}`, with `a,c` both swapping `x,z` and `b(z)=z`.
Writing `p=b(x)`, the two adjacent braid relations at `z` give
`a(p)=c(p)=p`, and `aba=bab` at `x` gives `b(p)=x`. Since `d` commutes
with `a,b`, it fixes `z,p`; but `cdc=dcd` at `x` gives respectively
`x` and `z`, a contradiction. No transitivity of `<a,b,c>` or finiteness is
used. The supplied checker also returned exit 0: six S3 and 24 S4 singleton
triples, no B5 extensions.

## Sol's E6 Euler and window arithmetic

The topological bookkeeping is consistent. Replacing two cusps plus one node
by one unibranch E6 changes the normalization preimage count by `-3` and the
node count by `-1`; hence `beta'=(r-1)^2-3`, `chi(A2\D)=nu-1`, and the
smooth-stratum coefficient changes by `+3d`. Removing the three ordinary
pair terms and inserting the E6 branch count gives exactly

    1 = T - [mu-3d + pair12+pair13+pair23 - triple]
      = T - C_E,

where `C_E` is the complement of the union of the three retained sets. The
pointwise form is valid because a point failing all three tests has `s>=3`,
so its `binom(s-1,2)` contribution is at least one.

For all consecutive windows, equivariance makes their complements have one
cardinality `c`. If `q(x)` counts length-three windows contained in the failed
indices, then `q(x)<=max(s-2,0)<=binom(s-1,2)`. Thus
`(r-2)c<=T`; under `T-c=1`, `(r-3)c<=1`. For `r>=5` this forces `c=0,T=1`,
contradicting `W>=2`. For `r=3` the pointwise identity gives `T=c`, not one.
The sole remaining case is `r=4`, exactly the B5 theorem above.

## Applicability boundary

The conditional suffix is therefore:

- if C/31's actual affine-source Euler adapter applies;
- if the local root action is genuinely marked through `B_n`;
- if full-centralizer transport gives the equivariant retained sets;
- if the E6 three slice tests are the actual transported labels on its single
  analytic branch; and
- if C4/pure-braid transitivity is available,

then the first-E6 Euler equation is impossible for every `n>=4` (pointwise
for `n=4`, windows for `n>=6`, and B5 support for `n=5`). The finite theorem
does not need local B4 transitivity.

The packets do not prove marked factorization for a degenerate complement,
triviality of the local torus-knot kernel, full degenerate peripheral
centralizers, or the source's local label paths. No global E6 exclusion,
fingerprint theorem, or JC2 conclusion follows.

REOPEN if the actual local marked paths fail to identify all three `R_i` with
the single E6 branch label, if C31's affine-source hypotheses are absent, or
if a finite B5 action satisfying the displayed hypotheses violates
`T-c0!=1`.
