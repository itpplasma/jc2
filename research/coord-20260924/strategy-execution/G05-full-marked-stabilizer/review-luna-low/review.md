# Independent Luna Low review: G05 full marked stabilizer

**Verdict: PASS WITH SCOPE.** I found no invalid bridge in the exact
substitution or the stated exclusion of the `U_a L_b U_c` family. The result
correctly leaves the full marked stabilizer open. It establishes no JC2
conclusion and constructs no Keller source.

## Frozen packet and provenance

I checked the packet at base `de4c2a107186eeec260021c83740fa3a409a2290`.
The candidate SHA-256 is
`12f33f6e156b31c4f3719837c789bc421a12a778bd077742fad47f69c143ee34`;
the patch SHA-256 is
`444676b2a92eeced263e55fc762f76d17a88a8be99ce99d84bda1a140fe9442a`.
The oracle SHA-256 is
`8f9a9e33c436431d3ed2737bace5b2c93fc42009ba7a0e7cc13c96b24a816d43`,
and the saved output SHA-256 is
`b6c28307f807a3020fae605e78aaef9f67de76af2b2f200816b793c8d5fef503`.
All match `freeze.json`. The recorded empty-stderr hash also matches.

I verified the prerequisite source hashes: marked-shear proof/review
`604d7458…2224ec` / `00e08ab6…fb919`; S17 proof/review
`ce02e79f…b926812` / `962d2756…f87bb`; S18 result/review
`b0ac132e…8d04b5` / `e3566faa…57951`; and T06 result/oracle
`703ace79…732ef01` / `93417529…b7992c`. These are the source pins stated
in the packet. I read the required frontier, live-plan opening, frontier proof
context, exact marked-shear theorem and review, S17 and review, S18 and
review, T06, and the computation rules in `docs/agent/mathematical-contract.md`.

The frozen command `timeout 120 python3 …/oracle.py` exits 0 and reproduces
the saved JSON. This is a finite rational specialization (`a=2,b=3,c=5`),
not a universal proof. I independently reconstructed the symbolic
substitution below; that derivation, rather than the finite replay, supports
the all-nonzero-coefficient claim.

## Symbolic audit

In the fixed chart `x=B/t^2`, `y=t^3/B`, the successive coordinates are
`u=x+c y^2`, `v=y+b u^2`, `X=u+a v^2`, `Y=v`. Factoring gives exactly

`u=B t^-2(1+alpha)`, `alpha=c t^8/B^3`,

`v=b B^2 t^-4 C`, `C=(1+alpha)^2+beta`,
`beta=t^7/(b B^3)`,
`X=a b^2 B^4 t^-8 A`, `A=C^2+eta`,
`eta=(1+alpha)t^6/(a b^2 B^3)`.

Consequently `t'=XY=ab^3 B^6 t^-12 AC` and
`B'=X^3Y^2=a^3b^8 B^16 t^-32 A^3C^2`. At a finite nonzero D0 residue
`B0`, each correction has positive t-order and `A,C` have residue 1.
The leading coefficients of `t'` and `B'` are nonzero for all nonzero
`a,b,B0`; no cancellation can change orders `-12,-32`. These are incompatible
with preservation of the D0 valuation. On E (`B=1+ts`),
`(B'-1)/t'` has leading term `a^2 b^5 t^-20`. On either M chart, using
`w_i'=(B'-1-i t')/(t')^2 = X-1/(t')^2-i/t'`, the `X` term has leading
order `-8` and the other terms have positive order, so the result has order
`-8`. Thus the residue coordinates have poles; their lower-order terms
cannot cancel the stated leading terms.

For the general exponents in the packet, the same calculation uses the
fixed chart `x=B/t^2,y=t^3/B` and

`alpha=c t^(3r+2)/B^(r+1)`,
`beta=t^(2m+3)/(b B^(m+1))`,
`C=(1+alpha)^m+beta`,
`eta=(1+alpha)t^(2mn-2)/(a b^n B^(mn-1))`,
`A=C^n+eta`.

For `m,n,r>=2`, every correction has strictly positive t-order. The
leading orders are `ord(t')=-2m(n+1)`, `ord(B')=-6mn-4m`,
`ord(s')=-4mn-2m`, and `ord(w_i')=-2mn`. The leading coefficients contain
only nonzero powers of `a,b,B0`, so exceptional coefficient cancellation
is impossible under the stated `abc != 0` and `B0 != 0` hypotheses. The
`w_i'` leading term comes from `X`; `1/t'` and `1/(t')^2` have positive
orders. Hence every member of precisely this `U_n L_m U_r` family fails
already at D0 and also has the stated E/M poles. Degrees `m,n,r>=2` and
nonzero shear coefficients are essential to this calculation.

The use of the same ordered source charts is consistent: all are evaluated
through `t=xy`, `B=x^3y^2`, `E:B=1+ts`, `M_i:s=i+tw`, with the transformed
chart coordinates formed from `t'=XY`, `B'=X^3Y^2`. In particular the M
identity is an algebraic rewrite of the chart definition, not a change of
marking or an assumption that the transformed point remains in the chart.
A pole is exactly the failure of the required finite residue coordinate.

## Scope, controls, and remaining class

The exact excluded family is the three-factor reduced shape `U L U` with
both outer factors upper and middle factor lower, all three nonlinear and
with nonzero coefficients. This is not a result about arbitrary reduced
Jung words. It does not prove that all words containing a lower factor fail,
and it does not promote the reviewed high-tail upper-shear subgroup to the
full stabilizer.

The marked-shear review supports only the subgroup `(x+h(y),y)` with
sufficiently high tail for the specified finite jets; residue-only affine
scope is `(x+b y,y)`. S17 is conditional on an actual split Keller source
and preserves the specified source markings under upper shears. S18 classifies
only its affine stabilizer. T06's lower-shear check excludes the
swap-conjugate upper shear at its stated E valuation; it does not supply a
composite normal form. Those sources are controls and do not enlarge G05's
claim.

No reduced word is shown to survive. The first lower-containing reduced
shape not excluded by this packet is a two-factor `U L` or `L U` shape; the
packet's theorem starts at `U L U`. Longer alternating words, including
length four and above, also remain unclassified. Thus the first surviving
*class of possibilities* is untested, not a verified stabilizer element.
The exact surviving established subgroup remains the high-tail upper shears
(and the affine residue-only subgroup stated above).

There is no bad bridge inside G05's claims. The first open bridge for a full
stabilizer theorem is from excluding this one `U L U` family (plus the cited
single lower-shear/affine controls) to excluding every reduced word with a
lower factor, including possible cancellation after further alternation.
No such monotone invariant or all-word cancellation argument is supplied.

The conditional suffixes from S17 and marked-shear remain: if an actual
source with their hypotheses exists, admissible upper shears preserve its
full J and the specifically marked charts/finite jets; the reviewed
capacity consequence is `C(P)>=4`. Neither strict capacity `>4`, a width
bound after normalization, existence of a source, nor transport of unrelated
markings follows here. There is no width descent, source exclusion, or JC2
result.
