# External record: uniform finite-tail reduction and toric charts in every direction

13 September 2026, 23:25. **AUTHOR PROOF, external (a frontier-model
session run by the controller outside this repository, given the night's
packet and chris 0603411; 473 exact checks in the companion checker,
re-run here: PASS); independent review pending.** Recorded verbatim as an
independent attempt on the same programme. Relation to the repository
lanes, assessed by the controller:

1. **Theorem 1 (high-row normal form)** agrees with the uniform reduction
   of `uniform-chart-reduction-and-n5-witness.md` (G=P_n+sum lambda_j P_j)
   and states it for an arbitrary leading coefficient A(r) with
   d_0=gcd(s, orders of A) and v=s/d_0: deg_w J(F,G)<=s-2 iff
   G=sum c_k H_k over C(r)[w]. It correctly insists that polynomiality and
   descent of the H_k are separate obligations (the d=4 lane proved them
   for the literal chart) and that the lower fractional modes must be
   retained.
2. **Exact cutoff and resonances** (tau_1..tau_(s-1), rows 0..s-2, kernel
   C r^(-h/3) at 3|h) agree with the lane; the new content is the concrete
   all-n consequence at m=2: rows 4..1 force tau_1=tau_2=0, tau_3=ell/r,
   tau_4=3ell+(a ell-kappa/2)/r-ell/r^2 for a single constant ell, with row
   0 the fifth identity. This is the precise uniform target for (2,n): the
   self-tail of an admissible F with its constants c_k cannot realize
   these values (an independent tail can).
