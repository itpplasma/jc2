# Simple-pole source translation: an exact preservation dichotomy

21 September 2026. GPT-6 Astra Pro. AUTHOR-PROOF; fresh review required.
Initial source 958d25f2; pre-write main 4e63e465aa4830bd635639cca91b4ba9e8a39111.
This continues AP's actual source reduction. It neither proves target descent nor excludes every simple-pole source.

## 1. Same source, exact coordinates and the new question

Keep packet 01's original R=C[P,Q] in B=C[x,y], constant nonzero Jacobian, finite normalization S, UNIQUE missing prime M, and normalized simple-pole coordinates. Write a for its normal ramification, f for its residue degree and t=1/x. AP gives

    y=sum_(j=2)^a c_j t^j + t^(a+1)(nonconstant residue + higher terms),
    c_j in C,    m=min{j:c_j!=0},    2<=m<=a.

Define the ORIGINAL SOURCE POLYNOMIAL

    Z=x^(a+1)y-sum_(j=2)^a c_j x^(a+1-j).             (1)

This Z is a collar coordinate, not AG's separately named synchronized detecting coordinate. It has valuation zero and nonconstant residue at M; at every other height-one prime it is a source polynomial. Thus Z belongs to S by normality. In the ORIGINAL function field, not only in a formal approximation,

    y=sum_(j=2)^a c_j t^j+t^(a+1)Z,
    L=C(x,y)=C(t,Z).                                  (2)

The valuation is the t-adic Gauss valuation on C(Z)(t). Indeed for a polynomial sum p_i(Z)t^i with p_i in C[Z], every nonzero p_i(Z) has valuation zero because the residue of Z is transcendental. Distinct t-orders cannot cancel. Quotients give the same statement for rational functions. In particular the residue field is C(Z_bar), without a further hidden residue extension at this source chart.

The question is whether the source translation derivative partial_x preserves the actual normalization, and whether that is enough to descend it to the target. These are DIFFERENT questions.

## 2. Exact normalization-preservation threshold

Let delta=partial_x with y held fixed, the locally nilpotent translation derivation of B. Differentiating (1)--(2) gives

    delta(t)=-t^2,
    delta(Z)=sum_(j=2)^a j*c_j*t^(j-a)+(a+1)t Z.       (3)

Therefore

    v_M(delta Z)=m-a.                                (4)

The coefficient of the lowest term is m*c_m!=0, so no cancellation is suppressed.

**Theorem ST.** In this single-missing/simple-pole sector,

    delta(S) subset S   if and only if   m=a.          (ST)

Proof. If m<a, the explicit Z in S has delta Z of negative valuation, proving failure.

If m=a, the t-adic valuation ring of Section 1 is C(Z)[t]_(t). Formula (3) is the derivation

    -t^2 partial_t + (a*c_a+(a+1)tZ) partial_Z.

Both coefficients have nonnegative t-order. Rational functions of Z and every t-adic unit denominator remain regular under this derivation by the quotient rule. It therefore preserves the valuation ring at M. For any h in S, delta h is also in B, since delta is the original polynomial derivative. It is regular at every other height-one prime because those primes lie in X. Normality then gives delta h in S. QED.

The companion translation partial_y never preserves S in this sector:

    partial_y Z=x^(a+1),   v_M(partial_y Z)=-(a+1).    (5)

Consequently one cannot assume that the normalization is stable under both original source partial derivatives merely because the pair is Keller.

When m=a, the restriction delta|S is locally nilpotent: each element is an original polynomial and repeated partial_x differentiation terminates. Yet it has NO slice in S. Any g in B with delta g=1 is x+h(y), h in C[y]. Since v_M(y)=a>0, h(y) is regular at M and cannot cancel the simple pole of x. Thus x+h(y) is not in S. This prevents applying a slice theorem with the original x as a supposedly integral slice.

## 3. What TARGET preservation would prove

The following is a classical equivariance consequence, restated with a full source adapter. It is not a claim that target preservation holds.

**Conditional target-descent consumer.** For any polynomial plane Keller map, if a polynomial source coordinate translation delta=partial_x satisfies delta(R) subset R, then F is an automorphism.

Proof. Delta restricts to a nonzero locally nilpotent derivation on R, a polynomial ring in two variables. It cannot restrict to zero, since then R would lie in C[y], contradicting transcendence degree two. Rentschler's plane Ga-action theorem supplies target polynomial coordinates u,v with delta u=0. Consequently their pullbacks satisfy

    u(P,Q)=H(y),    H in C[y].

