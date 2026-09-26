# Uniform pole obstruction and the complete e=2 positive-pole reduction

26 September 2026. AUTHOR PROOFS; fresh independent mathematical review required.
Consumer: W16_SCOPE_ASSEMBLY. Existing owner: W16_BRIDGES / global-constant-field-adapters / all-prime-adapter-coverage.
Read base and patch target: 91b938751a052672cebf5c0bf1478ed816e536a6.

This packet removes the COPRIMALITY restriction from a large positive-pole
exclusion and removes the PRIME-q restriction from the e=2 source-coordinate
reduction. It does not close W16 or JC2. Its final two residual classes are
stated in Section 7; in particular, no-positive-second-pole charts are NOT
excluded by the positive-pole argument.

The principal external input is Mondal's valuation-sign theorem. This is an
application of a published research mechanism, not a claim to have invented
key forms, their sign theorem, or a new proof of that theorem.

## 1. Source, valuation, and the external theorem

Keep one original source S=C[x,y], an actual Keller pair P,Q in S, and an
admitted source chart in E=C(u,c):

    x=u^(-q), y=phi(u)+u^n*c, n=q+e, q,e>=1,
    phi(u)=-sum_j beta_j*u^(n-j), beta in w*C[w].             (1)

For this packet's positive-pole theorem, the least exponent of phi is -r<0.
Every fixed exponent t of phi is an integer strictly smaller than n. Its
coefficient is nonzero; remove zero coefficients before taking gcds. All
coefficient magnitudes are arbitrary complex numbers.

Let v be the restriction to L=C(x,y) of the u-adic Gauss valuation on E.
Its value group may be s*Z; divide by s when a primitive valuation is needed.
This positive rescaling changes no sign. Since E/L is finite and its Gauss
residue field has transcendence degree one, v is divisorial. Since v(x)<0,
it is centered at source infinity. These are the hypotheses needed below.

The entire source intersection is

    I=S intersect C[u,c]={F in S : v(F)>=0}.                 (2)

This equality uses the FINITE Laurent pullback of each source polynomial:
there are no denominators in c and no infinite tail in its original chart.

External input M (primary text read): Pinaki Mondal, "How to determine the
sign of a valuation on C[x,y]?", arXiv:1301.3172v1. Theorem 1.4 is on printed
pp.2-3, Definition 2.4 on p.5, and Proposition 2.20 on p.8. The theorem
statements and proof of Theorem 1.4 on pp.9-10 were inspected.

The exact imports are:

(M1) For a divisorial semidegree delta=-v, delta is nonnegative on S if
and only if its last key form has nonnegative delta-value. A strictly
positive last value makes delta strictly positive on nonconstant S.

(M2) For the generic degree-wise Puiseux expansion of delta, the last key
form is a monic product over the conjugates of a Puiseux root agreeing with
the fixed expansion through every exponent before the free coefficient.
The root has the polydromy order of the fixed expansion. These are
Proposition 2.20(1)-(2).

No algebraic contraction of the actual finite normalizer is assumed. Key
forms may have negative powers of x. We use M1 on the SOURCE polynomial
ring, precisely to avoid mistaking a Laurent key form for a polynomial.

## 2. An exact support-only last-key value, including repeated leading roots

Let t_1<...<t_m be the fixed exponents of phi, with t_1=-r. Define

    d_0=q, d_i=gcd(d_(i-1),t_i), h=d_m,
    K=sum_i (d_(i-1)-d_i)*t_i,
    Omega=n+K/h.                                           (3)

Each difference d_(i-1)-d_i is divisible by h, so Omega is an integer.

LEMMA 2.1. In the unnormalized u-valuation, the last key form k_last has

    v(k_last)=Omega.                                      (4)

Proof. The stabilizer of the FIXED Laurent polynomial phi under u->zeta*u,
zeta^q=1, has order h. Thus phi, as a degree-wise Puiseux polynomial in x,
has polydromy q/h and q/h distinct conjugates. Exactly
(d_(i-1)-d_i)/h of the distinct nonidentity conjugates first differ at
exponent t_i. This counts DISTINCT conjugates, not q cover lifts.

