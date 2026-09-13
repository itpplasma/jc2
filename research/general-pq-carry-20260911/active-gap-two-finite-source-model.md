# A lower-degree finite source model from active gap two

13 September 2026. PROVED HERE at the stated scopes; independently audited.
This constructs an actual polynomial finite projection in the original
source field. It does not construct a Keller mate. Original JC2 is OPEN.

## Packet and input dictionary

TERMINAL CLAIM: construct the genuine lower-degree finite source projection
in every remaining active-gap-two source class.

ESTABLISHED INPUT: the complete actual primitive monic signed-strip Keller
source hypotheses of `universal-finite-contact-active-gcd.md`, sections 1-5.
In particular P,Q are original polynomials, J(P,Q)=kappa!=0, their
rectangles have corners (alpha*p,beta*p), (alpha*q,beta*q), the actual
endpoint is monomial, and every generic x=0 root of P=s has y order>-1.

Let

    d=gcd(p,q),
    g=gcd(p, all active r in the pre-scalar Magnus window [1-p,q]),
    p_star=p/g, q_star=q/g,
    a=alpha*g, b=beta*g, Delta=beta-alpha.

The universal contact packet proves actual residue-degree divisibility
by p_star and the refined budget

    sum_E e_E*ell_E=b-ell_0,
    sum_E h_E*ell_E=a,
    g*Delta-ell_0=sum_E (e_E-h_E)*ell_E,
    ell_0,ell_E>=1.                                  (1)

Assume g*Delta=2. The published consumer additionally gives g<d, so in
the nonexcluded model p_star>=2 and gcd(p_star,q_star)=d/g>1. No proof
below assumes this gcd is one.

FIRST GAP ADDRESSED: leading degree ratios do not determine the residue
field when their numerator and denominator are not coprime. The complete
actual finite jet supplies the needed field identification.

FALSIFIER: an actual residue cover of degree greater than one despite the
proved exact finite-jet denominator p_star; or use of gcd(a,b)=1 in the
constant-cluster/transport argument.

CHECK: exact inertia divisibility, original completion, polynomial
transport, and norms over every generic source branch. The complete
transport proof below uses only the produced divisor profile.

## 1. Residue-field identification from the full finite jet

The positive integers in (1) force

    ell_0=1, one escaping E, ell_E=1,
    e=b-1=a+1, h=a,
    [F_E:C(s)]=p_star,
    deg_y P(0,y)=p_star.                              (2)

Put q_0=res_E(Q), F'=C(s,q_0) subset F_E. The actual finite contact has
all active terms a_r*eta^r*s^(r/p) above exponent -1, and their exponent
gcd is g. Therefore at EVERY place of F' above s=infinity, its inertia
index is divisible by p/g=p_star: integer exponents in a local parameter
force p|e_infty*r for every active r, and Bezout gives p_star|e_infty.

