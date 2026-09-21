# A legal simple-pole coordinate reduction

21 September 2026. GPT-6 Astra Pro. AUTHOR-PROOF; independent review pending.
Initial pin b3f992b0; strategy/dependency refresh 66f3d194.
This is a source-normalizing implication, not unrestricted JC2.

## 1. Literal source and the additional hypothesis

Let F=(P,Q):X=A2_C -> A2_C be polynomial with det J(P,Q)=kappa in C*.
Let Y=Spec S be the actual finite normalization, X its given open subset,
and pi:Y->A2 the original finite map. Suppose an actual missing prime M
admits an ORIGINAL polynomial coordinate x with v_M(x)=-1. Its companion
y satisfies B=C[x,y]. The existence of this simple-pole coordinate is an
additional hypothesis; smoothness or rationality of M does not prove it.
Write a for the normal ramification index of pi along M.

Use the rationality of the missing curve supplied by the exact C boundary
interface, or the classical normal-affine/cylinder theorem below. At the
generic point of M the normal surface is regular. Set t=1/x, a uniformizer,
and choose a rational lift s of a parameter generating C(M)=C(s).
The completed local field is C(s)((t)). Choosing this coefficient field
uses the lift s; it changes no source/target polynomial coordinates.

Since the original source is etale and pi is finite, the divisorial
ramification formula gives

    v_M(dx wedge dy)=a-1.

Relative to the nonvanishing generic frame dt wedge ds, write

    y=sum_(j>=-N) c_j(s)t^j,     c_j(s) in C(s).

## 2. Polynomial, rather than rational, polar subtraction

**Theorem SP.** Every c_j with j<a+1 is constant in C, and
c_(a+1) is nonconstant. In particular the polynomial

    H(T)=sum_(-N<=j<=0) c_j T^(-j) in C[T]

