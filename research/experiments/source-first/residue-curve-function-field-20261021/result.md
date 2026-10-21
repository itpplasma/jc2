# The sharp residue layer: cusp realization and a distinguished singularity

Read base: 1e859988ad1ac5a1b9f508359e59d15786f1316d.
Author-checked mathematics; independent review and promotion belong to the controller.

**HYPOTHESIS under test.** Does the open layer e=a-M+1>0 exclude
noncoprime mixed profiles for every polynomial map with nonzero constant
Jacobian residue? The first missing implication is realization on one literal
C[x,y] with the actual full-normalization prime, rather than a formal chart.
Theorem A in the supplied unconditional-realization packet misses this layer.

**VERIFIED preliminary loss audit.** The leading residue theta can be constant;
then its next coefficient, rather than theta itself, carries the residue
transcendence. A rational chart alone forgets polynomial membership of BOTH
outputs. The calculation below retains that membership. No exact global Keller
identity is inferred from any finite-order approximation.

**VERIFIED nearest evidence.** Read the supplied Theorems A/B, their proof and
checker, the local-realization packet's carrier definition, and the repository
three-variable normalization control. The configured idea search for
'residue theta second layer gcd ramification' returned no match. A targeted
search found the sharp layer only as the supplied packet's open question.
The initial directory probe reported that this owned directory did not exist
(the failing ls command named this exact path); mkdir created it. No mathematical
claim is based on that filesystem diagnostic.

## 1. Sharp-layer chart, with its second volume coefficient

**VERIFIED lemma.** Assume the hypotheses and conclusion e>a-M of the supplied
Theorem B, and now e=a-M+1>0. Write d=gcd(M,a), m=M/d, b=a/d.
Then there is c in C* such that, with

    w=x^b y^m, t=w-c, T=x^r y^s, bs-mr=1, r>=0, s>=1,

we have v(t)=1, v(T)=d, and u=res(t^d/T) is transcendental. Moreover
k(E)=C(u), and the field chart is EXACTLY

    x=t^(-M) u^m(c+t)^s, y=t^a u^(-b)(c+t)^(-r).       (1)

Here the same letter u denotes the rational function t^d/T, not just its residue.
The source volume is

    dx wedge dy=-t^(a-M) u^(-(b-m)-1)(c+t)^(s-r-1) dt wedge du. (2)

In particular E-bar=P1 and theta=c is constant in this coefficient field.

**VERIFIED proof.** If theta=res(w) were nonconstant, the leading
coefficient of dx wedge dy would be nonzero at order a-M-1 (differentiate
alpha^b beta^m in the leading chart of Theorem B). This contradicts the
actual volume order e-1=a-M. Thus res(w)=c in C*, for every d>=1.
Let h=v(w-c)>=1. The determinant-one monomial change gives

    dx wedge dy=w^(s-r-1) T^(b-m-1) dw wedge dT.

Since v(dw wedge dT)>=h+d-1, its order is at least a-M+h-1.
The actual finite normalization and nonzero Jacobian residue give order e-1=a-M,
hence h=1. With t=w-c and T=t^d eta, the leading wedge coefficient
is d(res eta); equality forces res eta nonconstant. A rational function in
C(t,T)=C(x,y) is a quotient of finite sums t^i T^j: their lowest coefficients
are nonzero Laurent polynomials in the transcendental res eta. Thus its residue
belongs to C(res eta), and every residue does so. This proves k(E)=C(u), and
inverting the monomial chart proves (1)-(2). This is a proof on the arbitrary
actual valuation, not an assumption that it has the construction's chart.

**VERIFIED second-order terms.** In a general coefficient chart
x=t^(-M)(alpha+t alpha1+...), y=t^a(beta+t beta1+...), the coefficients
of t^(a-M-1) and t^(a-M) in dx wedge dy are respectively

    C0=-M alpha beta' - a alpha' beta,
    C1=-M alpha beta1' + (1-M)alpha1 beta'
       -(a+1)alpha' beta1 - a alpha1' beta.