It follows that [F':C(s)]>=p_star. The tower and (2) force

    F_E=C(s,q_0),

and F_E has exactly one place above s=infinity, of index p_star. This
does NOT follow from the leading ratio q_star/p_star when its numerator
and denominator are not coprime. It follows from the full finite jet,
including any negative active modes above -1.

Also gcd(e,h)=1 because e=h+1. This is the local coprimality needed for
all source-root conjugates and for t^e=x in the original completion.
Neither gcd(alpha*g,beta*g)=1 nor gcd(p_star,q_star)=1 is used below.

## 2. Constant pole part and actual polynomial source transport

The all-order proof is recorded here to identify every gcd use. Split
the residue field over an algebraic closure of C(s), and set x=t^e.
The monic polynomial

    F_s(t,Z)=t^(h*p_star)*(P(t^e,t^(-h)*Z)-s)           (3)

has all roots t-integral, since every escaping slope is h/e and all other
roots are finite. Its coefficients are initially finite Laurent
polynomials, hence

    F_s=F(t,Z)-s*t^(h*p_star), F in C[t,Z].

The invariant x^h*y^e has residue c in C*: each nonzero limiting Z root
is algebraic over C, and this residue is unchanged by residue embeddings.
The e ramification conjugates are distinct because gcd(e,h)=1. Thus

    F_s(0,Z)=Z^p_star*(Z^e-c)^p_star.                   (4)

For a nonzero root a_j of Z^e=c, let G_(j,s) be its monic degree-p_star
Hensel factor. Their reductions have constant nonzero pairwise resultants,
so uniqueness modulo t^(h*p_star) gives

    G_(j,s)-G_(j,0) in t^(h*p_star) C[s][[t]][Z].

For an actual root z_j(t,s)=t^h*y, evaluating the difference implies
ord_t G_(j,0)(z_j)>=h*p_star. Factor G_(j,0) over the constant-coefficient
Puiseux field as product_l(Z-b_l(t)). At least one factor then satisfies
ord_t(z_j-b_l)>=h. Consequently every negative t coefficient of y is a
complex constant. This argument retains the whole polynomial perturbation
-s*t^(h*p_star), not a finite list of tail rows.

The parameter t is available in the completion of the ORIGINAL E field.
Indeed choose integers A,B with e*A-h*B=1, put v=x^A*y^B and w=x^h*y^e.
Then v is a uniformizer and x/v^e=w^(-B), whose residue is a nonzero
complex constant and therefore has an e-th root. Hensel/binomial lifting
gives t=v*(w^(-B))^(1/e) with t^e=x. A separable coefficient lift of F_E
then identifies this completed field with F_E((t)). All residue embeddings
fix the proved constant negative coefficients.

It follows that, in each of the e nonzero clusters, every one of its
p_star branches has the same pole prefix t^(-h)*a_j(t), where

    a_j(t) in C[t], deg a_j<h, a_j(0)^e=c.

The literal source substitutions

    P_j(t,Y)=P(t^e,t^(-h)*a_j(t)+Y),
    Q_j(t,Y)=Q(t^e,t^(-h)*a_j(t)+Y)                    (5)

are polynomials in C[t,Y]. To see this for P_j, divide the selected
degree-p_star cluster factor after Z=a_j+t^h*Y by t^(h*p_star); every root
becomes integral. The complementary factor is a unit. Equation (3) shows
P_j-s is integral, hence its finite Laurent expression is polynomial.
Its residue K_j(Y) has degree p_star. The constant Y_0 of a branch obeys
K_j(Y_0)=s, is transcendental over C, and generates F_E by section 1.

For Q_j, a negative leading t coefficient would be a nonzero polynomial
B(Y) and would survive substitution Y=Y_0+O(t), since B(Y_0)!=0.
This contradicts actual Q-integrality. Its residue L_j(Y) has degree
q_star by the leading exponent q/p=q_star/p_star from finite contact, and

    C(K_j,L_j)=C(Y),
    J_(t,Y)(P_j,Q_j)=kappa*e*t^(e-1).                 (6)

Moreover Y_0'=1/K_j'(Y_0)!=0, so ord_t(y_s)=0. The original target
ramification calculation from dP wedge dQ=kappa dx wedge dy yields

    r_E=e+ord_t(y_s)=e.                              (7)

Thus (5) is a degree-e source cover globally, but (7) is the ramification
index on the original normalization, with residue-cover degree one.

## 3. The reduced approximate root and its finite source model

Define

    R=(P^(1/p_star))_+,

with leading monomial x^a*y^b and polynomial part taken at y=infinity.
From (3), finite monic root extraction gives

    D_eff=(F^(1/p_star))_+=t^h*R(t^e,t^(-h)*Z)
             in C[t,Z].                             (8)

A monomial x^i*y^j of R contributes t^(h+e*i-h*j)Z^j.
If i<=-1 and j>=0 that exponent is at most h-e=-1; distinct i in a
fixed coefficient cannot cancel. Therefore R belongs to C[x,y].
The source rectangle gives deg_x R<=a, and deg_y R=b. By (4),

    D_eff(0,Z)=Z*(Z^e-c).

The i=0 row of (8) permits only j<=1 and fixes its linear coefficient:

    R(0,y)=-c*y+d_0, c!=0.                           (9)

The root is also polynomial on every chart (5). In fact all monic
clusters in (3) are congruent modulo t^h to their shared prefixes, so

    F_s=H(t,Z)^p_star mod t^h,
    H(t,Z)=Z*product_(j=1)^e (Z-a_j(t)).

Since h*p_star>=h, the same holds for F; finite root extraction gives
D_eff=H+t^h E(t,Z), E in C[t,Z]. Substituting Z=a_j+t^h Y proves

    R_j(t,Y)=R(t^e,t^(-h)*a_j(t)+Y) in C[t,Y],
    R_j(0,Y)=e*c*Y+d_j.                              (10)

For generic R=r, equation (9) supplies one finite root at x=0, and the
e distinct charts (10) supply one root each. These b=e+1 roots exhaust
the degree-b equation. P and Q are regular on each, by (5). Their monic
norm polynomials, initially in C[x,x^(-1),r,T], consequently lie in
C[x,r,T]. Thus P,Q are integral over C[x,R]. Conversely R is regular
on every generic P=s branch by (9)-(10), so R is integral over C[x,P].

The two integral closures of C[x,R] and C[x,P] in the SAME field L=C(x,y)
therefore coincide. Their finite projection degrees are respectively

    [L:C(x,R)]=b, [L:C(x,P)]=b*p_star.

Here g<d, so p_star>=2 and this is a strict source projection reduction
in every surviving active-gap-two class. It is not a degree-reducing
plane automorphism and does not supply R with a Keller mate.

There is also an exact common-root identity. Since every active r is a
multiple of g, the full pre-scalar expansion is a Laurent polynomial
in Y_eff=P^(1/p_star). Taking the q_star-th root at y=infinity gives

    (Q^(1/q_star))_+
       =R+a_(q-g)/q_star.                            (11)

Indeed the leading two terms of that formal root are Y_eff and the
displayed constant; all other commuting terms have negative Y_eff
exponents. The scalar remainder contributes only negative y degree
as well. Formula (11) retains the allowed constant, including its zero
stratum. It uses the actual active lattice, not a reduced top ratio.

This projection does not identify the normalization with that of C[P,Q],
does not supply R with a Keller mate and is not an original-plane
polynomial automorphism. No x=infinity boundary is discarded.

## 4. The primitive root and its precise scope

The original primitive approximate root

    D=(P^(1/p))_+

is also polynomial in the active-gap-two model: the slope h/e gives
M=beta*h-alpha*e=alpha<e in section 5. Its degree bounds are
deg_y D=beta, deg_x D<=alpha. If g>1, then

    D(0,y) is constant, v_E(D)=-alpha<0.              (12)

The exact normalized reduction proving this is

    [t^alpha D(t^e,t^(-h)*Z)]_(t=0)
        =[(Z^b-c*Z)^(1/g)]_+=Z^beta.

Its next possible exponent is beta-e=1-beta*(g-1)<0; evaluating at a
nonzero cluster root leaves a nonzero leading coefficient. Thus D is
not in the common finite normalization from section 3 when g>1.
When g=1, D=R and (9)-(10), not (12), apply.

The surviving active-gap-two possibilities are g=1,Delta=2 with d>1,
or g=2,Delta=1 with d>2 divisible by two. They are not the excluded
coprime/effective-degree-gcd-two specializations.

## 5. The general strict-slope polynomial root theorem

The source-polynomial root theorem is more general than this model.
For integers A>=0, B,k,E>=1 and H>=0, let P in C[x,y] have leading y
term x^(A*k)y^(B*k). Suppose all generic P=s roots have pole slope
at most H/E, with

    M=B*H-A*E<E.

Then (P^(1/k))_+ belongs to C[x,y]. To prove it, normalize
F_s=t^(k*M)(P(t^E,t^(-H)*Z)-s), which is monic with all roots integral.
Its coefficients are integral Laurent polynomials, so F_s is polynomial
and M>=0. Finite monic root extraction gives

    (F^(1/k))_+=t^M*(P^(1/k))_+(t^E,t^(-H)*Z)
        in C[t,Z].

A negative x coefficient x^i y^j, i<=-1,j>=0, would contribute exponent
M+E*i-H*j<=M-E<0, a contradiction. No cancellation between distinct i
in the same y coefficient is possible. Rectangle bounds give deg_x of
the root at most A. At the actual source-chart hypotheses, finite monic
extraction preserves the hatted monomial endpoint, and original-plane
polynomiality gives the corresponding marked support ideal. The core
theorem uses no Keller hypothesis or coprimality of A,B,k.

Here F=t^(k*M)*P(t^E,t^(-H)*Z), without the independent -s term.
It is also polynomial because M>=0. Root extraction is applied to F,
not to F_s; this distinction includes k=1 correctly. The rectangle
assumption is needed only for the stated x-degree bound.

The strict inequality is necessary for this argument. For example
P=x^2*y^6+2*c*y^3, c!=0, has largest root slope 2/3 and
(P^(1/2))_+=x*y^3+c/x. Here B=3,A=1 and B*(2/3)-A=1 exactly;
the approximate root has a genuine x pole. This is a polynomial
non-Keller control, not a counterexample to the strict-slope theorem.

## 6. The arbitrary-gcd Delta-one root corollary

For EVERY actual Delta=1 source pair, with arbitrary degree gcd and
arbitrary active gcd, D=(P^(1/p))_+ is polynomial and D(0,y) is constant.
This does not require g*Delta=2.

A direct endpoint proof is shortest. The actual monic hatted polynomial
Ahat=x^p P(x,w/x) has Ahat(0,w)=w^(beta*p). Its finite monic root is

    Dhat=w^beta+sum_(j=1)^beta d_j(x)*w^(beta-j),
    d_j in x*C[x].

The exact inverse expression is D=x^(-1)Dhat(x,xy). Every positive-y
term is divisible by x, and the constant term x^(-1)d_beta(x) is also
polynomial. Hence D lies in C[x,y] and its restriction to x=0 is constant.
Equivalently, every actual root slope theta<1 gives
beta*theta-alpha=beta*theta-beta+1<1, so section 5 proves polynomiality.

Only the additional active-gap-two profile supplies the exact E pole in
(12) and the E-regular effective root R. These distinct scopes are retained.

## 7. Evidence and nonclaims

The source interface is the independently audited
`unrestricted-minimal-source-front-end.md`. The universal active-gcd
contact/budget and maximal-gcd exclusion are proved in
`universal-finite-contact-active-gcd.md` and
`source-key-polynomial-characteristic-consumer.md`, respectively.

The active-gap-two frozen proof input has SHA256
`c433ec0406ca921ee56054a260b3236cb4be9cb0f7e5219730f791ac698d2734`;
its independent PASS review has SHA256
`8e9b7aa667436fad676d666c9227037cd4c770b80072d92eeab9283113129946`.
The review checks the full-jet residue-field premise, including active
negative modes and noncoprime p_star,q_star, and all transport/norm steps.

The all-order polynomial-transport proof also has an independent audit,
SHA256 `871ed9a5d94d5d2f685c7bdd0fa1c7f56f974b74fa7391e6e5978c56e64cb2cb`.
The same-field finite-normalization proof has an independent audit,
SHA256 `80566601dcc60cd574914488778892ab72e2b9d43e51be46623d742eba1dbbb0`.
Sections 2-3 include those full proofs with the exact replacement
p_star=p/g and the residue-field premise proved in section 1.
The audits do not substitute reduced top degrees for the actual source
Magnus lattice.

For a useful distinction, take
R=x^2*y^4-y, P=R^2, Q=R^3 and x=t^3,y=t^(-2)+Y.
Then R becomes a polynomial with restriction 3Y, while
D=(P^(1/4))_+=x*y^2 becomes t^(-1)+2*t*Y+t^3*Y^2 and has a pole.
Also R-D^2=-y is nonzero. These functions have Jacobian ZERO; they test
the distinction between primitive and effective roots and the retained
carry, not the Keller hypothesis.

No argument identifies the common normalization of C[x,P] and C[x,R]
with the normalization of C[P,Q]. No argument supplies a polynomial
Keller mate for R, makes the source cover a plane automorphism, discards
x=infinity, or closes the cases g*Delta>2.
