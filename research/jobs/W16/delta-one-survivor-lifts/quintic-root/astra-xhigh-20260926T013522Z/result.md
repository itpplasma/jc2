# Quintic-root exclusion by the pulled-back Euler vector field

**AUTHOR-LEVEL — independent review required.** 26 September 2026.
Base: `8d79d4c75b1371c08145689836c485408e20c8ab`.

The complete quintic-root delta-one family in the selected carrier has no
nonzero-constant-Jacobian pair. This is uniform in even `d>=6` and coprime
integers `h,k>=2`, including both near-neighbor orientations. The proof
compresses the full power identity, exact Jacobian, and membership into a
polynomial vector field; its equilibria give the obstruction.

## Exact scope and source

Keep one unchanged pair in the reviewed common function field:

```
S=C[s,t], T=C[u,c], u=1/s, c=s^3*t+s,
I=S intersect T=C[t,st,s^2*t,c],
P,Q in I, J_(s,t)(P,Q)=kappa in C*,
p=dh, q=dk, L=hk-h-k, w=dL+2, D=p+q-2,
W=Q^h-lambda*P^k, lambda=beta^h/alpha^k,
deg_t(P,Q,W)=(p,q,w), x=s-a,
[t^p]P=alpha*x^(5p/2), [t^q]Q=beta*x^(5q/2),
[t^w]W=gamma*x^(5w/2), alpha*beta*gamma != 0.
```

Here `a` is arbitrary. The symbol `x` denotes a polynomial expression in
`s`, used for expansion and differentiation; the chart map and membership
continue to use the original `s`. In particular no translation of the carrier
is asserted. Every power, Jacobian, and membership row, including both
lowest-t endpoints, is retained through these exact polynomial hypotheses.

The leading data are the reviewed quintic profile. The proof below actually
needs only these data, `h,k>=2` coprime, and the displayed exact identities;
there is no search cutoff in `d`. It makes no assertion of chart admission,
q>1 transfer, or literal target-ring integrality for other profiles.

## Polynomial vector field from the full pair

Write `P=t^p A(s,z), Q=t^q B(s,z), W=t^w G(s,z)`, `z=1/t`.
The complete power identity is `B^h-lambda*A^k=z^D G`. As reviewed in the
strict Wronskian and loss-comparison packets, differentiation gives

```
k*A_z*B-h*A*B_z=z^(D-1)*(xi0(s)+xi1(s)*z),
xi0=-D*alpha*gamma/beta^(h-1) * x^5.
```

For completeness, the divisibility follows by the logarithmic derivative
of `B^h/(lambda A^k)=1+O(z^D)` in `C(s)[[z]]`; polynomiality then gives
it in `C[s,z]`. The Wronskian has degree at most `p+q-2=D`, since its
potential degree `p+q-1` term cancels by `kp=hq`. Its initial coefficient
is `-D A_0G_0/B_0^(h-1)`. Thus this uses the full power identity, including
the shifted tail, rather than an independently assigned `G`.

Put `H=h+k`, `K=hk`, and define the polynomial vector field

```
V=U*partial_s+Z*partial_t,
U=(h*P*Q_t-k*Q*P_t)/kappa,
Z=(k*Q*P_s-h*P*Q_s)/kappa.
```

Direct calculation gives `V(P)=hP`, `V(Q)=kQ`, and
`partial_s U+partial_t Z=H`. The Wronskian identity says

```
U=Astar*x^5*t+b(s),  Astar=-D*alpha*gamma/(kappa*beta^(h-1)) != 0,
Z=-(5/2)*Astar*x^4*t^2+(H-b'(s))*t+e(s).             (1)
```

Two uses of *complete* membership remove the unbounded coefficient arrays.
First, in the fixed second chart,

```
u^3 U=(h*P*Q_c-k*Q*P_c)/kappa in C[u,c],
u^3 U=Astar*(1/u-a)^5*u^6*c
       -Astar*(1/u-a)^5*u^5+u^3*b(1/u).
```

