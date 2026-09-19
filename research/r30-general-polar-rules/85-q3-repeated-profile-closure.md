# q=3 repeated-profile closure — actual scale versus rectangle bound

19 September 2026. **AUTHOR-DISCOVERY / PASS WITH SCOPE.** Using
the full native equation J(P,Q)=1, this note proves that the *actual*
q=3 reduced degree scale has a nonzero Q corner and odd mate exponent. It
then feeds those facts into the reviewed opposite-face coupling to exclude
distinct-root [3,3] and [3,2,1]. If m is only a rectangle bound rather than
the actual reduced scale, a precise two-axis degree-drop branch remains open.
No PLAN.md or docs/proof-graph.yaml edit was made.

## Frozen inputs and exact control

The current reviewed main is

~~~text
e9f4a4190114162f606e54679630764f43ae5538
~~~

Relevant input digests are

~~~text
665f22c1042f72024984b198541b14880b20f942e4012473ce61ea7118c1623a  79-q3-opposite-face-full-keller-coupling.md
a5d25acf49420883a1e89288889a4bb682d999f1d4b047d55863614de1f35b3f  81-q3-opposite-face-full-keller-coupling-luna-review.md
8a2d4fcbfc0dd0fe74cda0fcee0aab7393fbb2667135144c7630bbd6c9dfac24  20-q3-normalization-bridge-review.md
82aa7c68e06fdd54fdc6ffefc8a329296a844b3f716e845fa06e51996ff7ebd3  22-q3-rns-source-bridge-audit.md
010163b4d7b9ebeb3f70dbc7dff23dff9f9924d47deb6fb2473fe87b37361ed7  docs/proof-graph.yaml
d64979f433f3e70a79454410603963cf73f8113b5050ba760dc9070e21ecebbf  check_q3_repeated_profile_closure.py
~~~

Replay:

~~~text
python3 research/r30-general-polar-rules/check_q3_repeated_profile_closure.py
PASS top homogeneous q3 kernel: d=5m, Q_top=beta*(x^2*y^3)^m
PASS reduced r=2 scale parity: m odd
PASS x-leading chart row and lower-band separation
PASS y-leading chart row and lower-band separation
PASS beta=0 degree-drop ODE survivors are outside exact-scale cell
PASS [3,3]/[3,2,1] collision valuation cases
q3 profile exclusion is conditional on exact reduced RNS scale and corners
~~~

## Actual degree scale forces the corner and parity

Assume only the literal P rectangle [0,4]x[0,6], the attained corner
[x^4*y^6]P=1, and the full identity J(P,Q)=1; no canonical P-only
kernel or finite-face root is used. Since the rectangle has no other
degree-ten monomial,

~~~text
P_top = x^4*y^6 = H^2,       H=x^2*y^3.
~~~

Let Q_d be the nonzero homogeneous top part of Q. The highest homogeneous
Jacobian row is

~~~text
J(H^2,Q_d)=0.
~~~

The polynomial ring is a domain, so J(H,Q_d)=0. Explicitly,

~~~text
J(H,Q_d) = x*y^2*(2*y*Q_{d,y} - 3*x*Q_{d,x}).
~~~

For a monomial x^i*y^j, the parenthesized operator has eigenvalue
2*j-3*i. Homogeneity and vanishing therefore force

~~~text
(i,j)=(2*m_*,3*m_*),       d=5*m_*,
Q_d=beta_* (x^2*y^3)^m_*,  beta_* != 0.
~~~

Thus the full Keller equation itself forces a nonzero northeast coefficient
at the *actual* scale m_* = deg(Q)/5. If the passport declares that its
rectangle scale m is this actual reduced scale, then
[x^(2*m)*y^(3*m)]Q=beta_* != 0.

The reduced degree gcd is

~~~text
gcd(deg(P),deg(Q)) = gcd(10,5*m_*) = 5*gcd(2,m_*).
~~~

Consequently the q=3 reduced exponent r=2 (equivalently gcd equal to five)
forces gcd(2,m_*)=1, hence m_* is odd. This is a source-level degree-row
argument, not a consequence of the canonical P-only family.

The exact RNS residual interface recorded in the graph uses the stronger
form P=H^2+U, Q=beta H^m+V, 1<2<m, gcd(2,m)=1, with strict residual
rectangles. Under that interface, beta nonvanishing and odd m are therefore
available inputs (and also agree with the direct top-row derivation above).
The q=3 source-bridge notes do not prove that every broad passport statement
already has this exact-scale interface.

## Opposite x-leading chart and profiles

When the exact scale m and its nonzero corner are available, set

~~~text
A0(u)=[x^4]P,       H0(u)=[x^(2*m)]Q.
~~~

Then A0 is monic of degree six and H0 has degree 3*m with leading
coefficient beta. In x=tau^(-1), y=u, the complete lower-band expansions
give

~~~text
J_(tau,u)(P,Q)
 = 2*tau^(-2*m-5)*(m*A0'*H0 - 2*A0*H0')
   + O(tau^(-2*m-4)).
