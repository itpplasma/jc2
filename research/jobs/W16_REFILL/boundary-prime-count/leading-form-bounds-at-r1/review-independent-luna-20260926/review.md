# Independent review: q=3, e=1 fifth-support exclusion

## Verdict

The claimed exclusion is valid on the subcase `b=0, t!=0`, but Mechanism 1 does not establish it when `b!=0`. The first invalid bridge is the displayed Laurent expansion for `H`: with the stipulated chart, `H` has a pole of order one. The proposed exact intersection and contraction of `H=0` are consequently false for `b!=0`. The source/chart adapter itself matches the current singleton continuation (same `S=C[x,y]`, same embedding and chart), so this is not a cover-to-source transfer issue; it simply does not supply the asserted all-parameter singleton exclusion.

## Direct reconstruction

Keep `x=u^-3`, `y=-t*u^-1-a*u^2-b*u^3+c*u^4`, with `c` indeterminate, and

`H=y^3+t^3*x-3*t*b*y+3*t^2*a`.

The coordinate assertion is lawful: `H=t^3*x+(y^3-3tb*y+3t^2a)`, so `(y,H)` is a polynomial coordinate system of `S`, with `J_(x,y)(y,H)=-t^3`.

But for `b!=0`, direct expansion gives

`H=3*t^2*b*u^-1 - 3*t^2*b*u + (3*t^2*c+3*t*a*b)*u^2 + O(u^3)`.

In particular `H` is not in the literal intersection `C[x,y] intersect C[u,c]`. The proposed expansion omitted its `u^-1` term, so its valuation/semigroup argument cannot be applied. This also directly disproves the proposed intersection `C[H,yH,y^2H]`, which contains `H`.

There is a regular source polynomial that directly refutes contraction of the claimed line. Set `K=H+3tb*y=y^3+t^3*x+3t^2*a`. Its `u^-3` and constant terms cancel, and its first term is `-3t^2*b*u`; hence `K` is in `C[u,c]` and thus in the literal intersection. On the actual source line `H=0`, `K=3tb*y`, which is nonconstant when `bt!=0`. Therefore the actual line `H=0` is not contracted by the intersection.

For `b=0`, the calculation changes: `H=K=3t^2*c*u^2-3t*a^2*u^3+O(u^5)`. In the Gauss valuation over `C(c)`, `v(y)=-1`, `v(H)=2`. At any fixed weight `-i+2j`, the leading coefficients of the monomials `y^i H^j` have distinct powers `c^j`, so terms of minimal weight cannot cancel. Thus membership is exactly `i<=2j`, and the semigroup generators `(0,1),(1,1),(2,1)` give the literal intersection `C[H,yH,y^2H]` in this subcase. Specializing the residue to `c=0` raises some individual valuations but does not change regularity in the whole chart: the generic leading coefficient is a nonzero polynomial in the independent chart coordinate `c`. Since every nonconstant element of this ring is divisible by `H`, the actual source line `H=0` is contracted and any two such members have Jacobian vanishing there.

## Singleton continuation adapter

The continuation uses the same normalized `{2,3,5}` chart and the same actual source pair, so the embedded-intersection method would be a valid adapter if its calculation covered the admitted coefficients. The continuation's broad sentence that `t!=0` eliminates the entire fifth-support stratum is not supported: it remains blocked for `b!=0` (including the mixed-support case `a,b,t` all nonzero). The `b=0, t!=0, a!=0` slice is excluded by the corrected calculation above. No claim is made here about another possible obstruction for `b!=0`.