The first two summands are polynomial in `u,c`, so `deg b<=3`.
Second, `partial_s` preserves `I`: it sends the four generators to
`0,t,2st,3s^2t+1`. Hence `Z in I`. Substituting (1) into the second chart
and taking its coefficient of `c^0` gives

```
-(5/2)*Astar*(1/u-a)^4*u^4
 -(H-b'(1/u))*u^2+e(1/u) in C[u].
```

The first two terms are polynomial because `deg b<=3`; therefore `e` is
constant. In the rest of the proof write
`b=b0+b1*x+b2*x^2+b3*x^3`, and use `e` for that constant.

There is one more consequence of the original constant Jacobian. At any
zero `v` of `V`, the equations `V(P)=hP,V(Q)=kQ` give `P(v)=Q(v)=0`.
Differentiating them there yields

```
D(P,Q)(v)*DV(v)=diag(h,k)*D(P,Q)(v).
```

Since `det D(P,Q)=kappa`, every equilibrium is nondegenerate, with
`trace DV=H` and `det DV=K>0`. This assertion concerns the same affine
source plane, not a boundary or a covering chart.

## Invariant root fibre: b0=0

On the actual source line `s=a`, (1) restricts to
`((H-b1)t+e)*partial_t`. Write `f(t)=P(a,t), g(t)=Q(a,t)`.
The full Jacobian makes `f',g'` not simultaneously zero anywhere.
The eigenfunction equations restrict to

```
((H-b1)t+e)*f'=h*f,  ((H-b1)t+e)*g'=k*g.            (2)
```

If `H-b1=0`, a polynomial satisfying either equation must vanish:
for `e!=0` compare degrees, and for `e=0` use `h,k!=0`. This contradicts
nonzero Jacobian. Otherwise shift the parameter to
`T0=t+e/(H-b1)`. Each nonzero solution of (2) is a constant times a
single power of `T0`, whose degree is respectively `h/(H-b1)` or
`k/(H-b1)`, a positive integer. If both are nonzero, coprimality makes
these degrees `h*m,k*m` for an integer `m>=1`. Both derivatives vanish
at `T0=0`, again contradicting the Jacobian.

Exactly one restriction is consequently zero. If `f=0`, the exact
Jacobian on the line is `P_s(a,t)*g'(t)=kappa`, so `g` is linear with
nonzero slope. If `g=0`, the other orientation gives the same conclusion
for `f`. Thus `(P,Q)` is injective on this actual affine source line.
Gwozdziewicz's Theorem 1.1 makes it a polynomial automorphism. But then
`s in C[P,Q] subset T=C[u,c]`, contradicting `s=u^(-1) notin T`.

