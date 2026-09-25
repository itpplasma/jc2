# Independent review: exact q=2, e=1 beta-tail intersection

25 September 2026. **VERDICT: PASS WITH SCOPE.** The exact same-field
intersection and its nonzero-J consequence are correct for the fixed chart
profile `beta(w)=w^2+lambda*w^4`, `lambda != 0`. This gives a conditional
exclusion if an actual admitted Keller chart has this exact profile; it does
not establish admission or a source-wide exclusion.

## Freeze and inputs

The result, candidate patch, and all four named input hashes in `freeze.json`
recompute exactly. The checked repository commit object is
`117ed60745402fe6964669866bd2287c9da192d9`, the declared base. I used only
these frozen inputs and the packet for the mathematical review; no chart is
admitted by this review. No authoritative state was edited.

## Reconstruction

The substitution is internally consistent:
`X=u^-2`, `Y=u^-1(u^4*c-u^2-lambda)`. Thus
`F=Y^2-lambda^2*X-2*lambda` pulls back to
`u^2(1-2*lambda*c)-2*u^4*c+u^6*c^2`, and the packet's factorizations
`F=u^2*A0`, `Y=u^-1*B0` give `FY=u*A0*B0` and `FY^2=A0*B0^2` in `C[u,c]`.
This proves the proposed three-generator subring lies in the intersection.

Since `lambda != 0`, `(X,Y) <-> (F,Y)` is a polynomial coordinate change.
The monomials `F^a Y^b` therefore form a unique polynomial basis expansion
for any source polynomial. At `u=0`, with coefficient ring `C[c]`,

```text
F = u^2(A(c)+O(u^2)),   Y = u^-1(-lambda+O(u^2)),
A(c)=1-2*lambda*c.
```

For a monomial with `b-2a=L`, its coefficient at its leading power
`u^-L` is `(-lambda)^b A(c)^a`. Hence the entire `u^-L` coefficient for
the maximal positive `L` is
`(-lambda)^L * sum_a c_(a,2a+L) lambda^(2a) A(c)^a`, exactly as printed.
The powers `A(c)^a` are linearly independent over `C` because `A(c)` is a
nonconstant affine polynomial; at least one displayed coefficient is
nonzero. Terms with lower `b-2a` have larger leading `u` exponent, and
higher corrections to the leading terms cannot affect `u^-L`. Thus a
positive support value forces a genuine pole, so membership in `C[u,c]`
requires `b<=2a` termwise.

For `b=2r+epsilon`, `epsilon in {0,1}`, that inequality gives
`r+epsilon<=a`, and
`F^a Y^b=F^(a-r-epsilon)(FY)^epsilon(FY^2)^r`.
This proves the reverse inclusion and the exact intersection
`image(C[X,Y]) intersect C[u,c]=C[F,FY,FY^2]`.

## Nonzero-J consequence and scope

Modulo `(F)` in the intersection ring, every element is constant. If both
source outputs belong to this ring, their restrictions to the smooth curve
`F=0` are constant. Their differentials vanish on its tangent line, so the
Jacobian vanishes at every point of that curve. A constant Jacobian must
therefore be zero, contradicting `J(P,Q) in C*`.

The curve is smooth since `F_X=-lambda^2` is a nonzero constant. The argument
uses only the exact chart ring intersection and the fact that both outputs
lie in it. It is conditional on an actual admitted chart having precisely
this beta profile. The packet correctly claims neither that such a chart is
admitted nor that it proves a general q>1 source obstruction. The source and
cover fields remain distinct throughout, and no assertion about `u` as a
source coordinate is needed.

FIRST INVALID BRIDGE: none within the stated fixed-profile conditional scope.
NON-CLAIMS: no source chart admission, realization, or source-wide exclusion.
