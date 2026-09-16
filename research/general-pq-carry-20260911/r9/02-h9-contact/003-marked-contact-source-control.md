# R9-02: a descended contact lift exposes the indispensable source rows

15 September 2026. AUTHOR PROOF, unreviewed, of the explicit control and
its identities. NOT a Keller counterexample. The universal terminal claim
remains OPEN. Same base and worker branch as 002-adapter-transport.md.

## Working packet

TERMINAL CLAIM: actual positive-defect marked contact exclusion or the
required H10 collapse exit. We now test the proposed support-image shortcut.
ESTABLISHED: the complete coefficient image and all-row ideal equivalence
proved in 002; all calculations below are reconstructed from the displayed
source polynomials, not imported from unregistered contact tables.
FIRST GAP: exclude all other completions using the complete Jacobian ideal.
The displayed completion satisfies the explicit source/endpoint/contact marks
listed below but FAILS that ideal in two exact chart rows.
FALSIFIER: one of the displayed face, support or Jacobian identities fails;
or either quadratic root makes the source vanish.
FORBIDDEN: call this a Keller pair, claim it satisfies unstated GGV marks,
or treat a contact-source leading row as the whole Jacobian.
CHECK: `check_003_marked_contact_control.py`, 35 exact checks PASS;
all predictions held. No Groebner calculation or numeric root choice.

## 1. Exact contact over both coefficient roots

Let beta be either root of

    54*beta^2-36*beta+5=0.

Put

    c=4/3, d=2/9+4*beta/3, e=4*beta/9-4/81,
    h(z)=z^9+z^5+beta*z,
    k(z)=z^12+c*z^8+d*z^4+e.                            (1)

Then

    4*h'*k-3*h*k'=4*beta*e != 0.                       (2)

Proof: expand the left side. The positive-degree coefficients reduce to
zero modulo the stated quadratic; its constant is 4*beta*e. The quadratic
has no common root with beta*e, so neither branch is dropped. Equivalently,
its two roots are (6+sqrt(6))/18 and (6-sqrt(6))/18. QED.

The contact data are m=3,n=4,E=3,D=1. The scalar Lambda is one. Applying
the independently proved degree comparison (002, section 4), or expanding
(1) directly, gives

    B(z)=k(z)^3-h(z)^4,
    deg B=16,       lc B=beta*e/5.                      (3)

All its powers are multiples of four. The source coefficient is nonzero
on both coefficient strata, not only at a generic specialization.

## 2. Polynomial source lift, not merely a formal or Laurent contact

In the ORIGINAL polynomial ring let

    q=x*y^4-1,
    P=x^3*q^9+x^2*y*q^5+beta*x*y^2*q,
    Q=x^4*q^12+c*x^3*y*q^8+d*x^2*y^2*q^4+e*x*y^3.      (4)

The complete composite source map is

    x=1+t^16+z*t^11,       y=t^-4.                      (5)

It is the translated rho=4,h=1 chart followed by the actual-form adapter
`u=1+z*t^-5`, `t_old=t^4`; thus R=11,H=4,R-H=7=(m+n)D.
The starting root multiplicity is E=3, its W is 4 and source parameter
k_start=3, so the tested positive defect is 3*3-4=5.
The normal has b/a=4/5; this is an entered-contact control, not a proof
of the separate low-slope entry statement.

The source polynomials (4) satisfy ALL of the following explicit marks:

- the full rectangles `0<=i<=4r`, `0<=j<=12r`, for r=3,4;
- starting weights `4i-j<=4r`, with the entire weight-4r face
  `[x*(x*y^4-1)^3]^r`;
- the entire highest-y coefficients `x^12` for P at y^36 and `x^16`
  for Q at y^48, with no other term in either highest-y face;
- the strict successor `j-2i<=4r`, equality only at (4r,12r);
- exact polynomial descent through (5), including its full inverse
  binomial coefficient equations, not only the deck congruence.

These assertions follow term by term from (4). For instance a term
`x^i*y^j*q^a` has starting weight 4i-j, and its highest-y monomial is
`x^(i+a)*y^(j+4a)`. The checker enumerates every source monomial rather
than checking just the distinguished vertices. No claim is made that an
arbitrary additional, unstated GGV successor condition has been checked.

Under (5),

    q=z*t^-5+t^-16,
    P=h(z)*t^3+strictly lower radial rows,
    Q=k(z)*t^4+strictly lower radial rows.                (6)

