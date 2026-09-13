# A universal left-face pole inequality and consecutive-slope exclusion

13 September 2026. **PROVED HERE at the stated actual-source hypotheses;
independently audited. Original unrestricted JC2 remains OPEN.**

A nonmonomial left face of a polynomial Keller component must admit a
rational homogeneous companion. The poles of this companion bound the face
weight. Applied to the actual source support, this excludes every
consecutive slope, proves polynomial primitive roots for every gap-two
source pair, and reduces active gap two to the cubic slope 1:3.

The exact proof candidate was frozen at main
`8e6fc0f444b42b41894162538307e95d4ad0d89a`, SHA256
`e184c6a216b7c60b17efdd3ef96b3522429ce144a106ace2a377b92812cd759f`.
An independent audit reconstructed the negative-weight slice, every pole
stratum, the original-support face and the strict root-polynomiality step;
its verdict was PASS, review SHA256
`b0ae49a7542a44bf6f21b222d604da295a4463527ee08df4bbeb24caf8fc1ff7`.
The proof below is self-contained apart from its named repository premises;
the scratch candidate and review are not required to use it.

## Working packet

TERMINAL CLAIM: prove every actual maximal left-root slope h/e satisfies
1<=beta*h-alpha*e<=Delta-1; exclude ALL Delta=1 source pairs regardless
of degree gcd; retain and strengthen the active-gap-two slope reduction.

ESTABLISHED: actual polynomial Keller P,Q, leading term
x^(alpha*p)y^(beta*p), full rectangle, 0<alpha<beta, Delta=beta-alpha,
actual monomial zero endpoint x^(p*Delta)P(x,w/x)|_(x=0)=w^(beta*p),
and nonconstant P(0,y). No coprimality of p,q is needed in this packet.

FIRST GAP: an actual left leading form must support the rational
homogeneous slice forced by J(P,Q)=kappa, not merely match a degree list.

FALSIFIER: a rational solution of (3) without any permitted positive
integer pole order; failure of the locally nilpotent action on C[P,Q]
to yield the homogeneous slice; or loss of the strict source endpoint
inequality when selecting the actual nonmonomial face.

FORBIDDEN INFERENCES: an approximate root has a Keller mate; polynomial
descent follows from field integrality; the initial form is squarefree;
or C(x,y)=C(x^h*y^e,xy) for general e-h. None is assumed.

CHECK: finite-dimensional leading-form argument, exact rational ODE,
pole orders at all singularities, and literal original source support.
Prediction: the face weight is STRICTLY smaller than the difference of
the two coordinates of its upper-right corner.

## 1. The original Keller equation forces a rational slice

Let w be an integer weight and let F=P_w be nonconstant with omega=w(F)>0.
There is a rational homogeneous tau in C(x,y) such that

    J(F,tau)=F,  w(tau)=w(x)+w(y).                   (1)

To produce it, first choose H in C[P,Q] with J(F,H_w)!=0. Suppose this
were impossible. Homogeneous H_w commuting with F are algebraically
dependent with F, so their leading monomial exponent vectors in a
w-lexicographic refinement lie on a fixed ray. This can also be checked
without a centralizer classification: weighted Euler and J(F,H_w)=0
give d(H_w^omega/F^m)=0 for m=w(H_w). A nonconstant polynomial H_w
must have m>0, and the resulting power identity makes its leading
monomial collinear with that of F. Constants give just the zero vector.

For V_D=span{P^i Q^j:i+j<=D}, algebraic independence gives dimension
(D+1)(D+2)/2. Its ordinary polynomial degrees are at most
D*max(deg P,deg Q). Only O(D) nonnegative lattice points on the fixed
ray satisfy that bound. Finite Gaussian elimination gives a basis of
V_D with distinct leading monomials, contradicting its quadratic
dimension. The finite-support argument is valid with negative weights.

Now delta=J(P,-) is locally nilpotent on the ORIGINAL algebra C[P,Q],
where it equals kappa*partial_Q. Its highest-weight action is
delta_0=J(F,-). Until an iterate becomes zero, delta_0^j(H_w) is the
leading form of delta^j(H). Thus it eventually becomes zero and its
first derivative is nonzero. Choose homogeneous polynomials xi,psi with

    delta_0(xi)=psi!=0, delta_0(psi)=0.

The explicit rational function

    tau=F*xi/psi

