# Reverse endpoint: exact finite lifts and the linear-Wronskian stratum

**AUTHOR-LEVEL — independent Astra review required.** Worker 7.3, 26 September
2026. Consumer W16_INTEGRALITY. Base
`8d79d4c75b1371c08145689836c485408e20c8ab`.

**Result: genuine cross-profile narrowing, with an exact endpoint-lift theorem.**
The saturated degree-six profiles force a linear bottom Wronskian and at most
one exceptional root. For every profile, prescribed top coefficients and the
nonzero bottom Jacobian row can nevertheless be glued through *all* membership
rows at the actual finite degrees. The missing requirement is the complete
power support and the remaining Jacobian equations on that same pair.

The proposed second independent reverse Jacobian endpoint is already dominated
by the reviewed `square-resonance/continuation-endpoint-chain-20260925` result:
the full chain rule makes it a multiple of the bottom Jacobian equation. The
reviewed unrestricted first-jet lift does not establish the finite-degree,
prescribed-top lift proved here. The [3,1] c2 continuation already establishes
the coefficient degree bounds used below; those bounds are not claimed as new.

## Frozen scope and endpoint operator

Keep exactly `I=C[t,st,s^2*t,c]`, `c=s+s^3*t`, inside `C[s,t]`, with the
same marked source and chart `u=1/s`. For the full strict delta-one array use
`p=dh`, `q=dk`, `w=d(hk-h-k)+2`, `D=p+q-2`, coprime `h,k>=2`, and the
prescribed top coefficients `A0=alpha*rho^h`, `B0=beta*rho^k`, with
`deg(rho)<=3d` and `lambda=beta^h/alpha^k`. All source-relevant cutoffs remain.
Write `f=P(s,0)`, `g=Q(s,0)`, `r=W(s,0)=g^h-lambda*f^k`.

For any `F=sum_(ell=0)^N f_ell(s)t^ell in I`, inversion of the literal chart
rows gives the exact finite identity

```
f_ell(s)=sum_(j=ell)^N binom(j,ell)*s^(j+2ell)*H_j(1/s).
```

Thus `deg f_ell<=N+2ell`. More precisely, if the prescribed top coefficient
is `A(s)=sum a_m s^m`, the bottom value `F(s,0)=f` and derivative
`F_t(s,0)=v` are realizable in `I` with `deg_t F<=N` and `[t^N]F=A`
**if and only if**, for `N>=2`,

```
deg A<=3N, deg f<=N, [s^N]f=a_(3N), deg v<=N+2,
[s^(N+2)]v=N*a_(3N),
[s^(N+1)]v=(N-1)*[s^(N-1)]f+a_(3N-1).                 (E)
```

There are no genericity or nonvanishing assumptions in this statement.
Necessity follows from the inverse rows: `H_N=u^(3N)A(1/u)` and the top
two coefficients in the displayed sum. To prove sufficiency put `y=s^2*t` and

```
F0=f(c)+sum_(m=0)^(2N) a_m*s^m*t^N
        +sum_(j=1)^(N-1) a_(2N+j)*c^j*y^(N-j).
```

Every term lies in `I`; each has t-degree at most N. Its top coefficient is
A, its bottom is f, and its first derivative is
`v*=s^3*f'+a_(3N-1)*s^(N+1)`. By (E), `V=v-v*` has degree at most N.
For `V=sum v_m s^m`, add the explicit polynomial

```
L_N(V)=sum_(m=0)^(N-2) v_m*t*c^m
         +v_(N-1)*(st)*c^(N-2)+v_N*(s^2*t)*c^(N-2).
```

It has t-degree at most N-1, zero bottom, and first derivative V. This proves
the iff, including every membership row and both specified ends of F.

## All-profile finite endpoint lift

Fix any f,g satisfying the bottom degree and top-coefficient constraints in
(E) for A0,B0. There exist polynomials P,Q of the **actual degrees p,q** in I,
with these exact A0,B0,f,g and `J(P,Q)|_(t=0)=kappa!=0`, if and only if
`gcd(f',g')=1`. This statement makes no assertion about full power support.

Necessity is the bottom Bezout equation. For sufficiency choose
`f'*v0-u0*g'=kappa` with `deg u0<=p-2`, `deg v0<=q-2`; ordinary polynomial
Bezout supplies these bounds, including a zero or constant derivative.
If `deg rho=3d`, put

```
theta=[s^(3p-1)]A0/(p*[s^(3p)]A0)
     =[s^(3q-1)]B0/(q*[s^(3q)]B0).
```

The equality follows by expanding the same rho powers. If `deg rho<3d`,
both numerators are zero (h,k>=2); set theta=0 without dividing by either
zero top coefficient. Let `T=s^3+theta*s^2`, `u=u0+f'*T`, `v=v0+g'*T`.
These satisfy (E) for each output and `f'*v-u*g'=kappa`. Apply the finite
lifts independently to these *specified coefficients of one resulting pair*.
Their nonzero prescribed A0,B0 ensure degrees p,q. This handles the leading
coefficient exceptional stratum explicitly, without a saturation that drops it.

Consequently, the top common profile, every H row, and the genuine bottom
nonzero-J row alone cannot provide the requested gluing exclusion. Unlike an
unbounded local lift, this statement retains the actual finite support p,q.

## New saturated endpoint restriction from full W support

