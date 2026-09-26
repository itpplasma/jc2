# G44: the next polynomial consumer

23 September 2026. Astra Max technical strategy. The
[G44 edges now have a fresh Luna pass](../../row8c-g44-original-frame-low/review-luna/review.md).
The [polynomial reduction](../../row8c-g44-polynomial-consumer-low/proof.md)
is frozen AUTHOR-PROOF in fresh review. The next steps below remain
conditional on that reduction. This is not an independent review or a
new proof. The earlier frozen strategy is unchanged.

**The polynomiality producer is now frozen; do not duplicate it.** It
uses one edge-removing shear and a toric inversion, before reconstructing
the entire original polygon. In swapped coordinates `(X,Y)=(V,U)`, set

`phi(X)=X, phi(Y)=Y+beta X^-2`,
`psi(X)=x^-1, psi(Y)=x^3 y`.

Both are automorphisms of the relevant Laurent polynomial ring. The
first preserves the bracket; the second has Jacobian `-x`. Its decisive
assertion, currently under review, is

`v_(1,-3)(phi(P))=v_(1,-3)(phi(Q))=0`.

It implies that `P*=psi phi(P)` and `Q*=psi phi(Q)` are **polynomials**
with bracket a nonzero scalar times x. The surviving lower edge then
gives, without assuming a full polygon,

`deg(P*,Q*)=(22,33)`,
`P*_top=c y^6(y-alpha x)^16`,
`Q*_top=c' y^9(y-alpha x)^24`.

This is the smallest concrete polynomial system currently in reach.
The author reconstructs the argument of GGV17 Proposition 8.1 without
importing its special numerical hypotheses: phi removes the `(1,-2)` edge while preserving
the `(-1,4)` edge and its auxiliary endpoint factor `p/q=3/11`. If a
new edge occurred strictly between `(1,-2)` and `(1,-3)`, Corollary 7.4
would require its root to have endpoints `(3,1)` and `(k,0)` with
`0<k<1`. The review must verify the full positive-valuation interval and
unchanged degree ratios after phi. This is the decisive source check; an
untracked negative x-power cannot be discarded because its Laurent
ancestor had polynomial coefficients.

**Next restrict the reduced x-columns before solving coefficients.**
The lower shear `Y -> Y+alpha X^-4` corresponds under psi to the lawful
linear shear `y -> y+alpha x`. Its candidate lower endpoint is `(21,8)`
in normalized Laurent coordinates. GGV17 Proposition 8.2 is a plausible
finite producer for x-degrees `(6,9)`: aligned successor corners must
satisfy

`0<=b'<8, 4b'-a'<11, 21b'-8a'>0`,
`21b'-8a' divides 13 gcd(21-a',8-b')`.

The integer filter leaves `(5,2),(13,5)`. A Low author should reconstruct
the auxiliary-divisibility premise and subsequent nonaligned-endpoint
step, as in GGHV22 Proposition 4.1; the arithmetic filter alone is not
that proof. The expected nonaligned endpoints are `(2,1),(-1,0)` at
direction `(-3,8)`. Their polynomial images would pin the first columns
and the exact leading coefficient `C3(y)=constant*y^8`.

**The literal published consumer does not yet apply.** GGHV22 Theorem
5.1 requires `C3=y^8(y+1)`, with an x-leading vertical edge from `(6,16)`
to `(6,18)` and its Q counterpart. G44 instead leads toward a monomial
column and total degrees 22,33. Do not rename these data into that
theorem. Also, `(3,1)` is explicitly allowed as a possible last lower
corner by GGV16 Remark 3.19; the corner alone cannot give a contradiction.

The cheapest subsequent falsifier is the exact reduced face equation.
If the proposed column adapter passes, write the `(3,-1)` faces as
`x y A(z)` and `x B(z)`, `z=xy^3`, with degrees 5 and 8. The bracket
condition becomes

`2z A B' - 3z A' B - A B = kappa`.

Test this bounded polynomial identity first. A solution retires only
the face-only exclusion; it must still extend to the full polynomial
pair, with bracket exactly proportional to x and the prescribed total
top forms. A unit ideal with an independently checked exact certificate
would be decisive once the adapter is proved. Do not replace x by
`x+g(y)` without checking that the weaker consumer still excludes its
own controls.

**Priority stays covering first, chart admission in parallel.** G44 now
deserves one bounded polynomial-reduction author, conditional on the
edge review. A positive reduction would make its remaining algebra much
smaller. Even a G44 exclusion leaves arbitrary chart admission and the
unbounded chart residual, so this does not outrank complete-support OB
or the new componentwise LAT source obstruction.

Source passages read: GGV17 arXiv:1401.1784v3, Proposition 8.1 and
Proposition 8.2, printed pp.51–54; GGV16 arXiv:1605.09430v2, Remark 3.19,
printed p.13; GGHV22 arXiv:2204.14178v1, Proposition 4.1, pp.5–7 and
Theorem 5.1, p.14. The local primary PDFs and exact G44 input hash are
pinned in `sources.json`. No authoritative document was edited.
