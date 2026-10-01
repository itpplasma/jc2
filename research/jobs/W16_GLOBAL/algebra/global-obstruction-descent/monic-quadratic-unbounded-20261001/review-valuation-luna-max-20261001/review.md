# Independent audit: quadratic obstruction at retained valuations

**VERDICT: PASS WITH SCOPE.** Both claims follow from the weighted-kernel theorem, valuation comparison, and the exact factor/trace alternatives. The proof does not require a bound on the normal degree or the retained valuation. It supplies neither a chart selector nor a higher-degree, `m=0`, or JC2 result.

## Frozen scope and dependencies

Reviewed `valuation-quadratic-obstruction.md` at base `181a3f72ddb1aa5d1d86bce05bfd2e614aa5a903`, SHA256 `442837e372478796c9e490340865e2249febeb2b114c8e75db196697d3d3568b`; the exact addition patch `/tmp/jc2-valuation-quadratic-candidate.patch` has SHA256 `e3f662886286cdf7102737a46d37baa6cc71ccfc5e9ecddadfeff03bc6601eb9`. The reviewed dependencies and their prior reviews are hash-frozen in `freeze.json`. I independently reconstructed the polynomial identities; no finite oracle is used as proof.

The input is a polynomial ring `T=C[U,c]`, a polynomial pair `A=alpha(c)U^2+a(c)U+b(c)`, `B in T`, and exact `J_(U,c)(A,B)=kappa U^m`, with `m>=1`. A discrete valuation `v` of `Frac(T)`, trivial on `C`, has `v(U)=-h<0`, `v(c)=k>0`, and `v(A),v(B)>=0`. Claim I concerns `2s<d`, where `d=ord_0(alpha)` and `s=ord_0(a)`; Claim II adds odd `m` and a noncollapsed line `U=0`.

## Claim I: unbalanced root, arbitrary `m`

If `alpha(0)!=0`, the `alpha U^2` term has valuation `-2h`, strictly below the other terms (at least `-h` for `a(c)U` and at least zero for `b(c)`), contradicting `v(A)>=0`. Thus `d>=1`.

Take the weighted-root theorem with `wt(c)=1`, `wt(U)=s-d`, and `q=d-2s>0`. After subtracting `b(0)`, its initial form is `A0=alpha0*c^d*U^2+a_s*c^s*U`; the theorem's finite subtraction of full invariants `A^K` gives `C=B-f(A)` with `v(C)>=0`, no components below `W*=m(s-d)-s+1`, and a nonzero homogeneous component `H` of weight `W*` satisfying `J(A0,H)=kappa U^m`. This is the actual polynomial leading equation; it does not assume an arbitrary leading component is exact.

The two initial terms of `A0` have valuations `dk-2h` and `sk-h`. If `h<=sk`, both are nonnegative: `dk-2h>=k(d-2s)>0`. If `h>sk`, the `a_s` term is negative. Unless `h=(d-s)k`, one of the two terms is uniquely lowest and negative, which contradicts `v(A)>=0`. More explicitly, for `sk<h<(d-s)k`, the `a_s` term is uniquely lowest; for `h>(d-s)k`, the `alpha0` term is uniquely lowest and is negative. Hence the alternatives in the proof are exhaustive. At equality `h=(d-s)k`, cancellation is necessary. The unit `T0=c^(d-s)U` has a nonzero residue `tau`, and the negative initial term factors as

\[
 c^sU(\alpha_0T_0+a_s).
\]
Regularity of `A` forces `alpha0*tau+a_s=0`.

At this cancellation, every monomial of weight `W` has valuation exactly `kW`; a sum has valuation at least `kW`. If its initial polynomial evaluates nonzero at `T0=tau`, equality holds. Components of weights above `W*` have strictly greater valuation, so they cannot cancel a negative leading value of `H`. The three possible core forms and their Jacobian equations are:

* `s=0,d=1,m>=2`: write `H=U^(m-1)F(T0)`, `T0=cU`. Direct differentiation gives
  \[
  J(A_0,H)/U^m=(\alpha_0T_0+a_0)F'-\alpha_0(m-1)F=\kappa.
  \]
  At `tau=-a0/alpha0`, `F(tau)=-kappa/[alpha0(m-1)] !=0`; hence `v(H)=k(1-m)<0`.
* `s=0,d=2`: write `H=cU^mF(T0)`, `T0=c^2U`. Differentiating gives
  \[
  J(A_0,H)/U^m=[a_0-2\alpha_0(m-1)T_0]F+2T_0(\alpha_0T_0+a_0)F'=\kappa.
  \]
  At `tau=-a0/alpha0`, `F(tau)=kappa/[(2m-1)a0] !=0`; `v(H)=k(1-2m)<0`.