The theorem was checked in the local primary source
`literature/gwozdziewicz-1993-injectivity-one-line-v1.pdf`, printed pp. 1–2
(Theorem 1.1 and its proof), version arXiv:alg-geom/9305008v1.
[Primary-source record](https://arxiv.org/abs/alg-geom/9305008v1).
Its characteristic-zero, algebraically closed field, polynomial map,
constant nonzero Jacobian, and actual source-line hypotheses all hold here.

## Transverse root fibre: b0!=0

For `x!=0`, the equation `U=0` solves uniquely to
`t=-b/(Astar*x^5)`. Substitution in `Z` gives

```
Z(x,-b/(Astar*x^5))=R(x)/(Astar*x^6),
R=e*Astar*x^6+x*b*b'-H*x*b-(5/2)*b^2.              (3)
```

In particular `R(0)=-(5/2)b0^2!=0`. Every root `rho` of `R` therefore
corresponds to an affine equilibrium, where implicit differentiation of
`U=0` gives

```
det DV = -Astar*x^5 * d/dx[Z(x,-b/(Astar*x^5))]
       = -R'(rho)/rho = K.                       (4)
```

Every root is simple. If `n=deg R>=3`, the polynomial
`R'(x)+K*x` has degree `n-1`, yet vanishes at all `n` distinct roots of
`R`, an impossibility. It remains to exclude `n=0,1,2` without any genericity
assumption on the coefficients. The coefficients needed from (3) are

```
r0=-(5/2)b0^2,
r1=-b0*(H+4*b1),
r2=-3*b0*b2-(3/2)*b1^2-H*b1,
r3=-2*b0*b3-(2*b1+H)*b2,
r4=-(b1+H)*b3-b2^2/2,
r5=0,  r6=e*Astar+b3^2/2.                       (5)
```

If `n=0`, `r1=r2=r3=0` force

```
b1=-H/4, b2=5*H^2/(96*b0), b3=-5*H^3/(384*b0^2).
```

Then `r4=155*H^4/(18432*b0^2)!=0`, a contradiction.

If `n=2`, equation (4) at its two distinct roots forces the polynomial
identity `R'+K*x=0`. Hence `r1=0,r2=-K/2`. Together with `r3=0`, these
force

```
b1=-H/4,
b2=(5*H^2+16*K)/(96*b0), b3=-H*b2/(4*b0),
r4=(5*H^2+16*K)*(31*H^2-16*K)/(18432*b0^2).
```

But `H>0`, `K>0`, and `4K<=H^2`, so `r4!=0`, a contradiction.

Finally suppose `n=1`. From `r2=r3=0` obtain

```
b2=-b1*(3*b1+2*H)/(6*b0), b3=-(2*b1+H)*b2/(2*b0),
r4=-b1*(2*H+3*b1)*(6*H^2+20*H*b1+15*b1^2)/(72*b0^2).
```

The required `r4=0` forces `b1/H` to be one of
`0, -2/3, (-10+sqrt(10))/15, (-10-sqrt(10))/15`, all real.
At the unique root, (4) instead gives

```
K=r1^2/r0=-(2/5)*(H+4*b1)^2<=0,
```

contrary to `K=hk>0`. This exhausts all possible degrees and completes the
exclusion.

## Controls, evidence, and review boundary

`verify_euler.py` recomputes the equilibrium determinant by a raw Jacobian
matrix and the coefficients of (3) over an exact rational function field.
It checks all three exceptional-degree eliminations symbolically, not over
a finite sample of `d,h,k`. A polynomial automorphism checks the pulled-back
Euler identities; a complex-eigenvalue fixture checks that the spectral
oracle accepts an algebraically compatible case outside `h,k>0`. A negative
fixture and a deliberate derivative-coefficient mutation are rejected.
It also reconstructs the capsule's E-row-only control: all its E rows pass,
while the full shifted power identity fails, so it cannot supply the nonzero
quintic coefficient in (1). The zero-J and nonconstant-J controls cannot
supply the inverse Jacobian or constant-divergence argument. The executable
checks support the displayed universal proof; they are not source-existence
tests. Run `python3 verify_euler.py` in this directory; `checks.txt` retains
the compact output. `freeze.json` records exact source and artifact hashes,
base commit, and the uncommitted candidate patch digest.

**Exact new delta:** a uniform exclusion of the complete selected quintic
family, rather than another bound on `A1`. The reviewed shifted-power
precut and E-row controls remain correct in their scopes; this proof uses
full polynomial derivation of the Wronskian plus membership to couple the
opposite ends. Their compatible finite prefixes are not contradicted.

**First gap:** no unsupported bridge is asserted inside this candidate;
the proof still requires fresh independent Astra xhigh review. Even if
accepted, actual chart entrance, other ODE profiles, q>1, and production of
literal-ring integrality remain open. No controller state is promoted.

**Surviving conditional suffix:** given the full-pair vector field (1),
`deg b<=3`, constant `e`, and the equilibrium spectrum `(h,k)`, the
transverse-fibre contradiction is entirely algebraic and independent of the
ODE normalization, first-coefficient cuts, and the injectivity theorem.
The latter is needed only for `b0=0`.

**Strongest next discriminator:** independently reconstruct (i) the two
membership implications and (ii) the equilibrium similarity and sign in
(4). If these pass, stop quintic finite-row extensions and apply the same
Euler-field construction to the other delta-one root shapes. For another
shape the leading coefficient of `U` changes, as do the degree bounds on
`b,e` and the elimination polynomial; a common vector-field formula alone
is not an exclusion. Keep the source and chart map fixed in that transfer.
