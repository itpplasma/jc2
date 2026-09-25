# Independent review: one-bottom-zero full-array branch

**VERDICT: PASS.** The frozen result correctly derives necessary conditions for the stated one-bottom-zero stratum and expressly leaves the coupled full-array system unresolved. I found no unsupported bridge in the claimed scope.

## Freeze and scope

The frozen base is `bb3bd1a3ab9a2deb78917c37715110999ae7828f`, equal to `HEAD`. Every listed input hash and both candidate hashes match `freeze.json`; see the accompanying provenance. I read the cited c2 endpoint result and review, the strict-membership result and review, and the candidate patch.

The claim is conditional on one unchanged pair in the selected ring
`I=C[t,st,s^2*t,s^3*t+s]`, nonzero constant Jacobian, even `d>=4`, coprime `h,k>=2`, and the reviewed `[3,1]`, `delta=1` profile. The result does not claim a full pair or a contradiction.

## Reconstruction

Output swap is a valid symmetry: it preserves `I`, negates the Jacobian and `W`, exchanges `(h,p)` with `(k,q)`, and leaves `d,S,rho,w` intact. The nonzero leading constants and strict delay remain nonzero (the sign of `delta` may change). Thus a case with `b_0=0` is transported to the analyzed case `a_0=0` with the same form of hypotheses.

For `J=P_sQ_t-P_tQ_s`, the coefficient of `t^n` is

```text
sum_(i+j=n) ((j+1)*a_i'*b_(j+1) - (i+1)*a_(i+1)*b_j').
```

At `n=0`, `a_0=0` gives `kappa=-a_1*b_0'`. Since this is a nonzero constant in `C[s]`, both factors are nonzero constants; hence `a_1=alpha`, `b_0=beta*s+gamma_0`, and `kappa=-alpha*beta`. At `n=1`, the terms are `-alpha*b_1'-2*beta*a_2`, yielding the displayed `a_2`. At `n=2`, they are `a_2'b_1-alpha*b_2'-2*a_2*b_1'-3*beta*a_3`; substitution gives exactly the displayed `a_3`, including its signs. For `1<=n<p`, the only occurrence of `a_(n+1)` has coefficient `-(n+1)b_0'=-(n+1)beta`; the later rows remain terminal constraints. No omitted row is silently treated as solved.

The ordinary coefficient convolution for `Q^h-P^k` is correct. Since `a_0=0,a_1=alpha`, `P^k` first contributes at degree `k`, with coefficient `alpha^k`; the stated `g_0,g_1,g_2` follow, including the indicator term when `k=2`. Reversing the finite coefficient arrays gives `B(z)^h-A(z)^k=z^D G(z)`: `qh=pk=dhk`, `D=dhk-w=p+q-2`, and the stated coefficient ranges are exact. These `G_i` are determined by the arrays. The strict profile also makes all ordinary `g_n` above `w` zero.

For fixed chart substitution `s=1/u, t=u^2(uc-1)`, expansion of each power gives the stated `H_j` with sign `(-1)^(ell-j)` and exponent `2ell+j`. Polynomiality of every `H_j` is precisely membership in the stated intersection ring. A negative power `u^{-r}` in row `j` collects the coefficient of `s^(2ell+j+r)`, so the all-row equations are correct. At `j=0,r=1`, the P equation gets its `ell=2` contribution from `[s^5]a_2=-3alpha/beta*[s^6]b_1`; the Q equation gets `b_0`'s coefficient `beta`, then `-[s^3]b_1`; the remaining sums start at the stated indices. These are necessary constraints on the same coefficients and do not alone conflict with `J_1`.

The chart Jacobian multiplier is the coordinate determinant
`det(d(s,t)/d(u,c))=-u`, hence `J_(u,c)=-kappa*u`. The top rows are `u^(3p)rho^h(1/u)` and `u^(3q)rho^k(1/u)`. Substituting `rho=gamma*sigma^(d/2)(s-a)^3(s-b)` gives the displayed powers of `u`, `(1-au)`, and `(1-bu)`; both are polynomials for the stipulated even `d`.

With all H rows, the chart expressions lie in `C[u,c]`. On `c=1/u`, the endpoint values are indeed `P#=0` and `Q#=beta/u+gamma_0`. The kernel of evaluation `C[u,c]->C[u,u^(-1)]`, `c|->u^(-1)`, is `(uc-1)`, giving the stated factorizations. Differentiating the first factorization in `c` along that divisor gives `P#_c=uH(u,1/u)=u^3 alpha`, hence `H(u,1/u)=alpha*u^2`. The factorization and chart Jacobian do not by themselves impose the full common-power identity; the result correctly retains that as an additional obligation.

## First gap and surviving conditional suffix

**First unsupported step: none in the claims made.** The exact unresolved implication is still to eliminate or realize, for one common finite pair, the simultaneous full common-power coefficient system, every ordinary Jacobian row, and every literal H membership row, with the specified profile. The first displayed rows, factorizations, and top coefficients do not establish either existence or impossibility.

**Conditional suffix that survives:** all displayed identities and membership constraints are valid under the frozen hypotheses. They are necessary conditions (and the H rows are equivalent to literal membership); no finite-prefix solution is asserted to extend to a full pair.

**Nonclaims:** no source-pair admission, full-array elimination, compatible pair, chart admission, or W16/JC2 conclusion.
