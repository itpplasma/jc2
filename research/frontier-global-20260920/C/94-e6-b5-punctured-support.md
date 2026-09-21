# The first-E6 B5 support residue is impossible

21 September 2026. DISCOVER / author proof; fresh independent review pending.
Research pin: `d5bfc6036cd084ade98ff4a903f96f0fdedeae9c`.
Scratch only: no repository edits, promotion, or geometric classification.

## Exact finite-action theorem

Let `a,b,c,d` be the standard-generator images in a finite transitive
`B5` action on `Omega`, where `|Omega|>1`, and suppose the image of `P5`
is transitive. Let `R1,R2,R3,R4` be subsets satisfying

    R1 subset Fix(a), R2 subset Fix(b),
    R3 subset Fix(c), R4 subset Fix(d).

For each point let `s(x)=#{i:x notin Ri}` and put

    T = sum_x binom(s(x)-1,2),
    C123 = Omega \ (R1 union R2 union R3),
    C234 = Omega \ (R2 union R3 union R4).

Assume `|C123|=|C234|=:c0`. Then

    T-c0 != 1.                                             (1)

Here every `s(x)>=1`: membership in all four Ri would make x fixed by
every standard generator, contradicting nontrivial transitivity. Thus
the binomial expression is unambiguous and is zero when s=1 or s=2.

The equality of triple cardinalities is the only retained-set transport
condition needed in this theorem. In the intended geometric application,
the stronger condition is an equivariant family `R_h subset Fix(h)` on
the conjugacy class of a standard half-twist, obtained from a subset
invariant under its full centralizer. The braid `delta=abcd` conjugates
`(a,b,c)` to `(b,c,d)`, so it carries C123 to C234 and supplies that equality.
Equal cardinalities of the individual Ri are not used separately below.

## A singleton triple cannot be fixed by the fourth generator

We first prove a lemma valid on an arbitrary set, with no transitivity or
finiteness assumption. Suppose a,b,c,d satisfy the B5 Artin relations and

    Supp(a) intersect Supp(b) intersect Supp(c) = {x}.

Then `d(x)!=x`.

For completeness, here is the elementary singleton-support argument from
C/51, independently reviewed in C/56. Let `O=<a,c>.x`. Because a and c
commute and both move x, neither fixes any point of O. Thus b fixes
every point of `O\{x}`. If z is in that set and `a(z)!=x`, b fixes z
and a(z), so evaluating `aba=bab` at z yields `a^2(z)=a(z)`, impossible.
Hence a maps every member of `O\{x}` to x. Injectivity and a(x)!=x
force `O={x,z}`, and both a,c swap x,z while b fixes z.

Put `p=b(x)`, which differs from x,z. The two adjacent braid relations,
evaluated at z, give `a(p)=c(p)=p`. Evaluating `aba=bab` at x gives
`b(p)=x`. Consequently

    Q={x,z,p},   a|Q=c|Q=(x z),   b|Q=(x p).                (2)

Now suppose d fixes x. Since d commutes with a and b, it also fixes
`z=a(x)` and `p=b(x)`. Evaluate the remaining relation `cdc=dcd` at x:

    cdc(x)=x,                    dcd(x)=z.

This contradicts x!=z, proving the lemma. Equivalently, on Q the relation
would force `c^2=c`, although c is a nontrivial transposition there.
No assumption that `<a,b,c>` is transitive on Omega occurs at any step.

## Proof of the theorem

Suppose for contradiction that `T-c0=1`. For a point failing s tests,
let q(x) count the windows 123 and 234 entirely contained in its failed
indices. Directly by s=1,2,3,4,

    q(x) <= binom(s(x)-1,2).

Indeed the possible upper bounds for q are respectively 0,0,1,2,
while the weights are 0,0,1,3. Summing gives

    2c0 = sum_x q(x) <= T = 1+c0,

so `c0` is either 0 or 1.

