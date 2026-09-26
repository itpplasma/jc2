# Both output pole divisors and the affine-prime obstruction

MODE / RESULT: FALSIFY -> REPAIR; exact common-resolution narrowing.
Consumer B0_NEW_GLOBAL_INPUT. Unreviewed; no promotion.
Frozen base: ae342cd1c6d02eea13f75dfa98ca61000ad1a6f3.

The complete output pole divisors on every cusp component do not detect an
ambient affine polar prime missed by the entire carrier. A common surface
resolution does detect that prime. The repaired exact-J control below retains
both cusp points, has no deleted finite carrier points, and still has two
genuine finite-target escaping ramification points. Polynomial extension of
the complete carrier, even to any fixed infinitesimal thickness, does not
remove the ambient obstruction. This is not a polynomial Keller example.

## 1. The actual-source pole filtration and its missing implication

For a polynomial Keller pair P,Q on S=C[x,y], take a common smooth projective
resolution pi:V->P2 of both maps to P1, using blowups over source infinity.
Let B=V minus A2, with every boundary prime retained. Its effective polar
divisors D_P=(P)_infinity and D_Q=(Q)_infinity are supported on B.
For any effective divisor D supported on B the exact common pole space is

    F(D)=H0(V,O_V(D))
        ={f in C(x,y): ord_E(f)>=-coeff_E(D) for every prime E of V}.

Thus both outputs belong to their specified spaces. This description
includes every affine prime with bound zero, not only intersections with T.
Conversely a rational function without an affine pole belongs to C[x,y],
by unique factorization of a reduced numerator and denominator. Common
boundary-supported polar divisors therefore characterize polynomial
extension; they do not establish it from restrictions to a curve.

The full Jacobian identity adds the following local cancellation condition.
At a generic prime E, choose regular coordinates u,v with E=(u=0), and write
P=u^(-p)A, Q=u^(-q)B with A,B units and p,q signed integers. Then

    dP wedge dQ = u^(-p-q-1) W du wedge dv,
    W=q B A_v-p A B_v+u(A_u B_v-A_v B_u).

If k_E=ord_E(dx wedge dy), J(P,Q)=kappa forces

    ord_E W=p+q+1+k_E.

When p,q>0 and this order is positive, the leading residues satisfy
B_0^p/A_0^q in C*: the leading differential cancels. This is a genuine
joint-output requirement, but the localized exact-J control satisfies it
at every prime too. It does not by itself prohibit a polar affine prime.

On each normalized cusp component P=z_i^r, Q=beta*z_i^s, so the complete
restricted polar divisors remain r(z_i)_infinity and s(z_i)_infinity.
Every finite-target missing point contributes zero to these pole divisors,
including a ramified one. Source infinity, output infinity, and retained
points are different markings. A common surface may also contain divisors
where just one output is polar, even though the cusp components have both
outputs polar at every target-infinity point.

## 2. First failure: two factors from one exact pair

Let w=x^2+1 and U=Spec C[x,y,1/(xw)]. On this single source take

    P=w^2, Q=w^3+(y-x^(-2))/(4xw), J(P,Q)=1,
    Q^2-P^3=f_+ f_-/(16x^6 w^2),
    f_+=x^2y-1, f_-=x^2y-1+8x^3 w^4.

Both factors are present. Their normalizations are P1_x, with restrictions

    C_+: y=x^(-2),       z_+=w,
    C_-: y=x^(-2)-8xw^4, z_-=-w.

The complete missing-point markings are as follows, separately on each.

| x | source position | target stratum | e_z | pole(P),pole(Q) | Delta |
|---|---|---|---:|---|---:|
| 0 | y has pole 2; genuine source infinity | z=+1 or -1 | 2 | 0,0 | 1 |
| +i,-i | deleted finite points (x,y)=(+i,-1),(-i,-1) | z=0 | 1 | 0,0 | -2 |
| infinity | source infinity | z=infinity | 2 | 4,6 | 1 |

At x=+i,-i, P,Q have zeros of orders 2,3. At infinity y has a zero of
order 2 on C_+ and a pole of order 9 on C_-. The two polynomial carrier
factors meet at the deleted finite points with contact order 4. No other
points are deleted. This defeats a sign inference from a simultaneous
complete output-pole ledger, but not one requiring a complete polynomial
Keller plane or a retained generic cusp fibre.

## 3. Substantive repair: the entire finite carrier is retained

Fix a in C*, U=Spec C[x,x^(-1),y], and take one exact pair

    P=x^2-a, Q=(x^2y-1)/(2x^3), J(P,Q)=1,
    Q^2-P^3=h/(4x^6),
    h=(x^2y-1)^2-4x^6(x^2-a)^3.

Its source field has degree 2 over K=C(P,Q): x^2=P+a and
y=2xQ+x^(-2). The polynomial h is irreducible because x^2-a is not a
square in C(x); its quadratic expression in y is primitive. Crucially
h(0,y)=1, so the full affine curve h=0 lies in U: localization deletes no
finite point of the carrier. Its normalization is

    x^2=z^2+a, x!=0, y=2xz^3+x^(-2),
    x=(t+a/t)/2, z=(t-a/t)/2, t in P1.

All retained points and all four missing points are accounted for below.

| t or condition | marking | e_z | pole x,y | pole P,Q | Delta |
|---|---|---:|---|---|---:|
| t^2=a; z=0 | two retained cusps (x,y)=(+/-sqrt(a),1/a) | 1 | 0,0 | 0,0 | -2 |
| t^2=-a; x=0 | two genuine source-infinity points; finite nonzero z | 2 | 0,2 | 0,0 | 1 |
| t=0,infinity | two source-infinity, target-infinity points | 1 | 1,4 | 2,3 | 0 |

