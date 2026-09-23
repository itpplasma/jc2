# Independent Luna review: original lower-edge denominator filter

**Verdict: INDEPENDENT-PASS-WITH-SCOPE (IPWS)** for the conditional theorem
in `../proof.md`. I found no invalid bridge in the polynomial auxiliary,
certificate-preserving Laurent shear, positive angular interval, or
last-crossed-edge divisibility argument. The result applies only when the
actual original pair already has the stated chart, degree ratios, and edge
(A); it supplies no producer for those hypotheses and proves no general
row-8c admission or Jacobian-conjecture conclusion.

## Frozen inputs and source checks

I reviewed `proof.md` at SHA-256
`8f166014e25e21e3fa365d67729c0ab16dc097b080979c2b31bfdbc25930c850`,
with `check.py` SHA-256
`6789f363195931cedddfb4e35bd08374cedfcd54227b1d5e4fa9944733655d1c`,
against base commit `196400005f1c3a90423ea1fbe422fc7690f8f1d0` and patch
SHA-256 `997cee65ddf95497c286ca8433818a79d7ac63867ae1c44bf1b46eec38c93f51`.
The base equals the checked-out HEAD and the candidate patch digest matches
`freeze.json`. I inspected the exact GGV arXiv:1401.1784v3 PDF, SHA-256
`8b4267512c438c7ceda7e30cb63c225a554cf0d2195dc6325e9d1e42ab520c60`,
printed pp. 8 and 41 (PDF pages 8 and 41): Theorem 2.6, Remark 2.5,
Proposition 7.3, and Corollary 7.4. The source says the power exponent is
`qm`, the interval ends at but excludes the initial direction, and the
auxiliary from Theorem 2.6 is the one used by the corollary. This matches
the proof's use. I also read the scoped G44 polynomial-consumer review and
the closest hostile control, the last-crossed-edge filter; this review does
not import their G44-specific conclusion.

## Reconstructed argument

For the assumed genuine edge, `v_eta(P)=2g(b-3a)>0` and `eta` has positive
coordinate sum. Theorem 2.6 applies to the actual polynomial outputs in
coordinates `(X,Y)=(f+lambda,u)`. It supplies a polynomial auxiliary `F`
of weight `b-a`, with start aligned with `(6g,2g)` or equal to `(1,1)`.
If the latter, every nonnegative integral monomial on that homogeneous line
has `j>=1`, satisfies `ai=b(j-1)+a`, and has strictly increasing `i-j`
with `j`; so start `(1,1)` forces `F` to be a scalar multiple of `XY`.
Remark 2.5 then forces the genuine initial form of `P` to be a monomial,
a contradiction. In the aligned case `st_eta(F)=(3t,t)` and its weight
forces `t(b-3a)=b-a`; polynomiality makes `t` a positive integer. With
normalized common start `(3g,g)`, the reduced denominator in Corollary 7.4
is exactly `q=g/gcd(g,t)`.

The expansion at the actual `E1` gives `c1=-beta4`,
`c2=-(beta3+lambda beta4)`, and
`res(X^3 Z)=res(L)-beta2-2lambda beta3-lambda^2 beta4` for
`Z=Y-c1X^-1-c2X^-2`. The latter residue is transcendental. Since both
correction weights `a,2a` are below `b`, substitution preserves every
eta-initial form, including the initial form of the actual `G0` certificate
and the resulting auxiliary. The substitution is a Laurent automorphism
with Jacobian one and integral exponents. Thus Corollary 7.4 applies to the
transformed actual pair in `C[X,X^-1,Y]`, still with ratios `m:n=2:3`,
normalized start `(3g,g)`, and the same denominator `q`. The ordinary and
`Y` degrees are unchanged because every correction has lower respective
degree.

For each support point on the eta face other than `T=(6g,2g)`, the point
is `T-k(b,a)` with `k>0`; hence its `i-j` is strictly smaller. Thus `T`
is the unique start endpoint. With `omega=(1,-3)`, `omega(T)=0` and
`eta(T)>0`. Every direction strictly inside the clockwise arc eta-to-omega
is a positive linear combination of eta and omega with positive eta
coefficient, so its support value at `T` is positive. At omega, the
valuation calculation gives `v_omega(H)=2>0`. In particular every crossed
edge in this arc has positive support value throughout the preceding arc
from eta. Such edge directions are candidates in the definition of
`(rho_tilde,sigma_tilde)` in Proposition 7.3, and therefore lie in the
Corollary 7.4 interval. The same is true if an edge occurs at omega.
This checks the endpoint and orientation point where interval slippage
would invalidate the argument.

For any nonzero integral Laurent `H`, grouping terms by
`k=i-3j` gives a nonzero coefficient polynomial in `X^3 Z` times `X^k`.
Its residue cannot vanish because `res(X^3Z)` is transcendental. Therefore
`nu(H)=-v_omega(H)` for the whole carrier, not merely for a finite jet.
Since `nu(H)=-2`, the terminal maximum is `2`. At every crossed edge,
Corollary 7.4 makes the initial form an `(2q)`-th power in the integral
Laurent carrier, so both edge endpoints lie in `(2q)Z^2`. The finitely
many exposed edges have a last crossing: after it the winning endpoint
persists to omega, or, if the last crossing is at omega, either endpoint
attains the terminal maximum. Evaluating `(i,j) -> i-3j` on that endpoint
shows `2q | 2`, hence `q=1` and `g|t`.

Finally, `gcd(a,b-3a)=1`, so integer `t=1+2a/(b-3a)` forces
`b-3a | 2`. The two listed cases and parity condition follow directly;
the examples `eta=(-1,4)` and `eta=(-1,5)` give `t=3` and `t=2` as stated.

## Concrete support controls and scope

The non-Keller support control in the proof is a useful falsifier for any
attempt to infer power propagation from the edge and pole numbers alone.
At `d=8`, for
`H=X^24Y^8+X^20Y^7+X^2`, the first two points both have eta-weight `8`,
with `T=(24,8)` the unique start endpoint since their `i-j` values are
16 and 13. At omega their values are `0`, `-1`, and `2`, respectively.
Thus the terminal pole is 2 while the support edge can end at `(2,0)`,
which is not in the required high-power lattice. This does not contradict
the theorem: the control has no asserted Keller mate or certificate. It
pinpoints why the Keller-specific propagation is essential. The proof's
other degree/pole controls likewise do not purport to be Keller pairs.

The exact scope is the original-plane subclass satisfying the chart
expansion and actual valuation, ratios `deg(P):deg(Q)=deg_Y(P):deg_Y(Q)=2:3`,
and the specified genuine eta edge with both starts in (A). The proof does
not establish that an admitted chart has such an edge, that its ordinary
degrees are `(8g,12g)`, or that eta is `(-1,4)`. The degree-22 G44 example
is an instance; `g>=4, eta=(-1,4)` is excluded within this subclass. The
separate common-chart edge producer and all-degree chart admission remain
outside this result. I found no defect requiring a narrower scope than the
author's stated conditional theorem.
