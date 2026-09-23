# Independent Luna audit: d18 weighted Jacobian / G3

**VERDICT: REPAIR**

## Frozen inputs and scope

Reviewed the frozen proof `proof.md` at base
`afb7c112f9b18a887ac7387ff2cdca491c1aacaa`; the frozen candidate patch SHA-256
is `600ab2eb830a260a592b22bdb87932e319495e2c1c207856f94eae4d2f7f53ce`.
The patch digest matches `candidate.patch`. The proof SHA-256 is
`7a21bb99cd1d7be70f12d4a32a309e29885e7e988da99e9024a55de1965202df`.
I also read the exact d18 chart proof and its prior scoped review, the bl3
Theorem D review, the d18 corner reconciliation, and the cited primary source
`1605.09430v2.pdf` (SHA-256
`c3828c7911619aff1c3ffa86bdb00f3822ab30c4f4af23f6abdb2baff6a4afab`).

The audited conclusion is precisely G3 in the d18 chart:
`beta4=[f^4]beta=0` and `a=[f^2]b17=0`. The argument does not exclude the
`(72,108)` degree cell and supplies no G1′ full upper-corner transfer.

## Findings

The chart carrier is used with its needed hypotheses: actual polynomials
`P,Q in C[f,u]`, nonzero constant Jacobian, `L=f^3u+f^-2 beta(f)` with
`deg beta<=4`, expansion of `P` through `b18 L^18`, and
`maxexp_f b_j<=2`. The ordinary-degree-72 argument successively kills
`[f^2]b18` and `[f^1]b18`, leaving `b=[f^0]b18 !=0`. The resulting support
envelope is correct: every support point `(k,i)`, where `k=deg_u` and
`i=deg_f`, satisfies `i-k<=36`. Equality can occur only in the top face

`f^36 H(T)`, `T=fu`, `H(T)=(T+beta4)^17 (b(T+beta4)+a)`.

This face is a monomial exactly when both `beta4=0` and `a=0`. If
`beta4=0`, `H=T^17(bT+a)`, which is monomial exactly when `a=0`. If
`beta4!=0`, `H` has a root at the nonzero point `T=-beta4` and degree 18,
so it cannot be a monomial in `T`. Thus whenever either G3 equality fails,
the exposed face has at least two support points. Since it is the face of
the support maximizing `i-k`, those points form a genuine nontrivial Newton
edge of slope `+1` in coordinates `(x,y)=(u,f)`.

The packet's first version of this last step says that for `beta4!=0` the
face contains both `f^36` and `f^54u^18`. The first endpoint need not occur:
with `beta4=1`, `b=1`, `a=-1`, the face polynomial is
`T(T+1)^17`, whose constant term is zero. This is only an algebraic chart
control, not a Keller pair. The next paragraph of the packet gives the exact
repair: use the nonzero root `T=-beta4` to prove that `H` is nonmonomial,
without asserting the `f^36` endpoint. With that replacement, the exposed
edge claim follows.

The primary-source import is correctly scoped. Guccione–Guccione–Valqui,
arXiv:1605.09430v2, Corollary 1.6 (printed p. 5) states for a
characteristic-zero field and any `P,Q` in their `L=K[x^{±1/l},y]` with
`[P,Q]=mu in K*` that the Newton polygon of `P` has no edge of slope 1.
Its statement and proof appear in §1 before the article imposes minimality
or standard-pair hypotheses for §2. Take `l=1`, `K=C`, `x=u`, `y=f`;
the bracket changes sign but stays a nonzero constant. No minimality,
standardness, or degree-reduction hypothesis is being smuggled in.

The packet's shorter direct route is valid and proves G3 from the stated
chart envelope alone: the no-slope-one result makes the exposed face a
monomial; its degree-18 polynomial `H` must then be `bT^18`; its displayed
factorization forces `beta4=0`, and then `a=0`. It does not require the
Q-side E1 bound or the weighted Jacobian lemma.

The separate weighted Jacobian calculation is also algebraically sound at
the stated carrier. Ordinary-degree filtration gives the asserted
`b18,c27` top coefficients and `z=[f^3]c26` as the only possible weight-55
term. The weight-91 bracket coefficient is `-54bz`, so `z=0`; then the
weight-90 identity gives `K^2=C H^3`, whose order at `T=-beta4` forces
`a=0`, and subsequently `[f^2]c26=0`. These conclusions use the constant
nonzero Jacobian, not finite tests. This calculation is redundant for G3
once Corollary 1.6 is applied, though it supplies the additional stated
Q-coefficient vanishings.

## Reconciliation and non-claims

The separate reconciliation correctly leaves G1′ open. This proof establishes
the chart's two G3 coefficient equalities and hence the local successor
window they characterize. It does not establish that the standard
`(2,3)`-pair has GGHV22 Proposition 4.1's full upper corner set, prove the
remaining G1′ transfer, or exclude the exact `(72,108)` cell. The earlier
conditional Corollary D suffix remains conditional for exactly that reason;
G3 alone does not repair the upper-corner bridge.

**FIRST BAD BRIDGE:** the sentence asserting both extreme monomials on the
face whenever `beta4!=0`; the constant endpoint can vanish.

**REPLACEMENT ARGUMENT:** as proved above and already stated in the packet's
shorter route, `H` has degree 18 and a nonzero root when `beta4!=0`, so it is
nonmonomial. Corollary 1.6 rules out its exposed slope-one edge. If
`beta4=0`, nonzero `a` likewise makes `H=T^17(bT+a)` nonmonomial and is ruled
out. Thus both G3 equalities follow.

**CONDITIONAL SUFFIX THAT SURVIVES:** all coefficient calculations and
weighted Jacobian deductions remain valid under their stated d18 chart
hypotheses; the full upper-polygon / G1′ transfer and cell exclusion remain
conditional.

**UNNECESSARY DEPENDENCIES:** Q's E1 pole bound and the weighted Jacobian
calculation are unnecessary for G3, though the latter supports the
additional Q-coefficient claims.

**REOPENING CONDITION:** none for G3 after correcting the endpoint sentence.
Any claim excluding `(72,108)` must separately supply and review G1′'s
upper-corner transfer.
