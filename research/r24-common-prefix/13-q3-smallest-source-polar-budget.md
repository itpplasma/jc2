# R27 packet 13 — polar budget for the complete smallest q=3 source family

18 September 2026. **AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED.** JC2 remains
**OPEN**. Companion checker: `check_q3_smallest_polar_budget.py`.

Packets 11-12 proved that the separable first band, and then the complete
first transverse band at source exponent `r=2`, cannot be a submersion.
This packet keeps **all native source bands** in the smallest simple-root
`q=3, ell=0` cell and computes the projective gradient budget.

The result eliminates the generic opposite-face branch: if the opposite
degree-six face polynomial is squarefree, the source has exactly 24 affine
critical points counted with multiplicity (provided the gradient polars have
no common component; if they do, submersion already fails). Hence every
critical-point-free source in this normalized q=3 family must lie on the
opposite-face discriminant.

## 1. Complete normalized native source family

Use the smallest live source cell

```text
(u,v;r)=(2,3;2),   Delta=4,
```

normalize the finite nonzero R24 face root to `alpha=1`, normalize the
zeroth terminal polynomial to

```text
A(W)=W^2,
```

and require first simple-root leakage at order one.

It is convenient to put

```text
s=1/x,   u=y,
Psi(s,u)=s^4 P(1/s,u).
```

A direct coefficient comparison with the literal `[0,4]x[0,6]` source
rectangle and the normalized q=3 face conditions is reversible and gives

```text
Psi=A0+s B0+s^2 C0+s^3 D0+s^4 E0,                    (1)

A0=u^6+a5 u^5+a4 u^4+a3 u^3+a2 u^2+a1 u+a0,

B0=b0+b1 u+b2 u^2,

C0=c0+c1 u+c2 u^2
   -2 a4 u^3-2 a5 u^4-2 u^5,

D0=d0-b2 u,

E0=u^4+a5 u^3+a4 u^2
   -(c2+a3)u-(c1+a2).                                 (2)
```

Thus

```text
P=x^4 Psi(1/x,y) in C[x,y].
```

The northeast monomial is `x^4 y^6` with coefficient one.

In the terminal chart

```text
x=tZ,  y=t^-2 Z^-1,  Z=1+t^4 W,
```

the first two rows are exactly

```text
[t^0]P=W^2,
[t^1]P=lambda,    lambda=b1+d0.                       (3)
```

Hence

```text
lambda!=0                                             (4)
```

is precisely the simple-root `q=3, ell=0, m=1` leakage condition in this
normalization.

The point of (1)-(2) is that no independent later native source band is being
discarded.

## 2. The q=3 infinity point has fixed polar intersection 27

The total degree of `P` is ten, with top homogeneous monomial
`x^4 y^6`. Homogenize the generic source polynomial and work first at
`[0:1:0]`:

```text
Phi(sigma,X)=sigma^10 P(X/sigma,1/sigma).
```

The two projective gradient polars in this chart are

```text
F=Phi_X,
G=10 Phi-sigma Phi_sigma-X Phi_X.                     (5)
```

Put

```text
sigma=tau^2,   X=tau^3 U.
```

Exact substitution into the full family (1)-(2) gives

```text
F=tau^9 f(tau,U),
G=tau^12 g(tau,U),                                    (6)

f(0,U)=4U(U-1)(U+1),
g(0,U)=2(U-1)(U+1)(3U^2-2).                          (7)
```

The only common roots on the exceptional weighted line are `U=+1,-1`,
and they are simple roots of `f(0,U)`.

The root of `f(tau,U)=0` near either sign moves at order at least
`tau^6`. More precisely, for `epsilon=+-1`,

```text
g-(epsilon/2)f
```

has a double zero in `U-epsilon` at `tau=0`, while its first nonzero
constant-on-that-branch term is

```text
-(epsilon/2) lambda tau^9.                            (8)
```