Indeed x has unique top t^16, y=t^-4 and q has top z*t^-5. The three
P terms have top radial degree 3 and exactly the three coefficients of h;
the four Q terms have degree 4 and exactly the four coefficients of k.
All other terms are strictly lower. Therefore the COMPLETE polynomial
Delta=Q^3-P^4 has the full forced contact row t^12*B(z), not just an
arbitrarily prescribed local jet. Its whole y^144 face cancels by the
same scalar Lambda=1, as required by 002, section 1.

Thus cancellation of the global upper face plus the explicitly stated
rectangle/successor/descent marks does NOT exclude the selected contact
jet. This is a negative result for that inference, not for H9.

For a still simpler linear-image witness, the single polynomial

    D_star=x*y*[x*q^3]^5*q=x^6*y*q^16                  (7)

has terminal leading monomial z^16*t^12, lies below the cancelled upper
face and satisfies the strict defect successor bound. Multiplication by
beta*e/5 gives the exact leading coefficient (3). The stronger witness
(4) already realizes the entire nonlinear binomial defect.

## 3. The full source: exactly where the candidate fails

Direct differentiation of (4) gives the COMPLETE identity

    J_(x,y)(P,Q)=-beta*e*x*y^4.                         (8)

Here is a compact independent way to verify it, avoiding an assumed
contact-factorization oracle. Regard q,y as independent, set
`x=(q+1)/y^4` in (4), differentiate there, and use
`det D(q,y)/D(x,y)=y^4`. After reduction modulo the quadratic, this is

    y^4*(P_q*Q_y-P_y*Q_q)=-beta*e*(q+1),

which is (8). It is not a nonzero constant; it vanishes on x=0 and y=0.
Set kappa=-beta*e. Its exact source residual is

    J(P,Q)-kappa=kappa*(x*y^4-1)=kappa*q.                (9)

The determinant of (5) is -4*t^6. Combining it with the independently
computed (8) gives

    J_(z,t)(P_tilde,Q_tilde)
       =4*beta*e*(t^6+z*t+t^-10).                      (10)

The first term is precisely the required contact source from (2).
The other TWO terms are nonzero, with radial exponents 1 and -10.
The positive and negative missing rows are both explicit. Their inverse
under (5) recovers (9), by the all-row coefficient-ideal equivalence of 002.
Dropping either or treating the first source row as the full equation
would certify a false Keller pair.

## 4. A restricted repair is impossible, but the general repair is not settled

Even allowing arbitrary f(y),g(y), the pair
`P+f(y), Q+g(y)` cannot have constant nonzero Jacobian.
Its Jacobian is (8)+g'(y)P_x-f'(y)Q_x. In x, the derivatives have degrees
11 and 15 respectively, with nonzero coefficients over C[y], whereas (8)
has degree one. Therefore the x^15 coefficient forces f'=0; then x^11
forces g'=0, leaving (8). Constants do not change it. The argument works
on both beta roots. This rules out only this additive one-variable repair;
it does not rule out general coupled lower-row corrections.

## Consequence for the lane

The support-only exclusion suggested in the anchor's primary strategy
fails at these explicitly reconstructed marked endpoints, even for a pair
of descended polynomials and its actual nonlinear Delta. The appropriate
continuation is fallback B: impose the FULL source ideal, preserving all
coefficients in (10) and their analogues for arbitrary completions.
An inequality derived solely from the selected defect and those source
support marks cannot finish the lane.

## First gap

For the actual unknown pair, prove that all coupled lower-row changes
allowed by the marked source image cannot remove every nonconstant
Jacobian coefficient while retaining the terminal contact. This control
identifies exact offending rows for one full lift; it does not prove that
the same rows are forced for every lift, nor supply the universal H10 exit.
The complementary valuation/deck calculation is continued separately.

## Controls and provenance

Everything in (1)--(10) is reconstructed here from explicit polynomials
and the fixed quadratic. The independent q,y Jacobian calculation is
separate from the angular-contact oracle. Both roots, lower positive and
negative source rows, full source supports and exact inverse substitution
are retained. The checker includes the simpler supported defect as a
second image oracle. This is a new full-source-polynomial non-Keller
control, not a reclassification of the existing near-Keller, completion,
finite-prefix, composition or Abhyankar controls. None of those is made
a true source pair by suppressing its failed hypothesis.
No independent reviewer or repository-wide integration gate is claimed.
