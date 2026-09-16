# Original-field ramification control and the missing vertical-divisor data

2026-09-16. Status: AUTHOR-PROOF / NEGATIVE-CONTROL; independent review pending.
No auxiliary source-root field is used. The second coordinate is deliberately rational, not polynomial on the entire original plane. Therefore this is NOT a JC2 counterexample.

## 1. A polynomial submersion and the actual original field

For every integer e>=2 set

    R=C[x,y], P=x+x^(e+1)y=x*(1+x^e y),
    q0=1/(e*x^e), delta=J(P,-).

Direct native differentiation gives

    J(P,q0)=1,
    delta=-x^(e+1)*partial_x+(1+(e+1)*x^e y)*partial_y.     (1)

P is a submersion on all of A2: P_y=x^(e+1), and on x=0 one has P_x=1. Equivalently, with a=x^e y,

    (1-(e+1)a)*P_x+(e+1)^2*x^(e-1)*y^2*P_y=1.

Put p=P and t=1/x. The inverse rational coordinate identities are

    x=t^-1, y=p*t^(e+1)-t^e,
    C(x,y)=C(p,t).                                         (2)

In particular this is the ORIGINAL field, not a ramified extension of it. With K=C(p), the actual generic affine source is

    S=K tensor_(C[P]) R=K[t,t^-1].                         (3)

Indeed P=x*(1+x^e y) makes x invertible on the generic fibre, and

    t=(1+x^e y)/P.

Conversely (2) expresses the generators in K[t,t^-1]. The rational mate is regular on this entire actual generic affine source:

    q0=t^e/e in S, delta=t^(1-e)*partial_t, delta(q0)=1.    (4)

Let B be the integral closure of K[q0] in the same field K(t). Then

    B=K[t], [K(t):K(q0)]=e.

For example T^e-e*q0 is Eisenstein at q0 in K[q0][T], and K[t] is normal and finite over K[q0]. The source Spec S omits just t=0 from Spec B. This is a finite-q0 place with ramification index e and different exponent e-1. Its completed local algebra is note 01, up to the invertible factor e in the base parameter.

Thus polynomiality of P, submersion of P, the actual original field, the actual generic affine source, regularity of q0 on that source, and delta(S) subset S coexist with genuine finite-q0 ramification. The omitted hypothesis is q0 in R, not original-field membership.

## 2. Actual polynomial derivative iterates exhibit the pole growth

The element g=P*t=1+x^e y is an ORIGINAL polynomial. For every r>=1,

    delta^r(g)=P*product_(j=0)^(r-1)(1-j*e)*x^(r*e-1).     (5)

Proof: delta(P)=0 and delta(x^a)=-a*x^(a+e). Induction gives (5), equivalently repeated t^(1-e)partial_t applied to p*t. Every coefficient in (5) is nonzero for e>=2. Its valuation at t=0 is 1-r*e, which tends to minus infinity.

Even the first local trace-dual witness is an actual original polynomial:

    delta(t)=t^(1-e)=x^(e-1),
    delta(t)*dq0=dt.                                      (6)

The primitive t lies in the actual generic source S, though not in R; clearing its p-denominator gives g=P*t in R and

    delta(g)*dq0=p*dt.

Consequently the supposedly forbidden polar coefficient is produced by actual polynomial differentiation, while the differential principal part remains zero. This is the concrete original-source realization of the local failure in note 01.

## 3. Exact individual residue image and all moment identities

Define at the one missing point

    rho(f)=Res_(t=0)(f*dq0), dq0=t^(e-1)dt.

For a,b>=0, substitution from (2) gives the exact formula

    rho(x^a y^b)=binom(b,j)*(-1)^(b-j)*p^j,
    j=a-e*(b+1),                                         (7)

when 0<=j<=b, and zero otherwise. Indeed x^a y^b=t^(-a+e*b)(p*t-1)^b, and the residue selects the coefficient of t^-e.

Every residue in (7) is in C[p]. Conversely rho(P^j*x^e)=p^j. Hence

    rho(R)=C[p].                                         (8)

The residue field is E=K=C(p), its normalization over C[p] is C[p], and its derivative saturation is also C[p]. The transverse derivative d/dp is surjective on this exact residue image, and the boundary value q0|_(t=0)=0 is polynomial. Thus the residue-image and polynomial-boundary CONCLUSIONS used from P1 do not exclude this finite-q0 ramification.

On S the rational horizontal lift is D_P=partial_p, and the vertical lift is D_Q=delta. Define

    M_l(f)=Res(q0^l*f*dq0), l>=0.

Then, for every Laurent polynomial f over K and every l>=0,

    M_l(delta f)=-l*M_(l-1)(f),
    M_l(partial_p f)=partial_p M_l(f),
    M_l(q0*f)=M_(l+1)(f),                                (9)

with the first lower term zero at l=0. These are the full componentwise P1 moment identities, not only residue cancellation. They follow either by the Laurent coefficient formula or by integration by parts.

There is no dependence on the constant-boundary-value special stratum: replace q0 by q=q0+h(p) for ANY polynomial h. Then q_v=h(p), D_P=partial_p-h'(p)*delta, and (9) becomes exactly

    M_l(D_P f)=partial_p M_l(f)+l*h'(p)*M_(l-1)(f),
    M_l(q*f)=h(p)*M_l(f)+M_(l+1)(f).

The ramification index and different remain e and e-1.

## 4. The exact global identities which do NOT survive as polynomial identities

For f in R and H=integral_0^x f(s,y)ds, the literal identity

    f=D_P(P_x H)+delta((q0)_x H)                           (10)

