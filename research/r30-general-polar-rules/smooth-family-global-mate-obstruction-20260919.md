# An all-degree smooth family: rational-time classification and failed polynomial descent

19 September 2026. AUTHOR-PROOF; independent Luna review pending.
Base: the terminal-resonance and capacity-saturation commits b0942c1 and
4f6770b; concurrent Luna integration 6b00b86 is preserved.
Companion checker: check_global_mate_descent_family.py.
This is an explicit family theorem and mechanism control, not JC2.

## 1. Family and exact conclusion

For integers n,b>=1 and d in C*, put

    W=x*y^b-1,  H=y^(n+1)*W,
    P=H^2+2*d*y*W.                                      (1)

Then:

1. P is an affine submersion for every n,b,d.
2. A rational R in C(x,y) with J(P,R)=1 exists if and only if

       b=(2j+1)n for an integer j>=0.                  (2)

3. No member has a POLYNOMIAL mate with nonzero constant Jacobian,
   including all the resonant members in (2).

The theorem separates rational exactness from polynomial descent on a single
all-degree source family. The subfamily b=2n is exactly the preceding
capacity-saturation counterexample. No completeness claim for RNS sources or
historical novelty claim is made.

## 2. Source geometry and terminal form

Writing P=A(y)x^2+B(y)x+C(y), one has

    A=y^(2n+2b+2),
    B=-2*y^(2n+b+2)+2*d*y^(b+1),
    C=y^(2n+2)-2*d*y.

At y=0, P_y=-2d. At y!=0, P_x=0 is equivalent to

    x_c=y^(-b)-d*y^(-b-2n-1).

The critical value and its derivative are

    P(x_c,y)=-d^2*y^(-2n),
    P_y(x_c,y)=2n*d^2*y^(-2n-1)!=0.

Thus there is no affine critical point. This is a proof for all parameters,
not a finite Groebner observation.

Set V=H+d*y^-n. In the source fraction field,

    P=V^2-d^2*y^(-2n).

The exact retained chart

    y=t^-1,
    x=t^b-d*t^(b+2n+1)+t^(b+n+1)*V

therefore gives

    P_hat=V^2-d^2*t^(2n),
    J_(t,V)(x,y)=t^(b+n-1).                             (3)

A polynomial mate pulls back to a series with only finite t-poles. The
no-pole lemma and local resonance theorem already force 2n | b+n. This
alone excludes every nonresonant member, uniformly in the mate degree.
The remaining proof shows exactly what happens in the resonant sector.

For comparison with the polar programme, M=2, N=2(n+b+1), D=N+2. Direct
homogenization and the linear first polar give

    Res_X(F,G)=8*n*d^2*sigma^(D+2n),
    B_extra=2n+4b+3.

The latter is exactly the full submersion capacity. The numerical canonical
formula M(D-k-1)-b with k=n+1 agrees with this primary order only for b=2n.
Do not extend that identification to the other members of (1).

## 3. A concrete generic-fiber model

Define z=y^n H+d=y^(2n+1)W+d. Then

    P=(z^2-d^2)/y^(2n),
    x=(z-d+y^(2n+1))/y^(2n+b+1).                         (4)

Over K=C(p), where p is transcendental, the generic fiber has function field

    L=K(y,z),    z^2=d^2+p*y^(2n).                      (5)

The right side has distinct roots over the algebraic closure of K, hence is
not a square in K(y); (5) is a genuine quadratic field extension. The
Hamiltonian derivation delta=J(P,-) satisfies

    delta(y)=P_x=2*z*y^(b+1).

Consequently delta(R)=1 is equivalent on (5) to

    dR = eta_b,   eta_b=dy/(2*z*y^(b+1)).               (6)

All rational functions below belong to the actual source function field via
(4); no artificial mate is imposed on the source.

## 4. Rational exactness reduces to a finite Laurent chain

Every R in L has a unique expression A(y)+z*C(y), A,C in K(y). Applying
the involution z -> -z to (6), or separating its two basis components,
gives A'=0 and

    (d^2+p*y^(2n))*C' + n*p*y^(2n-1)*C
        = 1/(2*y^(b+1)).                               (7)

Thus A belongs to K. Any rational solution C of (7) is Laurent polynomial:
at a finite nonzero alpha where d^2+p*y^(2n)!=0, a pole of order m>0
produces an uncancellable derivative pole of order m+1. At a simple root of
that polynomial, it produces leading coefficient

    (1/2-m)*(d^2+p*y^(2n))'(alpha)*c != 0