satisfies (1). No description of psi as a power of F is needed, so F
may have arbitrary repeated factors. Homogeneity gives the printed
weight. Local nilpotence on C[x,y] or on a normalization is NOT used.

## 2. Mixed-sign face coordinates and exact pole equation

Take w(x)=-e,w(y)=h with integers 0<h<e and gcd(h,e)=1. Suppose F is
a nonmonomial face with its largest x and y monomial at (m,n). Set
delta=e-h. Its exact factorization has the form

    F=x^l*y^r*f(u), u=x^h*y^e,
    f(u)=product_(i=1)^s (u-c_i)^S_i,
    c_i in C* distinct, S_i>=1, s>=1,
    l,r>=0, S=sum_i S_i,
    m=l+h*S, n=r+e*S,
    omega=w(F)=h*r-e*l>0.                           (2)

A nonzero complex scalar multiplying F has no effect and is omitted.
Every zero/repeated-factor stratum is included by its actual distinct
c_i and positive multiplicities. We do not saturate parameter strata.

The weight-zero invariant subfield of C(x,y) is C(u), because the
primitive kernel of the weight on the exponent lattice is Z*(h,e).
Equivalently, extend (h,e) to a unimodular lattice basis and use its
second monomial as a weight-one parameter. Consequently the rational
homogeneous tau of (1) is xy*phi(u), with phi in C(u).

This does NOT identify C(x,y) with C(u,xy): that equality need not hold
when e-h>1. Only the invariant-field assertion for tau/(xy) is used.

Differentiate the ACTUAL F and xy*phi(u). The equation J(F,tau)=F becomes

    omega*u*phi'(u)
      +[(r-l)+delta*sum_i S_i*u/(u-c_i)]*phi(u)=-1.  (3)

There is no omitted lower source coefficient in (3); it is a necessary
equation for the full leading form produced by the original Keller pair.

## 3. Pole orders give a strict face-weight inequality

A pole of phi at a finite point outside 0,c_1,...,c_s is impossible,
because the derivative term has one higher pole order and nonzero
coefficient. At zero a pole of positive integer order k requires

    omega*k=r-l.

At c_i a pole of positive integer order k requires

    omega*k=delta*S_i.

These conclusions follow from the respective leading coefficients
(r-l-omega*k) times the nonzero pole coefficient and
c_i*(delta*S_i-omega*k) times it. There are no other finite singularities.

At least one such finite pole MUST occur. Otherwise phi is polynomial.
For degree j>=1 its nonzero leading coefficient is multiplied on the
left of (3) by

    omega*j+(r-l)+delta*S>0,

which is incompatible with the constant right side. Thus phi would be
constant. Every term S_i*u/(u-c_i) then forces that constant to be zero,
also incompatible with -1. Here r>l follows from omega=h*r-e*l>0
and e>h, and s>=1 is essential.

Therefore at least one number in the list

    (r-l)/omega, delta*S_1/omega,...,delta*S_s/omega  (4)

is a positive INTEGER. In particular omega is at most its numerator.
But (2) gives

    n-m=(r-l)+delta*S,

where r-l>=1 and delta*S>=1. Each candidate numerator is at most
n-m-1. We obtain the universal inequality

    0<omega<=n-m-1.                                (5)

No coprime component degrees, squarefree face, residue-degree shortcut
or finite test is used. The full integer condition (4) is stronger
than the consequence (5).

## 4. The actual source necessarily supplies this face

Put m=alpha*p,n=beta*p and consider every non-top support point (i,j)
of P. The leading y coefficient is exactly x^m, so j<n for all these
points; the rectangle gives i<=m. The monomial endpoint gives

    j-i<n-m for every non-top support point.

Indeed a different monomial with j-i=n-m would survive in the hatted
x=0 specialization, contrary to its being w^n. Define

    theta=max_(non-top support)(m-i)/(n-j).

All these numbers are less than one by the preceding strict inequality.
There is a point (0,j0) with j0>0 because P(0,y) is nonconstant. Hence

    theta>=m/(n-j0)>m/n=alpha/beta>0.

Write theta=h/e in lowest positive terms, so 0<h<e. The weight
w=(-e,h) is maximized at the top corner and at every support point
attaining this maximum ratio. Thus the ACTUAL F=P_w is nonmonomial,
has upper-right corner (m,n), and satisfies

    omega=w(P)=p*(beta*h-alpha*e)>0.

