# R26 — S211 cubic Hermite normal form and automatic endpoint degree closure

18 September 2026. **AUTHOR-PROOF + exact scoped checker.** Terminal verdict: **OPEN**.

This note refines the global endpoint producer of notes 18--20 in two ways.
First, the surviving `[2,1,1]` passport has an exact cubic normal form after the
double root is translated to the origin.  The degree-11 Hermite modulus becomes
an extremely sparse semi-invariant polynomial and the ten nonconstant endpoint
conditions split into three `mu_3` character blocks.  Second, a direct
infinity-degree estimate for the formal common root shows that once the finite
Hermite congruence cancels all finite poles, the resulting endpoint coefficient
automatically lies in the **literal native depth-36 Q band**.  Thus no separate
"pole cancellation but excessive degree" escape remains.

No Family-F2 exclusion is claimed here.

## 1. Literal endpoint band at depth 36

In the F2 chart

```text
w=x*y^5,
t=y,
q=t^25 Q=sum q_n(w)t^n,
```

a monomial `x^i y^j` contributing to `q_n` satisfies

```text
n=25+j-5i,
j=n-25+5i.
```

Since `deg Q<=125`,

```text
i+j=6i+n-25<=125,
```

hence

```text
0<=i<=floor((150-n)/6).
```

At the Keller endpoint `n=36`, therefore,

```text
boxed: q36 in C[w],  deg q36<=19.                 (N36)
```

There is no forced positive power of `w` at this depth.

## 2. Infinity degree of the formal common root

Write as in note 18

```text
p=lambda_P*h^3,
h=sum_(n>=0) h_n(w)t^n,
h_0=c=w*r,
deg c=5.
```

For the literal P band, the same calculation with `deg P<=75` gives

```text
deg p_n <= floor((90-n)/6).                       (Pdeg)
```

Use `deg_inf f=deg numerator-deg denominator` for a nonzero rational function.
We claim

```text
boxed: deg_inf h_n <= floor((30-n)/6).             (Hdeg)
```

This follows inductively from the coefficient of `t^n` in `h^3`:

```text
3*c^2*h_n + sum_(i+j+k=n, all < n) h_i h_j h_k
   = p_n/lambda_P.
```

For every triple with sum `n`,

```text
sum floor((30-i)/6) <= floor((90-n)/6).
```

After division by `c^2`, whose degree is ten, `(Hdeg)` follows from `(Pdeg)`.

A convenient form valid for **every integer power** `m` is

```text
boxed:
deg_inf [t^N] h^m <= 5*m-ceil(N/6)                (PowDeg)
```

whenever the coefficient is nonzero.  For `m>=0` this follows by multiplying
`(Hdeg)`.  For negative `m`, write

```text
h=c*(1+u),
deg_inf u_n<=floor(-n/6)  (n>0),
```

and expand `(1+u)^m`; the same bound follows.  This is a valuation-at-infinity
statement in `C(w)[[t]]`, so it does not assume polynomiality of the individual
root coefficients.

## 3. The dependent endpoint automatically has native degree

The dependent normal form is

```text
q_dep=sum_(k=0)^7 beta_k t^(5k) h^(5-k),
D36=[t^36]q_dep.
```

For the `k`th summand put

```text
m=5-k,
N=36-5k.
```

Applying `(PowDeg)` gives the following exact upper bounds:

```text
k : 0   1   2   3   4   5    6    7
--------------------------------------
deg_inf contribution
    19  14  10   6   2   -   -6  -11
```

(the `k=5` coefficient is zero because `h^0=1` has no positive-depth term).
Consequently

```text
boxed: deg_inf D36<=19.                            (Ddeg)
```

On either endpoint passport the rational endpoint correction

```text
rho=A/c^2
```

is proper at infinity (in fact of degree at most `-11`).  Hence if the Hermite
condition of note 20 cancels every finite pole of

```text
q36=D36+rho,
```

then `q36` is a polynomial and `(Ddeg)` automatically gives

```text
boxed: deg q36<=19.
```

