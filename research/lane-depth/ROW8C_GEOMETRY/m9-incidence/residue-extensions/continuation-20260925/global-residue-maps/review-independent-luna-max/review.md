# Independent audit: simultaneous degree-three residue map

25 September 2026. **VERDICT: PASS WITH SCOPE.** The frozen rational-map
control has the stated degree, complete ramification, marked source-chart
orders, chart centers, and pole support. It shows that these curve and
valuation constraints alone do not contradict one retained-prime profile.
It does not realize an actual source or a Keller pair.

The requested OpenCode invocation of `openai/gpt-5.6-luna` with Max reasoning
returned `provider.no-route: Model unavailable`. This is a tool limitation,
not mathematical evidence. The audit below is a direct independent
calculation in this reviewer context; it is not attributed to a Luna Max
model response.

## Reviewed scope and freeze

Reviewed the frozen `result.md` at SHA-256
`df171344bc2f54aa1f27a61ae38ebc3318434e929c47ad5733edf5d45c1a351e`, its
author `freeze.json`, and all six pinned adapter/result/review files. The
candidate hash and all six input hashes match the author freeze both in the
worktree and at base commit
`fa05a2d86e2c48285ea1786edc3142394d5947f4`. That commit exists, has tree
`30c7bac88c40851662a1e334ea70a4c300eb1924`, and is an ancestor of current
`HEAD`. The candidate is absent at that base; the frozen addition patch is
hashed in `review-freeze.json`.

**REVIEWED SCOPE:** The degree-three map
\(q(u)=\alpha_0+\Delta u^3/(u^3+1)\), the displayed meromorphic \(x,y\),
their complete poles and marked expansions, the induced \(s,w\) chart
centers, and the distinction between the original source-open curve and
the finite curve over the affine target. No actual source realization is
reviewed or claimed.

**FIRST BAD BRIDGE:** None within the candidate's stated curve-and-valuation
control. The next unsupported bridge would be to identify these rational
functions with restrictions of one actual polynomial Keller source; the
candidate explicitly leaves polynomial membership and the surface Jacobian
identity open.

## Exact curve calculation

Let \(\Delta=\alpha_1-\alpha_0\ne0\). The numerator and denominator of
\(q\) have no common zero, so its degree is three. Its fibers satisfy

\[
q-\alpha_0=\frac{\Delta u^3}{1+u^3},\qquad
q-\alpha_1=-\frac{\Delta}{1+u^3}.
\]

Thus \(u=0\) is the unique point over \(\alpha_0\), with index three;
using \(v=1/u\), infinity is the unique point over \(\alpha_1\), also
with index three. The derivative is \(3\Delta u^2/(1+u^3)^2\). At each
root \(c^3=-1\), \(q\sim-\Delta/(3c^2(u-c))\), so these are three simple
poles and are unramified over target infinity. Every other finite fiber is
three distinct unramified points. The total ramification is \(2+2=4=2(3)-2\);
the table is complete.

In the frozen target frame,
\(\varphi_0=H\circ\nu_3=\tfrac7{16}z^2(8z^2+1)\) and
\(\varphi_1=\varphi_0+\tfrac1{16}\). A selected simple root \(\alpha_0\)
has \(\alpha_0^2=-1/8\), so both derivatives of the ambient coordinates
\(z^2,z^3+z\) are nonzero there: \(2\alpha_0\ne0\) and
\(3\alpha_0^2+1=5/8\). At a root \(\alpha_1\) of \(\varphi_1\),
\(\alpha_1\ne0\); also \(3\alpha_1^2+1\ne0\), since substituting
\(\alpha_1^2=-1/3\) into \(\varphi_1\) gives \(11/36\ne0\). Hence
\(q^2-\alpha_i^2\) and \(q^3+q-(\alpha_i^3+\alpha_i)\) each have exact
order three at the corresponding marked point, not merely a common
order-three curve parameter.

## Source-coordinate divisors and chart centers