All other points are retained and unramified. At retained cusps P,Q have
zeros of orders 2,3. At x=0 the source x has a zero, not a pole; y escapes.
The complete output polar divisors are 2[0]+2[infinity] and
3[0]+3[infinity] in t, while positive finite ramification totals 2.
Indeed eta_h=dx/h_y=dx/(4x^5z^3), H=T/h=1/(4x^6), and

    eta_h/H=x dx/z^3=dz/z^2.

This checks every Delta directly. It does not invoke an unmarked total
conductor budget. The generic cusp centre is retained with two points;
the target nonproper line P=-a is away from that centre.

## 4. A complete common surface resolution of the repaired control

Use homogeneous [X:Y:Z] on P2. The maps are

    P=[X^2-aZ^2:Z^2], Q=[X^2Y-Z^3:2X^3].

Their only indeterminacy is [0:1:0]. In its chart u=X/Y,v=Z/Y, resolve
successively with the following charts covering each remaining base point:

    u=xv:       P=x^2-a, Q=(x^2-v)/(2x^3v);        E11
    v=xb:       P=x^2-a, Q=(x-b)/(2x^3b);          E21
    b=xs:       P=x^2-a, Q=(1-s)/(2x^3s);          E32
    c=(1-s)/s:  P=x^2-a, Q=c/(2x^3).

The first three exceptional valuations of (u,v) are (1,1),(2,1),(3,2).
At x=c=0, three more blowups c=x^j c_j, j=1,2,3, give
Q=c_j/(2x^(3-j)); call their exceptional primes F1,F2,F3. The complementary
charts have a pole with nonzero numerator and no remaining indeterminacy.
For example in a complementary blowup chart x=c b, Q=1/(2c^2 b^3).
After F3 both maps are morphisms. No other base points exist.

Let L be strict source infinity and A_0 the strict affine line x=0. The
following is the **complete** prime table; unlisted primes have no poles.

| prime | pole P | pole Q | ord(dx wedge dy) |
|---|---:|---:|---:|
| L | 2 | 0 | -3 |
| A_0 | 0 | 3 | 0 |
| E11 | 0 | 1 | -2 |
| E21 | 0 | 3 | -1 |
| E32 | 0 | 3 | -2 |
| F1 | 0 | 2 | -1 |
| F2 | 0 | 1 | 0 |
| F3 | 0 | 0 | 1 |

Thus D_P=2L and D_Q=3A_0+E11+3E21+3E32+2F1+F2. Every exceptional
prime lies over source infinity; A_0 is the unique forbidden affine polar
prime. F3 maps to P=-a with varying finite Q. The two finite-target missing
carrier points meet F3, at c_3=2z^3 and z^2=-a. The two target-infinity
branches meet L intersect E11, each with order 1 against L and 3 against E11;
pulling back D_P,D_Q gives exactly the orders 2,3 in the preceding table.
The carrier never meets A_0. This identifies how a complete carrier pole
ledger loses a real ambient prime, without deleting finite carrier points.

## 5. Polynomial carrier lifts do not repair ambient extension

Let B=x^2y-1. For every integer m>=1,

    v_m=(1-h^m)/x in S, Q_m=B v_m^3/2 in S,
    Q_m-Q in h^m S[1/x].

Consequently both outputs lift polynomially on the full carrier. More
strongly an exact calculation gives

    J(P,Q_m)=(1-h^m)^3-6m B^2 h^(m-1)(1-h^m)^2,

so J(P,Q_m)=1 modulo h^(m-1). Every prescribed finite order of the
full-carrier Jacobian identity has a polynomial lift with P fixed. Yet no
polynomial q can satisfy J(P,q)=1, because J(P,q)=2x q_y vanishes on x=0.
This is an exact scoped impossibility for this fixed P, not a Keller no-go.

Even the common primitive can be retained. On the complete normalized curve

    H=8z^5/5+2az^3+2/x, dH=x dy.

Its ambient rational expression is (2/5)(4P+5a)Q+2/x. It satisfies K(H)=L
because x=2/[H-(2/5)(4P+5a)Q] and y=2xQ+x^(-2). Replacing Q by Q_m
and x^(-1) by v_m gives a polynomial restriction lift of H as well. This
does not make the rational Q or H polynomial on the original affine plane.

## Exact conclusion and next distinct test

First gap: the joint restrictions and complete branch pole divisors do not
show that D_P,D_Q avoid affine primes of the original source. The repaired
control exposes that gap despite retained cusps, genuine escaping missing
points, a generating primitive, and every fixed carrier Jacobian jet.

Surviving conditional suffix: whole-source polynomiality is exactly the
absence of affine polar primes; with it and the full Jacobian identity,
a new marked-boundary inequality might constrain positive finite defects.
No such inequality is derived here. The source-cross packet's total
projective budget reduces to Riemann-Hurwitz and is not reused as a sign.

Non-claims: no universal no-go for pole methods, no literal RNS example,
no polynomial Keller counterexample, no B0 sign or promotion. The two
controls are separate sources and have never been combined.

Next distinct test: derive a marked finite-target boundary inequality from
the *ambient* two-output pole filtration with all affine orders nonnegative,
using the same P,Q arrays. Checking additional finite carrier jets or the
ratios div(P):div(Q) cannot supply this missing implication.

certificate.py checks exact identities, all marked valuations, the complete
resolution charts and volume orders, primitive, polynomial lifts, a genuine
Keller calibration, and deliberate mutation. manifest.json freezes inputs,
outputs and the payload patch digest; fresh independent review is required.
