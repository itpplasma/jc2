# Luna Max review — q=3 repeated-profile closure

19 September 2026. **PASS WITH SCOPE.** This is an independent audit of
`85-q3-repeated-profile-closure.md` and
`check_q3_repeated_profile_closure.py`. It does not edit `PLAN.md`,
`docs/proof-graph.yaml`, or any authoritative status. Review 91 exists as a
separate artifact; this review is intentionally numbered 93.

## Frozen packet

The current reviewed main is

```text
abeed525ff06ac056c2e6eaf2ed09a43b765ebe8
```

The exact review-input digests are

```text
cbdf58ef903947c7e6fa1cde364c89a07b1596d78eb6ad39b72d912f07ddc277  85-q3-repeated-profile-closure.md
d64979f433f3e70a79454410603963cf73f8113b5050ba760dc9070e21ecebbf  check_q3_repeated_profile_closure.py
```

The candidate embeds an older base and proof-graph digest. I did not treat
that historical graph snapshot as current state. The referenced opposite-face
inputs are unchanged and hash as follows:

```text
665f22c1042f72024984b198541b14880b20f942e4012473ce61ea7118c1623a  79-q3-opposite-face-full-keller-coupling.md
a5d25acf49420883a1e89288889a4bb682d999f1d4b047d55863614de1f35b3f  81-q3-opposite-face-full-keller-coupling-luna-review.md
8a2d4fcbfc0dd0fe74cda0fcee0aab7393fbb2667135144c7630bbd6c9dfac24  r24-common-prefix/20-q3-normalization-bridge-review.md
82aa7c68e06fdd54fdc6ffefc8a329296a844b3f716e845fa06e51996ff7ebd3  r24-common-prefix/22-q3-rns-source-bridge-audit.md
```

## Checker replay

```text
python3 research/r30-general-polar-rules/check_q3_repeated_profile_closure.py
PASS top homogeneous q3 kernel: d=5m, Q_top=beta*(x^2*y^3)^m
PASS reduced r=2 scale parity: m odd
PASS x-leading chart row and lower-band separation
PASS y-leading chart row and lower-band separation
PASS beta=0 degree-drop ODE survivors are outside exact-scale cell
PASS [3,3]/[3,2,1] collision valuation cases
q3 profile exclusion is conditional on exact reduced RNS scale and corners
```

## Actual-scale and top-row audit

In the stated P rectangle, the only total-degree-ten monomial is the
attained corner, so

```text
P_top=x^4*y^6=H^2,  H=x^2*y^3.
```

If Q_d is the nonzero top homogeneous part of a mate, the highest
homogeneous row of J(P,Q)=1 gives J(H^2,Q_d)=0. Since the polynomial ring is
a domain, this implies

```text
J(H,Q_d)=x*y^2*(2*y*Q_{d,y}-3*x*Q_{d,x})=0.
```

The operator on a monomial x^i y^j has eigenvalue 2*j-3*i.
Homogeneity therefore forces d=5*m_* and
Q_d=beta_*(x^2*y^3)^m_*, with beta_* != 0. This is an all-degree top-row
argument; the checker’s range d<=40 is only an exact control.

Consequently gcd(deg P,deg Q)=gcd(10,5*m_*)=5*gcd(2,m_*).
On the exact reduced r=2 interface, gcd(10,5*m_*)=5, so m_* is odd. If m
is merely an advertised rectangle bound, this does not identify it with
m_*, nor does it make the coefficient at x^(2*m)*y^(3*m) nonzero. The
candidate correctly leaves that passport identification open.

## Opposite x-leading chart and collisions

With the actual nonzero corners, write

```text
P=tau^(-4)*(A0+tau*P1+...),   Q=tau^(-2*m)*(H0+tau*Q1+...),
```

where A0 is monic of degree six and H0 has degree 3*m and leading
coefficient beta. Direct differentiation gives

```text
J_(tau,u)(P,Q)
 = 2*tau^(-2*m-5)*(m*A0'*H0-2*A0*H0')
   + O(tau^(-2*m-4)).
```

Here x=tau^(-1), y=u has
det(partial(x,y)/partial(tau,u))=-tau^(-2), so the full equation J(P,Q)=1
forces the displayed coefficient to vanish for m>=1. No lower x-band can
reach this exponent. Integration in C(u) gives

```text
A0^m=kappa*H0^2.
```

At a root, 2*f=m*e for the multiplicities e of A0 and f of H0; root
supports must coincide. For odd m, every e is even. Thus distinct [3,3] and
[3,2,1] are excluded. Collisions are retained: [6] and [4,2] are allowed,
while [5,1] and [3,3] remain forbidden on this row; an all-collision [6] is
allowed. The checker verifies representative exact factorizations and the
allowed odd-scale row.

## Other chart and scoped sign repair

For x=u,y=tau^(-1), the y-leading expansions give the correct leading
coefficient

```text
J_(tau,u)(P,Q)
 = 3*tau^(-3*m-7)*(m*B0'*K0-2*B0*K0')
   + O(tau^(-3*m-6)).
```

The checker replays this identity with arbitrary first lower bands. There is,
however, one harmless sign error in the candidate prose: in this chart

```text
det(partial(x,y)/partial(tau,u))=+tau^(-2),
```

not -tau^(-2). Hence J_(tau,u)(P,Q)=+tau^(-2) when J(P,Q)=1, rather than
the stated negative value. Since the leading exponent -3*m-7 is strictly
below -2, either sign still forces the same coefficient ODE, so the parity
and collision conclusions are unchanged. This is a required textual repair,
not a failure of the obstruction.

The y-chart equation integrates to B0^m=kappa_y*K0^2; it is an independent
consistency condition, not an exclusion of the x-chart [6] or [4,2]
survivors.

## Degree-drop and source scope

If the advertised Q corner beta is zero while the advertised x-degree or
y-degree remains attained, the corresponding integrated identity has
incompatible degrees: deg A0^m=6*m>2*deg H0 or
deg B0^m=4*m>2*deg K0. Thus a genuine beta-zero survivor must drop both
advertised axis degrees. The more general actual-degree equations in the
note,

```text
d*A0'*K-4*A0*K'=0,  A0^d=kappa*K^4,  deg(K)=3*d/2,
e*B0'*L-6*B0*L'=0,  B0^e=kappa*L^6,  deg(L)=2*e/3,
```

are correct for d=deg_x Q>0 and e=deg_y Q>0. The supplied controls are
face-compatible examples only; they are not Keller mates.

The first unsupported bridge is therefore the passage from a broad q=3
rectangle/passport to the exact reduced scale m=m_*, nonzero advertised
corner, and odd m. The reviewed opposite-face lemma applies after those
hypotheses are supplied. It does not consume the simultaneous degree-drop
branch, a nonconstant-prefix/source bridge, lower Keller rows, or affine
submersion.

```text
VERDICT: PASS WITH SCOPE
REVIEWED SCOPE: top homogeneous actual-scale derivation; exact x/y leading
  rows; lower-band separation; root multiplicity and collision cases; and
  the beta-zero degree-drop ODE boundary.
SCOPED REPAIR: change the y-chart coordinate determinant and transformed
  Keller sign from negative to positive; the forced ODE is unchanged.
FIRST BAD BRIDGE: rectangle/passport scale bound => actual reduced scale and
  its nonzero northeast Q corner (hence odd parity).
NON-CLAIMS: no closure of [6], [4,2], or even-scale faces; no
  source-to-canonical/prefix-removal theorem; no full Keller-pair
  construction; and no JC2 conclusion.
```

The candidate is therefore reusable with the sign correction and its explicit
actual-scale hypothesis kept attached.