Write
\[
B(u)=1+\frac{u^2}{2(u+1)^3},\quad
x=\frac{u^{10}+1}{u^2(u^3+1)^2},\quad
y=\frac{u^3}{(u^3+1)^2}B(u),\quad t=xy,\quad D=x^3y^2.
\]

At zero,
\[
x=u^{-2}(1-2u^3+O(u^6)),\quad
y=u^3(1+u^2/2+O(u^3)),\quad
t=u(1+u^2/2+O(u^3)),\quad
D=1+u^2+O(u^3).
\]
Consequently \(s=(D-1)/t=u+O(u^2)\) and \(w=s/t=1+O(u)\), so the
\(i=0\) chart center and finite chart coordinate are correct.

At infinity, with \(v=1/u\),
\[
x=v^{-2}(1-2v^3+O(v^6)),\quad
y=v^3(1+v/2+O(v^2)),\quad
t=v(1+v/2+O(v^2)),\quad
D=1+v+O(v^2).
\]
Thus \(s=(D-1)/t=1+O(v)\) and \((s-1)/t=O(1)\). More precisely,
\(D=1+v-11v^2/4+O(v^3)\) and
\(t=v+v^2/2+O(v^3)\), giving \((s-1)/t=-13/4+O(v)\). This verifies
the \(i=1\) chart center and finite chart coordinate. In both cases
\(D=1+i t+t^2w\) follows from the definitions of \(s,w\); \(D\) is a
unit at the marked point, and \(x=D/t^2, y=t^3/D\) hold identically.

At a root \(c^3=-1\), the numerator of \(x\) is
\(c^{10}+1=1-c\ne0\), and
\[
x\sim\frac{1-c}{9(u-c)^2}.
\]
For \(c\ne-1\),
\[
y\sim\frac{B(c)}{9c(u-c)^2},
\]
where \(B(c)\ne0\): otherwise \(2(c+1)^3+c^2=0\), which using
\(c^3=-1\) reduces to \(c(7c+6)=0\), impossible for such a root.
At \(c=-1\), the two factors give
\(y\sim-\tfrac1{18}(u+1)^{-5}\). At zero and infinity, \(x\) has
order-two poles and \(y\) has order-three zeros. The listed points are
therefore the complete pole support: \(x\) has order-two poles at
\(0,\infty\), and all three \(c\); \(y\) has order-two poles at the two
non-\(-1\) roots and an order-five pole at \(-1\). There are no other
denominator zeros.

The original source-open curve on which both \(x,y\) are regular is
\(\mathbb P^1\setminus\{0,\infty,c:c^3=-1\}\). The finite curve
\(q^{-1}(\mathbb A^1)=\mathbb P^1\setminus\{c:c^3=-1\}\) is a different
open set: it includes the two marked points, where \(x,y\) have poles.
This is compatible with the retained adapter, which places each marked
point in the finite normalizer but outside the original source \(X\).
It does not make \(x,y\) regular on the finite curve at those points.

## Surviving conclusion and non-claims

**CONDITIONAL SUFFIX THAT SURVIVES:** One rational normalization parameter
supports the two required index-three marked fibers, all infinity terms,
and one pair of meromorphic functions with both prescribed chart valuation
pairs and finite chart centers. Therefore the two marks plus the RH and
chart-valuation data alone do not exclude the same-retained-prime profile.

**NON-CLAIMS:** No map from the original affine plane is constructed. The
review does not show \(q^2,q^3+q\in\mathbb C[x(u),y(u)]\), does not extend
them to surface polynomials, and does not verify
\(dP\wedge dQ=dx\wedge dy\). The construction is not a finite surface
normalizer or an actual Keller source, and gives no exclusion or conclusion
for the m=9 carrier or JC2.

**REOPENING CONDITION:** Derive a common-source divisor/coefficient system
that certifies polynomial membership and the full surface Jacobian identity
across both marked charts and all points over target infinity.