Primes mean differentiation in the residue parameter. At the sharp chart,
alpha=c^s u^m, beta=c^(-r)u^(-b), alpha1=(s/c)alpha,
beta1=-(r/c)beta. Then C0=0 and C1=-c^(s-r-1)u^(-C-1), with C=b-m,
using bs-mr=1. These are precisely the first canceled and next nonzero
layers; the complete subsequent expansion from (2) is

    -c^(s-r-1)t^(a-M)u^(-C-1)
      *[1+((s-r-1)/c)t+((s-r-1)(s-r-2)/(2c^2))t^2+...] dt wedge du.

**VERIFIED coefficient bound (next weight layer).** For any F in C[x,y]
with v(F)>=0, expand F=sum_(n>=0) t^n F_n(u). Then

    F_n in C[u,u^(-1)], pole_(u=0)(F_n)<=floor(n/d),
    F_0 in C[u].                                            (3)

Indeed each monomial is w^(si-rj) T^(-mi+bj). Group by k=-mi+bj;
the coefficient is a Laurent polynomial in w, regular at w=c. Substitution
T=t^d/u gives t^(dk)u^(-k) times its Taylor series. Distinct k cannot cancel
because u is transcendental. Regularity excludes negative n and gives dk<=n.
For n=0 this says k<=0, exactly F_0 in C[u]. This controls whole polynomial
outputs, not just their leading source monomials.

## 2. What the coefficient bound really excludes

**VERIFIED theorem (smooth-image exclusion).** At the sharp layer with d>1,
if a>M, the boundary image is singular at

    q0=(res(P)(u=0), res(Q)(u=0)).

Consequently a line boundary image is impossible, independently of residue
degree f. If a=M=d>1, the sharp layer e=1 is impossible for EVERY image curve.
These assertions use only v(J-kappa)>=1, not exact global J=kappa.

**VERIFIED proof.** Put C=b-m, so e=dC+1. Suppose the image curve h=0
is smooth at q0. Choose a linear target function g with D=J_target(h,g)
nonzero at q0. The actual normal index says h(P,Q)=t^e h_e(u)+O(t^(e+1)).
The full conjunction and (2) give the leading identity in C(u) du:

    e h_e(u) d g0(u)
      =-kappa c^(s-r-1) D(P0(u),Q0(u)) u^(-C-1) du.    (4)

By (3), h_e has pole order at most floor(e/d)=C at u=0, and g0 is
polynomial. The left side has pole at most C. On the right D(P0,Q0)
is a unit at zero, so the pole has order C+1. Contradiction.
For a=M and d>1, e=1 and (3) makes P0,Q0,P1,Q1 all polynomials in u.
The t^0 coefficient P1 Q0'-P0' Q1 is polynomial, whereas (2) requires a
nonzero multiple of 1/u. This excludes singular images too. QED.

**VERIFIED scope.** The distinguished point u=0 is supplied by the SAME
source chart. It is not a freely chosen point on the image. If the image is
singular there, D(P0,Q0) can vanish and cancel precisely the extra pole in
(4). Dropping that factor incorrectly excludes the constructions below.
No global-Keller-only restriction has been proved here.

## 3. Realization of EVERY positive-sum sharp mixed pair

**VERIFIED construction theorem.** For all integers M,a>=1 with a>M, and
all K>=1, there are actual polynomial P_K,Q_K in C[x,y] with nonconstant
Jacobian, an actual missing prime E of their OWN full normalization, and

    v(x)=-M, v(y)=a, e=a-M+1, v(J(P_K,Q_K)-1)>=K.

Their boundary image is a monomial curve (a cusp whenever d>1), and the
residue degree can be
f=gcd(p,C), where C=(a-M)/d and p>C is any integer.
In particular p=C+1 gives f=1 for every M,a. Taking C=f and p=2f
realizes arbitrarily large residue degrees on sharp noncoprime profiles.

**VERIFIED exact setup.** Choose r,s as in section 1, now c=1. Set

    w=x^b y^m, t=w-1, T=x^r y^s,
    L>=max(ceil(r/b),ceil(s/m)), B=x^(bL-r)y^(mL-s),
    u=t^d/T=B t^d/w^L,
    N=dC=a-M, e=N+1, h=s-r-1,
    p>C, q=pN-C, lambda=q/p=N-C/p,
    A=C*binom(lambda,N) !=0.

All source exponents in B and T are nonnegative. C(t,u)=C(x,y), and
(1)-(2) give the normalized divisorial valuation and its residue C(u).

