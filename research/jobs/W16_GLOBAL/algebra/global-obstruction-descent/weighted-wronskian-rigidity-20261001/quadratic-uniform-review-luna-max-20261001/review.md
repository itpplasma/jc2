# Independent audit: uniform quadratic-W closure

**VERDICT: PASS WITH SCOPE.** The new Laurent/weighted-operator argument excludes every remaining quadratic-W source case with c-degree at least four. Composed with the exact prior resonance repair and the frozen lower-W exclusions, it yields deg_x W >= 3 for actual monic Keller pairs with both x-degrees at least three. This is not JC2 and does not force an arbitrary pair into a low-W case.

**Frozen provenance.** Base `59931eba75f7e7ea4071541b0c08499de1d602f3`. Candidate SHA-256 `d6fbbf2fce58b592b1c57e256bcc3f22fd80edfd018df83348624784ace3d0f2`; verifier `25323901bd187ba599d8292c8e72ea1d3dfab55fcdecbae723c5c43087dc8c40`; addition patch `b84f46be3c1c3ded0538a0f7f5348b1d524e543bd79f958e9071ec077b452d30`. The base exists, and the patch is the frozen addition. The previous quadratic packet and its repaired independent review match the hashes listed in `quadratic-uniform-freeze.json`.

## Proof reconstruction

The inherited source theorem supplies the actual field

    E=(alpha(y)x+d(y)) partial_x-(x^2+c(y)) partial_y,
    alpha=c'+lambda, lambda=(n+m)kappa,
    H=d^2+c alpha^2 != 0, deg H <= deg c.

Its field and equilibrium argument are carried by the original pair and its two outputs. I checked the prior review's exact beta=2 alpha repair: the cofactor-2 alpha eigenfunction has zero X coefficient from the X equation as well as zero eta coefficient from the X^2 equation. The inherited degree cancellation also makes deg c even and deg d=3 deg(c)/2-1. Thus for the new residual write deg c=2k, k>=2, and normalize c=-y^(2k)+O(y^(2k-2)) using actual affine source changes. The formal variable introduced below is only an injective expansion of that source; it is not a new polynomial source or cover.

In C((y^-1)), choose u=sqrt(-c)=y^k(1+O(y^-2)). Since H=d^2-alpha^2u^2 has degree at most 2k and d has leading coefficient plus 2k after the actual x reflection, the exact factorization gives

    epsilon=d+alpha*u=H/(d-alpha*u)=O(y^(1-k)),
    d=-alpha*u+epsilon.

The denominator has leading term 4k y^(3k-1). Set v=u^(1/k)=y+O(y^-1) and invert it formally, y=y(v)=v+O(v^-1). Polynomial substitution embeds C[x,y] injectively into C((v^-1))[x], preserving x-degree and the constant leading coefficient. With b=dv/dy=1+O(v^-2), the transported field divided by b is exactly

    D=D0+(lambda/b)D1+(epsilon/b) partial_x,
    D0=-2k v^(2k-1)(x-v^k) partial_x-(x^2-v^(2k))partial_v,
    D1=(x-v^k)partial_x,

and F=P(x,y(v)) satisfies DF=(n kappa/b)F. For x-weight k and v-weight 1, D0 raises weight by 2k-1; D1 preserves it; the nonconstant tail of 1/b lowers by at least two; and epsilon partial_x lowers by at least 2k-1. The right side's nonconstant multiplier has the same order-two decrease. Laurent coefficient series are bounded above, and each fixed weight has finitely many x-monomials, so every extraction used is finite and justified.

For a homogeneous component F_A=v^A R(t), t=x/v^k, direct differentiation gives

    D0 F_A=v^(A+2k-1)[k(t-1)^2(t+2)R'+A(1-t^2)R].

The kernel equation yields R'/R=(A/k)(t+1)/((t-1)(t+2)). A polynomial R therefore has only roots at 1 and -2, with multiplicities 2A/(3k) and A/(3k); hence A=3kj and F_A is a constant multiple of G^j, G=(x-v^k)^2(x+2v^k). If A is the largest weight of F, monicity gives A>=kn, while this kernel form and deg_x F_A<=n give A=3kj<=kn. Therefore A=kn, n=3ell, and F_kn=G^ell.

For h=1,...,2k-2, the weight kn+2k-1-h equation has only D0 F_(kn-h), since every other term would have to come from a component above the largest weight. This kernel component vanishes: kn-h is not a multiple of 3k. At weight kn the first cofactor equation is

    D0 F_B=n kappa G^ell-lambda D1 G^ell,
    B=kn-(2k-1)=k(n-2)+1.

Writing F_B=v^B R(t), deg R<=n, and using D1 G^ell=nG^ell(t+1)/(t+2), gives the frozen equation (*). The leading t-degree of its left side for r=deg R is (kr-B) times the leading coefficient of R. For r>=n-1, kr-B=k(r-n+2)-1 is nonzero because k>=2, and the left degree r+2>=n+1 exceeds the right degree at most n. Thus deg R<=n-2 with no assumption on the next source coefficient.

The right side of (*) has order at least 2ell at t=1. If R has order j there, the leading left coefficient is 3kj-2B, nonzero for j<=2ell-2 (at the largest such j it is -2k-2). Hence ord_1 R>=2ell-1. At t=-2 the right side has exact order ell-1 because its residual linear factor equals lambda!=0. If R has order h there, the leading left coefficient is 9kh-3B, nonzero for h<=ell-2 (at the largest such h it is -12k-3). Hence ord_(-2)R>=ell-1. These orders sum to 3ell-2=n-2, the degree bound, so

    R=C(t-1)^(2ell-1)(t+2)^(ell-1), C!=0.

Substitution into the left side gives C(k-1-t)(t-1)^(2ell)(t+2)^(ell-1). Comparing linear factors with (*) yields C=n(lambda-kappa), C(k-1)=n(2kappa-lambda), hence k lambda=(k+1)kappa. But lambda/kappa=n+m>=6 while (k+1)/k<=3/2 for k>=2, a contradiction. This excludes the entire even c-degree residual uniformly.

## Dependency and scope

The formal contradiction uses the actual first output and its cofactor, plus the shared lambda and all-root bound furnished by both actual outputs. It does not identify a formal Laurent expansion with a polynomial coordinate change, alter literal R=C[P,Q], or claim source integrality. The exact verifier passed under 120 seconds and 1 GiB; it corroborates identities, not the universal extraction argument.

For the combined statement deg_x W>=3, lower c-degrees are covered by `quadratic-wronskian.md` plus its frozen resonance repair. The autonomous and linear W exclusions are present at the frozen base and have their own reviewed records; their exact repairs are included as dependencies, not re-proved here. The new proof makes no assertion for x-degree >=3 W systems beyond this threshold, supplies no selector forcing low W, and does not prove JC2.

No candidate or authority file was modified. Requested invocation provenance: gpt-6-luna, MAX; serving identity was not independently verified.