By M2, the monic last key form has q/h conjugate roots. One agrees with
phi up to the free exponent n, where its coefficient is a constant rather
than the transcendental c. Its difference from y in (1) therefore has
order n. Each other root first differs at the corresponding fixed t_i<n;
its later Puiseux terms cannot alter that earlier nonzero difference.
Multiplying the root differences gives (4).

If v is not primitive, the normalized last value is Omega/s and has the same
sign. QED.

THEOREM 2.2 (exact all-support exclusion). If Omega<=0, every two members
of I have identically zero source Jacobian. In particular no Keller pair
belongs to I. If Omega<0, in fact I=C.

Proof. Lemma 2.1 and M1 give v(F)<=0 for every nonzero F in S. Consequently
reduction to the residue field of v is INJECTIVE on I: its kernel would
consist of source polynomials with v(F)>0, and there are none. The residue
field has transcendence degree one, so trdeg_C I<=1. Any two elements of I
are algebraically dependent, and their Jacobian is identically zero in
characteristic zero. If Omega<0, M1 gives v(F)<0 for every nonconstant F,
so (2) consists of constants only. QED.

## 3. Uniform two-pole inequality with NO coprimality hypothesis

Put

    d=gcd(q,r), B=qr/d-q-r.                                (5)

THEOREM 3.1. For arbitrary beta coefficients and support as in (1),

    e<=B  =>  trdeg_C I<=1  =>  J(F,G)=0 for every F,G in I. (6)

Hence every actual Keller chart with two positive source pole orders obeys

    qr/gcd(q,r) < q+r+e.                                  (7)

Proof. Among the q/h distinct conjugates, (q-d)/h already differ at the
leading exponent -r. Each of the remaining d/h-1 nonidentity conjugates
differs at an integer exponent at most n-1. Therefore

    Omega <= n-((q-d)/h)*r+(d/h-1)*(n-1)
          = [d*(e-B)-d+h]/h.                              (8)

Here h divides d. If e<=B the right-hand side is nonpositive. Apply Theorem
2.2. QED.

Write q=d*a,r=d*b with gcd(a,b)=1. If neither pole divides the other then
a,b>=2 and B=d*(ab-a-b)>=d. For fixed e, the remaining nondividing pole
pairs therefore form a PROVED finite set:

    1<=d<=e-1,
    gcd(a,b)=1, 2<=a<=b,
    ab-a-b <= floor((e-1)/d).                             (9)

## 4. Source-coordinate changes admit exact re-adaptation

LEMMA 4.1. Let (X,Y) be ANY polynomial coordinate system on the same source,
and suppose v(X)=-Q<0. There is an embedded rational chart E_new=C(t,D),
containing L and with

    X=t^(-Q), Y=psi(t)+t^(Q+e)*D,                         (10)

where psi is a finite Laurent polynomial with constant coefficients and
all exponents strictly below Q+e. The same valuation gives

    S intersect C[u,c]=S intersect C[t,D].                (11)

The source-coordinate volume exponent remains e-1. No old source degree or
delay is asserted to be invariant.

Proof. Write X=u^(-Q)*A(u,c), with nonzero leading coefficient A(0,c).
In an algebraic extension of C(c)((u)) choose t=X^(-1/Q)=u*A(u,c)^(-1/Q).
Because (X,Y) is a polynomial coordinate system, its source determinant is
a nonzero constant. Thus dX wedge dY has order e-1 in (u,c), and also in
(t,c). Since dX=-Q*t^(-Q-1)dt,

    ord_t ((partial Y/partial c)|t)=Q+e.                  (12)

Expand Y=sum_j b_j(c)t^j. Equation (12) says b_j belongs to C for every
j<Q+e, and b_(Q+e) is NONCONSTANT. There are finitely many negative
exponents, so psi=sum_(j<Q+e)b_j*t^j is finite. Define
D=t^(-Q-e)*(Y-psi(t)). Its residue b_(Q+e)(c) is transcendental over C.

Every source polynomial has a finite Laurent expression sum_j t^j F_j(D).
Its first nonzero coefficient cannot vanish at the transcendental residue
of D. Hence its valuation is the least exponent j, proving (11).
Identity (10) directly gives J_(t,D)(X,Y)=-Q*t^(e-1). QED.

## 5. Finite lawful pole descent; the last e=2 exceptional pair