Define a formal series phi=t+O(t^2) by

    phi(t)^(N+1)=(N+1) integral_0^t v^N(1+v)^h dv.      (5)

Its coefficients are rational, by the binomial expansion with constant term
one. Thus phi' phi^N=t^N(1+t)^h. For rational chart functions put

    Pbar=u^p+phi,
    Qbar=A^(-1) sum_(j=0)^N binom(lambda,j) phi^j u^(q-pj). (6)

Direct cancellation using (j+1)binom(lambda,j+1)=(lambda-j)binom(lambda,j)
gives the COMPLETE identity

    J_(t,u)(Pbar,Qbar)=-phi' phi^N u^(-C-1),
    J_(x,y)(Pbar,Qbar)=1.                             (7)

The first identity is an identity for finite polynomials in phi and Laurent
polynomials in u; phi is formal in t. Equation (5), not any conjectural
extension principle, gives the second identity in the completed field.

**VERIFIED polynomialization to arbitrary prescribed finite order.** Truncate
phi to a polynomial phi_H=t V_H(t) with phi_H-phi=O(t^H), where
H>=K+N+2. In (6), if l=q-pj>=0, then u^l=(B t^d)^l w^(-Ll).
Replace this inverse power of w by its degree-(H-1) Taylor polynomial at w=1.
If l=-k<0, use instead the EXACT polynomial identity

    phi_H^j u^(-k)=t^(j-dk) V_H(t)^j T^k,
    j-dk=(dp-1)(N-j)>=0.                            (8)

For Pbar use the same unit inversion for u^p. This produces literal source
polynomials Ptilde,Qtilde, both in the SAME x,y. Each output error has t-order
at least H (negative powers in u do not change t-order). In the formal chart,
partial_t loses at most one order and partial_u loses none. Division by the
source volume of order N shows

    v(J(Ptilde,Qtilde)-1)>=H-1-N>=K.

Their residues are u^p and A^(-1)u^q. Since gcd(p,q)=gcd(p,C)=f,
the irreducible image curve is

    H0(R,S)=S^(p/f)-A^(-p/f) R^(q/f)=0,

and its function field embeds as C(u^f) in C(u). This proves the claimed
residue degree; it is not read off from a provisional normalizer.

**VERIFIED non-Keller perturbation.** Let Z=H0(Ptilde,Qtilde), and choose
an integer c0>=2 with (c0-1)e>=K. Replace

    P_K=Ptilde(1+Z^c0), Q_K=Qtilde.

The target modification has determinant

    1+H0^(c0-1)(H0+c0 R partial_R H0).

It is a nonconstant polynomial, remains 1 modulo valuation K, and composition
preserves the residue curve. Its nonconstancy follows already from the distinct
nonzero S^(p/f) and R^(q/f) terms in the displayed factor. Algebraic independence
makes substitution into C[Ptilde,Qtilde] injective. Since a product of nonzero
polynomials has additive total degree, the final Jacobian is nonconstant.
The transformed H0 equals Z(1+O(Z^(c0-1))) at E, so e is preserved.

**VERIFIED actual normalization and missingness (for EACH final pair).**
The nonzero Jacobian makes P_K,Q_K algebraically independent, so their target
function field has finite degree in C(x,y). Their residues have kernel H0,
and residue field C(u^f). The valuation ring contains C[P_K,Q_K], hence contains
its finite full normalization A (it is integrally closed). The contracted prime
has residue transcendence degree one and height one in A. Its DVR is dominated
by O_v in the same fraction field and therefore equals O_v: write a field
element as a uniformizer power times a DVR unit to check equality.
Thus k(E)=C(u), and f is exactly the previously computed field degree.
At the generic smooth point of H0=0 the standard separating tangent and normal
parameters give v(dP_K wedge dQ_K)=e_E-1 in characteristic zero. Since
v(J)=0 and (2) has order N, e_E=N+1. This also proves v(H0(P_K,Q_K))=N+1
for the preliminary pair before perturbation.

Every element integral over C[P_K,Q_K] is integral over S=C[x,y] and hence
lies in S, so A is literally a subring of S. A prime of S lying over E would
contain its DVR uniformizer, while x, of value -M, would force that uniformizer
to be invertible after localization. This is impossible. E is genuinely missing.
The argument is rerun for the final outputs; no normalization of another map
is substituted. Scaling Q transports the construction to arbitrary kappa!=0.

