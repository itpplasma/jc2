# Independent audit: odd-exponent source exclusion

**VERDICT: PASS WITH SCOPE.** The proposed exclusion is valid for the exact original source chart stated in the candidate. The proof keeps source regularity and the retained divisor throughout; it does not select a quadratic chart on every source, identify source and cover fields, or settle higher degrees or even exponents.

## Reviewed scope and dependencies

The frozen claim is for `x=u^(-q)`, `y=u^(q+e)(c-beta(1/u))`, with `q,e>=1`, `beta in w*C[w]`, actual source polynomials `P,Q in C[x,y]`, chart polynomials `A=P(x,y)`, `B=Q(x,y) in C[u,c]`, `A=alpha(c)u^2+a(c)u+b(c)`, `alpha!=0`, exact `J_(u,c)(A,B)=kappa*u^m`, odd `m>=1`, and noncollapsed critical line `u=0`. I used the frozen odd trace reduction, nonresonant quadratic finiteness producer, and weighted-root theorem only at their stated scopes. Their prior review artifacts and hashes are in `freeze.json`.

## Source and cover accounting

With `w=1/u`, the retained cover relation is `x=w^q`, `c=w^(q+e)y+beta(w)`. Hence `A=P(w^q,y)` and `B=Q(w^q,y)` are regular at `w=0`, and `ord_w(c)>=1` in `C(y)((w))`; the latter order can exceed one if the leading terms permit it. No equality of the source and cover fields is used. The chart Jacobian is

\[
 J_{u,c}(x,y)=x_u y_c=-q u^{e-1},
\]

so for a Keller pair the power exponent is `m=e_chart-1` with its chart exponent. The proof never replaces that by an intrinsic missing-prime index or assumes `u` itself belongs to the source field. Where finiteness is used, either `u` is ruled out by the retained valuation ring directly, or `u^q=1/x` is integral over literal `R=C[A,B]` and lies in the original `Frac(C[x,y])`; normality of `C[x,y]` then contradicts the pole on retained `x=0`.

If `alpha(0)!=0`, its `u^2` term has retained order `-2`, while `a(c)u` and `b(c)` have orders at least `-1` and `0`. This contradicts source regularity of `A`. The trace theorem then leaves either constant `alpha` (already excluded) or `alpha=C(c-c0)^d`; the valuation forces `c0=0`. Scaling/translation of the target coordinate permits `alpha=c^d` without changing the generated literal target ring. Noncollapse also forces `b` nonconstant: if `b` is constant and `a!=0`, the `u^0` Jacobian row makes `B(0,c)` constant; if `a=0`, the `u^1` row either makes `B(0,c)` constant or, for `m=1`, requires a polynomial derivative to equal `kappa/(2c^d)`, impossible.

## Discriminant split and balanced factor case

Put `D=a^2-4c^d b`. If `deg D>d`, the reviewed producer applies: its hypotheses `b` nonconstant, quadratic `A`, polynomial `B`, exact `kappa u^m` with `m>=1`, and `deg D>deg alpha` all hold. It gives finiteness of `C[u,c]` over literal `C[A,B]`. The retained valuation ring contains that target ring, but not `u` (`ord_w u=-1`), contradicting integrality. Equivalently `u^q=1/x` is integral over the original normal source ring and has a pole. Thus `deg D<=d` is the only remaining sector.

When `2s>=d`, `D` is divisible by `c^d`, so this degree bound gives `D=D0 c^d` for a constant `D0`. Completing the square yields

\[
 A+D_0/4=c^d\bigl(u+a/(2c^d)\bigr)^2.
\]
For `d=2k`, this is `V^2` with polynomial `V=c^k u+a/(2c^k)`; for `d=2k+1`, it is `cV^2` with polynomial `V=c^k u+a/(2c^(k+1))`. Both partial derivatives of `A` are divisible by `V`, so `V | kappa u^m` in the UFD `C[u,c]`. Since `deg_u V=1`, `V` must be a scalar multiple of `u`; its leading `u` coefficient `c^k` forces `k=0`. The even case has `k>=1` and is impossible. The odd case then has `d=1`, `a=0`, and `b` constant, contrary to the already proved noncollapse consequence. This covers `D=0` as well as nonzero `D0`.

## Unbalanced cases `2s<d`

The weighted-root theorem applies at `c=0` without any degree/discriminant restriction. It eliminates `s>=2` and leaves only `s=0,d=1 or 2`, or `s=1` with even `d>=4` (and its stated arithmetic condition). The following checks the source proof’s remaining steps.

For `s=0,d=1`, write `a=a0+cH`, with `a0!=0`. `deg D<=1` gives `D=a0^2+D1c`, and completing the square gives, up to an additive constant,

