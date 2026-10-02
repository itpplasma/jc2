# Joint-flow worker B: whole-plane dilation control and divisor obstruction

Status: exact stronger control and exact missing common-translation row.
No unrestricted inverse or multiple-node count claim.

Frozen HEAD `1c31b4fefc97e258b4545d3ac71fca91ccdaab61`; tracked HEAD patch
SHA256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
Input single-flow control SHA256
`ffc2d0adb390e5913416e6ac105f44138497c1c7095fb7f2a34f92eb1ab32efc`.
Only this worker result is written; no shared proof state is changed.

For every positive coprime pair `1<r<s`, on the whole S=C[x,y] put

`d=r+4s`, `z=xy^4`, `W=d-3z`,
`V=5x^2 y^4 partial_x-2xy^5 partial_y`,
`A=x partial_x+V/d`, `B=y partial_y+4V/d`.

## 1. Exact joint rows that the control DOES satisfy

Both fields are polynomial on the entire plane. Since div V=0,
`div A=div B=1`. Writing `X=x partial_x`, `Y=y partial_y`, one has
`[X,V]=V`, `[Y,V]=4V`, `[X,Y]=0`; hence `[A,B]=0`.

Their weighted combination is precisely the frozen uniform control:

`rA+sB=x(r+5z)partial_x+y(s-2z)partial_y=E`.

The complete common zero set of A,B is the origin. On y=0, A is
x partial_x; on x=0, B is y partial_y. Off both axes their determinant
can vanish only on W=0, where neither field vanishes. The previously
verified complete zero set of E is likewise the origin with spectrum r,s.

The determinant is

`Delta=det(A,B)=xyW/d`.

The exact cofactors are

`A(z)=zW/d`, `B(z)=4zW/d`,
`A(W)=-3zW/d`, `B(W)=-12zW/d`,
`A(Delta)=Delta`, `B(Delta)=Delta`.

Thus whole-plane polynomiality, commuting dilation generators,
divergence one, and determinant-eigenfunction compatibility do not
remove the finite-parameter branches of this example.

## 2. Genuine simultaneous algebraic flow and its group composition

Fix generic initial x0,y0 with `z0=x0 y0^4 !=0,d/3`. Let
`rho=exp(tau_A)`, `sigma=exp(tau_B)` and

`D(rho,sigma)=1+(3z0/d)(rho sigma^4-1)`.

On the local branch `w^3=D`, w(1,1)=1, the joint flow is

`x=x0 rho w^5`, `y=y0 sigma w^(-2)`.

Indeed `z=z0 rho sigma^4/D`, and logarithmic differentiation gives

`partial_tau_A log x=1+5z/d`,
`partial_tau_A log y=-2z/d`,
`partial_tau_B log x=20z/d`,
`partial_tau_B log y=1-8z/d`,

which are exactly A and B. These are two parameters on the SAME source,
not flows on unrelated controls.

The local joint group law is exact. Set `a=rho sigma^4` and `k=3z0/d`.
After a first step a1, `D1=1+k(a1-1)` and `k1=k a1/D1`. Thus

`D1 [1+k1(a2-1)]=1+k(a1 a2-1)`.

Choosing the continued local cube roots multiplies w1 and w2, and the
coordinate formulas compose with rho1 rho2 and sigma1 sigma2. Commutation
and the actual local two-parameter composition therefore coexist with
the branching.

Inside `(C*)^2`, D=0 is a smooth nonempty divisor: its rho derivative
is `(3z0/d)sigma^4 !=0`. Its normalization has ramification index three.
At a general point above it,

`ord(w)=1`, `ord(x)=5`, `ord(y)=-2`, `ord(D)=3`.

The coordinate-and-parameter field contains w itself because
`w=(x/(x0 rho)) (y/(y0 sigma))^2`. Hence the ramification is not an
auxiliary-root artifact. A meridian sends w to zeta w, x to zeta^2 x,
and y to zeta y, for a primitive cube root zeta. The source reaches
infinity through y while both dilation parameters stay finite and nonzero.
This uses an actual normalization place, without dismissing other places.

## 3. Exact failure of common polynomial weight-one coordinates

There is a stronger obstruction requiring neither a second coordinate
nor a Jacobian assumption. Every prime in the divisor of a nonzero
rational simultaneous eigenfunction f is invariant under both A and B:
in `A(f)/f` or `B(f)/f`, a noninvariant prime would contribute a pole
that another distinct prime cannot cancel. Both fields being tangent to
that prime forces their determinant to vanish there. Thus its prime is
one of x,y,W, and

`f=alpha x^a y^b W^e`, `a,b,e in Z`.

Exact logarithmic differentiation gives

`A(f)/f=a+(5a-2b-3e)z/d`,
`B(f)/f=b+4(5a-2b-3e)z/d`.