It has the exact factorization (2): points on this line differ by integer
multiples of (h,e); choosing the smallest such point makes f have nonzero
constant term, so all its roots c_i are nonzero.

Apply (5), divide by p, and use integrality:

    1<=beta*h-alpha*e<=Delta-1.                     (6)

This theta also equals the largest generic x=0 root pole slope by the
monic Newton polygon, but that identification is unnecessary for (6).
If used for the root producer below, it follows directly by substituting
x=t^e,y=t^(-h)*Z: every monomial of the normalized P-s has nonnegative
t exponent and the reduction has a nonzero Z root.

For Delta=1 the interval (6) is empty. Thus ALL actual consecutive-slope
source pairs are excluded, for arbitrary p,q and arbitrary active gcd.
Together with unrestricted minimal-counterexample chart coverage, a
hypothetical globally minimal counterexample must have Delta>=2.

For Delta=2, (6) gives beta*h-alpha*e=1<e. The reviewed strict-slope
root theorem therefore makes D=(P^(1/p))_+ an original polynomial for
EVERY Delta=2 source pair, without assuming active g*Delta=2.

## 5. Active gap two collapses to the cubic source pencil

The reviewed active-gap-two model has a=alpha*g, b=a+2, N=p/g and
actual w=(-(a+1),a) leading form

    F=(x^a*y^(a+2)-c*y)^N,
    omega=a*N, n-m=2*N.

Inequality (5) forces a*N<=2*N-1, hence a=1. Consequently

    active g*Delta=2 => g=1, alpha=1, beta=3.

This agrees with the separately independently reviewed full ODE
classification of that binomial face. Its a=1 exception is genuine:
for R=xy^3-cy,

    tau=-R/(2*y^2), J(R,tau)=R,
    J(R,-1/(2*y^2))=1.

The companion is rational, not polynomial. This mechanism does not
exclude that remaining family. Depression and the source rectangle give
its constructed root exactly as

    D=x*(y^3+A*y+B)-c*y+C,
    A,B,C in C, c!=0.

The more general Delta=2 polynomial-root theorem in section 4 is retained;
it must not be narrowed to this active-gcd-one cubic family.

## 6. Scope and provenance

The rational leading-form slice is classical Dixmier/Keller machinery,
also used in [Makar-Limanov's 2025 paper on the shape of a counterexample](https://serdica.math.bas.bg/index.php/serdica/article/download/300/153/862),
DOI 10.55630/serdica.2025.51.299-314.
The argument above reconstructs the exact necessary slice and all pole
orders rather than treating a published shape theorem as automatically
applicable. No claim of historical novelty is made.

The reviewed actual source input is in the repository notes
unrestricted-minimal-source-front-end.md,
logarithmic-root-trace-primitive-elimination.md and
integral-characteristic-magnus-contact.md. The strict-slope root theorem
and active-gap-two actual initial form are in
active-gap-two-finite-source-model.md, main commit 8e6fc0f.

All conclusions concern the original P and its actual support. They do
not supply a polynomial Keller mate for D, erase later Magnus modes,
identify source and target normalizations, or prove the four inverse
identities. Delta>=2 with arbitrary active gcd remains in scope for
further work; no fixed-degree queue is substituted for that mission.

## 7. Independent hostile controls

`check_left_face_rational_slice.py` checks the differentiated two-factor
identity and arbitrary symbolic pole orders against their predicted
coefficients. Nine genuine polynomial Keller automorphisms retain their
repeated MONOMIAL initial forms; the nonmonomial hypothesis cannot be
dropped. Rational controls retain the cubic exception and a two-root form
with nonintegral origin ratio but integer nonzero-root resonances.

The source-support controls are labeled non-Keller. In particular
R=x^3*y^5-3*x*y^2 and P=R^3+y have a constant R(0,y) but a nonconstant
P(0,y), so approximate-root polynomiality cannot erase later source terms.
The control P=x^2*y^6+6*y^3 retains the root x*y^3+3/x at the excluded
equality threshold. These are exact hostile oracles, not a finite proof
of the universal theorem. The independently written checker was frozen at
SHA256 `597e2c56e9721d495e5c09f0340d71701d6b61708fc93b35904262728dfacd48`;
only its documentation is adapted for repository use.
