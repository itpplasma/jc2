# Integral ramification growth and a nonlinear source obstruction

2026-09-16. PROVED below at the author-proof scope; independent review pending.
This is a theorem over every commutative Q-algebra, not a theorem that the
actual H9/H10 systems possess the lattice in its hypothesis. The final
application remains conditional. No project-level evidence promotion.

## 1. Four objects, explicitly separated

In this note R is an arbitrary nonzero commutative Q-algebra. It is NOT
assumed reduced, a domain, or a field. Fix e>=2 and any monic polynomial

    f(s)=s^e+c_(e-1)s^(e-1)+...+c_0 in R[s].

Set A=R[q], N=R[s], with q acting on N as f(s). Monic division gives the
literal free A-basis 1,s,...,s^(e-1). In particular A embeds in N even if R
has nilpotents. N is a specified finite algebra, not an assertion that a
normalization of a nonreduced ring has been constructed.

Let Delta(q) be the resultant Res_s(f(s)-q,f'(s)), divided by its nonzero
rational leading coefficient. It is monic of q-degree e-1. For example
f=s^2 gives Delta=q, and f=s^3 gives Delta=q^2. The resultant determinant
and adjugate give a polynomial Bezout identity for f-q and f' after
inverting Delta. Define

    W=N[Delta(f(s))^-1],     delta=(1/f'(s))*d/ds.

Then f' is a unit in W, delta is a well-defined R-derivation of W, and
delta(q)=1. All divisions other than the displayed localization are by
nonzero rational numbers. Both Delta and Delta(f) are monic, hence
nonzerodivisors, so N embeds in W. Do NOT identify W with N[f'^-1]: the
former can invert additional unramified points above a branch value.

The finite normalization of a genuine field-valued Keller system is a
DIFFERENT object, discussed in 02. The finite raw marked U1 coefficient
module is also DIFFERENT and is not enlarged to W in the application.

For r>=0 put

    L_r=sum_(j=0)^r A*delta^j(N) subset W.

This is an A-MODULE, not a claimed algebra. For kappa in R put D=kappa*delta
and L_r^kappa=sum_(j=0)^r A*D^j(N).

## 2. Exact all-ring growth theorem

For j>=0 and 0<=a<=e-2 define

    theta_(j,a)=delta^j(s^a/f').

**Theorem 1.** There is the following internal direct sum of R-modules:

    L_r = N direct-sum
          sum_(0<=j<r, 0<=a<=e-2) R*theta_(j,a).             (1)

In particular L_r/N is free over R of rank r(e-1). This description and its
specified basis commute with arbitrary base change R->R', including
nilpotent thickenings and collisions of all branch points. Also

    Omega_(N/A)=(N/(f')) ds

is free over R of rank e-1. Hence the exact growth rate equals the rank of
this relative differential module, without reducing its coefficient base.

**Proof.** Polynomial differentiation R[s]->R[s] is surjective because R
contains Q. Thus delta(N)=f'^-1 N and N is contained in delta(N). Divide an
arbitrary polynomial by f', whose leading coefficient is the unit e:

    delta(N)=N+sum_(a=0)^(e-2) R*s^a/f'.

Differentiation of that formula gives the claimed spanning assertion by
induction. Multiplication by q introduces no extra elements: for n in N,

    q*delta^j(n)=delta^j(q*n)-j*delta^(j-1)(n),

and the right side lies in the indicated sum. Equivalently the R-modules
delta^j(N) are nested, so L_r=delta^r(N).

For directness use the injective expansion of W in R((s^-1)). It exists
because Delta(f) has unit leading coefficient. The highest exponent of
s in theta_(j,a) is

    a-e+1-j*e,

with unit rational coefficient

    e^(-j-1) product_(l=0)^(j-1) (a-e+1-l*e).              (2)

This follows by applying the leading part (1/e)s^(1-e)d/ds successively.
These exponents are negative and pairwise distinct as (j,a) varies.
A finite R-linear relation modulo N is therefore impossible: take the
largest exponent with a nonzero coefficient; its multiplier in (2) is a
unit and no other term can cancel it. This works for zero divisors, not
only field coefficients. The differential presentation follows by
differentiating q=f(s), and division by the unit-leading f' gives its
stated free basis. All constructions and the direct-sum basis are literal
polynomial/rational identities with prescribed units, so they commute with
arbitrary base change. QED.

This is an all-e theorem for every monic f, not a table of polynomial models.
It still does NOT assert that every actual generic Keller fibre is a
polynomial line with such a monic presentation.

## 3. Retaining the nonlinear kappa-source

**Theorem 2.** Inside W one has the exact R-module decomposition

    L_r^kappa = N direct-sum
      sum_(0<=j<r, 0<=a<=e-2) (kappa^(j+1))*theta_(j,a).   (3)

Here (kappa^(j+1)) denotes the IDEAL in R, not a free rank-one module.

**Proof.** D^h(N)=kappa^h delta^h(N). Insert (1) for each h. The sum of
ideals (kappa^h) over h>=j+1 is exactly (kappa^(j+1)), proving (3).
Directness is inherited from (1). QED.

The formula recomputes the correct image after every base change. It does
NOT imply that tensoring the image ideals commutes with a nonflat base
change. For R=Q[epsilon]/epsilon^2 and kappa=epsilon, the module (epsilon)
tensored with R/(epsilon) is nonzero, whereas the image ideal after that
base change is zero. A faithful family implementation must keep the maps
and their cokernel presentations rather than tensor an image as if flat.

## 4. Explicit nilpotence forced by any bounded stable lattice

Suppose Lambda is a finitely generated A-submodule of W satisfying

    N subset Lambda,          D(Lambda) subset Lambda.     (4)

Choose M>=0 such that Delta(f)^M Lambda subset N. Such an M exists by the
finite generation in (4), using a common denominator of its generators.

**Theorem 3 (integral source annihilation).** Under (4),

    kappa^(M(e-1)+1)=0 in R.                              (5)

Consequently the derivative saturation L_infinity^kappa is a finite
A-module if and only if kappa is nilpotent. With kappa invertible, there
is no nonzero coefficient algebra satisfying (4).

**Proof, including an explicit functional.** Put r=M(e-1)+1. The leading
Laurent term at infinity of delta^r(s) is

    c_r*s^(1-e*r),
    c_r=e^-r product_(j=0)^(r-1)(1-j*e) in Q^*.            (6)

Define the R-linear functional on W

    ell_M(w)=[s^(1-e)] Delta(f(s))^M*w.                    (7)

It vanishes on Delta(f)^-M N because a polynomial has no coefficient of
negative s-degree. Since Delta(f) is monic of s-degree e(e-1), the highest
exponent in Delta(f)^M delta^r(s) is exactly 1-e. Thus

    ell_M(D^r(s))=c_r*kappa^r.                            (8)

But D^r(s) is in Lambda by (4), so the left side is zero. The scalar c_r is
a unit even over a nonreduced R, proving (5). No passage to a residue field
or radical of an ideal occurred.

Conversely, if kappa^h=0, then D^h=0 on W and L_infinity^kappa is the
finite sum of its first h stages. Each stage is a finite A-module by (3):
N is finite free over A and there are only finitely many additional
R-generators. It is D-stable by construction. This proves the equivalence.
QED.

The functional is zero on every homogeneous correction already in the
bounded lattice, including D^r(h(q)) for h(q) in A. Its source value is a
unit times a POWER of kappa. Replacing this by a linear kappa conclusion
would discard genuine nilpotent possibilities. This is a nonlinear
obstruction compatible in spirit with, but NOT identified with, the
R10 source calibration ideal (lambda^2).

## 5. Exact counterexample to automatic finite stability; repair

For every e>=2 take R=Q, f=s^e and kappa=1. N is finite free of rank e over
A, yet

    delta^r(s^a)=(a/e)(a/e-1)...(a/e-r+1)*s^a*q^-r,

and

    L_r=A*1 direct-sum sum_(a=1)^(e-1) A*s^a*q^-r.        (9)

The saturation is not finite. Thus finite normalization alone does not
produce a stable lattice. This counterexample is an auxiliary finite-cover
model, NOT a polynomial Keller counterexample or an actual H6 corner.

The module saturation is not even an algebra in general. For e=2,
delta(s)^2=1/(4q), but every L_r in (9) has its constant component in A;
therefore that square belongs to no L_r. Any argument replacing a stable
module by an algebra must use a separate construction. Note 03 supplies
such a multiplicative-stabilizer construction when a finite stable module
has actually been obtained; it does not assume it exists.

## 6. Nonreduced collision control and predictions before checking

For R=Q[lambda]/lambda^2 and f=s^3+lambda*s, the integral basis is
1,s,s^2 and q=f(s). Direct calculation predicts

    delta(s)=s/(3q)+(2lambda/9)*s^2/q^2,
    delta(s^2)=2s^2/(3q)+4lambda/(9q).

In L_1/N, with v1=[delta(s)], v2=[delta(s^2)], this gives

    q*v1=(lambda/3)*v2,       q*v2=0.                    (10)

The module remains free of R-rank two, but its q-action retains the
nilpotent off-diagonal entry. Passing to lambda=0 erases real data.

Predictions for the forthcoming exact checker: (1), (2), (6), (8), (9)
and (10) pass rational symbolic calculations; the full R10 double-point
source identity retains ideal (lambda^2); the Astra local source gives
j=-3 rather than the unguarded -4. Passing those finite controls will not
be substituted for the written all-ring proofs.

## 7. Exact boundary of the theorem

This note proves an integral source obstruction IF the full incidence
produces a finite bounded stable lattice in the displayed monic algebra.
It has not constructed that lattice from the literal original polynomial
or U1 marked coefficient modules. Those are not replaced by their fraction
field spans here. The application map and the exact remaining universal
lemma are given separately in 04; H9 and H10 are not claimed proved by
(1)--(10) alone.
