# Every nonconstant target polynomial has a retained-line pole

30 September 2026. Controller supplement to the frozen Laurent control.
Keep the original R=C[P,Q] inside C[x,y,y^(-1)] and nu=ord_(y=0).
The stronger source-transfer assertion is

    R intersect C[x,y] = C.                         (N)

Thus no nonconstant polynomial target expression in this control even
belongs to the original complete plane-source ring. This is a uniform
obstruction to repairing the control by polynomial target substitution,
not just failure of its two chosen generators. It does not exclude any
actual plane Keller pair, because the control already violates that source
contract. Independent review pending.

## A finite algebraic basis

In R define

    h=9*Q^2-4*P^3,
    g=h^3+27*P^2,
    A0=C[P,g].

P and g are algebraically independent: g is a nonconstant polynomial
of degree six in Q over C[P]. The identity

    (9*Q^2-4*P^3)^3+27*P^2-g=0

is monic in Q after division by 729. Eliminating g gives precisely
C[P,Q], so R is free of rank six over A0 with basis Q^i, 0<=i<=5.
The triangular changes h^j*Q^epsilon, 0<=j<=2, 0<=epsilon<=1, have
diagonal constants 9^j and yield another basis. Therefore every target
polynomial has a unique finite expansion in monomials

    P^i*g^k*h^j*Q^epsilon,
    i,k>=0, 0<=j<=2, epsilon in {0,1},

with coefficients in C.

## Leading residues cannot cancel

The original source-coordinate formulas give the following exact leading
terms for the retained-line valuation, whose residue field is C(x):

    P = y^(-6) + higher terms,
    Q = -(2/3)*y^(-9) + higher terms,
    h = -3*y^(-4) + higher terms,
    g = 54*x*y^(-10) + higher terms.

The last cancellation is essential: h^3 starts with -27*y^(-12),
while 27*P^2 starts with +27*y^(-12). Their next terms leave the
nonzero coefficient 54*x. Here x is transcendental in the residue field,
not a chosen numerical source value.

Each basis monomial has pole order

    d=6*i+10*k+4*j+9*epsilon,

and nonzero leading residue proportional to x^k. For a fixed d, parity
determines epsilon. For a fixed k as well, the equality

    3*i+2*j+5*k=(d-9*epsilon)/2

determines j uniquely modulo three, hence uniquely in {0,1,2}, and then
determines i. Consequently distinct basis monomials of the same pole
order have different powers x^k in their leading residues. Those powers
are linearly independent over C, so the leading pole cannot cancel in
any nonzero expansion.

Every nonconstant target polynomial has at least one basis monomial
with positive d; its largest d is positive and survives. Thus its
retained-line valuation is negative. All polynomials in C[x,y] have
nonnegative valuation, proving (N).

## Source extension remains the missing premise

The complete Jacobian, shear, missing-line motion, exact primitive and
finite completion all coexist with this barrier. A hypothetical closing
argument based only on those structures cannot force source-polynomial
membership: in this model it would have to turn every nonconstant target
polynomial's negative retained-line valuation into a nonnegative one.
The barrier changes neither the source coordinates nor literal R.
It leaves the original plane-source U3 claim untouched.
