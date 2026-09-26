# Uniform second-layer image, with its exceptional exponent family

**AUTHOR-LEVEL; independent Astra xhigh review required.** 26 September 2026.
Consumer: W16_INTEGRALITY. Mode: DISCOVER / genuine narrowing.
Base: `8d79d4c75b1371c08145689836c485408e20c8ab`.

The corrected J2 row has a rational primitive for **every** first-layer
solution in the frozen delta=1 carrier. Its complete polynomial obstruction,
coupled to R2, is a two-component module class with an explicit divisibility
test. For d>=3 and k>h, this gives a complete second-layer classification:
only (h,k)=(2,3) and (2,5) add J2 conditions beyond R2. This is a common
image-membership theorem, not a common exclusion or a full-array solution.

## Scope and retained source

Keep exactly the selected source `C[s,t]`, chart `u=1/s, c=s^3*t+s`, and
intersection `I=C[t,st,s^2*t,c]`. Keep the same finite arrays, all R/J/H
rows, kappa!=0, and both actual endpoints from the reviewed strict-membership
packet. No source coordinate is changed and no source/chart admission is added.
Here delta=1; the integer d below is the leading common-degree parameter.

Fix coprime h,k>=2, d>=1, p=dh, q=dk, L=hk-h-k, w=dL+2 and D=d(h+k)-2.
Write the first-layer polynomials as

```
f=A0=alpha*r^h, b=B0=beta*r^k, g=G0=gamma*r^L*S,
S in C[s], S'/S=(2/d)*r'/r, alpha*beta*gamma != 0,
b^h=lambda*f^k, B1=(k/h)*(b/f)*A1,
Z=G1/g-(w/p)*A1/f,
J1: -f*g*(p*Z'+(f'/f)*Z)=h*kappa*b^(h-1).
```

The polynomial S and its logarithmic derivative are the reviewed delta=1
leading/ODE hypotheses. Put H=g/S=gamma*r^L, a nonzero polynomial.
All assertions below are pointwise over C for these fixed data; a gcd is
recomputed on each specialized fiber. No flatness or nonreduced parameter-
scheme elimination is asserted. D>2, so R2 has zero right side.

## Universal primitive and exact quotient

Put tau=k/h and c0=w/p (c0 is a scalar, not the chart coordinate). For every
polynomial A2, all rational solutions of R2 and the correctly indexed J2 are

```
B2 = tau*(b/f)*A2 + tau*(tau-1)/2*(b/f^2)*A1^2,
G2 = c0*(g/f)*A2 + (w-1)/p*(g/f)*A1*Z
                  + c0*(c0-1)/2*(g/f^2)*A1^2 + C*H,  C in C.    (1)
```

Proof: R2 is the second binomial coefficient of B/b=(A/f)^tau.
For J2 set a=A1/f and v=A2/f. Its G2 coefficient is
`(w-2)f'*G2-p*f*G2'=-p*f*H*(G2/H)'`.
Use J1 and `tau*(h-1)=1+(w-2)/p`. The other terms give exactly

```
(G2/H)' = [c0*S*v + (w-1)/p*S*a*Z
                         + c0*(c0-1)/2*S*a^2]'.                (2)
```

This proves (1), including the full rational kernel C*H. In particular every
residue of the divided J2 forcing vanishes. Rational exactness supplies no
further test at this layer for any survivor profile or resonance constant.

Formula (1) is converted to literal polynomial image membership as follows:

```
N=f^2, U=tau*b*f, X=c0*g*f,
V=tau*(tau-1)/2*b*A1^2,
Y=(w-1)/p*f*A1*G1 - w*(w+p-2)/(2*p^2)*g*A1^2.
```

All five numerators are polynomials; B2=(U*A2+V)/N and
G2=(X*A2+Y)/N+C*H. Thus the obstruction is the class of (V,Y) in

```
M=(C[s]/(N))^2 / ((U,X)*(C[s]/(N))).
```