Together with `(N36)`, this proves that the global Hermite congruence is not
merely a finite-pole test: at depth 36 it already lands in the complete literal
native Q band.  No extra infinity-degree condition remains after the congruence.

## 4. S211 has a cubic normal form

Now specialize to the endpoint-compatible `[2,1,1]` passport, scale its unique
double root to `w=1`, and put

```text
s=w-1,
q(w)=w^2-3w+3.
```

Then exactly

```text
q(1+s)=1-s+s^2,
(1+s)*(1-s+s^2)=1+s^3.
```

Therefore

```text
r=gamma*s^2*(1-s+s^2),
c=w*r=gamma*s^2*(1+s^3).                           (Cubic-c)
```

The degree-11 Hermite modulus of note 20 collapses to

```text
m211=w^2*(w-1)^5*q(w)^2
    =s^5*(1+s^3)^2
    =s^5+2*s^8+s^11.                               (Cubic-m)
```

The exact endpoint solution is

```text
A=-K/(3*gamma*s),
rho=A/c^2
   =-K/(3*gamma^3)*s^-5*(1+s^3)^-2.
```

Thus the required principal part of `D36=-rho+polynomial` at the double root is

```text
boxed:
PP_0(D36)=K/(3*gamma^3)*(s^-5-2*s^-2).             (Cubic-PP)
```

All negative powers belong to the single congruence class

```text
exponent == 1 mod 3.
```

The previously observed gaps at orders `-4,-3,-1` are therefore not accidental
isolated cancellations: they are the first manifestation of the cubic
character in `(Cubic-c)`.

## 5. The global S211 Hermite problem splits into mu_3 character blocks

Let `zeta^3=1`.  The modulus is semi-invariant:

```text
m211(zeta*s)=zeta^2*m211(s).
```

Hence the ideal `(m211)` is stable under `s -> zeta*s`, and the quotient

```text
R211=C[s]/(m211)
```

splits into the three character spaces represented by monomials of degree
`0,1,2 mod 3`.  In the standard degree-`<11` basis their dimensions are

```text
character 0: {1,s^3,s^6,s^9}       dimension 4,
character 1: {s,s^4,s^7,s^10}      dimension 4,
character 2: {s^2,s^5,s^8}         dimension 3.
```

The S211 endpoint condition is simply

```text
boxed:
rem(m211*D36,m211)=K/(3*gamma^3).                  (S211-cubic-HC)
```

Therefore all seven nontrivial-character coordinates must vanish, and the
trivial-character block must have only its constant coordinate.  This is the
same ten-condition Hermite remainder of note 20, but now separated into
independent cubic character blocks.  Reduction modulo `(Cubic-m)` preserves
exponent class mod three, so the blocks can be computed independently.

There is also a useful geometric packaging of the three simple points:

```text
1+s^3=(1+s)*(1-s+s^2).
```

Thus `s=-1` (the toric origin `w=0`) and the two simple roots of `r` form one
cubic orbit in the Hermite modulus, while the double root is `s=0`.

## 6. Immediate producer

For S211, do not construct a generic degree-11 remainder coefficient by
coefficient.  Work in the shifted coordinate `s=w-1` and compute

```text
N211=s^5*(1+s^3)^2*D36.
```

First test denominator clearance.  If it clears, project `N211` separately to
its three exponent classes modulo three and reduce each class using

```text
s^11=-2*s^8-s^5.
```

A nonzero character-1 or character-2 remainder excludes S211 immediately;
character 0 must reduce to exactly `K/(3*gamma^3)`.

Because Section 3 proves the infinity-degree bound automatically, an exact
match reconstructs a literal native endpoint coefficient `q36` rather than
only a rational finite-pole survivor.

This symmetry reduction should be consumed before a large generic endpoint
elimination.  S22 remains the secondary passport.

The adjacent checker verifies `(N36)`, the infinity-degree table, the sparse
cubic identities, the endpoint principal part, and the character dimensions.

JC2 remains **OPEN**.