Now require the complete same-pair identity `W=Q^h-lambda*P^k`, t-degree w,
and its prescribed G0. Suppose `deg rho=3d` and `deg G0=3w`. These hold for
the ODE degree-six profiles: sextic square, two cubic roots, and quintic/simple.
Let `a=[s^(3p)]A0`, `b=[s^(3q)]B0`, `gamma=[s^(3w)]G0`, all nonzero.
The inverse endpoint operator forces

```
deg f=p, lc(f)=a; deg g=q, lc(g)=b; deg r=w, lc(r)=gamma.
```

Set `C=h*f*g'-k*g*f'`. The exact same-pair identity

```
g^(h-1)*C = f*r'-k*r*f'
```

has right side of degree p+w-1 with coefficient `-D*a*gamma`.
Since `p+w-1-q(h-1)=1`, it follows that

```
C=ell*(s-xi),       ell=-D*a*gamma/b^(h-1) != 0.         (L)
```

No scalar or endpoint vanishing case was divided away: a,b,gamma and D are
nonzero in this stratum. Other profiles remain in the lower endpoint-degree
stratum; this is not an exclusion or an assertion that (L) holds there.

The exact exceptional-root alternatives following from (L) are:

* If gcd(f,g)=1, then f,g,r are pairwise coprime. Either all are squarefree
  and xi lies outside their roots, or exactly one has a double root at xi
  and all other roots of all three are simple.
* If gcd(f,g)!=1, its monic value is s-xi; f and g are both simple there
  and squarefree everywhere. The order of r at xi is min(h,k), and every
  other root of r is simple.

Proof: at an unshared root of f or g, C has order exactly multiplicity minus
one. At a root of r disjoint from f,g the same is true by the displayed
Wronskian identity. At a shared root with orders m,n, C has order at least
m+n-1; cancellation of `h*n-k*m` raises this to at least m+n. A linear C
therefore forces m=n=1, where h!=k prevents cancellation. Its only root is
xi. The order of r at that root is min(h,k), because h!=k. This proves all
alternatives without assuming coprimality in advance.

Finally any common divisor of f',g' divides C. Hence the required bottom
Jacobian condition reduces exactly to `not(f'(xi)=g'(xi)=0)`; on the shared
simple-root stratum it is automatic. This is the finite exceptional locus to
retain in an endpoint elimination, not a generic resultant assumption.

## Hostile controls and independent exact oracle

There is an explicit source-relevant endpoint control at d=3,h=2,k=3,
p=6,q=9,w=5, with alpha=beta=lambda=1:

```
f=s^6+2s^3+(27/2)s^2-(27/2)s-23/4,
g=s^9+3s^6+(81/4)s^5-(81/4)s^4-(57/8)s^3
      +(81/4)s^2+(1539/32)s-2333/16,
r=-(59049/1024)*(16s^5-8s^4+31s^2+220s-372),
C=(59049/64)*(13s-7).
```

Direct arithmetic gives gcd(f',g')=1 and pairwise coprime squarefree f,g,r.
This realizes the first alternative with xi off all three root sets. The
verifier displays exact Bezout U,V and checks the single source pair
`P=f(c)+t*U(c)`, `Q=g(c)+t*V(c)`. It has the required top coefficients
`s^18,s^27`, every H row, bottom W=r, and bottom J=1. Its actual W instead has
t-degree 16, with top coefficient `-2768896*s^42/419576389587`; it fails the
required w=5. No passing low data are represented as a full-array solution.

Separately, `P0=f(c), Q0=g(c)` has complete power support w=5, the leading
`G0=-(59049/64)*s^15`, and all membership rows, but J=0. Thus even (L), its
noncritical endpoint curve, and the full power/membership requirements do not
by themselves supply nonzero Jacobian forcing. These are two distinct controls;
their compatible pieces are not combined into a hypothetical source.

Run `timeout 120s python3 verify_endpoint.py`. The oracle extracts raw source
coefficients and every literal H row, checks both controls, and rejects a
deliberate incompatible-bottom mutation. The uniform statements are proved
above; these bounded checks are not their universal proof.

## First gap, surviving suffix, and next discriminator

**First gap:** force a contradiction between the finite supported identity
`Q^h-lambda*P^k=t^w*G` and all nonzero-J rows on the same membership lifts.
For saturated profiles the bottom f,g must first lie in (L)'s exact strata;
no argument here extends those endpoint curves to the whole system.

**Surviving suffix:** all reviewed full R/J/H equations, corrected J2 formulas,
two-cubic polynomiality threshold, and endpoint chain-rule dependence remain
valid. This result neither selects an individual survivor profile nor alters
source/cover fields, marked roots, source admission, or integrality status.

**Strongest next discriminator:** on the linear-C endpoint stratum, eliminate
the finite corrections preserving A0,B0 and the endpoint jets against *all*
power-support rows and nonzero-J forcing. Track the shared-simple-root stratum
and the possible double-root stratum separately. The explicit degree-16 defect
is a concrete falsifier for any proposed automatic-support lift.

**Why the next action changes:** unrestricted endpoints are no longer appropriate
unknowns for the three saturated profiles, but degree caps plus endpoint Bezout
cannot be the missing exclusion. The necessary new implication must use full
power support together with nonzero forcing. No W16/JC2 closure is claimed.

Exact inputs, this result and verifier, and the uncommitted patch digest are
recorded in `freeze.json`. No shared state, commits, or pushes were changed.