~~~

The chart determinant is -tau^(-2), so J=1 forces

~~~text
m*A0'*H0 - 2*A0*H0' = 0,
A0^m = kappa*H0^2.
~~~

At a root with multiplicities e=ord(A0) and f=ord(H0), the first local
coefficient is proportional to m*e-2*f; this remains valid at collisions.
For odd m, every multiplicity e of A0 is even. Hence:

- distinct [3,3] is impossible;
- distinct [3,2,1] is impossible;
- [3,3] with the two roots colliding becomes [6], which survives this
  row;
- [3,2,1] collisions produce [4,2] when the multiplicities 3 and 1
  collide (allowed), but [5,1] or [3,3] for the other pair collisions
  (not allowed), and [6] when all collide (allowed).

For even m, the same row only forces
H0=beta*A0^(m/2) and does not exclude these profiles. The statement is
therefore a direct full-Keller exclusion only on the exact primitive
odd-scale branch, not a closure of the collision or even-scale branches.

## Other coordinate chart

The other axis must be checked independently. Put

~~~text
B0(x)=[y^6]P,       K0(x)=[y^(3*m)]Q,
P=tau^(-6)*(B0+tau*P1+...),
Q=tau^(-3*m)*(K0+tau*Q1+...),
x=u, y=tau^(-1).
~~~

The P corner makes B0 degree four and monic; beta nonzero makes K0
degree 2*m with leading coefficient beta. Direct differentiation gives

~~~text
J_(tau,u)(P,Q)
 = 3*tau^(-3*m-7)*(m*B0'*K0 - 2*B0*K0')
   + O(tau^(-3*m-6)).
~~~

Again the coordinate determinant is +tau^(-2), so

~~~text
m*B0'*K0 - 2*B0*K0' = 0,
B0^m = kappa_y*K0^2.
~~~

Thus odd m also requires every root multiplicity of the y-leading P band
B0 to be even. This second chart gives an independent consistency
condition; it does not turn the x-face collision profiles [6] or [4,2]
into exclusions. The checker replays both signs, exponents, and arbitrary
first lower bands.

## Exact degree-drop survivor if m is only a box bound

Suppose instead that [0,2*m]x[0,3*m] is only an upper rectangle and the old
northeast coefficient beta is zero.

If Q still has x-degree 2*m with a nonzero lower-degree band H0, the
x-chart identity remains valid but has incompatible degrees:
deg(A0^m)=6*m, whereas deg(H0^2)<6*m. Therefore a full Keller pair with
beta zero must actually have

~~~text
deg_x Q < 2*m.
~~~

Likewise, if Q still has y-degree 3*m while its y-leading coefficient
has x-degree below 2*m, the other chart gives
deg(B0^m)=4*m versus deg(K0^2)<4*m; hence

~~~text
deg_y Q < 3*m.
~~~

So beta-zero is not an unexamined scalar stratum: a genuine survivor must
drop both advertised axis degrees. More generally, if d=deg_x Q>0 is the
actual x-degree and K=[x^d]Q, the first x-chart row is

~~~text
d*A0'*K - 4*A0*K' = 0,
A0^d = kappa*K^4,
deg(K)=3*d/2,
~~~

so d is even. If e=deg_y Q>0 and L=[y^e]Q, the y-chart row is

~~~text
e*B0'*L - 6*B0*L' = 0,
B0^e = kappa*L^6,
deg(L)=2*e/3,
~~~

so e is divisible by three. These are exact degree-drop ODEs, not
generic-rank statements. The checker includes explicit compatible face
controls in a larger box (which are not claimed to satisfy the full
constant Jacobian).

The top homogeneous argument then relabels the actual total degree by an
actual m_*, with beta nonzero there. What remains unproved from a
rectangle-only passport is that this m_* equals the advertised m and that
all lower terms fit the smaller exact RNS rectangle. This is the precise
missing passport hypothesis; it is not repaired by the leading-face
coupling alone.

## Result and boundary

**RESULT: PASS WITH SCOPE — SOURCE-FAITHFUL CLOSURE WITH AN EXPLICIT SCALE
GAP.**
Under the actual q=3 RNS reduced-degree interface (attained P/Q corners,
r=2, gcd(2,m)=1, and the stated literal Q rectangle), the full Keller
equation forces beta!=0 and odd m; note 79/81 then excludes the distinct
opposite-face profiles [3,3] and [3,2,1] without assuming the canonical
P-only kernel. Collision survivors [6] and [4,2] remain exactly as
recorded, as do even-scale and other profiles.

**FIRST BAD BRIDGE:** if “q=3 passport” means only literal support bounds
plus J=1, the bound scale is being silently identified with the actual
reduced scale (and hence its northeast coefficient with a nonzero one). The
explicit survivor boundary is simultaneous x/y degree drop, governed by the
two displayed chart ODEs. No arbitrary source-to-packet-13 bridge, prefix
removal, lower row closure, affine submersion theorem, or unrestricted JC2
conclusion follows.
