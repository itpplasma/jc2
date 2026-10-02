# Independent exact review: full-hypothesis positive-node flow control

RESULT: VERIFIED COUNTEREXAMPLE to 'all-positive finite zeros + rational
constant-J companion implies unramified algebraic flow over C*'. It also
refutes completeness under these intrinsic hypotheses. It does NOT refute
'at most one zero' or construct a noninverse polynomial Keller pair.

Frozen input: equations in controller prompt; independently differentiated.
Observed base: 1c31b4fefc97e258b4545d3ac71fca91ccdaab61.
Observed full tracked git diff HEAD --binary SHA-256:
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855.
No degree search, host work, commit, state promotion, or source mixing.

## 1. One coherent whole-plane source

On S=C[x,y], put z=xy^4, W=14-3z, and

E=x(2+5z)partial_x+y(3-2z)partial_y.

This is polynomial on all of C2. Direct differentiation gives

partial_x[x(2+5xy^4)]=2+10z,
partial_y[y(3-2xy^4)]=3-10z,
div(E)=5.

If x=0, vanishing of E forces y=0. If y=0, it forces x=0. If both
coordinates are nonzero, vanishing would simultaneously require z=-2/5
and z=3/2, which is impossible. Thus the COMPLETE finite zero set is
{(0,0)}, with linearization diag(2,3). There are no hidden finite saddles,
degenerate zeros, or omitted affine points.

The Hamiltonian description is also exact:
E=2x partial_x+3y partial_y+X_F, F=x^2 y^5,
with X_F=F_y partial_x-F_x partial_y.

## 2. Rational companion identities on the same source

Define the nonzero rational functions

H=x^(-9)y^6 W^(-19),   h=xyW/(42H).

Since E(z)=z(14-3z)=zW, we have E(W)/W=-3z. Hence

E(H)/H=-9(2+5z)+6(3-2z)-19(-3z)=0,
E(xyW)/(xyW)=(2+5z)+(3-2z)-3z=5,
E(h)=5h.

The exact partial derivatives are

H_x=(42H/(xW))(2z-3),
H_y=(42H/(yW))(2+5z).

Therefore h H_y=x(2+5z), -h H_x=y(3-2z), or E=h X_H.
Combining this with E(h)=5h gives J(h,H)=5 as an identity in C(x,y).
This verifies every stipulated intrinsic rational-companion hypothesis.
The rational coordinates are not claimed polynomial: their poles are real
and are permitted by the candidate's quantifiers.

Independent exact symbolic check over QQ(x,y) also returned
E(H)=0, E(h)-5h=0, J(h,H)=5, hH_y-E_x=0, -hH_x-E_y=0.
The displayed differentiation is the reusable proof, not a numerical check.

## 3. Flow derivation and normalization

Choose generic x0,y0 in C*, z0=x0y0^4, with z0 !=14/3. Set

t=exp(tau),  D(t)=1+(3z0/14)(t^14-1).

The logistic equation dz/dtau=z(14-3z) has solution
z=z0 t^14/D(t), since d log D/dtau=3z. Integration of the coordinate
logarithmic derivatives therefore gives the germ at t=1

x=x0 t^2 D(t)^(5/3),
y=y0 t^3 D(t)^(-2/3),

with D(1)=1 and the branch chosen to take D(1)^(1/3)=1.

Normalize this algebraic correspondence by introducing u with

u^3=D(t),   x=x0 t^2 u^5,   y=y0 t^3 u^(-2).

D has 14 distinct nonzero roots: its constant coefficient and leading
coefficient are nonzero under the generic assumptions, and
D'(t)=3z0 t^13 does not vanish at a root. Thus u^3-D(t) is irreducible over
C(t), because its divisor has simple zeros and D cannot be a cube.
At every root t*, the normalized curve is smooth with local coordinate u;
t-t* has order 3 in u.

The proposed base parameter is lambda=exp(5tau)=t^5. At t* !=0,

lambda-lambda*=5t*^4(t-t*)+higher terms,

so ord_u(lambda-lambda*)=3. The RAMIFICATION INDEX OVER lambda IS EXACTLY 3.
The auxiliary t->lambda cover is etale here and does not change this index.

## 4. No coordinate cancellation or quotient removes the branch