3. **Toric charts for alpha>1.** For every primitive direction (rho,sigma)
   the unimodular monomial chart x=t^rho z^a, y=t^sigma z^b is birational
   with monomial Jacobian t^(rho+sigma-1) z^(a+b-1); the pair becomes a
   finite Laurent system, and pole clearing gives the exact weighted
   equation (10) with Euler corrections. This corrects the controller's
   phrase "no birational adapted chart for alpha>1": a torus chart always
   exists; what is not established is that the high-row normal form and
   the residual contradiction transfer to the weighted system (10). It is
   an alternative to the cyclic-cover route being tested in parallel
   (lane L-W: y=t^3 turns the (3,5) chart into a (1,5) chart with
   J=-3kappa w, where Theorem 1's hypothesis holds).
4. **Quantifier guard.** Excluding the degree-sum-minimal counterexample
   at gcd 16 does not by itself give GGV's B>20; the adapter is lane L-K's
   task.
5. Its prior-art pointers (GGV 1406.0886 finite polynomial systems; Lee
   and Li, Magnus revisited IV) are recorded for the literature calibration.

Nothing here excludes a new (m,n) pair or proves the uniform theorem; the
note says so itself. JC2 remains OPEN.

Frozen files: note SHA256 `16b85394b04037c85f5d5e2d1d582fc0495ec0b4d5f269ea9348531a0f53665b`, checker SHA256 `63e8bffb57036f4b92bb532ea7e71750e1b5b4a711c946e49593c48c415bb4d6` (copied verbatim
as `check_external_uniform_finite_tail.py`).

The external text follows unchanged.

---

# Uniform finite-tail reduction and birational charts in every primitive direction

13 September 2026. **AUTHOR PROOF; independent review pending.**
Read against `itpplasma/jc2@0603411ebdca0a15326ee634783a287921b71594`
(`chris`). Original unrestricted JC2, the uniform d=4 inconsistency theorem,
and the unrestricted corner-family inconsistency theorem remain OPEN.
This note supplies exact finite algebra and corrects the proposed absence
of birational charts for alpha>1. It does not promote an earlier proof.

## 1. Exact working packet

TERMINAL: exclude every original polynomial Keller counterexample, with
all four inverse identities in the positive conclusion.

WAVE CLAIM: eliminate the second polynomial's free coefficient functions
uniformly at the d=4 chart, retain all lower fractional modes and their
resonances, bound exactly the required tail, and construct finite
birational toric encodings for arbitrary primitive corner directions.

INPUT: the literal d=4 chart has F,G in C[r,w], with

    s=deg_w F=3m, deg_w G=3n, m>=2,
    F_s=(-lambda)^(3m) r^m, G_(3n)=(-lambda)^(3n) r^n,
    J_(r,w)(F,G)=-kappa*w, lambda*kappa!=0.

The original descent ring and complete polygon bounds are separate inputs.
Neither is dropped after eliminating G. General theorems below need only
the stated coefficient-field and degree assumptions.

PREDICTION BEFORE CHECKS: only s-1 tail coefficients and residual rows are
needed, independent of n. The residual Euler equation has rational kernel
r^(-h/3) when 3 divides h. Any primitive direction admits a unimodular
monomial change; pole clearing changes the equation and must be retained.

FALSIFIERS: omitted lower fractional modes; a dropped resonant r-pole;
a nonnegative row depending on a deeper tail; automatic polynomiality of
a positive part; confusing a torus chart with an affine-plane isomorphism.

NO USE: cusp factorization, unproved infinite-tail vanishing, local-to-global
jet extrapolation, generic coefficient division, a finite list of all
corners, or unproved alpha=1. All tests below are exact controls, not the
proof of the universal statements.

## 2. General high-row normal form

Let K=C(r). Suppose F in K[w] has degree s>0 and leading coefficient
A(r) in K*. Set

    d0=gcd(s, {ord_xi(A): xi in P^1(C)}),  v=s/d0.

If A is constant the gcd is s. Choose B in K with B^d0=A (possible over
C), and define the branch of F^(k/d0) with leading term B^k*w^(v*k).
Let H_k be its polynomial part in w. Every H_k is defined by FINITE
binomial arithmetic in K[w], as specified in section 4.

**Theorem 1.** For G in K[w],

    deg_w J(F,G)<=s-2

if and only if

    G=sum_(k=0)^N c_k H_k, c_k in C.

The sum is finite, its nonzero coefficients are unique, and v*N=deg_w G
when G is nonzero and c_N!=0. For G=0 use the empty sum.

**Proof.** First each H_k has bracket degree at most s-2. This follows
from the finite differentiated binomial congruence in section 4; it does
not assert anything about vanishing of a complete negative tail.

For the converse, let b(r)w^j be the leading term of G, j>=0. The
coefficient of w^(s+j-1), which is above s-2, must vanish:

    j*A'*b-s*A*b'=0.                                      (1)

Thus b^s/A^j has derivative zero and is a nonzero complex constant.
For b rational, s divides j*ord_xi(A) at every place. This is equivalent
to v dividing j, by the definition of d0. Conversely if j=v*k, every
solution of (1) is b=c*B^k. Subtract c*H_k from G. This strictly lowers
its w-degree and preserves the high-row condition. Finite induction
terminates. Distinct H_k have distinct w-degrees, proving uniqueness.
This proof includes zero modes, repeated roots, rational coefficients
and every integration constant. QED.

For the d=4 chart, A=(-lambda)^(3m)r^m, so d0=m and v=3. The theorem
therefore gives the exact ALL-m,n normal form

    G=sum_(k=0)^n c_k [F^(k/m)]_+, c_n=1.                 (2)

Terms k divisible by m are polynomial compositions in F and can be
removed by a target shear. **Other lower modes must remain.** They are
kernels of successive high-row operators, not generally of J(F,-).
Consequently the proposed problem is about F PLUS finitely many constants,
not merely the top term F^(n/m).

There is no implicit assertion that each H_k, or their combination,
belongs to C[r,w] or to the original descent ring. Those exact tests
remain mandatory. For example F=r^2*w^6+w+1 has a positive part
[F^(5/2)]_+ containing a coefficient with an r-pole.

## 3. Exactly s-1 residual rows; every resonance is visible

Write the finite needed negative part of the sum in (2) as

    T=sum_(h=1)^(s-1) tau_h(r)*w^(-h).

No coefficient beyond this cutoff is required. Define F_i=[w^i]F.
The full nonnegative bracket is exactly

    [w^j]J(F,G)
      =sum_(i=j+2)^s ((i-j-1)*F_i'*tau_(i-j-1)
                     +i*F_i*tau_(i-j-1)'),
                  0<=j<=s-2.                            (3)

All rows j>=s-1 vanish by Theorem 1. Formula (3) is obtained by the
finite congruence of section 4 and direct differentiation: a missing term
w^(-h), h>=s, could contribute only powers <=s-h-1<0. Thus it is
mathematically incapable of changing any retained polynomial row.

The exact d=4 residual equations are (3) plus kappa*[j=1]=0. There are
**3m-1 rational-coefficient identities in r, independently of n**,
which become polynomial identities after clearing the explicit denominators.
Their values are already polynomial when the candidate G is polynomial. Their coefficient
sizes and the number of constants still grow with n; this is not a
bounded-complexity or degree-independent decision procedure.

For h=s-j-1 the last summand is

    (-lambda)^(3m)*m*r^(m-1)*(3r*d/dr+h)tau_h.            (4)

On Laurent monomials r^ell the eigenvalue is 3ell+h. A rational solution
of the homogeneous equation is zero unless 3 divides h; in that case
its full rational kernel is C*r^(-h/3). Hence the possible kernel
constants occur at h=3,6,...,3m-3. In particular the m=2 resonance is
r^(-1), not a polynomial kernel that can be discarded. Inhomogeneous
compatibility conditions are retained; invertibility is not asserted
at resonance.

For a general leading A, replace (4) by

    s*A*d/dr+h*A'.                                      (5)

Its rational homogeneous solutions are multiples of A^(-h/s), when
that power is rational. This ties every resonance to the actual divisor
multiplicities of A, including all distinct roots, rather than pretending
that every corner has the same monomial Euler operator.

### Concrete all-n consequence when m=2

Normalize lambda=1 and use the retained literal F parametrization, so

    F_6=r^2, F_5=-6r^3-2a*r^2+2r.

Rows 4,3,2,1 force, for a single constant ell,

    tau_1=tau_2=0, tau_3=ell/r,
    tau_4=3ell+(a*ell-kappa/2)/r-ell/r^2.                 (6)

These formulas hold for every n, with tau coming from ALL the modes in
(2), not just its leading mode. Row 0 is the fifth residual identity;
it is not declared unnecessary for the general theorem. Formula (6)
follows by applying (4) successively; its scalar row is replayed directly
by the checker. What remains is to show that the SELF-TAIL coefficients
of an admissible F and constants c_k cannot realize the required values.
An arbitrary Laurent tail can do so; substituting an independent tail
would discard the nonlinear self-tail condition.

The precise uniform no-solution target is therefore:

    F has its original finite support and every descent condition;
    G=sum c_k H_k has its original support and every descent condition;
    tau_h are the finite root coefficients of THAT SAME F and c_k;
    all equations (3) hold with kappa!=0.

Prove that system empty, or give a genuine lower-degree Keller reduction.
No emptiness claim is made in this note.

## 4. Finite binomial implementation, not an infinite-tail argument

Set z=1/w and write F=A*w^s*U(z), U(0)=1. For q=k/d0 the coefficients
b_j of the unique finite unit power U(z)^q modulo z^(L+1) satisfy

    b_0=1,
    j*b_j=sum_(i=1)^min(s,j) (((q+1)*i-j)*u_i*b_(j-i)),    (7)
    U(z)=1+sum_(i=1)^s u_i*z^i.

This comes from U*b'=q*U'*b and divides only by the positive integer j.
It is equally the unique solution of b^d0=U^k in the finite nilpotent
quotient. Put S_L=B^k*w^(v*k)*sum_(j=0)^L b_j*w^(-j).
Then S_L^d0-F^k has w-degree at most s*k-L-1. Applying J(F,-) and
using d0*S_L^(d0-1)*J(F,S_L)=J(F,S_L^d0-F^k) gives

    deg_w J(F,S_L)<=s+v*k-L-2.

Thus choosing L=v*k gives degree <=s-2. Choosing

    L=v*k+s-1

makes that bracket have degree <=-1. The latter is exactly the positive
part plus the coefficients h=1,...,s-1 in (3). Differentiation loses at
most one degree; no infinite list of unexamined coefficients is used.
The implementation uses (7) over QQ(r) and verifies (3) independently by
ordinary polynomial differentiation. It handles nonmonomial A=B^d0 too.

## 5. Alpha>1 does not mean there is no birational chart or finite system

A root-coordinate map (x,y)->(D(x,y),1/y) may have degree alpha>1.
That is NOT a nonexistence theorem for all birational adapted charts.

**Theorem 2 (explicit toric encoding).** For every primitive integer
direction (rho,sigma), choose integers a,b with rho*b-sigma*a=1. Put

    x=t^rho*z^a, y=t^sigma*z^b,
    t=x^b*y^(-a), z=x^(-sigma)*y^rho.                     (8)

These are inverse maps of tori and identify the ORIGINAL rational
function fields; no finite cover or alpha=1 hypothesis is needed.
Their Jacobian is

    J_(t,z)(x,y)=t^(rho+sigma-1)*z^(a+b-1).               (9)

An original exponent (i,j) maps to (k,l)=(rho*i+sigma*j,a*i+b*j).
Conversely i=b*k-sigma*l, j=-a*k+rho*l. Thus original polynomial
descent of a finite Laurent polynomial is EXACTLY the condition that
every retained exponent has both inverse exponents nonnegative. A
specified original Newton polygon adds its finitely many exact support
inequalities. A face normal to (rho,sigma) is a single t-row, with all
its root multiplicities retained in its z-polynomial. Everything here
is elementary unimodular monomial arithmetic. QED.

For example (rho,sigma)=(-5,2) admits a=2,b=-1:

    x=t^(-5)z^2, y=t^2/z,
    t=1/(x*y^2), z=1/(x^2*y^5), J=t^(-4).

This is birational although a chosen polynomial root-coordinate map in
that geometry can have degree >1. The map is a torus isomorphism, NOT a
polynomial automorphism of the affine plane, and no degree descent follows.

### Pole clearing: retain the exact replacement equation

The transformed P,Q are finite Laurent polynomials, not automatically
ordinary polynomials in t,z. Choose nonnegative A,B,C,D clearing their
poles, and write

    P=t^(-A)z^(-B)U, Q=t^(-C)z^(-D)V, U,V in C[t,z].

Then J_xy(P,Q)=kappa is EXACTLY

    tz J(U,V)-D*t*U_t*V-A*z*U*V_z
       +C*z*U_z*V+B*t*U*V_t+(AD-BC)*U*V
      =kappa*t^(A+C+rho+sigma)*z^(B+D+a+b).              (10)

Increase clearing exponents if needed so the right side is polynomial.
The shifted inverse-exponent conditions from (8) enforce original
descent. With fixed original supports (10) is a FINITE polynomial
coefficient system. It includes every mixed and resonant row.

Thus the statement "alpha>1 gives no polynomial descent and no finite
row system" is false. What is not established is the stronger claim
that these finite WEIGHTED systems all admit the simple d=4 residual
contradiction. Removing the Euler corrections in (10) would be an error.
The high-row theorem of section 2 transfers only when its actual
polynomial and degree hypotheses hold; it is not silently applied to
(10) after erasing the correction terms.

## 6. Logical scope and prior art

At the fetched chris head 0603411, the (2,3) certificate is present;
its note explicitly still labels (2,5) and (2,7) residual consistency
OPEN. A user-reported later certificate must be read at its committed
revision before it is an input. The certificate's final equation
3*T*T'=z uses a NONZERO CONSTANT z, not an independent variable. If the
right side were the variable r, T=r/sqrt(3) would solve it. Likewise
an arbitrary product U*V'=constant can have solutions; the same-factor
and degree conditions are essential.

A statement excluding only a DEGREE-SUM-minimal counterexample in the
d=4 chart does not, by logic alone, prove GGV's B>20, where B minimizes
the DEGREE GCD over all counterexamples. The B>20 conclusion needs the
front-end and residual hypotheses for a gcd-minimal B=16 representative,
or a proof that the intervening degree reductions preserve the necessary
minimality/degree-gcd properties. Do not drop this quantifier adapter.

This wave rederives classical fractional-power and unimodular-coordinate
algebra as an explicit finite interface. No historical novelty is claimed.
Primary sources read in this wave:

- J. A. Guccione, J. J. Guccione, C. Valqui, *On the shape of possible
  counterexamples to the Jacobian Conjecture*, arXiv:1401.1784v3 (2016),
  Introduction (definition of B and discussion of its corner method),
  Section 1 (primitive directions, weighted supports and the bracket
  chain rule), and the referenced corner statements. Primary HTML:
  https://arxiv.org/html/1401.1784v3
- The same authors, *A system of polynomial equations related to the
  Jacobian Conjecture*, arXiv:1406.0886. Primary HTML:
  https://arxiv.org/html/1406.0886 . Finite polynomial-system formulations
  are prior art, not a claim of novelty here.
- K. Lee and L. Li, *Magnus' formula revisited, IV*, arXiv:2408.01279.
  Primary HTML: https://arxiv.org/html/2408.01279 . Fractional-power
  expansions and polynomial-part/remainder methods are prior art.

Repository provenance, pinned at chris 0603411:

- `chart-polygon-consequences.md`: literal degree/leading-form/descent input;
- `chart-system-two-three-certificate.md`: (2,3) mechanism and higher-mode
  parametrizations, including the nonzero-constant terminal equation;
- `solve_chart_system_two_three.py`: retained independent-template formulas;
- `ggv-literal-chart-corner-theorem.md`: existing corner adapter;
- `AGENTS.md`: exact scope, no erased modes, low-churn review discipline.

Run `python check_uniform_finite_tail.py` from any directory. In-session
execution: **473 exact checks passed**, including nonmonomial leading
coefficients, genuine r-poles in positive parts, lower nonkernel modes,
resonant Laurent kernels, finite cutoff, completion-control determinant
and failed descent, primitive direction inverses, both-axis pole clearing,
and the m=2 scalar-row formula. This is not independent review or a
machine proof of either universal theorem, and proves no new excluded
(m,n) pair. These are review-pending deliverables, not a promotion of the
authoritative repository proof graph. The durable outputs are the all-m bounded residual interface
and the explicit arbitrary-direction finite chart construction.
