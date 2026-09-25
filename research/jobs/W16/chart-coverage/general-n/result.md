# W16 q=1 chart: general-n Jacobian and exact-J reduction

25 September 2026. Scoped algebraic derivation. This extends the selected
q=1, n=3 exact-J leading-form argument to arbitrary n; it does not establish
an admitted source beyond the adapter hypotheses, eliminate the terminal key
form, or close W16.

## Fixed embedding and scope

Keep the original source coordinates `s,t` fixed, with

```text
S=C[s,t],  T=C[u,c],  u=s^(-1),  c=s^n*t+beta(s),
theta(s,t)=(u,c),  I=S intersect T,
n>=2,  beta(s) in s*C[s].
```

This is the q=1 same-field carrier: `Frac(S)=Frac(T)`. The exact arbitrary-
`beta` coefficientwise description of `I`, and the explicit generators
`I=C[t,st,...,s^(n-1)t,c]` when `beta=s`, are already proved in the cited
two-chart pilot. I use that result without changing the embedding or
reproving the intersection. For arbitrary `beta`, the pilot's full criterion
is needed; the finite generator list above is asserted only for `beta=s`.

## Full Jacobian transfer

Differentiate the fixed transition in coordinate order `(c,u)`:

```text
s=u^(-1),       t=u^n*(c-beta(u^(-1))),
J_(c,u)(s,t)=det [[0,-u^(-2)],[u^n, d(t)/du]]=u^(n-2).
```

Consequently, for source polynomials `P,Q` and their chart pullbacks
`A=P o theta`, `B=Q o theta`,

```text
J_(c,u)(A,B)=u^(n-2)*(J_(s,t)(P,Q) o theta).
```

The substitution is injective, so the full identity
`J_(c,u)(A,B)=kappa*u^(n-2)` is equivalent to the source identity
`J_(s,t)(P,Q)=kappa`. In reversed order,
`J_(u,c)(A,B)=-kappa*u^(n-2)`. This agrees with the reviewed singular-source
adapter `-q*kappa*u^(e-1)` after setting `q=1`, `e=n-1`. In particular, the
exponent is `n-2`; it is not always one.

## General-n exact-J leading-form and shear lemma

**Claim.** For this fixed embedding, let `P,Q in I` satisfy
`J_(s,t)(P,Q)=kappa in C*`. After finitely many polynomial target-coordinate
shears preserving `C[P,Q]`, `I`, and the Jacobian, their positive
`t`-degrees `p,q` are nondividing. If `d=gcd(p,q)`, `p=d*h`, `q=d*k`, then
`h,k>=2`, `gcd(h,k)=1`, and for some `r in C[s]` and `alpha,beta0 in C*`,

```text
in_t(P)=alpha*(r(s)*t^d)^h,
in_t(Q)=beta0*(r(s)*t^d)^k,
deg_s(r)<=n*d.
```

Here `beta0` is a scalar, distinct from the chart polynomial `beta(s)`.

**Proof.** Write a nonzero `F in I` uniquely in chart form as
`F=sum_(j=0)^D p_j(u)c^j`, `p_D!=0`. Substitution into source coordinates
shows that `deg_t(F)=D` and its leading coefficient is
`a_D(s)=s^(nD)*p_D(1/s)`. Since this coefficient is in `C[s]`,
`deg_s(a_D)<=nD`. This top-degree identity is independent of the lower
terms of `beta`. It also gives `I intersect C[s]=C`: a source element of
`t`-degree zero must have `D=0` and lie in both `C[s]` and `C[s^(-1)]`.