Let g0=gcd(N,U,X), monic. The exact necessary-and-sufficient test for the
existence of polynomial A2,B2,G2 is

```
g0 | V,       g0 | Y,       N*g0 | U*Y-X*V.                    (3)
```

This eliminates the three second-layer variables without factoring roots.
For an explicit inverse choose a polynomial Bezout identity
`u0*U+x0*X+n0*N=g0`. When (3) holds, the polynomial

```
Astar=-(u0*V+x0*Y)/g0
```

solves both congruences. Indeed U*Astar+V equals
`[x0*(X*V-U*Y)+n0*N*V]/g0`, divisible by N, and the X equation is similar.
Necessity follows by substituting the two congruences. The entire solution
set is

```
A2=Astar+(N/g0)*T, T in C[s],
```

because the common annihilator of U and X modulo N is the ideal (N/g0).
Also g0 is associated to `f*gcd(f,b,g)`, so the remaining A2 modulus is
associated to `f/gcd(f,b,g)`.

No root factor, leading coefficient of a varying jet, or w-p is inverted.
The only scalar divisions are by fixed nonzero integers and prescribed
nonzero leading constants. The rational derivation localizes at f, but
(3) exactly restores all f-primary components; it is not just saturation
away from f=0. U or X may vanish modulo N, and V or Y may be zero. Constant
r, coincident roots, marked s=0, and degree drops are covered by the same
fiberwise gcd test. In particular, determinant vanishing alone is insufficient.

## Complete classification when d>=3 and k>h

No reordering of an assigned pair is required for (1)-(3). This corollary
applies when its given exponents satisfy k>h. Then S divides r up to a unit.
At a root of r of multiplicity m, put e=2m/d, a positive integer. The forced
ODE has a nonzero constant right side. A rational solution has
`ord(Z)=1-e`; e=2 is impossible. To see this, the leading coefficient of
`2*S*Z'+S'*Z` at a putative pole of order j is proportional to e-2j.
The forcing requires j=e-1; at e=2 this resonates and cannot yield the
nonzero constant. A possible homogeneous pole j=e/2 cannot supply that
constant and, for e>2, is of lower order. At e=1, Z is regular with nonzero
value. There are no poles off S=0. In particular S*Z is a polynomial and
the stated leading order is unaffected by square-profile resonance constants.

For first-layer-compatible data, polynomial R2/J2 solvability is exactly:

| Given exponent pair | Condition on A1 | Allowed A2 |
| --- | --- | --- |
| (2,3) | r divides A1 | A2=-F modulo r/S |
| (2,5) | r/S divides A1^2 | every polynomial A2 |
| every other k>h | r^max(2h-k,0) divides A1^2 | every polynomial A2 |

Here, only in the first line,

```
F=(w-1)/w*A1*Z + (c0-1)/2*A1^2/f.                            (4)
```

If r divides A1, F is polynomial. In every line all G2 are then given by
(1), and the free C*H is retained. These statements concern polynomial
R2/J2, before imposing the next chart-membership caps.

Proof of the exceptional first line: f=alpha*r^2 and g=gamma*r*S. At any
root, let nu=ord(A1). The A2 term in G2 has order at least e-m. The linear
and quadratic A1 terms in (1) have orders nu-m+1 and e-3m+2nu.
If nu<m, the latter is strictly smaller than both other orders and is
negative, since e=2m/d<m. Its coefficient is nonzero because
`c0-1=(2-d)/(2d)!=0`. Hence r must divide A1. Conversely, under that
divisibility A1*Z and A1^2/f are polynomial, and (1) becomes
`G2=c0*(gamma/alpha)*(S/r)*(A2+F)+C*H`. This proves precisely the congruence
in the table. R2 is then polynomial automatically. This argument cannot
be extended to d=2: the quadratic coefficient vanishes there.

