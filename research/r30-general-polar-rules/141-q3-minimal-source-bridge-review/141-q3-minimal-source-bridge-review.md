# Independent review 141: q=3 minimal-source bridge

19 September 2026. This is an independent audit of the H1/H2 lemma and
chart-adapter warning in 140-q3-minimal-source-bridge. It consumes the
independently audited minimal-source front end at its frozen scope. It does
not audit H3, packet-13 residual equations, or any JC2 conclusion.

## Frozen inputs and replay

The review was run at
HEAD=0ca03b08843e412bdc70a41ecd61c859d347e06f. The worktree contained the
untracked author directories 140-native-rns-dual-discovery and
140-q3-minimal-source-bridge; they were not modified. Input hashes are:

| input | SHA-256 |
|---|---|
| 140-q3-minimal-source-bridge.md | b98e9f069d9514adc6a715514a545e178a293f372303fe490e30247253541663 |
| check_q3_minimal_source_bridge.py | 8f06dc44d7ce3e1d3e954a76fe72c1592f74b3df727e07e5de9bbd4f941c4a58 |
| q3-minimal-source-bridge.json | ea6aef88bc3b13ee09502d5b7e6f25e204acd8b9cf77fe49557c08bccee6dd80 |
| general-pq-carry-20260911/unrestricted-minimal-source-front-end.md | 900daedb078161b766e7014f38c28cc8196322b81c947abf4a6e624c20d21637 |
| r24-common-prefix/13-q3-smallest-source-polar-budget.md | 1a969cc39a047430d1649a533f6774cde43f5b34105a2d813d23a9fd235240c4 |
| tail-compatibility-20260910/positive-weight-principle-review.md | de78103d6f08d0911b690bcc6f4c8b1071fd5d843d61c220d2bf12c3e6962ea7 |
| two-line-compatibility-20260910/outer-face-independent-audit.md | 77cfe888fd0205aa78b4989b1cad4f01c23d719b6aa96d35995b84ace1f1f38e |

Replay used a temporary receipt destination:

~~~
python3 research/r30-general-polar-rules/140-q3-minimal-source-bridge/check_q3_minimal_source_bridge.py --json-out /tmp/q3-minimal-source-bridge.XXXXXX.json
~~~

The output was PASS_SCOPED_H1_H2_WITH_ADAPTER_GAP; the temporary receipt was
byte-identical to q3-minimal-source-bridge.json. The checker hash and frozen
front-end/packet-13 hashes also agree with the receipt.

An independent arithmetic replay, not importing checker functions, returned:

~~~
PASS: independent H1/H2 divisibility and chart-level arithmetic
~~~

It checked the degree scale, odd sample scales, packet face points, strip
values, and the fact that the full rectangle itself has minimum i-2j=-12 at
(0,6).

## Reviewed statement and H1/H2 reconstruction

The front-end theorem is used only in this form: a globally ordinary-degree-
sum-minimal genuine Keller counterexample can be put in literal source
coordinates with

~~~
0 < alpha < beta,       gcd(alpha,beta)=1,
s_source > p_source >= 2,
p_source does not divide s_source,
top(P)=(x^alpha y^beta)^p_source,
top(Q)=beta_Q (x^alpha y^beta)^s_source,  beta_Q != 0,
supp(P) subset [0,alpha*p_source] x [0,beta*p_source],
supp(Q) subset [0,alpha*s_source] x [0,beta*s_source].
~~~

This is precisely the audited front-end output after renaming its mate
exponent q to s_source, so it cannot be confused with packet 13's passport
label q=3. The renaming is mathematically necessary and is handled
consistently in the note and checker.

At the proposed match

~~~
(alpha,beta,p_source)=(2,3,2),
~~~

the front-end gives

~~~
top(P)=x^4 y^6,             supp(P) subset [0,4] x [0,6],
[x^4 y^6]P=1,
top(Q)=beta_Q (x^2 y^3)^s_source,
supp(Q) subset [0,2*s_source] x [0,3*s_source].
~~~

The ordinary degrees are

