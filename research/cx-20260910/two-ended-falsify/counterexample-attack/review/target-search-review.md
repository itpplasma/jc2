# Independent review of the degree-(72,108) sparse search

VERDICT: PASS at the stated family and mate-degree bounds.

Frozen base: `f136afd39398ff2b65e0129edf8b905e650141c1`.
Frozen SHA256 inputs:

- `sparse/target_search.py`:
  `50ac094d398f394af41d98c363ed0c4da17bc6dce88f0bc0197423c147153477`.
- `sparse/search.py`:
  `0119d5c8b7179339dd18d949d0a3bd622ae85bcd2e0c0a7bbb67e7dcb8f63607`.
- `sparse/target-certificates.json.gz`:
  `d608f429841db9091fa4cf433b117c7a39d0f8288dad958d463d42ae2580297d`.

## Gradient pruning proof

For P=x+x^A*y^B+c*x^r*y^s, set
u=x^(A-1)*y^B and v=x^(r-1)*y^s on the source torus.
Direct differentiation gives

    P_x=1+A*u+c*r*v,
    (y/x)*P_y=B*u+c*s*v.

If s, rB-sA and (A-1)s-B(r-1) are all nonzero, the prescribed

    u=s/(rB-sA),  v=-B/(c*(rB-sA))

are nonzero and make both derivatives zero. The exponent determinant
being nonzero guarantees a torus solution: choose complex logarithms of
u and v, solve the invertible two-by-two linear system for logarithms of
x and y, and exponentiate. This also covers r=0, where v has a negative
x exponent. No integrality of a logarithm choice is required.

For s=0,r>=2, the axis y=0 instead gives P_y=0 and
P_x=1+c*r*x^(r-1). Its nonzero complex root is a critical point. Every
critical-point certificate excludes all polynomial mates Q, irrespective
of their degree, since their Jacobian must vanish at that point.

## Independent verification

The verifier `verify_target.py` imports neither search program. SymPy
directly differentiates the source monomials. For each of 5,248 torus
records it evaluates the resulting derivative coefficients at the
prescribed nonzero monomial values and verifies both derivatives vanish,
as well as the nonzero exponent determinant. For each of 124 axis
records it directly verifies the specialized derivative polynomials and
the nonzero root equation.

For the remaining 29 records it independently differentiates each Q
monomial in 0<=i<=48,0<=j<=60 against the source monomials and pairs the
resulting polynomial coefficients with the supplied exact functional.
All 86,681 monomial pairings vanish and all 29 functionals take value one
on 1. There are 2,989 Q monomials, including the constant. These
certificates exclude every complex-coefficient Q in that rectangle;
rescaling also excludes any nonzero constant Jacobian there.

Independent family enumeration checks all 5,401 distinct cases:
the baseline plus every allowed single lower exponent in
[0,32] by [0,40], except (0,0),(1,0),(32,40), with coefficient in
{-2,-1,1,2}. This coverage check is distinct from the derivative oracle.
All inputs remained unchanged during verification. The exact hashes,
counts and verifier digest are recorded in `target-verification.json`.

FIRST BAD BRIDGE: none in either gradient pruning or the bounded linear
certificate exclusion.

REPLACEMENT ARGUMENT: none needed.

NON-CLAIMS: The 29 linear-certificate records are not proved to have no
mate outside the specified rectangle. No general reduction theorem for
that degree cutoff is supplied by this audit. The family fixes the first
component to one added lower monomial with four possible coefficients;
it is not exhaustive over all first components in the sector. The sector
notation and displayed total top degrees do not by themselves establish
every additional normalization or residual-sector hypothesis.

REOPENING CONDITION: Any broader coefficient family or degree rectangle
requires further certificates or an independent general theorem. The
5,372 critical-point exclusions already apply to arbitrary polynomial
mates and need no repeated higher-degree mate search.
