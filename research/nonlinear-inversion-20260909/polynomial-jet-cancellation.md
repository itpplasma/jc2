# Nonlinear inversion II: polynomial jet cancellation and an all-order obstruction

9 September 2026. Mathematical input:
`70cd00cdb9e1348a14fad21e1fde99325f58e4a8`.
Isolated branch: `research/nonlinear-inversion-20260909-astra`.

**AUTHOR PROOFS, independent review pending. ORIGINAL JC2 REMAINS OPEN.**
This is a producer attempt in the assigned independent lane, not a relative
integration calculation, a boundary argument, or an HC4 special-case list.
The constructive result is a finite polynomial correction of one jet; the
unproved step is termination. The exact controls below are already
polynomial automorphisms and hence cannot be JC2 counterexamples.

## 1. Make the local cancellation step genuinely polynomial

An affine target normalization with its explicit inverse reduces a Keller
map to F(0)=0, JF(0)=I, det JF=1:

    T(w)=JF_original(0)^(-1)(w-F_original(0)),
    T^(-1)(w)=JF_original(0)w+F_original(0).

Suppose F(z)=z+H_m(z)+terms of order >=m+1, where m>=2, H_m=(U,V) is
homogeneous of degree m, and z=(x,y). The order is the least total degree
of a nonzero term, not the total polynomial degree. The homogeneous part
of degree m-1 of det JF=1 gives U_x+V_y=0. Define

    K=(y U-x V)/(m+1).

Euler's homogeneous identity and U_x=-V_y give

    K_y=U,      -K_x=V.                                (J1)

This primitive is only a homogeneous polynomial in the ORIGINAL source
variables. No descent to different coordinates is assumed.

Put d=m+1 and choose d+1 distinct complex numbers t_i. The homogeneous
binary forms (x+t_i y)^d are a basis of forms of degree d: their coefficient
matrix is a Vandermonde matrix times nonzero binomial column factors.
Thus a finite linear solve gives

    K=sum_(i=0)^d lambda_i (x+t_i y)^d.                 (J2)

For a summand K_i=lambda_i l_i^d, l_i=x+t_i y, put

    v_i=lambda_i d (t_i,-1),
    S_i(z)=z-v_i l_i(z)^m.

The linear form l_i annihilates v_i, so l_i(S_i(z))=l_i(z). Consequently

    S_i^(-1)(z)=z+v_i l_i(z)^m                         (J3)

is a polynomial inverse in both directions. The derivative of the added
term is rank one, with zero trace, so det JS_i=1; this also follows by
conjugating with a linear coordinate whose first coordinate is l_i.
The formula works when lambda_i=0 as well.

Let C=S_d o ... o S_0, retaining the order and every factor. Substituting
one homogeneous degree-m correction into another introduces only terms
of order >=2m-1. Since 2m-1>=m+1, (J1)-(J2) yield

    C(z)=z-H_m(z)+terms of order >=m+1,
    C o F(z)=z+terms of order >=m+1.                    (J4)

C is a polynomial automorphism with inverse S_0^(-1) o ... o S_d^(-1).
A crude degree bound is deg C<=m^(m+2). Thus, if deg F=D, the next map
has degree at most D m^(m+2); no degree decrease is asserted.

This is a legal finite inversion step in the exact polynomial objects,
not the invalid use of the time-one flow of a general polynomial vector
field. Repeating it matches any prescribed finite jet. However, increasing
jet order is not a decreasing well-founded complexity: it can increase
without bound. No passage from these finite corrections to a finite
polynomial inverse has been proved.

## 2. A Keller jet whose Hamiltonian flow is not polynomial

For EVERY integer r>=2 consider the explicit shears

    A_r(x,y)=(x+y^r,y),     B_r(x,y)=(x,y+x^r),
    F_r=B_r o A_r=(x+y^r, y+(x+y^r)^r).

Their inverses subtract the same monomials. In particular

    G_r(u,v)=(u-(v-u^r)^r, v-u^r)                      (J5)

satisfies both G_r o F_r=id and F_r o G_r=id: in the first composition
v-u^r becomes y, and in the other composition x+y^r becomes u. These
component calculations give all four inverse identities for this family.
Their Jacobians are exactly one.

The first nonlinear jet of F_r is (y^r,x^r), with Hamiltonian

    K_r=(y^(r+1)-x^(r+1))/(r+1),
    D= y^r partial_x+x^r partial_y.

This D is NOT locally nilpotent, even though it came from a genuine
polynomial automorphism. Indeed the ideal (x-y) is D-stable, because
D(x-y)=y^r-x^r. On its quotient C[t], D becomes t^r d/dt. For every k>=0,

    (D^k x)|_(x=y=t)
      = product_(j=0)^(k-1)(1+j(r-1)) t^(1+k(r-1)).     (J6)

The empty product is one. Induction proves this formula, and all its
coefficients are nonzero in characteristic zero. In particular no finite
power of D annihilates x.

