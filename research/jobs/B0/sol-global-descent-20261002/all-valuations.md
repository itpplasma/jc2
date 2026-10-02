# All infinity extensions: source-produced mixed-center selector

Worker candidate, 2 October 2026. B0 global descent; not promoted.
Fresh independent Sol reconstruction required before decisive use.

## Scope and gain

ONE actual polynomial Keller source S=C[x,y], R=C[P,Q], K=Frac R,
L=Frac S, mu=[L:K], with the STAGED primitive-H identity at N=1,
p>q>=2, gcd(p,q)=1, g>=3, d=rg, e=sg, 1<r<s coprime:

    M=x^p*y^q, D=p+q, X=1/x, Y=1/y,
    rho=M*f^(1/d), f in 1+XY*C[X,Y],
    P=rho^d, Q=beta*rho^e+c*rho^(1-d)-delta,
    delta=C*xy*rho^-d*(1+XY*h), h in C[[X,Y]],
    beta*c*C!=0, C=-kappa/[d*(p-q)].

The primitive-H premise is inherited staged evidence, not proved here for
arbitrary N. No q=1 or N>1 source narrowing is claimed.

Before: C(M,xy) subset Frac(gr R) controls one ordinary-infinity summand
of the extension degree, e0*f0<=p-q. After: the same actual cancellations
exclude EVERY other both-polar extension of that restricted valuation.
ALL remaining extensions must have one coordinate pole and one nonpole.
This is genuine narrowing, but NO full-sum bound or termination theorem.

## 1. Transfer formal cancellations to actual polynomial support

Let n=g*(rs-r-s)+1, alpha=r*beta^(r-1)*c,
gamma=r*beta^(r-1)*C, eta=-d*alpha^(d-1)*gamma.
The actual elements U=Q^r-beta^r*P^s and V=U^d-alpha^d*P^n in R satisfy

    U=alpha*M^n*(1+XY*A),
    V=eta*xy*M^(dn-1)*(1+XY*B),                         (1)

with A,B in C[[X,Y]]. In particular U,V, being POLYNOMIALS, have strict
coordinatewise gap below their northeast monomials; (1) is stronger than
an ordinary-total-degree top statement.

Derivation: write J=d+e-1,

    a=(c/beta)*rho^-J,
    z=xy/rho, b=(C/c)*z*(1+XY*h),
    U=beta^r*rho^(er)*[(1+a*(1-b))^r-1]
      =alpha*rho^n*[1-b+a*T], T in C[[X,Y]].

Here a has exponent (pJ,qJ), and z has exponent (p-1,q-1), both positive.
Thus U/(alpha*M^n) belongs to 1+XY*C[[X,Y]]. In V the leading term is
-d*alpha^d*(C/c)*xy*rho^(dn-1). Every correction divided by z still has
positive X AND Y exponent: z and a/z do, and XY*h does. This proves (1).
The coefficient eta agrees with -d*alpha^d*C/c.

We first infer polynomial support from these formal coefficient identities,
THEN evaluate the resulting finite polynomials at valuations. No formal
series is evaluated on a mixed branch or asserted to converge there.

## 2. Actual K-generators and inherited transcendental residue

Since gcd(d,e,n)=1, choose integers a0,b0,c0 with a0*d+b0*e+c0*n=1.
Define actual rational functions in K

    H=P^a0*(Q/beta)^b0*(U/alpha)^c0,
    B0=V/(eta*H^(dn-1)).                                (2)

For any valuation of L at which x,y BOTH have negative value, the strict
polynomial gaps imply unique dominating northeast monomials, so

    v(H)=p*v(x)+q*v(y), v(B0)=v(x)+v(y).                 (3)

Moreover their leading multiplicative residues are those of M and xy.
The Q support used here is the stipulated closed source rectangle, which
already has a unique dominating northeast term at any both-polar valuation.

Let v0=-ordinary_degree on L, normalized to value group Z. Let
w=v0|K/e0 be the normalized restricted valuation, where e0>0 is the
positive generator of v0(K*), and G=gcd(D,2). Then

    w(H)=-D/e0, w(B0)=-2/e0,
    h0=H^(2/G)/B0^(D/G) in K, w(h0)=0,
    res_w(h0)=(x/y)^((p-q)/G).                          (4)

The last equality is interpreted in the residue field embedding induced
by v0. It is transcendental over C. Every extension vi of w inherits an
injective map of residue fields, so its residue of h0 is ALSO transcendental.
This inherited transcendence is essential; equal x,y orders alone would
not exclude a contact valuation with constant residue x/y.

## 3. Unique both-polar extension

Normalize any extension vi of w to value group Z, with ramification ei,
and suppose vi(x)=-a<0, vi(y)=-b<0. Equations (3)-(4) give

    p*a+q*b=ei*D/e0, a+b=2*ei/e0.

