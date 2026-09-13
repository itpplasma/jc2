# Two-ended dictionary and the assembled global budget

13 September 2026. **PROVED HERE at its bounded scope: Astra one-shot,
self-audited; independent Sol audit PASS (lane R6, fresh oracle, recorded
in `chris-wave-independent-reviews-20260913.md`), conditional on the
AUTHOR PROOF normalization-budget and Picard inputs.** Outcome of worker packet MC-3: the
dictionary between the source-chart data of an x=0 escaping divisor and the
boundary-budget data of the finite normalization is complete at the stated
scopes, the budget, Hurwitz and Picard identities assemble consistently for
the cubic model and both g=2, Delta=2 types, and NO contradiction follows.
The two failure points of the contradiction proposed in the packet are
named: f*M>=2 does not give f>=2 (the corrected residue dictionary is
delta_i=(p/g)*m_i, f_i*m_i=ell_i, M_i=(d/g)*m_i, so ell=1 forces f=1), and
extra finite-Q ramification cannot be deleted to obtain mu<=p+2. Durable
content: the exact target ramification rho=e+ord_t(partial_s y)>=e-h+1>=2
at x=0 escaping divisors; stratum-wise lower bounds on mu (cubic 3, Type I
a=0 3, Type I a!=0 6, Type II 6 or 9 according to eta=e12-4c(a3*c+d0));
N_int=0 under pure leading x edges and N_opp<=alpha*d-1; the H=deg gcd(f',g')
correction of ramification-two lines without assuming finiteness of the
two-chart surface. Original unrestricted JC2 remains OPEN.

Frozen member SHA256: dictionary `bee4c899c8d52e26b158d1ec6bc93640e229f5a05cc1712541073ea6304e33e9`, assembled identities `9c6b1659588a705bf467611c11b855ed8e1a7d6dbf8235e928676d4a51c210f6`.
Companion checker: `check_two_ended_dictionary.py` (74 exact equalities and
feasibility witnesses; arithmetic only, not realizability).

Final candidate, developed incrementally from 2026-09-13 17:38 UTC.
Frozen repository base: branch `chris`, commit
`b48be233c12c782a7749afa31aa955003c475d46` (packet cites older `2aecffc`).
All repository material is read-only. No delegation and no web access.

## Working packet (DISCOVER, followed by FALSIFY)

**TERMINAL CLAIM:** Original unrestricted plane JC2 over C, requiring all four
polynomial inverse identities, or an exact genuine plane Keller counterexample.
This bounded lane only seeks a dictionary and necessary global constraints.

**ESTABLISHED (source audit completed):** The packet's normalization budget,
generic-fibre Hurwitz and Picard-rank identities, source escaping-place degree
and valuation budgets, and Nguyen's degree divisibility as quoted locally.
Global AUTHOR PROOF inputs remain AUTHOR PROOF inputs, not newly proved results.

**FIRST GAP:** Identify divisorial target ramification from the escaping branch
and its first coefficient depending on the generic target value; retain all
residue-field degrees and target parametrization nonprimitivity indices.

**FALSIFIER:** The triangular automorphism and P=xy must satisfy the applicable
identities. Composition controls of Jacobian zero must never be excluded by a
step that does not use the constant nonzero Jacobian.

**FORBIDDEN INFERENCES:** No identification of affine Kummer Y=0 with boundary;
no unproved N=X; no primitive Nguyen parametrization assumption; no transverse
regularity inferred from a budget; no JC2 promotion from degree bounds.

**CHECK:** Exact valuation/differential proof, assembled cubic and g=2,
Delta=2 Type I/II identities, independent symbolic oracle, frozen SHA256.

## Prediction recorded before computation

The cubic model under N=X should give a consistent system, including
mu=3+H. Any additional constraint could involve interior boundary lines or
residue-degree divisibility, but the suggested universal upper bound mu<=p+2
must be derived and checked rather than assumed. The product constraint
f_j M_i=(d/g) ell_E does not by itself give the same lower bound for f_j.

## Source audit and derivation

The source dictionary and stronger bounds are proved below. Sections 3-4
retain the predictions made before computation; sections 5-7 give the final
proofs. The assembled global consequences are in assembled-identities.md.

## 1. First proved dictionary (2026-09-13 17:41 UTC)

Use `rho_E` for target divisorial ramification, reserving `e_E` for
`v_E(x)`; use `n=p/g` and `d=gcd(p,q)`. Normalize every valuation on the
ORIGINAL field C(x,y) to value group Z.

After an unramified residue extension one may choose `x=t^e` and write
`y=sum_{m>=-h} c_m(s)t^m`. Let `m_*` be the first exponent with
`partial_s c_m != 0`, differentiating with t fixed. Then

    rho_E = e + m_* = e + ord_t(partial_s y),
    rho_E >= e-h >= 1.