\[
 A=cv^2+a_0v,\qquad v=u+H/2.
\]
If `H=0`, then `b` is constant, excluded above. Otherwise let `h=deg H>=0`, and use `wt(c)=1`, `wt(v)=-1`. The top part of `kappa(v-H/2)^m` has weight `mh>=0` and is a nonzero multiple of `c^(mh)`. The exact derivation is homogeneous of shift `-1`. Thus the weight-`mh` target component can only come from a homogeneous component of `B` of weight `mh+1>0`. If that component has greatest `v` exponent `N`, its corresponding monomial has `c` exponent `j=mh+1+N`; the coefficient of the next `v` power under the derivation is `2j-N=2mh+2+N`, nonzero. No lower `v` term can cancel that highest `v` power, so its image cannot equal a polynomial independent of `v`. Weight components separate because this derivation has a single shift. This also rules out `h=0` and does not assume `B` has no unrelated higher-weight invariant terms.

For `s=0,d=2`, write `a=a0+a1c+c^2H`, `a0!=0`. The discriminant bound gives `D=a0^2+2a0a1c+D2c^2`; with `v=u+H/2`, again up to a constant,

\[
 A=c^2v^2+(a_0+a_1c)v,
\quad \delta=(2cv+a_1)(c\partial_c-v\partial_v)+a_0\partial_c.
\]
The first summand preserves weight and acts on weight `W` as multiplication by `W(2cv+a1)`; the second lowers weight by one. For `deg H=h>=1`, the top right-side weight is `mh>0`. Descending from the greatest weight of `B`, any component above `mh` would have nonzero preserving image and cannot occur. At weight `mh`, the equation would require `2cv+a1` to divide a nonzero scalar multiple of `c^(mh)`, which it does not (if `a1=0` it has a `v` factor; otherwise it is coprime to `c` and is not a unit). If `H` is a nonzero constant, the top right-side term is a nonzero constant. The same descending argument rules out all positive-weight components of `B`; the weight-zero preserving part is zero and the lowering part would require a weight-one component, already absent. So no such `B` exists. `H=0` again makes `b` constant. These arguments cover every `H` including constants.

For `s=1,d>=4`, use the finite invariant subtractions from the weighted-root proof to replace `B` by `B-f(A)`, `f` polynomial, with every monomial `c^j u^i` satisfying

\[
 j-(d-1)i\ge-m(d-1),\qquad i\le m+j/(d-1).
\]
This is finite for the individual polynomial, preserves the exact Jacobian, and preserves source regularity because both `A` and `B` are source polynomials. At `c=0`, the exact Jacobian row is

\[
 -(a_1u+b'(0))\,\partial_u B(u,0)=\kappa u^m.
\]
Since `a1!=0`, divisibility in `C[u]` forces `b'(0)=0` and
`B(u,0)=-kappa*u^m/(m*a1)+constant`. Let `ell=ord_w(c)>=1`. The displayed nonzero `u^m` term has retained valuation `-m`. Every monomial with `j>0` has

\[
 j\ell-i\ge j-i\ge -m+j\left(1-\frac1{d-1}\right)>-m,
\]

and every `j=0,i<m` term has valuation `-i>-m`; `j=0,i>m` is excluded by the weight bound. Hence the `u^m` term is the unique term of valuation `-m`. This contradicts the nonnegative retained valuation of `B-f(A)`. The estimate correctly allows `ord_w(c)>1` and uses the original-cover valuation `ord_w(u)=-1`.

## Countercontrol and scope limit

The supplied pair is an exact warning against dropping source regularity. Put `z=cu+1/2`, `w0=cz`; then

\[
 A=w_0^2+z,
 \quad B=-\tfrac83w_0^3-(4z-1)w_0-u.
\]
The Jacobian of `(z,w0)` in `(u,c)` is `w0`; direct chain-rule calculation gives `J(A,B)=u`. On `u=0`, the image is `(c^2/4+1/2,-c^3/3-c/2)`, nonconstant. Along `u=-t/2,c=1/t`, one has `z=w0=0`, so `(A,B)=(0,t/2)` while the input escapes. The map is quasifinite: its Jacobian is nonzero off `u=0`, and the critical line itself is not contracted. Thus the algebraic hypotheses alone do not imply finiteness. It is not an admitted source chart: for any retained relation `u=w^-1`, `c=beta(w)+w^n y=O(w)`, one gets `z=O(1)`, `w0=O(w)`, and `B=-w^-1+O(w)`, a pole on the retained line.

The proof therefore excludes exactly the stated noncollapsed, source-regular, quadratic, odd-power chart with arbitrary `q,e,beta` and arbitrary `deg_u B`. It does not choose such a chart on every Keller source, does not cover even `m`, `m=0`, higher primitive normal degrees, or parameters descended by `u\mapsto u^h`. In particular, the actual source hypothesis gives `ord_w u=-1`; the separate descended-parameter case must retain its own valuation and cannot be handled by renaming that parameter `u` here. JC2 remains open.

No replacement is needed for this frozen claim. Any broader conclusion needs an independently proved selector or a proof that handles the changed retained valuation/degree hypotheses.
