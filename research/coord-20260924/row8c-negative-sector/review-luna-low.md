# Independent review: rational negative-sector control

2026-09-24. **PASS-WITH-SCOPE.** Frozen input: base `64d9bb08ad73d5e51ca739b196fe63312561f139`, candidate patch SHA-256 `98dadf4e750e8254529e68bcff83627f07cc4fe3a306388626f14839c0763064` (matches `freeze.json`). I reviewed `proof.md` and the complete construction, then reran `check.py` (exit 0; all four exact parameter rows reproduced). No authoritative files were changed.

## Reconstructed decisive argument

The birational source coordinates are `z=x`, `w=(x^(a+1)y-1)/x^(a+e)`. Thus (1) and (2) describe the same rational functions in `C(x,y)`, and `U={xD!=0}` is exactly `z,w!=0`. Direct differentiation gives

`dx∧dy=z^(e-1) dz∧dw=dP∧dQ`,

so `J_xy(P,Q)=1` as an identity of rational functions, not merely on a finite jet. The expressions in (2) have poles on the original plane (for example, `P` has a pole of order `2(a+e)` at the generic point of `x=0`), so this is not a polynomial Keller pair.

For `A=C[P,Q,w,z]/(w^2-P, z^e-2ew(w^3+w-Q))`, the two monic relations make `A` free of rank `2e` over `C[P,Q]`. The second relation is Eisenstein at `Q-w^3-w` over `C(w)[Q]`, so the resulting algebra is a domain with fraction field `C(w,z)`. After eliminating `P`, its hypersurface singular locus is only `(w,z,Q)=(0,0,0)`; the hypersurface is Cohen–Macaulay and regular in codimension one, hence normal. It is therefore the integral closure of `C[P,Q]` in this source field. On `wz!=0`, it is `Spec C[w,w^-1,z,z^-1]`, exactly `U`.

The full omitted divisor is obtained from `z=0`: its equation is `w(Q-w^3-w)=0`, giving precisely `M={z=0,Q=w^3+w}` and `N={z=w=0}`. On `M`, the image is the nodal cubic `Q^2=P(P+1)^2`, and `w=Q/(P+1)` generically recovers its normalization parameter, so `f_M=1`, `(n_P,n_Q)=(2,3)`. Substituting into the image equation gives leading order `e` along `M`, hence `e_M=e`. At generic `N`, the relation gives `w=-z^e/(2eQ)+O(z^(2e))`, so `v_N(P)=2e`; the residue coordinate `Q` is unchanged, giving `e_N=2e`, `f_N=1`, and `(n_P,n_Q)=(0,1)`. Since `xy=z^-a+z^e w`, both divisors have `v(xy)=-a`. Their complete signed vectors are respectively `(-2a,-3a)` and `(0,-a)`, with total `(-2a,-4a)`; no omitted component is dropped.

Finally, differentiating the stated `H` gives `P dQ-x dy=dH` on `U` for arbitrary integers `a>=1,e>=2`. In particular the rational Liouville primitive exists despite the arbitrarily negative valuation. For `e=3,a=1`, `M` has the specified index-three nodal package and signed vector `(-2,-3)`; at fixed `e=3`, varying `a` makes `v_M(xy)` arbitrarily negative without changing that package.

## Scope and first boundary

The packet refutes exactly a proposed *pointwise negative-sector exclusion or lower bound on* `v_M(xy)` derived solely from rational full-J, a finite normalizer in the same function field, residue degree one, the nodal `(2,3)` image, index/volume data, and rational exactness of `P dQ-x dy`. Those data do not control the negative valuation, even when the volume order is `e-1` and the associated rational periods vanish.

It does not refute an implication whose hypotheses include an actual polynomial map on all of `A2`, the literal split `E` chart and its two positive primes, complete active-support/projection conditions (here `N` is `P`-constant), disjoint omitted curves from an original-plane source (here `M,N` meet), or a common resolved source carrying both split primes, the negative prime and output-polar terms. These are the first missing source-contract bridges; the construction makes no claim to satisfy them. It therefore cannot be inserted as an actual negative-valuation term into the original-polynomial signed ledger. The global actual-source negative sector and polar totals remain open.

## Check scope

`check.py` independently recalculates the original-coordinate rational Jacobian and coordinate substitution, image-equation expansion, primitive derivatives, and representative `N` leading-order balances/singular-locus derivatives using exact SymPy arithmetic. Its four parameter rows are useful checks, not the uniform proof; the general algebraic arguments above come from the displayed formulas. I found no bad bridge in the claimed rational-control scope. The checker is not an oracle for polynomiality or for any original-plane source contract, and the packet correctly disclaims those conclusions.