The coefficient field constants of partial_s are C. This formula does
not assert that all pole coefficients are constant. It follows by comparing
`dP wedge dQ = kappa dx wedge dy` at the DVR: the target form has order
`rho_E-1`, whereas the source form has order `e-1+m_*`.
The nonzero constant Jacobian is essential at this equality.

The field tower gives, independently of ramification,

    f_E delta_i = [F_E:C(s)] = n ell_E.

Define M_i INTRINSICALLY by `delta_i=M_i p/d` on the normalization of D_i.
Nguyen's QUOTED/CHECKED degree ratio makes M_i a positive integer. Then

    f_E M_i = (d/g) ell_E.

Important terminology repair: M_i is the common degree multiplier of the
NORMALIZED target component's two coordinate polynomials. If a chosen
Nguyen parametrization has covering degree c_i onto that normalization,
its displayed degree multiplier is c_i M_i, not M_i. The dictionary must
not silently identify these two numbers.

The finite active contact holds already in C(s,q0)=C(D_i), not only in
F_E. Applying its denominator argument there strengthens the tower to

    delta_i = n m_i,   M_i=(d/g)m_i,   f_E m_i=ell_E,
    m_i a positive integer dividing ell_E.

Thus ell_E=1 forces f_E=1 and M_i=d/g. In particular f_E M_i>=2
NEVER by itself forces f_E>=2. Multiple source divisors may have the
same target image; then the same m_i must be used for all of them.

## 2. Opposite-end version

For `x=t^(-a)`, `y=sum_{m>=b} c_m(s)t^m`, a,b>0, put
`m_*=ord_t(partial_s y)`. At an actual finite-target boundary divisor,

    rho_E=m_*-a >= 1,
    f_E delta_i=[F_E:C(s)],
    delta_i=M_i p/d,
    [F_E:C(s)]=(p/d)*ell_opp,   f_E*M_i=ell_opp in Z_(>0).

Equivalently, in the primitive original completion with y=t^b, write
x=sum a_m(s)t^m and let ell_* be the first exponent with partial_s a_m
nonzero. Then rho_E=b+ell_*. Finite Q requires b+ell_*>0; zero gives
a forbidden logarithmic residue, and a negative value gives a Q pole.

A term m_*=a would produce a nonzero logarithmic derivative residue and
is impossible under the Keller identity. A value m_*<a makes Q polar,
so that place belongs to B_inf, not the finite normalization boundary.
There is no established p/g denominator at this opposite valuation.

In a first-bounded chart `y=t^b`, `x=c(t)+t^ell Z` with nonconstant
residue A(Z) of P, the chart determinant has order b+ell-1. If its
valuation restricts to k times the primitive original valuation, then

    k rho_E=b+ell,
    deg A = [C(Z):F_E] f_E delta_i.

Keep both the transverse index k and the residue covering degree. For a
primitive chart with residue field C(Z), k=1 and rho_E=b+ell. Whole-chart
regularity does not by itself assert these primitivity conditions.

## 3. Source-profile prediction for the next exact calculation

The full g=2, Delta=2 root forms should determine more than the coarse
source budgets. In Type I the strata a=0 and a!=0 are expected to have
one escaping divisor with respective (e,h,ell)=(2,1,2) and (4,2,1).
In Type II the simple level 4c should give (3,2,1); the double level c
must retain its own splitting coefficient. Ramification will be computed
from the ORIGINAL two-form, not guessed from these valuation pairs.

The general Hurwitz identity contains extra positive finite ramification
from every additional boundary divisor. Consequently the packet's proposed
mu<=p+2 is conditional on the absence of those terms; it is not available
in the general interior/opposite case.

## 4. Refined prediction before the symbolic oracle

Full source substitutions predict the following EXACT profiles, with no
claim that any of them is realized by a polynomial Keller counterexample.
Write n=p/2 in the active-gcd-two rows.

| Model / coefficient stratum | (v(x),-v(y),ell) at x=0 | target rho | residue degree over C(P) |
| --- | --- | --- | --- |
| Triple cubic g=1 | (2,1,1) | 2 | p |
| Type I, a=0 | (2,1,2) | 2 | p |
| Type I, a!=0 | (4,2,1) | 5 | p/2 |
| Type II, simple level 4c | (3,2,1) | 3 | p/2 |
| Type II, double level c, eta=0 | (3,2,2) | 2 | p |
| Type II, double level c, eta!=0 | (6,4,1) | 5 | p/2 |

Here `eta=e12-4c(a3*c+d0)`, with a3,d0,e12 exactly the coefficients
in `g2-delta2-higher-root-reduction.md`, sections 6 and 2.
All displayed source divisors are predicted to have f=1. For ell=1 this
is the finite-contact tower; for ell=2 a separate reduced-critical-divisor
argument is required and will be proved, rather than assuming primitive
parametrization. The resulting x=0 contributions sum rho*f are respectively
2, 2, 5, 5, 8 (combining both Type II levels).