**VERIFIED smallest noncoprime mechanism.** For M=2,a=4, d=2, C=1, N=2,
p=2,q=3 and A=3/8, the finite binomial pair before volume correction is

    Pbar=u^2+t,
    Qbar=(8/3)u^3+4tu+t^2/u,
    J_(t,u)(Pbar,Qbar)=-t^2/u^2.

Here t=x^2 y-1, T=xy, u=x t^2/(1+t), and t^2/u=T is already a source
polynomial. Positive powers of u have only powers of the unit 1+t in the
denominator and are polynomialized to arbitrary order as above. The boundary
cusp is (R,S)=(u^2,(8/3)u^3). Its singularity at u=0 supplies the missing
factor in (4). This exact calculation is the cheapest falsifier of the blanket
'noncoprime sharp indices are impossible' bridge.

## 4. Residue function field, principal divisors and residue degree

**VERIFIED scope of Theorem B.** Its volume count and weight-zero exclusion
already allow arbitrary f and arbitrary irreducible image curve. Replacing the
residue field by C does not preserve the argument. At the sharp layer the
stronger calculation above forces C(u), not a higher-genus function field.
Its zero-weight residue theta=1 is constant; applying Mason-Stothers to theta
has no nonconstant input. A Mason bound without fixed support/pole data would
not yield a new restriction on these explicit polynomial families.

**VERIFIED compact-curve ledger.** In the realizing family the normalized
boundary image has parameter v=u^f, and E-bar=P1_u maps to P1_v with degree f.
For f>1 its ramification is f-1 at each of zero and infinity and zero elsewhere:
in local parameters v=u^f and 1/v=(1/u)^f this follows directly. Thus

    2g(E-bar)-2=-2f+2(f-1)=-2.

Likewise div(u)=[0]-[infinity] has degree zero, and

    div(u^(-C-1)du)=-(C+1)[0]+(C-1)[infinity]

has degree -2, exactly the canonical degree. These equalities are balanced,
not contradictory. The pole at zero is paid for by the cusp gradient's zero in
(4). This checks Riemann-Hurwitz and the principal-divisor mechanism directly;
no literature import or unverified theorem adapter is needed.

**VERIFIED f>1 conclusion.** For every prescribed f>=1, take C=f, p=2f,
q=f(2df-1), any d>=2, M=d and a=d(f+1). Then gcd(p,q)=f, so the construction
has exactly that residue degree, arbitrary finite Keller order, sharp index,
and a singular non-line image. Consequently these three features together
cannot universally exclude all sharp noncoprime profiles. The construction
only realizes f dividing C in its own chosen monomial family. A theorem that
all possible sharp pairs satisfy f|C is **HYPOTHESIS**, not proved or asserted.
There is no claim to realize every prescribed curve, f at fixed M,a, multiple
primes, exact global Keller pair, or arbitrary marked finite data.

## 5. Kill tests and the precise plane-specific step

**VERIFIED Theorem A calibration.** Its charts have
z0=1+t^n z with n=e-(a-M)-1>=1. Their full wedge order is e-1, so they lie
strictly above the sharp layer considered here. The smooth-image exclusion
has the extra sharp-layer premise and excludes none of those families. The
M=a=1,e=1 sharp calibration from the supplied packet has d=1 and is likewise
retained. The new balanced obstruction applies only to d>1.

**VERIFIED automorphism calibration.** For all integers m,k>=2,
(P,Q)=(x+y^m,y+(x+y^m)^k) has inverse y=Q-P^k,
x=P-(Q-P^k)^m, with all four identities. Its full normalization is S and it
has no affine missing prime. Statements with that premise are vacuous, not
falsified or confirmed by testing a valuation not centered as required.

**VERIFIED three-variable calibration.** Use the original polynomial map in
docs/control-normalization.md, with J(a,b,c)=-2 and its actual full normalization.
On its chart put tau=b-4t+3ct^2. At the actual missing ramification divisor tau=0,

    x=2/tau, y=t-tau/2,
    z=-(3/2)t tau+(5/4)tau^2-(c/8)tau^3,
    a=t^2-ct^3+tau*t/2, b=tau+4t-3ct^2.