~~~
deg(P) = (2+3)*p_source = 10,
deg(Q) = (2+3)*s_source = 5*s_source.
~~~

The front-end's global-minimality conclusion is deg(P) does not divide
deg(Q). Since the common factor 5 cancels, this is exactly
2 does not divide s_source. Hence s_source is odd. This proves the claimed
nonzero P corner, actual Q rectangle, nonzero Q corner, and odd actual scale
at the matched front-end chart. No gcd(s_source,p_source)=1 was smuggled in:
the front end explicitly allows arbitrary gcd of the mate exponents.

Therefore the H1/H2 suffix is valid conditional on the parameter match and
the front-end chart being the chart consumed by H1/H2. It does not yet place
an arbitrary packet-13 passport source in that chart.

## Independent audit of the packet-13/front-end mismatch

Packet 13 uses its native toric chart

~~~
x=T Z,       y=T^(-2) Z^(-1),
Delta_packet = 2*3-2 = 4,
wt_T(x^i y^j)=i-2j.
~~~

Its normalized q=3 source family contains the selected level

~~~
i-2j=-8,
support = {(0,4),(2,5),(4,6)}.
~~~

The front-end matched parameters instead have

~~~
Delta_front=beta-alpha=1,
j-i <= p_source*Delta_front = 2
~~~

The three packet-level monomials have j-i values 4, 3, and 2 respectively.
Thus (0,4) and (2,5) violate the front-end signed strip, while (4,6) is on
its boundary. The arithmetic mismatch is exact and is independently
replayed by the checker.

There is one wording boundary worth preserving. The set
{(0,4),(2,5),(4,6)} is the packet-13 selected weight level and actual native
face under its coefficient equations; it is not the extremal face of the
bare rectangle [0,4] x [0,6]. The bare rectangle has a lower i-2j value
-12 at (0,6). This does not weaken the adapter warning: the packet's actual
face monomials (0,4) and (2,5) still violate the front-end strip if the two
charts were silently identified. The note's conclusion should be read with
this selected-level qualification, not as a claim that rectangle arithmetic
alone creates the packet face.

The source substitutions are also genuinely different. The front-end's
literal chart at alpha=2,beta=3 starts with x=z^3 and y=z^(-2)t (after its
constant-prefix normalization), while packet 13 starts with
x=T Z and y=T^(-2) Z^(-1), followed by Z=1+T^4 W. No equality between z,t
and T,Z, nor a legal polynomial source/target operation converting one chart
to the other, is supplied. The packet/front-end adapter is therefore an
actual open bridge, not a cosmetic parameter rename.

## Verdict

**VERDICT: PASS WITH SCOPE.**

The H1/H2 lemma is correct at the exact matched minimal-source hypotheses:
the parameter rename is sound, ordinary-degree divisibility gives odd
s_source, and the front-end supplies the full Q rectangle and nonzero
corners. The checker is an exact arithmetic witness and replayed
byte-for-byte.

The chart warning is also correct. The first downstream unsupported bridge is

~~~
literal packet-13 q=3 passport/source
  => the same matched (alpha,beta,p_source,s_source) front-end chart
     with the front-end signed strip and marked coordinates.
~~~

No repair to the mathematics of 140 is required. A textual clarification
should call the -8 set the packet-13 selected face/weight level, rather than
the extremal face of the rectangle by itself.

## Conditional suffix and nonclaims

Once the source-faithful chart/parameter adapter is supplied, H1/H2 follow
from the front end as stated. Packet-13 H3 data remain independent: its
leading-face conditions, finite nonzero root, direct lambda condition,
constant prefix, affine submersion, reduced fibers, contacts, and 24-unit
budget are not derived here.

This review does not establish a universal q=3 passport reduction, a chart
adapter, fixed-partition closure, a Keller counterexample, H3, or JC2.

REOPENING CONDITION: provide a legal source/target operation or a theorem
identifying packet 13's native chart with the matched minimal-source front-end
chart, including all strip and marked-support data. Do not import the
front-end strip into packet 13 before that adapter is proved.