The target coordinate change has nonzero constant Jacobian. Thus, writing V'=v(P,Q),

    -H'(y)*partial_x(V')=kappa' in C*.

Both factors are polynomials, so H is affine linear with nonzero slope and partial_x(V') is a nonzero constant. Therefore V'=c*x+G(y), and u(P,Q),v(P,Q) are a triangular polynomial coordinate pair. Undoing the target change yields both polynomial inverse compositions and all four identities. QED.

The imported statement was checked in M. Miyanishi, 'Ga-Action of the Affine Plane', Nagoya Math. J. 41 (1971), 97--100, DOI 10.1017/S0027763000014094: the publisher's extract explicitly states the characteristic-zero triangularization theorem and credits R. Rentschler, C.R. Acad. Sci. Paris 267 (1968), 384--387. The original 1968 proof was not read here. This classical ingredient is not claimed as new, and the application remains author-level pending reconstruction.

Preserving S in (ST) does NOT prove delta(R) subset R. Target preservation is a separate global statement about the original P,Q. The sufficient condition is stronger than the existence of a Ga-action on the normalizer, an action on its missing curve, or a regular source volume form.

## 4. Two exact controls for proposed descent shortcuts

### 4.1 Normalization preservation without target preservation

Reuse the existing whole-polynomial non-Keller family in the normalized sign convention

    P=y,    Q=x^(a+1)y-c*x,    c in C*, a>=2.

Its actual smooth finite normalization has the chart

    x=t^-1,    y=c*t^a+t^(a+1)Z,    Z=Q.

It is the same binary-form normalization as the independently reviewed trace-control packet, after rescaling signs. Its field degree is a+1. Here m=a, so (ST)'s ring-theoretic proof gives delta(S) subset S, but

    delta Q=(a+1)Q/x+a*c.                             (6)

If delta Q belonged to K=Frac(R), (6) would give x=(a+1)Q/(delta Q-a*c) in K, contrary to the degree a+1 extension. Hence even generic target descent fails in this control. Its separating premise is

    J(P,Q)=c-(a+1)x^a y,

which is not constant. This refutes automatic target descent from normalizer preservation, not the full Keller implication.

### 4.2 Averaging a locally nilpotent derivation need not preserve nilpotence

A different finite polynomial control stops a tempting trace repair. Let A=C[r,s], R0=C[U,V] with U=r^2,V=s; A is finite free of rank two over R0. Put h=r+s^2 and define

    Delta(r)=1+4hs,    Delta(s)=-2h.

In polynomial coordinates h=r+s^2, k=s+h^2, Delta(h)=1 and Delta(k)=0. Thus Delta is a locally nilpotent derivation with a slice on the whole affine plane.

Average using the normalized field trace of C(r,s)/C(r^2,s):

    D=(1/2)Tr composed with Delta on R0.

The trace is the sum of r and -r substitutions. Direct calculation gives

    D(U)=8UV,    D(V)=-2V^2,
    D^n(V)=(-2)^n*n!*V^(n+1) !=0.                    (7)

Thus D is a polynomial derivation, but not locally nilpotent. The finite map (r,s)->(r^2,s) has nonconstant Jacobian 2r. The example does not rule out a Keller-specific averaging theorem; it proves that finite flatness and source local nilpotence alone do not supply one.

## 5. Exact remaining source split

For m<a, the ordinary source translation has a measured obstruction to extending across M, exhibited by Z. For m=a, it extends to S but has no integral slice, and descent to R is not proved. The reviewed absence of an interior critical divisor must enter a new argument if it is to force target preservation or trace regularity.

Packet 01 independently identifies every c_(r+1) with the centered low-power trace-kernel class. Combining the two statements gives a precise residual: constant collar coefficients obstruct either source-translation extension (m<a) or the known trace-zero primitive at degree a-1 (m=a). Neither obstruction is contradictory by itself. No inference here puts an arbitrary source into the simple-pole, single-prime class.

## 6. Review and provenance

New author results: the exact collar polynomial Z, valuation formula (4), preservation dichotomy (ST), and the explicit source/target-preservation separation at this interface. The equivariant Keller consumer is classical; the old non-Keller family is reused with attribution; no novelty claim is made for general locally nilpotent derivation theory.

Fresh review must check the actual single-prime source scope, exact rational coordinate change in (2), Gauss valuation argument, use of height-one regularity, local nilpotence without a slice, Rentschler's imported hypothesis, and the non-Keller boundaries of both controls. No independent review, repository gate, or Lean build is claimed. The unrestricted Route-A producer and JC2 remain OPEN.