Consequently the ENTIRE rational joint-character lattice is

`{(m,n) in Z^2 : 5m-2n =0 mod 3}`,

equivalently `m=n mod 3`. It has index three. Weight (1,0) would require
`a=1,b=0,e=5/3`; weight (0,1) would require `a=0,b=1,e=-2/3`.
Neither exists even as a rational function on C^2. Polynomial characters
have the additional inequalities a,b,e>=0. The actual Keller frame has
the two primitive rational characters P,Q, so its joint-character lattice
contains Z^2. The control has an exact finite character obstruction.

Suppose nonzero polynomials P,Q on this same plane obey the full common
coordinate identities

`A(P)=P`, `B(P)=0`, `A(Q)=0`, `B(Q)=Q`.

These identities themselves force algebraic independence: evaluating the
two differentials on A,B gives determinant PQ, nonzero in C(x,y).
Writing `J=J(P,Q)`, the determinant identity gives

`J Delta=PQ`.

The determinant cofactor identities imply `A(J)=B(J)=0`. A,B span the
tangent space over C(x,y), so J is a nonzero constant. Thus
`PQ=J xyW/d`.

The factors x,y,W are distinct irreducibles. For W this follows because
it is linear in x, with coefficient y^4 and nonzero constant d. At the
origin, A has linear part x partial_x and B has linear part y partial_y.
The nonzero constant J forces P to have a nonzero x-linear term and Q
a nonzero y-linear term. Therefore unique factorization leaves only

`P=alpha x W^k`, `Q=beta y W^(1-k)`, `k in {0,1}`.

But the exact logarithmic cofactors require

`A(P)/P=1+(5-3k)z/d`, `B(P)/P=(20-12k)z/d`,
`A(Q)/Q=(-5+3k)z/d`, `B(Q)/Q=1+(-20+12k)z/d`.

All four common-coordinate identities require `k=5/3`, impossible.
Thus the failure is an exact fractional divisor allocation, not an
unproved assertion that the fields reconstruct a Keller problem.

On the algebraic cover `a^3=W`, the formal normalization
`P=x a^5`, `Q=y a^(-2)` does satisfy all four identities and `J(P,Q)=d`
off the cover's branch divisor. This identifies the missing exponents
5/3 and -2/3 exactly. It is NOT a polynomial coordinate pair on C^2:
the expressions are multivalued, and Q has a pole at a=0.

The corresponding translations would have to be `D_P=A/P`, `D_Q=B/Q`.
For instance the x coefficient of D_P is
`(1+5z/d)/a^5`; at W=0 its numerator is 8/3, so the order-five pole
cannot cancel. No common polynomial inverse-Jacobian translation frame
extends this formal normalization over the whole source.

## 4. Intrinsic divisorial isotropy and the actual-source joint relation

On W=0 one has x=d/(3y^4), with y invertible. The AMBIENT coefficients
restrict to

`A_x=(8/3)x`, `A_y=-(2/3)y`,
`B_x=(20/3)x`, `B_y=-(5/3)y`.

Thus intrinsically on that curve, `A=-(2/3)y partial_y` and
`B=-(5/3)y partial_y`, so `5A-2B=0`. Neither A nor B vanishes.

For the actual Keller frame, in contrast,
`A=P D_P`, `B=Q D_Q`, `det(A,B)=PQ/kappa`. The nonzero Jacobian makes
P,Q squarefree with no common curve; their zero curves meet transversely.
On a general point of each component of P=0, A itself vanishes and B
does not; on each component of Q=0, B itself vanishes and A does not.
Thus **every rank-drop divisor has coordinate isotropy**, not mixed
isotropy. This is a joint source-produced divisor constraint, covering
every component of the actual determinant divisor without properness.

More generally, for any commuting polynomial divergence-one A,B with
nonzero Delta, `A(Delta)=B(Delta)=Delta`, so both fields are tangent to
every irreducible component of Delta=0. They cannot both vanish along
one such component: if A vanishes there, its divergence fixes its normal
linear coefficient to one, and A(Delta)=Delta forces multiplicity one;
both vanishing would force determinant multiplicity at least two.
Where A is nonzero, write `B=phi A` on the curve. Commutation gives
`A(phi)=0`, so phi is constant on the irreducible curve. The isotropy
line is therefore intrinsically constant. The actual Keller frame adds
the restrictive conclusion that this line must be a coordinate axis.
The control has the forbidden mixed line (5,-2) on W=0.

## Return

The control falsifies the joint-dilation-only repair of the single-flow
branching claim, even with genuine two-parameter algebraic composition.
The full actual Keller hypotheses reject it by the precise common
translation/eigen-coordinate divisor obstruction above. This does not
prove that arbitrary actual-source omitted boundary monodromy is trivial;
it identifies a new exact joint row that the control cannot satisfy.
