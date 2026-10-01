# Independent review: integrated global leading cofactor packet

**Verdict: PASS WITH SCOPE.** The exact reviewed result is `research/jobs/W16_GLOBAL/algebra/global-obstruction-descent/global-leading-cofactor-20261001/result.md`, SHA256 `e58c288c92741ceb286fabc5f39d9d660a2042963e6648f898fb2dc31b1c5f80`; exact base `7fc49a03edc4e4929e04de5c09b5a60d519581a3`; frozen worktree patch SHA256 `0b2f7998ae6745b9179b887a116bf38ad887e948566eba4d7f1c3dc07aa849d5`. All three match the requested values.

The core leading-cofactor proof and source adapter remain valid as in the earlier independent review. The affine closure also holds. In this actual-source packet, `rho=n*kappa` and `sigma=m*kappa` with positive integer generic source degrees, so the stated positive rational ratio is justified. In the distinct-weight case the inverse triangular formulas have nonzero diagonal coefficients by the constant Jacobian; in the equal-weight case the linear coefficient determinant is nonzero. Substitution gives both inverse compositions in each case, and composing with `x=z0+S(u,v)` gives both full source-space compositions. The singular case is excluded because for either `delta=0` or `delta!=0`, a nonzero coefficient requires `rho=j*lambda` for an integer `j>=0`, contrary to the open interval.

The first-integral appendix checks exactly. With `a=g*alpha`, `b=g*beta`, `gcd(alpha,beta)=1`, the cofactor cancellation gives nonconstant `I=Q^alpha/P^beta` and

`E = Dg*P^(beta+1)*Q^(1-alpha) X_I`,

as follows by applying both sides to `P` and using `J(P,I)=alpha*kappa*Q^(alpha-1)*P^(-beta)`. The multiplier's top term has coefficient `Dg*p^(beta+1)*q^(1-alpha)` and h-degree `a+b`. Since the first nonconstant term `G` of `I-c0` has negative degree, comparison with `X_(h^s)` gives `k=a+b-s>0` and `G=C*h^(-k)` with `C=-s/[k*Dg*p^(beta+1)*q^(1-alpha)]`; the sign is negative. The cancellation `F=Q^alpha-c0*P^beta` then has leading term `p^beta*C*h^(L-k)`. Its nonzero Jacobian with `P` proves nonconstancy; the polynomiality and nonconstancy imply `1<=k<=L-1`. Constant Jacobian forces `gcd(P,Q)=1`, which yields `gcd(F,PQ)=1`.

For `alpha,beta>=2`, coprimality gives `alpha*beta/(alpha+beta)>1` (the minimum coprime pair is `{2,3}`), so this F is outside the abstract theorem's cofactor interval. When either exponent is one, the stated divisibility shear is lawful. The packet correctly does not treat the general cancellation as a target automorphism or claim a degree decrease.

**Residual scope:** the packet establishes the necessary leading-form restriction for `deg H>=3` and an inverse for `deg H<=2`. It leaves the one-line and unequal-two-line high-degree cases, the uniform reduction bridge, U3, and JC2 open. No invalid bridge or mathematical repair was found; the packet does not prove a polynomial inverse on the residual cases or make a novelty claim.