For Type I a!=0, put a=-lambda^2, w=t^2,
r=lambda/t-d0+t*z. Then x=c*t^4+lambda*t^5-d0*t^6+z*t^7,
y=t^(-2). Direct prediction: R|_(t=0)=2lambda*z+A*c+b and
J_(t,z)(x,y)=2t^4, hence rho=5.

For Type II use the original birational coordinates t=x*y,
u=x^2*y^3, so x=t^3/u, y=u/t^2 and dx wedge dy=dt wedge du/u.
Then R=t^(-2)C0(u)+t^(-1)C1(u)+C2(u)+O(t), with

    C0=u*(u-c)^2*(u-4c),
    C1=2u*(u-3c)*(a3*u+d0)+e12*u,
    C2=(a3*u+d0)^2+2u*(u-3c)*b1+e00+e23*u.

At u=4c, translating u by a constant multiple of t and then by t^2*z
gives a linear R residue and two-form order 2. At u=c and eta=0,
u=c+t*z gives a quadratic residue and two-form order 1. At eta!=0,
t=tau^2, u=c+lambda*tau+beta*tau^2+z*tau^3 with
lambda^2=eta/(3c) and the uniquely cancelling constant beta gives a
linear residue and two-form order 4. Every omitted term is regular and
cannot change these leading coefficients.

## 5. FALSIFY pass: strengthen the general bound, and remove chart covers

The generic lower bound in section 1 can be strengthened under the actual
source hypotheses. Since P(0,y) is nonconstant, some zero-x monomial has
strictly negative valuation at every escaping place. In x=t^e coordinates
the lowest-order equation for the nonzero leading coefficient c_(-h) is a
NONZERO polynomial over C, independent of s. Thus c_(-h) is constant,
m_*>-h, and

    rho_E >= e-h+1 >= 2.

This uses nonconstancy of P(0,y) as well as the nonzero constant Jacobian.
It deliberately does not assert constancy of the entire pole part. The
rational example P=x*y^2, Q=-1/y has J=1 and unramified escaping boundary;
P(0,y) is constant there, so it is an exact test of the missing hypothesis.

To avoid even a temporary ambiguity about the degree-two source charts,
the nonzero-pole profiles have birational charts in the original field.

Type I, a!=0: set v=1/(r+d0), w=v^2*(-a+z*v^2). Then

    dx wedge dy=v^4*(-a+z*v^2) dv wedge dz,
    R|_(v=0)=-z/a+A*c+b.