Let X=x/x0 and Y=y/y0. On the correspondence

X^2 Y^5=t^19,
t=lambda^4/(X^2 Y^5),
u=XY^2/t^8.

Thus the actual coordinate-and-lambda function field is exactly C(t,u),
not a quotient that could identify the three branches. This also gives
[C(t,u):C(lambda)]=3*5=15.

Moreover W=W0/u^3, where W0=14-3z0. Consequently H=H0 and
h=h0 t^5=h0 lambda, so lambda is the actual rational companion parameter
h/h0, not an unrelated choice of covering variable.

At the finite ramification point,

ord_u(x)=5,   ord_u(y)=-2.

Hence y tends to infinity while x tends to zero. The point is genuinely
missing from the affine source C2; it cannot be a regular source point
concealed by cancellation. Continuation around lambda* multiplies u by a
primitive cube root; both x and y are multiplied by its square, so the
source coordinates have nontrivial three-branch monodromy.

Equivalently, on the normalization
E(u)=z0 t^14/u^2,

which has a pole of order 2 at u=0. The escape occurs at finite complex
time tau*, because t* is finite and nonzero and a local logarithm exists.

## 5. Exact scope of the refutation

This one source simultaneously retains polynomial E on whole C2, constant
divergence 5, nonempty finite zero set, ALL zeros positive nondegenerate
with the same coprime eigenvalues 2,3, and rational h,H with J(h,H)=5.
The algebraic flow has genuine ramification and escape over finite lambda
in C*. Therefore those intrinsic hypotheses do not force unramifiedness,
absence of finite-time escape, completeness, or source-ring local finiteness.

The zero-count assertion remains unrefuted: this source has exactly one zero.
An approach to that assertion must now allow branched finite-time escape
rather than infer its absence. The stronger full-family polynomial Keller
hypotheses are not all present: h,H are rational, and no polynomial dual
translation pair or global original eigenpair is produced here.

## 6. Independent extension to every positive weight pair

After completing the (2,3) derivation above, read the frozen author artifact
sol-flow-20261002-control.md, verified SHA-256
ffc2d0adb390e5913416e6ac105f44138497c1c7095fb7f2a34f92eb1ab32efc.
Its universal-weight formulas are also correct. Independently put

c=r+s, d=r+4s, k=2r+5s, z=xy^4, W=d-3z,
E=x(r+5z)partial_x+y(s-2z)partial_y,
H=x^(-3s)y^(3r)W^(-k), h=xyW/(3dH).

For all positive integer r,s, direct calculation gives

divE=c, Ez=zW,
H_x/H=3d(2z-s)/(xW), H_y/H=3d(r+5z)/(yW),
EH=0, Eh=ch, J(h,H)=c.

The zero-set proof remains exact: off the axes it would require
z=-r/5=s/2. Thus the only zero is origin, with eigenvalues r,s. Every
positive coprime pair 1<r<s requested by the candidate is covered.

The normalized flow has u^3=D(t), D=1+(3z0/d)(t^d-1), and
x=x0 t^r u^5, y=y0 t^s u^(-2), lambda=t^c. Every nonzero root t* of
D is simple under z0!=0,d/3. Consequently ord_u(lambda-lambda*)=3.

For arbitrary weights the global field recovery used in Section 4 need
not recover t: gcd(c,2r+5s) can be 3. This does not remove the local
ramification. The ACTUAL coordinate subfield contains xy^2, whose order
at the missing point is 5+2(-2)=1. Therefore its value group is already
all of Z. The normalization map from C(t,u) to the coordinate-and-lambda
field has ramification index 1 at this place; lambda retains order 3.
Residue fields are C. This independently closes the possible auxiliary-root
or forgetting-t loophole for EVERY positive integer weight pair.

Universal-weight verdict: PASS, with exact finite C* ramification index 3.
No global degree-15 claim is made outside the (2,3) specialization.

Local finiteness fails by an independent source-ring oracle: on C[z],
E=z(d-3z)d/dz. Induction gives degree(E^n z)=n+1 and leading coefficient
(-3)^n n!. Thus these source polynomials are linearly independent. Since
z=xy^4 belongs to C[x,y], E is not locally finite on the source ring.