* `s=1,d>=4`: write `H=U^mF(T0)`, `T0=c^(d-1)U`. Differentiating gives
  \[
  J(A_0,H)/U^m=(d-2)T_0(\alpha_0T_0+a_1)F'-m(d\alpha_0T_0+a_1)F=\kappa.
  \]
  Thus `F(tau)=kappa/[m(d-1)a1] !=0`, and `v(H)=-mh<0`.

The weighted-root theorem already excludes `s=0,d=1,m=1`, `s>=2`, and `s=1` except even `d>=4`; all displayed denominators are therefore nonzero. In every cancellation case the negative value of `H` is the value of the whole least component of `C`, since higher weights have strictly higher valuation. This contradicts `v(C)>=0`.

It remains, among the weighted theorem's cases, to handle `s=1,d>=4,h<=k`. At `c=0`, the exact Jacobian identity is

\[
 -(a_1U+b'(0))\,\partial_U C(U,0)=\kappa U^m.
\]
Because `a1!=0`, divisibility in `C[U]` forces `b'(0)=0` and
`C(U,0)=-kappa U^m/(m a1)+constant`. Every monomial `c^jU^i` of `C` has `j-(d-1)i>=-m(d-1)` by the weighted theorem. Hence

\[
 v(c^jU^i)=jk-ih\ge -mh+j\left(k-\frac{h}{d-1}\right).
\]
For `j>0` this exceeds `-mh`, since `k>=h` and `d>=4`; for `j=0,i<m` it also exceeds `-mh`, and `j=0,i>m` is excluded by the weight bound. The forced `U^m` term is therefore the unique term of valuation `-mh<0`, again contradicting `v(C)>=0`. This proves Claim I for every `m>=1` and arbitrary `h,k`.

## Claim II: odd exponent, all quadratic coefficients

For odd `m`, the reviewed trace theorem gives constant `alpha` or `alpha=C(c-c0)^d`; the retained valuation excludes the constant case and forces `c0=0`. After scaling, take `alpha=c^d`. Noncollapse forces `b` nonconstant: if `b` were constant and `a!=0`, the `U^0` Jacobian coefficient would make `B(0,c)` constant; if `a=0`, the `U^1` coefficient either does so for `m>1` or requires a polynomial derivative equal to `kappa/(2c^d)` for `m=1`, impossible.

If `deg D>d`, where `D=a^2-4c^d b`, the reviewed nonresonant producer makes `T=C[U,c]` finite over literal `R=C[A,B]`. Then `U` is integral over `R`. The valuation ring `V={z:v(z)>=0}` contains `R`; integrality over `R` implies integrality over the integrally closed valuation ring `V`, so `U in V`, contradicting `v(U)<0`. This is valid for an arbitrary valuation on the cover field and requires no source/cover field equality. Thus `deg D<=d`.

If `2s<d`, Claim I applies. If `2s>=d`, `D` is divisible by `c^d`, and the degree bound gives `D=D0c^d`. Completing the square gives `A+D0/4=c^d(U+a/(2c^d))^2`. For `d=2l` this is `V0^2` with polynomial `V0=c^lU+a/(2c^l)`; for `d=2l+1` it is `cV0^2` with polynomial `V0=c^lU+a/(2c^(l+1))`. Both partial derivatives of `A` are divisible by `V0`, so `V0|kappa U^m` in `C[U,c]`. A degree-one-in-`U` divisor of `U^m` must be a scalar multiple of `U`; its leading coefficient `c^l` forces `l=0`. The even case is impossible, while the odd case gives `d=1,a=0,b` constant, contradicting noncollapse. This proves Claim II.

## Actual source, valuation, and scope limits

For the original admitted chart, `w=1/u` gives `v(u)=-1` and `c=w^(q+e)y+beta(w)` has positive valuation; source polynomials give `v(A),v(B)>=0`. Also `u^q=1/x` lies in the original source field, while no claim that `u` lies there is needed. For a lawful exact descent `U=u^h` with `A,B in C[U,c]`, the same retained valuation has `v(U)=-h`; Claims I and II use only those valuation data and the exact descended power-Jacobian hypothesis. No field identification is introduced, and no exponent is promoted to an intrinsic ramification index.

The older resonant polynomial pair in `odd-source-quadratic.md` is a valid scope control: it shows that quadratic plus power Jacobian plus noncollapse alone need not imply finiteness, but it has a pole on the retained chart and so fails the present valuation hypothesis. No counterexample to the theorem results.

The two claims are necessary exclusions only. They do not imply that every Keller source has such a quadratic presentation or exact descent. Balanced even-exponent roots, higher primitive normal degree, `m=0`, and unrestricted source selection remain open; JC2 remains open.

## First bridge and clarification

No fatal bridge was found. The initial valuation dichotomy is slightly compressed in the candidate: when `sk<h<(d-s)k`, the `a_s` term alone is negative; when `h>(d-s)k`, the `alpha0` term is uniquely negative. Spelling out these two comparisons yields exactly the asserted alternative `h<=sk` or `h=(d-s)k`, with no stronger hypothesis.