holds in the ORIGINAL rational field. It can be verified directly from J(P,q0)=1, with no discarded term. Its first input P_x H is polynomial. But (q0)_x=-x^(-e-1), and already for f=1, H=x,

    (q0)_x H=-x^-e notin R.

Likewise D_P(y)=x^(-e-1) is not in R. The two lifted derivations commute and preserve S, but only delta preserves the whole original R. Thus (10) is NOT the full native-polynomial-column assertion in P1's actual Keller theorem.

Also q0^m f need not be in R for a fixed polynomial f and all m. In fact it eventually has an affine pole along x=0 for every nonzero fixed f. The step Q^m f in R for all m is a global polynomiality input in P1-BV, not a consequence of q0 being regular at the selected finite end.

These failures are stated explicitly. The control satisfies every imported LOCAL differential/principal-part identity, not every GLOBAL hypothesis of an actual polynomial Keller pair. No claim otherwise is used in the argument.

## 5. No rational correction can produce a polynomial mate

**Theorem VC.** P=x+x^(e+1)y has no polynomial Jacobian-one mate, for every e>=2. More precisely, every rational mate has the form

    q0+h(P), h in C(P),                                  (11)

and none belongs to R.

**Proof.** In the original field K(t), delta=t^(1-e)partial_t, so its rational constants are exactly K. This proves (11).

There are two irreducible components of P=0:

    D0={x=0}, D1={1+x^e y=0}.

They are disjoint, and P has order one along each. The second component is isomorphic to G_m, with x invertible and y=-x^-e; in particular it is an actual affine divisor of the original source, not a selected point at infinity.

Along D1, q0 is regular, so polynomiality of q0+h(P) forbids any pole of h at p=0. Along D0, q0 has pole order e, whereas h(P) is then regular. Its pole cannot cancel. Contradiction. QED.

For a literal attempted repair take h(p)=-1/(e*p^e). Then

    q0-1/(e*P^e)=N_e(x,y)/(1+x^e y)^e,
    N_e=((1+x^e y)^e-1)/(e*x^e) in R.                     (12)

At x=0, N_e=y and the denominator is 1, so the D0 pole has disappeared. On D1, however, N_e=-1/(e*x^e) is nonzero and the pole order is e. The correction transfers the affine pole instead of removing it globally.

## 6. Exact native cokernel obstruction, not a renamed different

Let M=R/delta(R), viewed as a C[P]-module. Then

    Ann_(C[P])([1])=(P^e).                               (13)

**Proof of the upper inclusion.** If a(P)=P^e*b(P), the polynomial

    H=b(P)*(1+x^e y)^e/e

satisfies delta(H)=a(P), because (1+x^e y)^e/e=P^e*q0 in the rational field and delta(P)=0.

**Proof of the lower inclusion.** Suppose delta(H)=a(P) with H in R. The rational-constants calculation gives H=a(P)q0+h(P). At D1 the first term is regular, so h has no pole at p=0. If m=ord_0(a)<e, the first term has pole order e-m at D0, which cannot cancel against the regular second term. Therefore e divides no integer here: the exact required statement is m>=e, or equivalently P^e divides a(P). This proves (13), including arbitrary a, not only powers of P. QED.

In the component-resolved torsion theorem of the one-shot packet, [1] is represented by the vector of affine principal parts (1/(e*p^e),0), modulo the diagonal. Formula (12) proves that first principal part directly. Formula (13) gives its exact annihilator without importing the general classification theorem.

The finite-Q different has length e-1, while this native torsion element has annihilator P^e. They live over different base rings and are not identified. This family verifies their simultaneous behavior, not a universal bridge between them.

## 7. Missing global datum and remaining universal obligation

Passing from R to S=R tensor_(C[P]) C(P) erases the two vertical divisors D0,D1. Passing further to the single finite-Q completion erases even more of their information. Both q0 and its correction (12) are regular at the selected finite-Q end, but neither is regular simultaneously on all original affine divisors.

For a genuine polynomial Keller pair that simultaneous affine regularity, and the two polynomial lifted derivations, are already hypotheses. The STILL UNPROVED step is to turn those hypotheses into a uniform finite-Q pole bound for a full-rank integral lattice. The local inverse different does not supply such a bound: note 01 proves it is invisible to the proposed principal-part test.

This is exactly where the fallback stops. It does not assert the genuine global datum is absent from the user's setup; it is absent from the attempted LOCAL deduction and from this rational control. No unrestricted JC2 verdict is changed.

## 8. Evidence and new predictions before replay

The initial checker already passed 3789 exact assertions, including (1)-(12) at recorded finite indices, trace-dual checks, componentwise moments and four inverse identities on genuine automorphisms. In the next checker revision, predict before execution:

- delta((1+x^e y)^e/e)=P^e for e=2,...,7;
- the numerator of P^m*q0 has x-order m, denominator x-order e, for 0<=m<=e+2;
- the horizontal and multiplication moment identities with nonconstant q_v=h(p) agree with independent Laurent differentiation.

The all-e proof of (13) is the two-divisor argument above, not these tests. Primary exact inputs inspected: R15-P1 notes 01-03 at b91484183ef88ad999f395a528b1a02dda18b2c6, R12-01/02 at 39e33fe4faa96de370ff17f57253df5a8c3da988, R11 Astra-B section 6 at b285e2d8a1dc1ccbc8a7c413d3966ae5041f2728, and one-shot 03-torsion-classification.md and 04-arbitrary-genus-rational-controls.md at 22d4f70d076d5e85e0618c957a982adfb118cffd. This control extends the elementary rational-mate calibration; no historical priority is asserted.