For the other pairs L>=h, so both A2 multipliers in (1) are polynomial.
The J2 linear term is polynomial because S*Z is. R2 is polynomial exactly
when `r^max(2h-k,0)` divides A1^2. The only remaining J2 requirement is
`r^max(2h-L,0)` dividing S*A1^2. The only pairs with L>=h but L<2h are
(2,5) and (3,4). In each, 2h-L=1. For (3,4), R2 already requires
r^2 dividing A1^2, which is stronger. This proves the table.

For the reviewed two-cubic profile r=R^n, S=R, the second line is exactly
`ord_a(A1),ord_b(A1)>=ceil((3n-3)/2)`. Thus that reviewed threshold is
recovered, not claimed anew. The new content is (1)-(3) uniformly and the
other exponent families, including the exceptional (2,3) A2 modulus.

## Literal membership and endpoints remain attached

The next P and Q membership rows are exactly

```
deg(s^4*A2-(p-1)*s^2*A1+binom(p,2)*f) <= 3p-2,
deg(s^4*B2-(q-1)*s^2*B1+binom(q,2)*b) <= 3q-2.                (5)
```

They must be applied to the same A2 family above. This leaves an exact
finite linear test at this layer, rather than a rational existence claim:
the previous P caps give deg(f)<=3p, deg(A1)<=3p-2; hence (5) forces
deg(A2)<=3p-4. Reduce Astar modulo T0=N/g0. If deg(T0)<=3p-4, write
`A2=rem(Astar,T0)+T0*T`, with deg(T)<=3p-4-deg(T0), and impose the high
coefficients in (5). If deg(T0)>3p-4, only T=0 is possible and the remainder
itself must satisfy the bound. These are necessary-and-sufficient linear
equations in the remaining coefficients. No existence of their solution is
asserted without that test.

If the W cap is also imposed, append
`deg(s^4*G2-(w-1)*s^2*G1+binom(w,2)*g)<=3w-2` to that same linear test.
Its dependence on C vanishes: deg(s^4*H)<=3w-2 because deg(r)<=3d.
This cap is necessary for a complete array but does not identify G2 with
the coefficient of the full common-power relation.

In particular the mandatory equality `G2=[z^(D+2)](B^h-lambda*A^k)` and
all intervening power rows remain active. So do every later J/H row and
both actual endpoint equations, including
`a0'*b1-a1*b0'=kappa` and
`A_p'*G_(w-1)-A_(p-1)*G_w'=h*kappa*B_q^(h-1)`.
No second-layer solution is promoted to a polynomial source pair.

## Evidence, first gap, and next action

`verify.py` independently extracts R0..R2 and J0..J2 from the full product
identities. It passes the reviewed square-resonance samples, the reviewed
two-cubic hostile fixed jet and a threshold survivor, reversed exponents,
constant r, the (2,3) congruence and an out-of-scope d=2 mutation. Fifty
separate coefficient-linear-system controls check (3), including zero
columns, repeated roots and inconsistent targets. These bounded exact
checks test formulas; the preceding proof supplies the universal argument.
Run with `timeout 120 python3 verify.py`. Exact input/output hashes and a
scoped patch digest are in `freeze.json`; no shared state was edited.

**First gap:** after (3) and (5), the allowed A2 residue classes have not
been shown compatible or incompatible with the full finite power array and
the actual endpoints. The reviewed R4/R5 exclusions of selected two-cubic
jets remain valid; their surviving higher-order jets are not excluded here.

**Surviving conditional suffix:** full R/J/H and both endpoint identities
remain the original source equations. All existing profile-specific
exclusions apply after intersection with this exact second-layer locus.

**Strongest next discriminator:** for (2,3), impose A1=r*J and the exact
A2 residue (4) before any all-row/termination argument; for (2,5), retain
the reviewed root threshold and later R4/R5 cuts. In every other k>h pair,
retire second-layer J2 residues/primitive searches: R2 already dominates.
Transfer (1)-(3) to every profile lead as the common polynomial-image test;
do not transfer the (2,3) strengthening to d=2 or to reversed exponents.
No chart admission, literal target-ring integrality, W16 closure or JC2
conclusion follows.