Type II, eta!=0: set sigma=u-c, t=sigma^2*(K+L*sigma+z*sigma^2),
where K=3c/eta and L=(2c-K*C1'(c))/(c*eta). Then

    dx wedge dy=-sigma^4/(c+sigma) d sigma wedge dz,
    d(R|_(sigma=0))/dz=(c*eta)/K^2 != 0.

These substitutions are birational because v or sigma and the new z are
rational functions of the original coordinates. Localize only at the
explicit factors with nonzero constant term. They give normal affine
charts containing the WHOLE line v=0 or sigma=0. Both x and R are regular,
so integrality puts P,Q in those chart rings. The determinant is a unit
away from that line and its restriction P is nonconstant. Quasi-finiteness
and the actual normalization therefore embed the charts openly in X.
There is no source/Keller-sheet cover identification in these profiles.

Next oracle prediction: these two birational substitutions reproduce rho=5,
and the rational P=x*y^2, Q=-1/y control has rho=1 as just explained.

## 6. Completed proofs of the profile and residue assertions

### 6.1 The charts classify actual original boundary divisors

**PROVED HERE, using the reviewed source-integrality inputs.** For any
valuation with v(x)>0 and v(P)=0 whose residue P is transcendental, the two
integrality directions imply that R is finite and its residue is
transcendental. Indeed if res R were constant, integrality of P over
C[x,R] would make res P algebraic over C. Conversely a place with x=0,
transcendental finite res R has finite P,Q, and integrality of R over
C[x,P] forces res P nonconstant. Thus the escaping divisors can be found
on the ORIGINAL finite source projection (x,R), without replacing its
field by an auxiliary root field.

The charts above are birational, after using section 5's replacements.
In the regular cases use (r,w) for Type I, and (t,z) with
u=4c+shift*t+t^2*z or u=c+t*z for Type II. Every inverted factor has
nonzero constant restriction to the added line. Their residue fields are
therefore C(z), or C(r), in the original function field. Their two-forms
have the orders computed above, so their target ramification indices are
exactly the displayed values. Integrality makes the actual P,Q regular
on each entire chart, not merely on a selected series. Since the line
maps finitely to the P-line, its image in the finite boundary is also
closed; it therefore covers that entire boundary component.

For the generic R fibre, the finite x=0 line contributes ell0 points.
Type I has ell0=2. When a=0 its escaping line has (v(x),degree(res R))
=(2,2); when a!=0 it has (4,1). In both cases the total is 2+4=6,
the degree of x on that fibre. Type II has ell0=1; the simple level
contributes (3,1), and the double level contributes (3,2) or (6,1).
The total is 1+3+6=10. These account for every x=0 place; no further
escaping divisor is omitted. This is a divisor-degree argument, not a
geometric-irreducibility assumption about the R fibre.

For actual P, Type I a=0 has residue degree p, since its actual transform
is monic of degree p in r. When a!=0, its unique escaping divisor and
sum e*ell=4 force ell=1. In Type II the first source row of P is
`t^(-p) C0(u)^(p/2)`. At the simple-level chart, z enters with t^2;
the highest residue term is `(36c^3)^(p/2) z^(p/2)`. Later source rows
cannot reach that z degree at order zero. At the double-level regular
chart, z enters with t; the highest residue term is
`(-3c^2)^(p/2) z^p`, again unaltered by later rows. This proves the
ell values 1 and 2, respectively. In the ramified double case the
source budget `3 ell_simple+6 ell_double=9`, with both ell positive,
forces both to be 1. The Q residue degrees follow by Nguyen's ratio,
retaining its normalized-component multiplier.

The normalized source valuations, all residue degrees, and target
ramification indices in section 4 are consequently PROVED HERE at the
stated actual-source scopes. The symbolic oracle checks their literal
substitutions; it is not their universal proof.

### 6.2 A reduced critical divisor forces a primitive residue map

**PROVED HERE.** Let F,G in C[z][[t]] have nonconstant residue pair (f,g)
and

    J_(z,t)(F,G)=t*U(z,t),   U(z,0) a nonzero constant.

Assume f=A(h), g=B(h), where h is the polynomial map from the source
line to the normalization of its image. Then deg h=1.

Write f'=D*u, g'=D*v, gcd(u,v)=1. The constant Jacobian row says
`f'*G1-g'*F1=0`, so F1=L*u and G1=L*v for a polynomial L. The next row is

    [t]J = 2D*(u*G2-v*F2)+L^2*(u'*v-u*v').

If deg h>1, choose a zero z0 of h'. Polynomial composition gives
D=h'*D0(h) up to a scalar, and u=u0(h), v=v0(h), because the coprime
parts of A',B' stay coprime after composition. Both D and
u'*v-u*v'=h'*(u0'*v0-u0*v0')(h) vanish at z0. The displayed Jacobian row
would vanish there, contradicting U(z0,0)!=0. Therefore h is affine.

This applies to Type I a=0 and the regular double level of Type II.
Their transformed Jacobians have first coefficient -kappa or kappa/c,
respectively. These are the ell=2 cases not settled by the contact
lower bound alone. It follows that EVERY x=0 profile in the table has
f=1. This argument uses the nonzero Jacobian coefficient explicitly;
no assertion that Nguyen's original parametrization is primitive enters.

For the ell=1 cases M_i=d/g; for ell=2, g=2 cases M_i=d. Thus the full
index d/g can occur entirely in the normalized target degree multiplier.
The two Type II images are necessarily distinct when eta=0, since their
P-degrees are p/2 and p. When eta!=0 they are allowed to coincide, and
all sums still count both source divisors.

### 6.3 The point corrections that the dictionary actually determines

For a smooth added line with target ramification 2 as above, put
`H_E=deg gcd(f',g')`, with h_z the order of that gcd at z. Then

    psi_E has degree 1,   b_E(z)=h_z,   sum_z b_E(z)=H_E.

This local statement does NOT assume that the union of the displayed
charts is finite over the target. The local proof in the trace note's
section 6 applies at each point of the line inside the actual finite X:
the reduced Jacobian has nonzero gradient, hence the differential has
rank one. At a common derivative zero of order h choose a target linear
coordinate U with nonzero transverse derivative. It is a local source
coordinate, and the boundary is U=phi(z), ord phi=h+1. The other target
coordinate has fixed-U derivative a unit times U-phi(z). On U=0 its
order is h+2, so the finite local degree is h+2. Subtracting the generic
contribution 2 gives b=h. The case h=0 is the ordinary fold, degree 2.

Accordingly B0=H in the cubic and Type I a=0 rows. In Type II eta=0,
B0=H_double+B_simple, with B_simple>=0 still unknown. At the target
ramification 3 and 5 lines no formula for the exceptional point
corrections is claimed here. Generic valuations do not determine them.
For general escaping divisors, psi's coefficients and b_j(t) likewise
require the full closed-point germs; the orders (e,h,m_*) do not supply
them. This is an exact boundary of the dictionary, not an omitted zero
stratum.

## 7. Visible-end lower bounds and the role of the parameters

For arbitrary residual source parameters define m_i as in section 1.
The exact contribution at x=0 is

    W0 = sum_E (e_E+m_*E)*ell_E/m_i,

and the proved inequalities are

    W0 >= sum_E (e_E-h_E+1)*f_E >= 2*N0 >= 2.

The source budgets remain
`sum e_E ell_E=beta*g-ell0`, `sum h_E ell_E=alpha*g`,
`sum (e_E-h_E)ell_E=g*(beta-alpha)-ell0`.
These cannot be converted to a growing d/g bound on W0: m_i absorbs
that factor. For Nopp actual finite-Q opposite divisors, all their
ramification and residue indices are positive integers, hence

    W_visible=W0+Wopp >= W0+Nopp.

In the requested families the coefficient-independent parameter bounds are

| (alpha,beta,g) | lower bound for W_visible |
| --- | --- |
| (1,3,1), cubic | 2+Nopp |
| (1,3,2), Type I | 2+Nopp; strengthened to 5+Nopp if a!=0 |
| (3,5,2), Type II | 5+Nopp; strengthened to 8+Nopp if eta!=0 |

All p,q,d satisfying the actual residual hypotheses are retained. The
bounds' independence of d is a result, not an assumption that d is small.
The tuple (alpha,beta,p,q,g,d) does not determine a, eta, the opposite
first-dependent exponents, the polynomial covers, or the point corrections.
No stronger exact value for those unspecified quantities follows simply
by substituting the six parameters into the original budgets.

## 8. Source audit, scope, and check result

Read-only source inputs: AGENTS.md; docs/target.md; PLAN.md; relevant
proof-graph nodes; docs/proof.md; docs/normalization-boundary-budget.md;
docs/generic-fiber-mordell-weil.md sections 1-6 and 8;
docs/plane-boundary-and-fibers.md; and the packet's zero-endpoint,
finite-contact, active-gap-two, opposite-cluster, and cubic-trace notes.
The Type I/II full shapes use g2-delta2-higher-root-reduction.md.
The required frontier-efficiency, literature-transfer, source-Euler,
chris-wave handoff and obstruction audits were also read. No external
paper was fetched; Nguyen is used exactly through the local quoted ratio
and its checked polynomial-parametrization adapter.

Global normalization/Picard inputs remain AUTHOR PROOF as requested.
The new arguments above are PROVED HERE in this single lane, with a
self FALSIFY pass and exact symbolic checks, not independent review or
historical novelty certification. No polynomial Keller counterexample
has been constructed, no transverse regularity inferred, and no target
field membership of an approximate root asserted.

Oracle result after the final cover-index refinement: PASS, 74 exact
identities plus full-support, resultant-degree and arithmetic assertions.
The final executable records the exact controls and their scopes.

### Final opposite-cover falsifier prediction

The chart y=t^2, x=t^(-6)+t*Z can have transverse index k=1 but
residue covering degree 2; y=t^2, x=t^(-6)+Z can instead have transverse
index 2. Thus these indices cannot be identified with each other or
silently set to one. For the first chart the rational Keller pair

    A=x-y^(-3), P=A^2/y, Q=y^2/(3A)

has J=1, P=Z^2, Q=t^3/(3Z). In the ORIGINAL field C(A,P),
Q=A^3/(3P^2); hence rho=3, residue field C(P), and the chart residue
extension C(Z)/C(P) has degree 2. This predicts k*rho=2+1=3 while the
residue P-degree is 2. It is a rational control, so the original-polynomial
Nguyen exclusion is deliberately unavailable. A transverse double cover
of the quoted rational simple-root control predicts order k*rho-1=1.

# Part II: assembled identities

Repository base: chris, b48be233c12c782a7749afa31aa955003c475d46.
Global normalization, boundary budget and Picard inputs are AUTHOR PROOF;
conclusions using them inherit that dependency. The source-profile proofs
are in dictionary.md. This is a single-lane proof candidate and self-audit,
not independent review or a claim of historical novelty. JC2 is OPEN.

## 1. Prediction and its disposition

Prediction recorded before the oracle: the cubic N=X identities should be
consistent, including mu=3+H. This is confirmed. The suggested deduction
of a growing lower bound from f*M=(d/g)ell is invalid: the product's
factor d/g can lie entirely in M. The suggested unconditional mu<=p+2
also fails to follow from Hurwitz once additional finite-Q ramification
is retained. Both first failed implications are identified explicitly
below; no extra term is silently set to zero.

The cubic N of the supplied trace note is its triple-root two-chart
surface. The pure-edge conclusions below apply to that exact model and
to both active-gcd-two types. If “cubic” is used more broadly to include
the squarefree cubic sector without pure x-leading edges, retain Nint
in the master system; the proof setting it to zero does not apply there.

## 2. The exact system with every missing divisor retained

Partition finite-target boundary divisors of the ORIGINAL normalization X
into three sets: E0, the x=0 escaping places; Eopp, the x=infinity,y=0
places; and Eint, all remaining places. Their counts are N0,Nopp,Nint,
and N=N0+Nopp+Nint. The letters denote original boundary curves, never
the affine Kummer divisor Y=0.

For any such set S put

    W_S = sum_(E in S) rho_E*f_E,
    R_S = sum_(E in S) (rho_E-1)*f_E*delta_(i(E)),
    B_S = sum_(E in S,z in E^nu) b_E(z).

Write W+=W_opp+W_int, R+=R_opp+R_int, B=B0+B_opp+B_int.
For Q-polar closed points b of the projective generic P fibre put
D_b=[kappa(b):C(P)] and q_b=-v_b(Q). Define

    T=sum_b D_b,   ninf=# {b},   G=g_P,   nu=nu_P.

Here T is the number of GEOMETRIC polar points; ninf counts their
Galois-conjugacy classes. They must not be substituted for each other.
Nguyen makes every nonproper component's P coordinate nonconstant, so
there are no omitted P-vertical boundary curves in this application.

The complete equations are

    mu = 1+W0+W+ + B,                                (B)
    mu+T+2G = 2+R0+R+,                              (H)
    rank Pic^0 = N+ninf-nu-1 >= 0,                   (MW)
    sum_b q_b*D_b=mu,   1<=ninf<=T<=mu.              (P)

All rho,f,delta,D_b,q_b are positive integers. Every b_E(z) is a
nonnegative integer, supported on finitely many points. Distinct source
boundary curves may have the same target image; W and R sum over SOURCE
curves and retain all those terms. Their image shares one common delta_i.

## 3. Values supplied by the source dictionary

In this table B0 is the correction from x=0 lines only. H is the degree
of the derivative gcd of the indicated degree-(p,q) residue pair; all
of its roots and multiplicities are retained. B3 and B5 denote still
unknown nonnegative corrections on lines of ramification 3 or 5.
Every source line in this table has f=1.

| Model | N0 | (rho,delta) for E0 | W0 | R0 | B0 |
| --- | ---: | --- | ---: | ---: | --- |
| Cubic, g=1 | 1 | (2,p) | 2 | p | H |
| Type I, a=0 | 1 | (2,p) | 2 | p | H |
| Type I, a!=0 | 1 | (5,p/2) | 5 | 2p | B5 |
| Type II, eta=0 | 2 | (3,p/2), (2,p) | 5 | 2p | B3+H_double |
| Type II, eta!=0 | 2 | (3,p/2), (5,p/2) | 8 | 3p | B3+B5 |

Type II retains eta=e12-4c(a3*c+d0), including eta=0; the source note
retains precisely these coefficients. H_double refers only to its
ramification-2 line. The ramification-3 and -5 corrections are NOT
identified with a derivative gcd by this work.

For the cubic and Type I a=0,

    mu=3+H+W+ +B+,                                  (C1)
    T+2G=p-H-1+(R+-W+)-B+,                          (C2)

where B+=B_opp+B_int. Thus the local H calculation survives when N is
not finite. In Type I a!=0 and Type II eta=0 the corresponding identities
are

    mu=6+W+ +B,
    T+2G=2p-4+(R+-W+)-B.                            (C3)

For Type II eta!=0 they are

    mu=9+W+ +B,
    T+2G=3p-7+(R+-W+)-B.                            (C4)

MW always has N=N0+Nopp+Nint with the N0 in the table. The coincidence
of two rows' W0,R0 does not identify their numbers of boundary lines.

## 4. Direct inequalities, including a complete elimination of T and ninf

Let C=W0, K=R0, m=Nopp+Nint. Since W+>=m,

    mu>=1+C+m+B,
    0<=Nint<=mu-1-C-B-Nopp.                         (I1)

The parameter-independent lower bounds for mu (before corrections or
extra lines) are therefore 3,3,6,6,9 in the table's order. They are
necessary inequalities, not claims that those degrees are realizable.

For the actual retained value R+, (H),(MW),(P) imply

    mu+2G+max(1,nu-N+1) <= K+R+ +2 <= 2mu+2G.        (I2)

Together with (B), positivity and the exact polar degree partition (P),
this displays all inequalities obtained by eliminating T,ninf from the
three requested identities and their stated sign bounds. Equivalently,

    max(0,ceil((K+R+ +2-2mu)/2)) <= G
       <= floor((K+R+ +2-mu-max(1,nu-N+1))/2),
    0<=nu<=N+min(mu,K+R+ +2-mu-2G)-1.               (I3)

These are necessary, with the actual integer pole degrees still retained
in (P); existence of an arbitrary numerical interval is not a
realizability theorem. At G=0, Pic^0 of the rational generic fibre is
zero, so additionally

    nu=N+ninf-1,   nu>=N.                            (I4)

For G>0, the requested rank sign alone supplies no independent upper
bound on the rank in terms of G. No rank bound from unchecked additional
literature has been inserted.

If there are no extra finite-target boundary lines, W+=R+=B+=0. For each
row, with its total B=B0, the system reduces to

    mu=1+C+B,
    T+2G=K+1-C-B,
    max(0,ceil((K-2C-2B)/2)) <= G
        <= floor((K-C-B)/2),                        (I5)
    nu<=N0+min(mu,T)-1.

The entries (C,K) are (2,p), (2,p), (5,2p), (5,2p), (8,3p).
This is a convenient specialization for all four higher-root strata;
it does not assume that their displayed charts exhaust X.

### Cubic N=X, separately and explicitly conditional

Only under N=X, or equivalently no extra boundary, (C1)-(C2) give

    mu=3+H,
    T+2G=p-H-1,
    1<=T<=H+3,
    0<=H<=p-2-2G,
    max(0,ceil((p-2H-4)/2)) <= G
        <= floor((p-H-2)/2),                        (I6)
    0<=nu<=ninf<=min(H+3,p-H-1-2G).

At G=0 also nu=ninf>=1. In a globally minimal surviving cuspidal cubic,
the already banked immersed reduction supplies H>=1; no such lower bound
is being deduced from genus alone. The same conditional formulas hold
for Type I a=0, with its own residue derivative gcd.

Hurwitz here gives mu=p+2-T-2G<=p+1, slightly sharper than the proposed
p+2. With extra finite-Q ramification the exact formula is instead

    mu=p+2+R+-T-2G.                                 (I7)

Dropping R+ is the first unsupported step in extending that upper bound.

### A strict consequence at the maximal cusp degree

For either ramification-2 single-line model, if H=p-1 then (C2) yields

    R+-W+ >= B+ +1+2G.                              (I8)

Thus extra finite boundary is necessary and cannot consist only of
unramified lines. More precisely at least one extra line satisfies

    (rho_E-1)*delta_i > rho_E.

For delta_i>=2 this requires either rho=2,delta>=3, or rho>=3,delta>=2.
In particular lines with (rho,delta)=(2,2), together with unramified
lines, cannot supply the missing strict surplus. This retains all point
corrections and follows from the actual constant-Jacobian Hurwitz identity.
It is a new explicit necessary inequality in this dictionary, not a
contradiction: the permitted higher-ramification/degree alternatives remain.

## 5. Nint is zero for the pure-edge models; Nopp stays unknown

**PROVED HERE from the supplied source inputs.** Assume
`[x^(alpha*p)]P=y^(beta*p)`, as in the triple cubic and both g=2 types.
Every finite-target boundary divisor dominates P. If y has a pole there,
the exhausted source pole budget puts it in E0 with v(x)>0. Otherwise
v(y)>=0. If also v(x)>=0, its valuation contains C[x,y] and has a centre
in the original affine plane. Uniqueness of the centre in the separated
X makes it an original point, contradicting boundary membership.
Consequently v(x)<0. If y were a unit, division of P-s by its unit
x-leading coefficient would give a monic equation for x over the DVR;
x would be integral and therefore regular, another contradiction.
So v(y)>0 and the divisor lies in Eopp. Hence

    Nint=0.                                         (I9)

This does not say that the opposite divisors are absent or that their
indices are known. If “interior” means merely “not yet explicitly
computed”, those unknown curves must be counted in Nopp, rather than
removed from the equations. For a cubic without the pure x-leading
coefficient, the last monic-integrality argument does not apply at its
other coefficient roots, and the master Nint remains unknown.

There are also useful purely numerical bounds in the pure-edge cases.
Let a_axis=deg_x P(x,0), with a_axis=0 when P(x,0) is constant. Let
h_E=v_E(y)>0 on Eopp, and h_b=v_b(y)>0 on every Q-polar point. The same
argument puts all Q-poles over y=0. The degree-alpha*p y projection gives

    a_axis+sum_(Eopp) h_E*f_E*delta_i+sum_b h_b*D_b=alpha*p.

Put Yopp=sum_(Eopp) h_E*f_E*delta_i. Since delta_i is a positive multiple
of p/d and q>p with p not dividing q implies p/d>=2,

    T+Yopp<=alpha*p-a_axis,
    Nopp<=floor((alpha*p-a_axis-1)/(p/d))<=alpha*d-1,
    nu<=N0+alpha*p-a_axis-1-(p/d-1)*Nopp,             (I10)
    2G>=K+Ropp+2-mu-alpha*p+a_axis+Yopp.             (I11)

Together with (I1),

    Nopp<=min(mu-1-C-B, alpha*d-1),   Nint=0.         (I12)

For the triple cubic and Type I, alpha=1; for Type II, alpha=3.
The source divisor-degree equality itself is not a Keller exclusion.
Its coupling to the target ramification and Hurwitz uses the nonzero
constant Jacobian; the composition controls lie outside those hypotheses.

## 6. Mandatory falsifiers and numerical feasibility

The checker differentiates literal source substitutions and uses a
separate finite cusp model for its cubic oracle. Its predictions were
recorded before execution. All controls passed.

* Automorphism P=x+y^n, Q=y+P^k: J=1; on P=s, Q=y+s^k. Thus mu=1,
  G=0,N=0,T=ninf=1,nu=0 and all applicable equations hold.
* P=xy with Q=x+y: J=y-x; the generic fibre is G_m with compactification
  P^1, two Q-poles and unit divisor (1,-1), so nu=1 and Picard rank zero.
  Q has degree two and TWO affine ramification points. General Hurwitz
  gives -2=-4+2. The abbreviated Keller formula would incorrectly omit
  them; the checker explicitly rejects its application here. The Keller
  boundary budget is not applied to this non-Keller finite map.
* Composition P=R^6+1, Q=R^9+R^8: J=0 identically, for every polynomial
  R. These controls retain their source shapes. They have transcendence
  degree one target and a composite, geometrically disconnected generic
  P fibre. No degree-mu finite target surface or connected Keller Hurwitz
  formula is available. They are not excluded by the source-shape work.
* Finite cusp chart F=r^p+w, G=r^(p+1)+(p+1)rw/p: J=-(p+1)w/p.
  Eliminating w gives Q=(p+1)sr/p-r^(p+1)/p, hence mu_V=p+1, G=0 and
  H=p-1. Its Euler identity is chi(V)=mu_V-1-H=1. Calling V the surface
  N would change this by one and is detected. Substitution into original
  (x,y) leaves a 1/y pole. It is not an original polynomial Keller pair.
* Rational P=xy^2, Q=-1/y has J=1 but constant P(0,y). Its escaping
  divisor has ramification 1. It confirms that the stronger x=0 lower
  bound requires the proved nonconstant finite source line.

Here are exact arithmetic witnesses for the requested system, all with
p=12,q=18,d=6 and the row's g. Every displayed Q-polar point is chosen
with residue degree one. These are integer solutions to the stated
necessary constraints, NOT actual maps, local realizability certificates,
or a claim that every other repository theorem is satisfied.

| Model | B | Nopp | mu | G | T=ninf | Q-pole orders | nu |
| --- | ---: | ---: | ---: | ---: | ---: | --- | ---: |
| Cubic N=X, H=2 | 2 | 0 | 5 | 3 | 3 | 3,1,1 | 0 |
| Type I a=0, H=2 | 2 | 0 | 5 | 3 | 3 | 3,1,1 | 0 |
| Type I a!=0 | 0 | 0 | 6 | 8 | 4 | 3,1,1,1 | 0 |
| Type II eta=0 | 2 | 0 | 8 | 7 | 4 | 5,1,1,1 | 0 |
| Type II eta!=0 | 0 | 0 | 9 | 12 | 5 | 5,1,1,1,1 | 0 |
| Cubic H=2; extra (rho,f,delta)=(2,1,2) | 2 | 1 | 7 | 3 | 3 | 5,1,1 | 0 |
| Cubic H=2; extra (12,1,2) | 2 | 1 | 17 | 8 | 3 | 15,1,1 | 0 |

In the extra-line rows take h_E=1; the y-zero degree bounds hold. For
example the last row has W0=2,Wopp=12,R0=12,Ropp=22, so
mu=1+2+12+2=17 and mu+T+2G=17+3+16=36=2+12+22. Thus the displayed
identities alone do not imply mu<=p+2=14. This is an algebraic
non-implication witness, not a polynomial Keller counterexample.

## 7. First remaining gap

No displayed necessary inequality is universally violated in any requested
stratum. We have determined the x=0 ramification and residue indices,
proved their stated lower bounds, and located all other boundary lines
in the pure-edge cases. The first remaining data are the actual opposite
first-dependent coefficients (hence rho), normalized image degrees and
cover maps, their exceptional point corrections, and the fibration
invariant nu_P. They are not functions of the six leading integers alone.

The attempted contradiction stops at these exact invalid bridges:

1. f*M>=2 does not imply f>=2; in all computed source profiles f=1.
2. mu<=p+2 is unavailable when R+ is retained.
3. rank Pic^0>=0 is an upper constraint on nu_P, not an upper bound on N.

The surviving conditional system is (B),(H),(MW),(P) with the table and
(I1)-(I12). Closing it needs actual opposite ramification/point data or
an independent bound on the generic-fibre rank or reducible fibres.
This lane supplies neither transverse regularity nor a terminal JC2 proof.