Thus neither member of a nonzero-Jacobian pair has `t`-degree zero. Write
`P=a(s)t^p+...` and `Q=b(s)t^q+...`, with `p,q>0`. The coefficient of
`t^(p+q-1)` in `J_(s,t)(P,Q)` is
`q*a'*b-p*a*b'`; lower terms cannot contribute at that degree. It vanishes,
so `(a^q/b^p)'=0` and `a^q=lambda*b^p` for `lambda in C*`. Put
`d=gcd(p,q)`, `p=d*h`, `q=d*k`, with `gcd(h,k)=1`. Factor valuations in
`C[s]` give `a=alpha*r^h`, `b=beta0*r^k`. The coefficient bounds
`deg_s(a)<=np`, `deg_s(b)<=nq` imply `deg_s(r)<=nd`.

If `h=1`, the target shear
`Q <- Q-(beta0/alpha^k)*P^k` cancels its leading `t`-term. It is a target
triangular automorphism, preserves `C[P,Q]`, keeps the outputs in the ring
`I`, and preserves the Jacobian because `J(P,P)=0`. If `k=1`, use the
symmetric shear `P <- P-(alpha/beta0^h)*Q^h`. The new degree strictly drops;
it remains positive, since a degree-zero member of `I` is constant and
would force zero Jacobian. Repeating terminates because `p+q` decreases.
At termination neither degree divides the other, hence `h,k>=2`.

No step uses `n=3` or `beta=s`; the selected `3d` bound becomes `nd`.
The argument is algebraic conditional on `P,Q in I` and exact constant
source Jacobian. The existing independent exact-J review covers the `n=3`
specialization only; this general-n extension is not independently reviewed.

## Admission and controls

The chart formulas represent an actual source only under the reviewed
singular-normalizer adapter: an actual Keller pair, its actual finite
normalization and an actual missing prime `M`, with `V=X union M` connected,
affine and normal and `M_red ~= A1`. The adapter does not assume `V` smooth;
it supplies a whole-chart morphism, original-source coordinates, polynomial
pullbacks, `n=q+e`, and the exact Jacobian. The repaired pole-coordinate
argument supplies a source coordinate with `q=-v_M(x)>0`. For `q=1`,
`e=n-1` and `u=1/x` lies in the same source function field, which is why
this intersection and exact-J lemma applies. For `q>1`, only `u^q=1/x` is
guaranteed in the source field; this same-field proof does not transfer.
Actual admission also forces at least one interior coefficient of `beta`
(`beta` is not divisible by `s^n`), by the reviewed affine-chart argument.
An arbitrary formal q=1 chart is not thereby an admitted normalizer chart.

The closest reviewed arbitrary-jet/nonintegral control is confined to
`n=3, beta=s`: its outputs lie in the exact intersection and its chart
Jacobian agrees with `kappa*u` to any fixed finite boundary order, but its
full source Jacobian is `1-(m+1)*(v(k)/a)^m`, nonconstant. It therefore
falsifies finite-jet/moment/conductor substitutes, not the exact-J lemma
above, and it does not by itself extend to all `n,beta`. Its nonintegrality
of `u` over the literal output ring is source-faithful. The separate
rational retained-pole model with Jacobian one is not a control in `I`: an
output has a pole on the retained source curve. Neither control may be
combined with the other.

For any source-polynomial candidate, `R=C[P,Q] subset S` and `u=1/s` lies in
`Frac(S)` but not `S`. If `u` were integral over literal `R`, its monic
equation would also make it integral over the normal ring `S`, forcing
`u in S`, a contradiction. Thus integrality would exclude such a candidate;
the general-n leading-form reduction proves no integrality and no
exclusion.

## Exact stopping point

The general-n derivation survives through legal divisible-degree shears and
the coprime nondividing key form with `deg_s(r)<=nd`. It supplies no next
shear, no contradiction from the remaining exact coefficients and
intersection constraints, no literal-ring monic equation, and no actual
Keller pair. The first algebraic gap is exactly the same terminal
nondividing case as at `n=3`. Universal source-frame entrance and W16 remain
open.

## Frozen inputs

Exact base at task start: `638e6689db33b17fec5a14e9947e5e32feec6b5d`.
The shared worktree already contained unrelated edits/untracked research; this
task changed only this capsule's result and freeze files. Input hashes are
listed in `freeze.json`.