The normalized residue field is C(t,c), of transcendence degree TWO. Direct
three-form calculation gives dx wedge dy wedge dz=(tau/4)d tau wedge dt wedge dc,
so e=2. For the two chosen mixed coordinates x,z, M=a=1 and
res(xz)=-3t is nonconstant. The numerical inequality e>a-M happens to hold
(2>0); this example does not refute that inequality. The analogous claim that
two mixed residues and their weight-zero theta control the full volume or force
a residue CURVE is FALSE: the extra dy factor changes the volume order and
E is a surface. In dimension two, dx wedge dy IS the whole volume and
C(x,y)=C(w,T) leaves just one residual variable. Those are exactly the two
steps used in section 1 and absent in this control. The scalar three-variable
ledger is not silently used as a plane counterexample or a proof of a universal
higher-dimensional inequality.

## 6. Verdict, surviving profiles and exact verification

**VERIFIED verdict: REALIZED.** Every positive-sum sharp profile
(M,a,e=a-M+1) with a>M is realized at an actual missing prime by non-Keller
polynomial maps to arbitrary finite Keller order, including all gcd(M,a)>1.
The remaining balanced sharp case is realized when M=a=1 (the supplied family)
and impossible when M=a>1 by section 2. Thus all positive-index instances of
the task's sharp layer are settled for polynomial maps with constant nonzero
Jacobian residue. There is no positive index at a<M in this layer.

**VERIFIED BEFORE/AFTER (relative to Theorem B's admitted profiles).** BEFORE:
sharp e=a-M+1, d>1 profiles were unclassified, with arbitrary residue degree
and boundary image. AFTER: at a>M the actual image must be singular at the
source-determined q0; in particular sharp line/smooth-image profiles are removed,
for every f. For example (M,a,e)=(2,4,3) with a line image was not excluded by
Theorem B and is now excluded. At a=M>1 the sharp profile is impossible, though
exact Keller balanced profiles were already excluded elsewhere in this repo.
Sharp positive-sum NUMERICAL profiles themselves remain: the cusp families
realize all of them non-Keller. No numerical (M,a,e) profile surviving elsewhere
is claimed newly excluded without its image marking. Other layers and JC2
remain open. This is an author-only restriction, not controller promotion or a
claim of historical novelty.

**VERIFIED lawful-coordinate scope.** The inequalities and distinguished point
are asserted in the fixed mixed source frame. A lawful triangular shear
(X,Y)=(x+F(y),y), inverse (x,y)=(X-F(Y),Y), cannot reduce x's pole since F(y)
is regular. A nonconstant shear Y=y+G(x), inverse y=Y-G(X), destroys positivity
of Y and is not silently treated as pole removal. No rational monomial chart
in this packet is declared a polynomial source automorphism. The constructed
non-Keller controls are not proposed as minimized hypothetical Keller sources.

**HYPOTHESIS / first unproved implication left.** Exact SAME global polynomial
J=kappa => a restriction beyond the finite-order cusp hosts at remaining
singular-image profiles. In particular there is no proof here that f divides C
for all sharp profiles, or that exact Keller pairs cannot realize the permitted
sharp cusp configuration. Polynomial Hamiltonian coefficients alone are not
silently a new hypothesis: at every fixed finite order they can also be
approximated by increasing the construction depth. No successor framework is
required by this result.

**VERIFIED diagnostic correction.** The small d=1,N=C=1,p=2 case in the
checker has q=1 and a smooth monomial image. Its source was the formula
q=pN-C in section 3, not a failed polynomial computation. The initial prose's
'q>p' was too broad and has been removed; the cusp assertion is now explicitly
limited to d>1. This does not change any noncoprime conclusion.

**VERIFIED execution scope.** check.py uses exact SymPy rationals. It checks
full wedges, birational inverses, binomial cancellation, volume correction,
source polynomialization and its error, the actual target normal equation,
f=1 and f=2 examples, a separate original-x,y differentiation oracle, positive
Theorem A/sharp controls, genuine automorphism inverse identities, the original
three-variable determinant and normalization chart, a nonconstant-residue
negative control, and deliberately mutated sign/last-binomial/gradient controls.
checks.json records all 123 passing outcomes; check.log is bounded.
freeze.json records sha256 inputs and outputs. The complete universal proofs
are sections 1-3, not extrapolation from the finite checks. No external model,
subagent, cluster, Git mutation, or write outside this owned directory was used.