Since p!=q, subtraction yields a=b=ei/e0. Thus x/y is a unit. The strict
supports in (1)-(2) imply

    res_vi(h0)=res_vi(x/y)^((p-q)/G).

Its inherited transcendence forces res_vi(x/y) transcendental over C.
In coordinates X0=1/x, T0=y/x, every nonzero coefficient in C(T0) has
value zero, so a polynomial sum in X0 has value a times its lowest exponent.
The same holds for quotients. Hence vi is a times the X0-adic valuation
on C(T0)(X0). Normalization forces a=1, and vi=v0. Its ramification is e0.
There is therefore EXACTLY ONE both-polar extension over w.

Every extension has w(P)<0, so it cannot have both x,y nonnegative and
cannot have a center in the original affine source (including an omitted
finite source center). Each other extension has precisely one coordinate
pole and the other nonpole. In P2_source its center is [1:0:0] or [0:1:0].
These points lie outside the affine source; no identification of source
image with finite normalization, or properness assumption, is made.

## 4. Explicit multiple-extension falsifier for the dropped source adapter

Take coprime p>q>=2, k=p-q, M=x^p*y^q, and polynomial map

    A=M+y, B=xy, Kc=C(A,B) subset C(x,y).

Its exact initial ring is C[M,xy]: distinct A^i*B^j have distinct top
monomials, since determinant p-q!=0. Both polynomial tops have strict
coordinatewise gaps where lower terms occur. Nevertheless

    mu_c=k+1, e0*f0=k,

with an ADDITIONAL mixed extension e1=f1=1.
Indeed y=B/x, and x has irreducible equation

    B^q*T^(k+1)-A*T+B=0.                                (5)

It is irreducible because as a linear polynomial in A its two coefficients
T and B^q*T^(k+1)+B are coprime in C(B)[T]. Gauss gives degree k+1 over
C(A,B). Here e0=G and f0=k/G from the exact initial ring.

In the w-completion, (5) has a root x=(B/A)*(1+higher-w-order), obtained
by contraction in x=B/A+(B^q/A)*x^(k+1). Thus the corresponding extension
is already in the completed base field (e1=f1=1), with

    v1(x)=(D-2)/G>0, v1(y)=-D/G<0.

This is the precise missing mixed-center summand. The map is NOT Keller:
J(A,B)=(p-q)*M-y. It is not a primitive-H RNS realization. It falsifies
only the inference "exact initial field + polynomial support + unique
both-polar extension => no other extensions / mu=e0*f0". The constant
Jacobian and full staged source identities remain necessary potential
inputs for excluding this additional extension; they have not done so here.

## 5. First missing producer and surviving suffix

After the source-produced selector, the unresolved contribution is

    sum_(mixed extensions vi|w) ei*fi.

No upper bound or zero statement for this sum is proved. The first missing
producer is an actual-source exclusion or quantitative bound for valuations
with one coordinate pole and the other finite, retaining ALL branches at
both special infinity points. A selected unramified branch, flat connection,
or generic RH identity cannot replace that producer.

If that producer excludes every mixed extension, the full degree would be
mu=e0*f0<=p-q (or equality if the independent exact-initial-field candidate
is separately proved). This conditional suffix is not itself a decreasing
rank or terminal inverse; a further legal reduction/terminal theorem is
required. The entire mixed-center residual remains, and N>1/q=1 receive
no claim. No field equality, finiteness, properness, or inverse is promoted.

## Frozen inputs

```json
{
  "base": "d46fc18d652f2a6f57e1b1d9c25c9ca5264896fa",
  "captured_utc": "2026-10-02T15:46:54.317187+00:00",
  "patch_path": "/tmp/jc2-all-valuations-ljll_j4y/tracked-worktree.patch",
  "patch_sha256": "3e22c72aedc2a206dc029a0cb01c060215256b090ff3b1d64ce9238b6d088229",
  "inputs": {
    "docs/agent/mathematical-contract.md": "9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5",
    "docs/agent/rules.md": "d827ebef2317620b937739ed55c33dd7573f15cc5bfe5bbe30dd6bf713f685f2",
    "research/coord-20260926/proof-paths/b0-path.md": "ada024153c083463da4f872b92d5260276696044be732a094e3334f4a3f097ae",
    "research/jobs/B0/rns-polynomial-extension/coefficient-coupling/primitive-h-all-g-20261002/result.md": "2c84c5e115143201187d00f87aa1aa4b09e4b49802a49fc23093ff7fbdbdab61",
    "/var/folders/l3/rxm2y4_d3gq1p8kqg20nlz340000gn/T/jc2-sol-parallel-20261002-py_32scx/instructions.md": "7fd2ffa6b72b95c849ff87618f99bf708b1cc0c39b030e4ba625cbf54955aeb3"
  }
}
```
