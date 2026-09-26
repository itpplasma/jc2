# Independent review: general q=2, e=1 even beta tails

25 September 2026. **VERDICT: PASS WITH SCOPE.** The frozen all-degree
intersection theorem and its conditional nonzero-constant source-Jacobian
obstruction are correct for the marked q=2, e=1 profiles with a nonzero
even tail, after the stated reviewed normalization. The argument does not
admit a chart or prove a source-wide exclusion.

## Freeze and scope

The result and patch SHA-256 values match `freeze.json`; the frozen base
`117ed60745402fe6964669866bd2287c9da192d9` resolves to that exact commit.
All five listed input hashes also recompute exactly. I additionally checked
the m=1 restriction-map correction and its independent review. The correction
freeze hashes recompute. A sentence in that earlier review calls
`res:I -> C[Y]` a “surjection”; that is a wording typo. Its proof, and the
correction itself, establish `im(res)=C`, which is the required fact.

Reviewed scope: (i) the q=2,e=1 residue/interior-profile implications and
marked beta action under the cited reviewed inputs; (ii) normalization to
`beta=w^2 a(w^2)` when there is a nonzero even tail; (iii) the exact
`I_beta` formula for every degree `m=deg(a)>=1`; and (iv) the resulting
conditional obstruction to nonzero constant source Jacobian. No chart
admission, chart selection, q=2,e=1 source-wide exclusion, W16 closure, or
JC2 conclusion is inferred.

## Profile normalization audit

Here `n=q+e=3`; the reviewed exact-J residue forces `b_e=b_1=0`, and the
reviewed interior-support condition forces `b_2!=0`. Consequently
`g=gcd(2,{3-k:b_k!=0})=1`, regardless of higher coefficients. These are
necessary conditions on an already admitted chart.

Specializing the reviewed marked action to q=2,n=3 gives
`beta_new(W)=alpha^3 d beta(W/alpha)-W^3 h(W^2/a)` with nonzero `alpha,d`.
The shear removes exactly arbitrary odd terms of degree at least 3; the
nonzero `b_2` scales and can be normalized to 1. Even terms of degree at
least 4 only scale and cannot be removed. Thus a profile with a nonzero
even tail has the stated representative `w^2 a(w^2)`, `a(0)=1`,
`deg(a)>=1`. This condition is invariant in the marked orbit; the orbit
`beta=w^2` is excluded from the theorem.

For `alpha=1`, the source change `Y_new=dY+h(X)` and chart change `c_new=dc`
are polynomial automorphisms. Re-expressing each source pair in the new
source coordinate preserves membership in the corresponding chart
intersection; its source Jacobian is multiplied by `d^-1`. Hence
nonvanishing of a constant Jacobian transfers both ways. This is a
coordinate normalization only, not evidence that a chart is admitted.

## Exact intersection, all degrees

Set `t=X=u^-2`, `D=t^-1 c-a(t)`, so `Y=uD`. With
`H=(a^2-1)/t` and `F=Y^2-H`, direct substitution gives
`F=t^-1-2t^-2a(t)c+t^-3c^2`. Since `Y^2=F+H(X)`, every source polynomial
has a unique expression `A(X,F)+YB(X,F)`, with `A,B in C[X,F]`.
The `A` part has even powers of `u`; the `YB` part has odd powers, so a
pole in one parity cannot cancel a pole in the other. In `t`, regular even
terms have exponent at most zero, and regular odd terms `u*t^r` likewise
have `r<=0`.

For `m>=2`, `deg_t F=m-2` with leading coefficient `-2 lambda c`, and
`deg_t D=m` with leading coefficient `-lambda`. In any nonzero sum
`sum a_ij X^i F^j`, the largest possible exponent is
`max(i+(m-2)j)`. Terms tied at that exponent have distinct powers `c^j`
(the index `i` is fixed by the tie), so their leading coefficient cannot
cancel. The same holds for `B`. Thus every nonzero `B` has degree at least
zero, and `YB=uDB` has leading t-degree `m+deg_t(B)>0`, hence a pole.
Regularity forces `B=0`. For `A`, it requires `i+(m-2)j<=0` termwise:
when `m=2`, precisely `A in C[F]`; when `m>=3`, precisely constants.
Conversely those elements are regular. This proves the stated exact
intersections for these cases.

For `m=1`, write `a(t)=1+lambda*t`. The leading terms are
`F=t^-1 rho(c)+...`, `rho(c)=1-2lambda*c`, and
`D=-lambda*t+...`. In sums in `X,F`, terms tied at maximal exponent `i-j`
have coefficients proportional to distinct powers `rho(c)^j`, linearly
independent over `C`; therefore regularity is exactly `i<=j`, giving
`A in C[F,XF]`. For `YB`, the extra degree-one leading term of `D` makes
regularity exactly `i<j` for every monomial of `B`, hence
`B in F*C[F,XF]`. The odd and even sectors cannot cancel. Consequently
`I_beta=C[F,XF]+FY*C[F,XF]`.

Here `H=2lambda+lambda^2 X`, and
`FY^2=F^2+2lambda F+lambda^2 XF`; since `lambda!=0`, these identities
give `C[F,XF]=C[F,FY^2]`. Therefore
`I_beta=C[F,FY,FY^2]`. This is the exact m=1 intersection and specializes
to the previously reviewed `w^2+lambda*w^4` case.

## Constant-Jacobian consequence and first invalid bridge

For `m=2`, the differentials of any two elements of `C[F]` are dependent,
so the source Jacobian is zero; for `m>=3`, the intersection consists only
of constants. For `m=1`, use the source restriction homomorphism
`res:I_beta -> C[X,Y]/(F) ~= C[Y]`, not a surjectivity assertion. The unique
monomials `F^aY^b` in the intersection satisfy `b<=2a`; hence the image is
exactly `C` (all constants occur). The cited correction also correctly
distinguishes its kernel `I_beta intersect (F)C[X,Y]` from `(F)I_beta`.
Thus for any outputs `P,Q` in the intersection, `P-c_P=F H_P` and
`Q-c_Q=F H_Q` for source polynomials `H_P,H_Q`. The curve
`F=Y^2-lambda^2X-2lambda=0` is nonempty and smooth (`F_X=-lambda^2`),
and both differentials are proportional to `dF` on it. Their Jacobian
vanishes along that curve, so it cannot be a nonzero constant.

The chart chain rule checks: `Jac_(u,c)(X,Y)=-2`; a source Jacobian `kappa`
would pull back to `-2kappa`. The intersection conclusion therefore
contradicts a nonzero source constant Jacobian if this chart is admitted.

FIRST INVALID BRIDGE: none within the reviewed conditional scope. The only
identified defect is the “surjection” wording in the earlier correction
review; its proof has the correct image `C`, and the present argument uses
that corrected statement. The m=1 theorem itself does not depend on the
mistaken word.

NON-CLAIMS: no chart admission or q=2,e=1 source selection; no exclusion
of the residual `beta=w^2` orbit; no q>1 source-wide theorem, W16 result,
or JC2 conclusion.