at order m, impossible because the RHS is regular there. Thus C has no
finite pole except possibly y=0, so C lies in K[y,y^-1].

For a Laurent monomial, the left operator in (7) is

    y^j -> d^2*j*y^(j-1) + p*(j+n)*y^(j+2n-1).        (8)

The lowest exponent of C must be -b: its nonzero d^2*j coefficient must
supply the only RHS pole. At the highest exponent the second coefficient
must vanish, so that exponent is -n. The recurrence connects exponents only
in steps of 2n; every coefficient in the chain starting at -b is nonzero
until termination. Therefore

    -n=-b+2n*j,  j>=0,

which is exactly (2). Other residue classes cannot give a nonzero finite
homogeneous chain: their lowest negative coefficient would not cancel, or
their highest nonnegative coefficient would not cancel. This proves necessity.

The same calculation with zero RHS shows that the constants of delta on L
are exactly K: a nonzero C would require (d^2+p*y^(2n))*C^2 to be in K,
contradicting the nonsquare polynomial. Thus no unproved source-constant-field
hypothesis is needed in the polynomial-descent step.

## 5. Explicit rational primitives in every resonant case

If b=(2j+1)n, put V=H+d/y^n and define

    R_j = -1/(2n*d^(2j+2)) *
          sum_(i=0)^j binom(j,i)*(-P)^(j-i)*V^(2i+1)/(2i+1).       (9)

In the (t,V) chart, differentiation at fixed P gives

    partial_V R_j |_P = -(V^2-P)^j/(2n*d^(2j+2)).

Since P=V^2-d^2*t^(2n),

    J_(t,V)(P,R_j)=t^(2n*(j+1)-1)=t^(b+n-1).

Dividing by the actual source-chart determinant in (3) proves
J_(x,y)(P,R_j)=1. This supplies rational Hamiltonian times of arbitrary pole
order and at arbitrarily large source degree, proving sufficiency in (2).

## 6. Why none descends to a polynomial

The zero fiber has three pairwise disjoint components:

    P=y*W*(y^(2n+1)*W+2d).

The last two factors are primitive linear polynomials in x over C[y],
irreducible by Gauss; they meet neither y=0 nor each other. The fiber is
reduced. Formula (9) has only y in its denominator and has nonzero leading pole

    R_j = -1/(2n*(2j+1)*d) * y^-b + higher y-orders

at the generic point of y=0. It is regular on the two other zero-fiber
components, where y is invertible.

If a polynomial Q had J(P,Q)=1, then R_j-Q would belong to the rational
constant field K=C(P), proved above. A rational function rho(P) can cancel
the pole at y=0 only by having a pole at P=0. But that creates the same-order
pole on EVERY component of P=0, while R_j and Q are regular on the other two
components. This is impossible. Nonzero constant Jacobians reduce to 1 by
rescaling the mate.

Thus all resonant members fail polynomial descent. This is a direct instance
of the componentwise principal-part obstruction already developed in R28,
not a new failure of the local terminal equations: those equations genuinely
possess primitives here.

## 7. Scope, provenance and verification

Solved at AUTHOR-PROOF scope: rational-time classification and polynomial-
mate exclusion for every n,b,d in (1). Local resonance and global descent
are complementary and sufficient on this entire family.

Not solved: reducing arbitrary RNS sources to (1), the whole resonant
canonical-kernel family, generic-fiber invariants of every survivor, or JC2.
M=2 here is a restricted source shape; crossing a numerical degree threshold
does not create a minimal Keller source. The family is an exact control and
a concrete target for R28, not a replacement for the arbitrary-source theorem.

R28 `02-native-polar-torsion.md` supplies the existing global principal-part
framework; `03-generic-time-dichotomy.md` and `05-newton-edge-time-residue-filter.md`
distinguish rational exactness from residues. The calculations here are author
deductions with no historical novelty claim. The anti-involution reduction is
an elementary algebraic integration argument, not a new theory of it.

`python3 check_global_mate_descent_family.py` was executed in the assistant
container using Python 3.13.5 and SymPy 1.14.0. PASS: 11 smooth-family/chart/
primary controls, 70 independently assembled Laurent-ODE systems, and 7 exact
rational primitives with actual source Jacobian and pole checks. Finite tests
are regressions, not the all-degree proof. The full repository gate and
independent Luna review were NOT run here. Review the field identification,
pole exclusion in (7), chain endpoints in (8), and three-component descent
before promotion.