At a two-positive-pole stage, first apply Lemma 4.1 so X=t^(-q) and all
negative-order coefficients of Y are constants. If r=k*q, subtract its
constant leading term a*X^k from Y. If q=k*r interchange coordinates and
do the same after re-adaptation. The positive pole-order sum strictly
decreases, so this terminates.

For e=2, (9) leaves only the unordered nondividing pair (2,3). Re-adapt
with the pole-two coordinate first and remove polynomial-in-x source shifts:

    x=u^(-2), y=a*u^(-3)+b*u^(-1)+d*u+f*u^3+u^4*c,
    a!=0.                                                 (13)

The exact-J source primitive gives beta_e=0. Define

    H=y^2-a^2*x^3-2ab*x^2-(b^2+2ad)*x-(2af+2bd).          (14)

Its exact pullback is 2a*c*u plus terms of order at least two. Every source
polynomial has a unique expansion sum a_ijk*x^i*y^j*H^k, i,k>=0,
j in {0,1}. Its exact valuation is the minimum of -2i-3j+k. Every
nonconstant regular monomial has k>=1. Thus I is contained in C+H*S, and
J(P,Q) is divisible by H, a nonunit. Contradiction.

## 6. The pole-one branch and the zero-tail branch are explicit

If a source coordinate has pole order one, Lemma 4.1 at e=2 gives, after
subtracting the nonpositive-power part,

    X=v^(-1), Y=a_1*v+a_2*v^2+v^3*D.

The residue identity forces a_1=0. If a_2=0, I is contained in C+Y*S and
every pairwise Jacobian is divisible by Y. If a_2!=0, rescale to

    X=v^(-1), Y_new=v^3*C_new-v^2,
    C_new=X^3*Y_new+X.                                    (15)

This is the selected q=1,n=3,beta=w intersection. Its output degrees,
leading profile and delay must be recomputed.

If instead the second coordinate is regular and q>=2, translate its constant
residue away. The normalized chart is

    X=u^(-q),
    Y=u^(q+2)*c-sum_(j=1..q+1) beta_j*u^(q+2-j),
    beta_2=0.                                             (16)

If all beta_j vanish, I is contained in C+Y*S and the pair is excluded.
Nonzero beta in (16) remains a real residual.

## 7. Exact source-wide conclusion at e=2; what remains unproved

THEOREM 7.1. An admitted e=2 chart supporting one unchanged polynomial
Keller pair can be re-expressed by a finite sequence of polynomial source
coordinate changes and same-valuation chart re-adaptations into one of:

(A) the selected q=1,n=3,beta=w chart (15), with ALL delays still to be
checked on its transformed same-source output degrees; or

(B) a no-positive-second-pole chart (16) with q>=2, nonzero beta of degree
at most q+1, and beta_2=0.

There is no PRIME-q or COPRIMALITY exception and no residual nondividing
positive-pole pair at e=2.

For general e the lawful descent stops additionally at the finite list (9).
The ramified-prime selector gives a ramified actual prime, not e_M=2.
Arbitrary ramification e>=3 is still possible. Therefore Theorem 7.1 is NOT
a W16 closure. Nor does it close residual (B), the higher-delay part of (A),
or the pure-beta terminal nondividing output-power system.

## 8. Checks, falsifiers, and review boundary

The companion checker passed 26,123 exact assertions with SymPy 1.14.0.
Twelve normalized resultants corroborate h*Omega and residue degree h, and
five multiplication-matrix norms provide an independent norm oracle. The
symbolic (2,3) exception and fixed-new-coordinate derivative identity are
checked. No computation certifies Mondal's theorem, its source adapter, the
formal re-adaptation lemma, or unrestricted scope; those require review.

Controls retain the zero and opposite-sign boundaries, including
q=6,r=4,e=2,phi=u^-4 with Omega=0 and nonconstant regular y^3-x^2, and
q=6,r=4,e=3 with Omega=1 and independent regular source polynomials.

Independent review must verify M2's distinct-root degree, division by h,
normalization of v, injectivity into the residue field when Omega=0, the
source-coordinate volume calculation, transcendence of the new residue,
the global normalizer map, termination, and both residual classes. Keep
W16 and JC2 OPEN.