defines a lawful source shear

    x'=x, y'=y-H(x),       inverse (x',y') |-> (x',y'+H(x')),

with v_M(y')>=1. No negative power of x is used in this shear.

Proof. Because x=t^-1,

    dx wedge dy=-sum_j c_j'(s)t^(j-2) dt wedge ds.

Its order is exactly a-1. Hence c_j'=0 for all j<a+1 and
c_(a+1)'!=0. The constants of d/ds on C(s) are exactly C. Removing the
finite nonpositive part uses a polynomial in x and gives the assertion.
The transported pair is P'(x',y')=P(x',y'+H(x')) and similarly Q'; its
Jacobian is still kappa. Thus this step is legal polynomial descent of the
coordinate pole part, not a formal or rational change of the Keller map.

## 3. The whole-plane Jacobian identity removes one further coefficient

**Theorem Z1.** For the SAME polynomial Keller source, c_1=0. Thus the
shear in SP actually gives v_M(y')>=2.

Proof. The polynomial one-form

    alpha=(P/kappa) dQ

extends regularly over Y, since P,Q are functions on the finite
normalization, and d alpha=dx wedge dy on X. The polynomial one-form
lambda=-y dx has the same derivative. Polynomial de Rham exactness of
A2 gives alpha-lambda=dG for some G in C[x,y]. This assertion can be
proved by integrating coefficients and subtracting: it uses the WHOLE
plane, not a punctured rational collar.

In C(s)((t)), take the coefficient of t^-1 dt while holding s fixed.
A regular alpha has no such coefficient. An exact rational differential
dG has none either: differentiating each t^j term gives j t^(j-1), whose
potential t^-1 coefficient is zero. Meanwhile

    lambda=y t^-2 dt

has residue c_1. Hence c_1=0. The argument takes place at the generic
smooth point and requires no global Gorenstein assertion about Y.

This is an actual source-forced coefficient vanishing. It does not say
that every c_j, or every trace-pole coefficient, vanishes.

## 4. One missing prime: one coordinate is already integral

Assume now M is the ONLY missing height-one prime, with no isolated
omissions as in the actual-source interface. At every other height-one
prime of Y, y' is regular because it is a source polynomial on X. SP and
Z1 give regularity at M too. Normality therefore yields

    y' in S,    v_M(y')>=2.                             (4.1)

Thus all traces of powers of y' are in R. This does not require its residue
degree f over the nonproper image to be one.

If f=1, the reviewed CA theorem now needs only ONE remaining trace:

    Tr(x^a) regular at the image of M -> F automorphic. (4.2)

Indeed its pole order would be exactly one if x retained its simple pole.
Regularity eliminates that pole, and both coordinates then lie in S.
The usual finite-etale-plane suffix gives all four inverse identities.

For arbitrary f, use RP with slope 1/a, hence q=a, p=1. Its nonzero
residue minimal polynomial has degree d<=f. At least one of

    Tr(x^a), Tr(x^(2a)), ..., Tr(x^(fa))

has a pole if x does. Regularity of these f traces is therefore sufficient.
This is still a conditional consumer, not a proof of their regularity.
There is no reduction of arbitrary missing-prime configurations to this case.

## 5. Stronger collar information from the published cylinder theorem

The following source application imports the cylinder theorem separately.
Primary published text read: Jelonek--Tibar, Math. Ann. 361 (2015),
1049--1054, Definition 2.1, the extension paragraph, Theorem 2.2 and
Corollary 2.3, DOI 10.1007/s00208-014-1100-0. The publisher's HTML contains
these exact statements. It attributes the underlying surface results to
Gurjar/Miyanishi; no novelty of that geometric input is claimed.

For a normal affine Y containing X=A1_x times A1_y, the projection x
extends to an A1-fibration Y->P1. With only M missing and v_M(x)=-1,
the fibre over infinity is the reduced curve M. Corollary 2.3 makes M an
A1; Theorem 2.2(c) makes Y smooth along this multiplicity-one component.
Together with smooth X, Y is smooth. This application is not the assertion
that all missing primes have residue degree one for pi.

The regular function t=1/x on a neighbourhood of this whole fibre defines
M with multiplicity one. Since Y is affine, a coordinate s on its closed
A1=M lifts to a global regular function. The pair (t,s) is an etale
coordinate pair along M: dt is normal and ds restricts to a nonvanishing
tangent differential. Its formal completion gives compatible expansions
with c_j in C[s]. Equivalently, local etale expansions agree generically,
and their coefficients have no finite pole on M. Normality first makes
t^N y regular near M, so no completion of an infinite ideal is required.

The form omega=dx wedge dy has exactly divisor (a-1)M on smooth Y. Thus
omega/(t^(a-1) dt wedge ds) restricts to a nowhere-zero regular function
on M=A1, hence a nonzero constant. Consequently c_(a+1)' is a nonzero
constant and c_(a+1) is affine linear in s.

**Theorem GSP.** Under these single-missing/simple-pole hypotheses,

    m:=v_M(y') satisfies 2<=m<=a,                       (5.1)

and its leading coefficient c_m is a nonzero constant.

Proof of the upper bound. Every original affine coordinate line is CLOSED
in affine Y. Indeed its map A1->Y is nonconstant; some regular function on
Y restricts to a nonconstant polynomial h on that line. The line ring
C[z] is finite over C[h], hence over the image of O(Y), so this immersion
is finite and therefore closed. It cannot acquire a point on M.

If all c_2,...,c_a were zero, y' would have the form

    y'=t^(a+1)(c_(a+1)(s)+O(t)).

The affine-linear coefficient has a simple zero s0. The residual zero
curve through (0,s0) has points with t!=0, by the local implicit function
theorem. Those points belong to the original coordinate line y'=0 in X.
They would put (0,s0) on its closure in Y, contradicting closedness.
Thus some c_m with 2<=m<=a is nonzero. SP says it is constant, proving
(5.1). In particular a=1 is impossible in this additional source sector.

This is not a bound on the ramification index a, nor proof of the existence
of a simple-pole coordinate. It gives a finite list of transition positions
for a fixed a. The coefficients c_2,...,c_a need not vanish from the argument.

## 6. Controls and exact remaining implication

For a>=2 and 2<=m<=a the chart

    x=t^-1, y=t^m+t^(a+1)s

has dx wedge dy=-t^(a-1)dt wedge ds, c_1=0 and nonzero c_m.
It passes the coefficient tests. It is not asserted to be a Keller source.
The concurrent polynomial control
trace-regularity-51b82ecf-astra/proof.md gives a whole affine normalization
with m=a and a NONCONSTANT interior Jacobian; its nonzero prescribed trace
survives these reductions. This prevents claiming that Z1 or GSP suffices.

Conversely y=t+t^(a+1)s has c_1=1 and passes the local volume-order test,
but cannot satisfy the global polynomial-primitive identity in Section 3.
This separates a genuine whole-plane use of J=kappa from local volume order.

Subtracting t^m to make the next coefficient nonconstant is NOT a legal
source shear: it subtracts x^-m, which is not in C[x]. Such a rational
change must not be relabelled as the SP polynomial shear.

The remaining source tasks are: prove the last trace regularity or a new
independent target-weighted obstruction for this normalized sector; and
handle cases where no simple-pole source coordinate is supplied, along with
multiple missing primes. Neither is proved by this note. The source index,
canonical-class formula and BP22 slack relation do not erase them.

## 7. Review boundary

Fresh review is requested separately for SP, Z1, (4.1)--(4.2), and GSP.
Check differential orders in C(s)((t)), the polynomial nature of H, the
regular target primitive versus polynomial source primitive, the exact
cylinder theorem hypotheses, the global formal collar, and closedness of
source lines. Classical input and its new application are distinct.
No independent review, full repository gate, or Lean build is claimed.