More strongly, the exponential exp(tau D)x in the degree-completed ring
restricts to

    t [1-(r-1)tau t^(r-1)]^(-1/(r-1)).                (J7)

This follows either from (J6) or by solving da/dtau=a^r with a(0)=t.
For every nonzero constant tau it has infinitely many nonzero homogeneous
terms. Restriction of a polynomial would be polynomial; hence this
formal time-tau coordinate is not a polynomial. No cancellation across
orders can change that conclusion, since the displayed degrees are
strictly increasing. This is an all-order proof, not a finite nilpotence
test.

Therefore the proposed step

    lowest Hamiltonian jet -> exponentiate its negative -> polynomial
    automorphism canceling that jet

is false already on F_r. Section 1 repairs polynomiality by factoring the
jet into shear directions, rather than exponentiating their sum.

## 3. The polynomial repair can increase degree from r^2 to r^4

The factor order invisible in the first jet is decisive for termination.
Consider the valid polynomial correction

    C_r=B_r^(-1) o A_r^(-1).

It has first nonlinear jet -(y^r,x^r), so it cancels the jet of F_r.
But it is not the true inverse, whose order is A_r^(-1) o B_r^(-1).
Write

    P=x+y^r,           Q=y+P^r,
    X=P-Q^r,           Y=Q-X^r.

Then C_r o F_r=(X,Y), and direct degree comparison gives

    deg(P,Q)=(r,r^2),       deg(X,Y)=(r^3,r^4).         (J8)

There is no possible cancellation in those highest terms: Q^r dominates
P and X^r dominates Q. The lowest nonidentity terms are

    X=x-r x^r y^(r-1)+terms of order >=2r,
    Y=y+r x^(r-1)y^r+terms of order >=2r.               (J9)

To check this for every r, first expand
Q=y+x^r+r x^(r-1)y^r+terms of order >=2r. In Q^r the two lowest relevant
terms are y^r and r y^(r-1)x^r; all remaining terms have order >=2r.
Thus X-x has the leading term shown. In X^r the first correction to x^r
has order at least 3r-2>=2r, proving the second formula. The leading
coefficients in (J9) are nonzero.

So the order of tangency to the identity rises from r to 2r-1, while the
maximum degree rises from r^2 to r^4. This holds for all r>=2 on genuine
Keller automorphisms with already known polynomial inverses. It refutes a
proof of degree descent based only on successful cancellation of a jet.
It does NOT prove that every intelligently chosen shear order fails, nor
that no well-founded complexity can exist. Choosing the true inverse
order finishes this particular family exactly.

## 4. The exact surviving question

The first attempted shortcut, a polynomial flow for the whole homogeneous
Hamiltonian, is refuted by (J6)-(J7). The repair using finitely many linear
shears is proved in (J1)-(J4), with polynomial inverses. The next inference,
that successive jet cancellations terminate as polynomial operations, is
NOT proved; (J8)-(J9) refute the suggested degree-decrease justification.

A continuing producer must use more than the first nonlinear jet to choose
and group its factors, or must prove all-degree cancellations including
the higher cross terms. No such universal choice or cancellation proof is
claimed here. The target-degree note separately explains why an arbitrary
search over TARGET automorphisms cannot lower the ordinary degree pair in
the nondivisible case. Source and genuinely mixed reductions remain open.

## 5. Evidence and source provenance

All calculations and the all-r proofs in this file were independently
derived from the displayed formulas. No external theorem on formal
symplectic approximation or Hamiltonian flows is imported. No outside
code or proof prose is copied. The accompanying checker uses exact rational
polynomials, checks actual inverse compositions, tests the finite-step
construction, and samples the universal formulas; samples are not their
proof. Self-checks are not independent mathematical review.

### Kaliman page handoff requested by the assignment

S. Kaliman, *On the Jacobian conjecture*, Proc. AMS 117 (1993), 45-51.
DOI: https://doi.org/10.1090/S0002-9939-1993-1106179-7
Primary-paper scan actually accessed:
https://scispace.com/pdf/on-the-jacobian-conjecture-2ke8cndajk.pdf
The host is a mirror; the document is the published AMS paper.

Checked printed pages: p.45 states the reduction for complex polynomial
pairs with Jacobian one and explicitly seeks a polynomial TARGET
automorphism. Page 49, Lemma 8, constructs the shear A_g(u,v)=(u+g(v),v).
Page 50, the final proof paragraph, proves rho(X_g) finite and chooses
(1,b) outside it; the resulting first component p_1+bq_1 has every fiber
irreducible. Page 48 states the finite-exception direction observation.
These four pages were visually inspected as well as read in parsed text.
This verifies the cited statement and the final generic-choice interface;
it is not an independent audit of all preceding lemmas. The global team
owns the additional nonvertical-boundary adapter and invariant recomputation.
Kaliman is not used as a premise of the nonlinear proofs above.
