# Independent Luna review: G44 original-frame edge adapter

23 September 2026. **VERDICT: INDEPENDENT-PASS-WITH-SCOPE.** Under the exact
original-plane common TD/T chart, the (11,33) standard predecessor, and the
G44 cell hypotheses in the frozen proof, both stated original-frame sloping
edge powers follow. This is a positive necessary-edge result. It excludes no
G44 pair, admits no arbitrary row-8c source to the chart, and does not prove
JC2.

## Frozen inputs

- Base commit: `3b450b37f4eb5cf7e227326eb9d2e531506301ee`.
- Candidate patch SHA-256:
  `159cd9ef9ae318e2a1d00d8b20827debc5953ad490d3bcb860cda40ea0212b19`.
- `proof.md` SHA-256:
  `023699db74877ef11a2464bc1bfa3de591567f0e5e586ee02982aee37fdfb3a5`.
- The patch digest, proof digest, and base match the frozen manifest and
  checkout. The local GGV17 and GGHV17 PDFs match the hashes in that manifest.

I read the exact common-chart d22 proof/review, the GGHV17 Theorem 2.20 and
its d22 complete-chain row, the GGV17 Theorem 2.6 and Corollary 7.4, and the
scoped D18 G3 and G1' proofs/reviews. I treated their chart and source
hypotheses at their stated scope.

## Lower face and auxiliary

The table row is `A0=(11,33)`, `A1=(19/4,8)`, with transition direction
`(4,-1)`. Clause 7 of Theorem 2.20 cannot produce this successor: its
original-frame scaled corner would be integral, whereas `2 A1=(19/2,16)` is
not. Clause 8 therefore applies with `l1=4`; its multiplicity is
`m_lambda=2*8=16`. Clause 13 makes `A0'` the original pair's last lower
corner. A point on its valid edge has the form `(11-k,33-4k)` for integral
`k`; nonnegativity gives `k<=8`, while its required positive `(1,-1)` value
gives `-22+3k>0`, hence `k=8` and `A0'=(3,1)`.

The original P face is consequently `U^6 V^2 p(U V^4)`, with degree 16 and
nonzero constant term in `p`. Clause 8 supplies a nonzero root of
multiplicity 16 in the face polynomial in `z=U^(1/4)V`. Since `z -> z^4`
is unramified there and `p` has degree 16, `p` is a scalar multiple of
`(t-alpha)^16` for `alpha != 0`. The paired Q face follows from the vanishing
leading bracket and the coprime 2:3 weights. This identifies the lower
endpoint in the original polynomial frame; it does not substitute the
fractional successor `A1` for that endpoint.

The auxiliary equation has the corrected sign in the candidate. Setting
`t=UV^4`, `R=U^6V^2(t-alpha)^16`, and `F=UV h(t)`, direct differentiation
gives

`[F,R]/R = -4h + 48t h/(t-alpha) - 22t h'`.

The polynomial solution of `[F,R]=R` is
`h=-(t-alpha)(11t-13alpha)/(52alpha^2)`. An independent exact SymPy
differentiation of the bivariate expressions returned `[F,R]/R=1` and,
for the paired Q face, `[(2/3)F,Qface]/Qface=1`. The difference of any two
solutions satisfies the homogeneous first-order equation and is proportional
formally to `t^(-2/11)(t-alpha)^(24/11)`, so it cannot be a nonzero
polynomial. Thus this is the polynomial auxiliary supplied by GGV17
Theorem 2.6, not a selected Laurent solution. Its relevant endpoints are
`(3,9)` and `(1,1)` in `(U,V)`.

## Actual-chart G3 and Corollary 7.4

The d18 G3 calculation extends with the indices changed to the d22 chart
bounds. Ordinary degree forces the top coefficient of `b22` to be a nonzero
constant. In weight `w(f)=1,w(u)=-1`, with `T=fu` and
`S=T+beta4`, the P face is
`f^44 S^21(b S+a)`, where `a=[f^2]b21`. If it were not a monomial it would
be an exposed slope-one Newton edge in the actual polynomial Keller pair
(coordinates `(u,f)`). The cited slope-one result applies without
minimality; hence `beta4=0` and `a=0`, and the unique maximum of `X-Y` after
swapping `(X,Y)=(V,U)` is `(66,22)`. The Q-side weighted bracket removes a
possible weight-67 term and the same slope-one argument gives its unique
maximum `(99,33)`. These are the needed G3 data in this d22 chart, rather
than an inference from ordinary degrees alone.

In the swapped frame the lower normal is `eta=(-1,4)`. It belongs to
`V_{>0}`, is an actual edge, and has positive P valuation 22. The normalized
starts are `(1/2)st_eta(P)=(1/3)st_eta(Q)=(33,11)`, so the strict
Corollary 7.4 inequality is `11<33`. The auxiliary changes sign under the
swap; its start is `(9,3)=(3/11)(33,11)`, giving coprime parameters
`p=3,q=11`. This verifies the additional auxiliary-start hypothesis.

The upper edge direction is `theta=(1,-2)` in the swapped frame. It lies in
the required order interval `(0,-1)<theta<eta`; in particular the target is
inside Corollary 7.4's interval, not beyond its endpoint. Positivity is also
verified on the whole interval from `theta` to `eta`: up to `(0,1)`, a
positive-X monomial of `P(X,0)` gives positive valuation for every direction
with positive first coordinate. This restriction is nonconstant, since a
constant restriction together with the Keller identity would make the map
injective on the full line and hence invertible by the cited line-injectivity
theorem. From `(0,1)` to `eta`, the vertex `(66,22)` has positive value at
both endpoints (22), so every positive combination has positive value.
These facts place the first upper edge in the precise positive-valuation
window of Proposition 7.3 and Corollary 7.4.

Corollary 7.4 gives the P face as a 22nd power. Its root is polynomial
because the 22nd power is polynomial. The endpoint `(66,22)` fixes the
root's high-Y endpoint at `(3,1)`; homogeneity leaves the other endpoint on
the X-axis. Equal weights, the slope range `sigma/rho<-1`, and positive
valuation force that endpoint to be `(1,0)`. Thus in swapped coordinates
the face is a scalar multiple of `[X(X^2Y-alpha_1)]^22`. The same argument
for Q gives exponent 33; their leading bracket vanishes and forces the same
nonzero root. Swapping back yields exactly the claimed original-frame upper
faces.

## Audit card

**FIRST BAD BRIDGE:** none found at the stated scope.

**CONDITIONAL SUFFIX THAT SURVIVES:** both original-frame edge-power
identities follow for a pair already satisfying the exact d22 common-chart
contract and the listed standard predecessor. The proof does not determine
the complete polygon below the lower endpoint, and it supplies no consumer
that excludes G44.

**NON-CLAIMS:** no G44 exclusion, no arbitrary chart admission, and no
unrestricted JC2 conclusion. The argument is plane-specific through
Newton edges, the polynomial Jacobian bracket, and source-line injectivity;
it gives no conclusion about the three-dimensional hostile control.