Since `lambda!=0`, each of the two common exceptional roots contributes
exactly nine to `ord_tau Res_U(f,g)). Thus

```text
ord_tau Res_U(f,g)=18.                                (9)
```

Now `deg_X F=3`, `deg_X G=4`. The change
`X=tau^3 U` contributes `tau^(3*3*4)=tau^36` to the resultant, whereas
the factors in (6) contribute

```text
tau^(9*4+12*3)=tau^72.
```

Therefore

```text
ord_tau Res_X(F,G)=36+18=54,
```

or equivalently

```text
boxed:
I_[0:1:0](P_x^h,P_y^h)=27.                            (10)
```

This number is independent of every lower native source coefficient as long
as the leakage parameter `lambda` is nonzero.

## 3. The opposite infinity point and the squarefree branch

At `[1:0:0]` use projective local coordinates

```text
x=1/s,   y=v/s.
```

Blow up the point by writing

```text
v=s u.
```

Then the same polynomial `Psi` from (1) appears. The pullbacks of the two
projective gradient polars factor as

```text
P_y^h = s^5 Psi_u,
P_x^h = s^6 (4 Psi-s Psi_s).                          (11)
```

Hence the first blowup contributes

```text
5*6=30                                                (12)
```

to the local polar intersection.

On the exceptional divisor `s=0`, the strict transforms are

```text
A0'(u),    4 A0(u).                                   (13)
```

Therefore if

```text
gcd(A0,A0')=1,                                        (14)
```

the strict transforms have no common point on the exceptional line, and

```text
boxed:
I_[1:0:0](P_x^h,P_y^h)=30.                            (15)
```

Condition (14) is exactly squarefreeness of the opposite degree-six
polynomial `A0`.

## 4. Bezout forces affine critical points

The leading homogeneous form of `P` is `x^4y^6`. Hence the only common
zeros of the leading forms of the two gradient polars on the line at infinity
are

```text
[0:1:0], [1:0:0].
```

Both polars have degree nine.

If the homogenized gradient polars have a common irreducible component, that
component cannot be the line at infinity (the displayed leading forms are not
both divisible by the homogenizing coordinate). It therefore meets the affine
plane and `P` is not a submersion.

Otherwise projective Bezout gives total intersection number

```text
9*9=81.
```

Under the squarefree assumption (14), equations (10),(15) leave

```text
81-27-30=24                                           (16)
```

in the affine plane. Consequently

```text
boxed:
lambda!=0 and Disc(A0)!=0
  ==> P has affine critical points
  ==> P cannot be a component of a Keller pair.       (17)
```

When the gradient ideal is zero-dimensional, its affine length is exactly
24.

Thus a critical-point-free source in the complete normalized smallest-q=3
family must satisfy

```text
boxed: Disc(A0)=0.                                    (18)
```

This is a genuine codimension-one restriction on the *opposite* infinity
face, not a finite terminal-row condition at the q=3 face.

## 5. Sharpness and controls

The exact sample

```text
P=x^4y^6+x^4+x^3y-2x^2y^5+y^4                       (19)
```

has

```text
A0(u)=u^6+1,  lambda=1.
```

Exact resultants give infinity orders

```text
27 at [0:1:0],
30 at [1:0:0],
```

and an affine gradient quotient of dimension 24.

The banked Briancon/ACL critical-point-free controls do not contradict (17):
packet 10 showed that they miss the finite nonzero q=3 face-root hypothesis;
in addition their opposite boundary is highly non-generic rather than the
squarefree branch isolated here.

## 6. Consequence for the q=3 programme

Packets 11-12 ruled out broad first-band classes. Equation (17) now uses all
native source bands in the smallest q=3 cell and shows that the generic
opposite-face branch is impossible for a Keller component.

The next falsification target is therefore no longer the full 13-parameter
family. It is the discriminant stratum

```text
Disc(A0)=0.
```

A critical-point-free q=3 witness, if one exists in this cell, must obtain at
least 24 additional units of polar intersection at the opposite infinity point
(or develop a common polar component, which already fails submersion).

The high-value continuation is to stratify `A0` by root multiplicities and
compute the extra opposite-infinity contribution. If the maximum compatible
with `lambda!=0` is below 24, the entire smallest q=3 source cell closes.
If a stratum reaches 24, construct it explicitly and send it to R28's
P-only generic-time filters before returning to mate rows.

## 7. Scope

Established here at **AUTHOR-PROOF** scope:

- the normalized full source family (1)-(4);
- the universal q=3 polar contribution 27;
- the squarefree opposite contribution 30;
- the Bezout consequence (17)-(18).

The checker symbolically verifies the family and the weighted leading polar
system, and on (19) independently computes both exact projective resultant
orders and the affine gradient length 24.

Not established:

- exclusion of the repeated-root discriminant strata;
- the analogous theorem for `r>2` or `ell=1`;
- the immersed `g=1` endpoint;
- a polynomial inverse or counterexample.