Let `t(x)` be the number of standard generators actually moving x and
let `W=sum_x binom(max(t(x)-1,0),2)`. As `Ri subset Fix(g_i)`, every
moved test is a failed retained test, so `t(x)<=s(x)` and `W<=T`.
The reviewed support-weight theorem C/60--61 gives `W>=2` under the
assumed P5-transitivity. Thus c0=0, which would give T=1, is impossible.

It remains that `c0=1,T=2`. Write `C123={x}` and `C234={y}`. These
singletons are disjoint: if x=y, that point fails all four tests and
alone contributes 3 to T. Thus

    failed indices of x = {1,2,3},
    failed indices of y = {2,3,4}.

Each contributes 1 to T, exhausting T=2. Every other point fails at
most two tests. Since `2<=W<=T=2`, both x and y must actually be moved
by all three generators whose tests they fail. In particular

    Supp(a) intersect Supp(b) intersect Supp(c) = {x},
    x in R4 subset Fix(d).

The singleton lemma just proved makes these two assertions incompatible.
This proves (1).

## Exact consumer and remaining scope

The first-E6 source-Euler adapter in Sol's packet assumes actual marked
Bn factorization, full-centralizer retained-set transport, the stated
local E6 retained-label compatibility, and pure-braid transitivity. For
n=5 it gives exactly `1=T-|C123|` after conjugating the marked cluster.
The theorem above contradicts that equation. Together with the window
count already established for n=4 and n>=6, the finite-action obstruction
therefore covers every n>=4, conditional on those geometric adapters.

This closes only the n=5 permutation residue. It does not prove that a
degenerate complement action factors through the root quotient, that the
root-map kernel acts trivially, that the degenerate normal peripheral
image is the full centralizer, or that the local retained-label formula
holds for an arbitrary source. It makes no unconditional first-E6 or
unrestricted-JC2 claim.

## Frozen evidence and finite controls

The following source files match the displayed research pin exactly
(`git diff <pin> -- <four paths>` returned no output):

    C/51-single-common-moved-point.md
      add0ca4e425a94da6da2a4a589797c448b864697c6442751585d375638539512
    C/56-luna-review-single-common-support.md
      bbe12ff179f3e87287bea12c15dfb8aa7cd5a7b3c6e255c7d580876dd3539947
    C/60-general-braid-support-weight.md
      d9c18845d14f943698fab9d089335178e0e6eb1cd1abfb9b11ad4f10336c92cf
    C/61-luna-review-general-braid-support.md
      492d8639096338ffe5fb0dbefa0dc9c715cfae1f8509f4fed036f9903b08cb45

Their path prefix is `research/frontier-global-20260920/`.
Sol's contextual packet was read at SHA-256
`41c6bd81bc8b1e794d9c9eb76d3901d20fcb30aedabf823b55563cba14ea635f`.
The finite theorem above does not import its geometric claims as proved.
Sol independently found the same residue argument and handed it over
during this check; the proof here adds the direct fourth braid-relation
contradiction, without the unnecessary final global-transitivity step.

Executed `python /tmp/astra-e6-b5-support-check.py`, exit 0. It enumerates
all B4 triples in S3 and S4 with singleton common support, then every
possible fourth permutation fixing that point and commuting with the
first two generators, and tests the final braid relation independently.

    S3: 6 singleton triples; 6 fourth-generator candidates; 0 extensions.
    S4: 24 singleton triples; 24 candidates; 0 extensions.
    Positive-weight patterns with T=2,c123=c234=1: only {123,234}.

These bounded controls do not replace the universal proof. Script SHA-256:
`3e8fb2fb6c12757533d3f2854dafece5ccb3665208637316ec680244af1d967f`.

MODE / RESULT: DISCOVER / complete conditional B5 finite-action exclusion.
FIRST GAP: none in the finite theorem; fresh independent review pending.
SURVIVING CONDITIONAL SUFFIX: marked first-E6 Euler plus retained transport
and P5-transitivity is impossible in degree n=5.
EXTERNAL GAPS: marked root factorization, peripheral retention, local source
compatibility. No assumption about transitivity of the local B4 restriction.
NON-CLAIMS: arbitrary degenerations, geometric classification, JC2 closure.
