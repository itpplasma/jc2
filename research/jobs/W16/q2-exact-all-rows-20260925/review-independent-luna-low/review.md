# Independent review: q=2, e=1, beta=w^2 all-row obstruction

**Verdict: PASS WITH SCOPE.** The exact pullback membership criterion, its weight decomposition, and the odd-weight contradiction are valid. They exclude the fixed terminal profile `(q,e,d,R,h,k,beta)=(2,1,3,3,2,3,w^2)` conditional on an actual admitted chart with exactly these parameters. This is a fixed-profile exclusion, not actual chart admission: neither the scalar compatibility checks nor this contradiction constructs an actual source chart. No universal q>1 result or W16/JC2 closure follows.

## Frozen packet and input audit

The checkout HEAD is the specified base `107132bda1cfc9f85fab2b3e7a4468c36c4b3212`. The candidate result and patch match their freeze SHA-256 values (`edacaac...277c2` and `f32f37e...3bc70`). The frozen source-degree terminal adapter, q>1 beta residue result, q>1 chart coverage result, and mathematical contract match their listed hashes when read from the specified base.

Two freeze-input caveats do not affect the reviewed algebra. First, `research/jobs/W16/qgreater-terminal-profile-falsifier-20260925/result.md` is absent from the base commit (though present in the current workspace); its recorded hash matches that workspace copy. I treated it as the prior scalar compatibility control and independently checked its displayed tuple arithmetic: `g=1`, `G=3`, `qR=6<=nd=9`, and off-residue bounds `14<=18`, `20<=27`. Those checks establish only scalar compatibility. Second, the freeze's listed `docs/queue/w16.yaml` hash does not match either the base-commit version or the current modified file. Per instruction, I read the queue only from the specified base; its base hash is `879c6704...7423bb`. The queue is not needed for the algebraic proof.

## Exact membership rows and weights

For a monomial `X^a Y^j`, substitution at this chart gives

`X=w^2`, `Y=w^-3(c-w^2)`, hence

`X^aY^j = sum_{ell=0}^j binom(j,ell)(-1)^(j-ell) c^ell w^(2a-j-2ell)`.

Thus for `F=sum c_(a,j)X^aY^j` and `nu=2a-j`, the contribution of weight `nu` to the coefficient of `c^ell` is

`w^(nu-2ell) [z^ell] C_(nu,F)(z-1)`, where `C_(nu,F)(z)=sum_(2a-j=nu)c_(a,j)z^j`.

For a degree-`D` output, collecting all terms gives the packet's rows

`H_(ell,F)=sum_(j=ell)^D binom(j,ell) f_j(w^2)(-w^2)^(j-ell)w^(3(D-j))`,

with pullback `sum_ell c^ell w^(-3D)H_(ell,F)`. Every `H` is an ordinary polynomial: the least possible exponent in an individual term is `3D-j-2ell >= 0` for `j<=D`, `ell<=j`. Membership in `C[w^-1,c]` is therefore equivalent to `deg_w H_(ell,F)<=3D` for every row, including zero rows. Equivalently, no positive power of `w` may occur in any coefficient of `c^ell` after the common `w^-3D` factor.

For fixed `ell`, distinct weights give distinct powers `w^(nu-2ell)`, so they cannot cancel across weights. The degree cap is exactly the vanishing of the positive-exponent terms `nu-2ell>0`. For each positive integer `nu`, this asks that the Taylor coefficients of `C_(nu,F)(z-1)` of orders `ell=0,...,ceil(nu/2)-1` vanish. This is equivalent to `(z+1)^ceil(nu/2) | C_(nu,F)(z)`. This derives the complete all-row condition and does not use a same-field `T intersect K_source` replacement.

## Odd-weight contradiction and terminal leading coefficient

The terminal leading form gives `q_9(X)=gamma*rho(X)^3`. Since `deg rho=3`, `deg q_9=9` and

`[X^9]q_9(X)=gamma*lc(rho)^3 != 0`.

The monomial `X^9Y^9` therefore gives a nonzero `z^9` coefficient in `C_(9,Q)`. All monomials of weight 9 have `j=2a-9`, hence odd `j`; because `0<=j<=9`, `C_(9,Q)` is an odd polynomial of degree at most 9. The all-row membership condition for `nu=9` requires `(z+1)^5 | C_(9,Q)(z)`. Oddness carries multiplicity five at `-1` to multiplicity five at `+1`. These are distinct roots, so `(z^2-1)^5` divides `C_(9,Q)`. A nonzero polynomial with this divisor has degree at least 10, contradicting degree at most 9. Nonzeroness is certified by the nonzero `z^9` coefficient above.

This contradiction precedes any use of lower coefficient choices or the exact Jacobian equations. Adding the same-source-array Jacobian constraints cannot restore a polynomial already excluded by membership. The displayed Jacobian coefficient equations are consistent with the ordinary expansion of `P_XQ_Y-P_YQ_X`; no q=1 recurrence or q=1 same-field membership rule enters the argument.

## Scope and first bridge

There is no invalid bridge in the claimed conditional exclusion. The conclusion is: if a single actual admitted source chart has these exact q,e,beta data and the terminal source profile, then its source polynomial `Q` cannot have all its exact chart-membership rows. The calculation does not show that the scalar tuple is realized by an actual pair or chart, nor does it exclude other q,e,beta or degree profiles. In particular, fixed-profile exclusion must not be reported as actual chart admission or as a source-wide q>1 exclusion.

Field distinction is preserved throughout: for `q=2`, `K_source=C(w^2,y)` is properly contained in `K_cover=C(w,y)`. The variable `u=w^-1` is used only as a chart coordinate; it is never asserted to be a source coordinate. No equality `K_source=K_cover` is used.
