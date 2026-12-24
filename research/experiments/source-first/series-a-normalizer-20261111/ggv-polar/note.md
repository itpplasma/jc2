# GGV's equation (3.8) as a factorization along the polar curve of Q

2026-12-24. Author only, not reviewed. Identities (3)-(6) are checked
symbolically, the strategy in "Open" is not a proof.

## Question

GGV 2013 (arXiv:1310.8249v3), Theorem 2: B = 16 if and only if (3.8), (3.9)
have a polynomial solution with mu0 != 0. GGV conjecture that every solution
has mu1 = mu2 = 0 (section 3.5). An argument valid for every deg q1 is
missing. This note gives (3.8) a form in which J = [P,Q] itself appears.

## Model

GGV's Theorem 1 form (section 3), with p_i, q_i in K[y]:

    P = x^3 y + x^2 p2 + x p1 + p0,   Q = x^2 y + x q1 + q0,
    [P,Q] = J := x^4 y + mu3 x^3 + mu2 x^2 + mu1 x + mu0,               (1)
    A := y p1 - q1 p2 + (3/4) q1^2.                                     (2)

## Derivation

Put xi := -q1/(2y), the zero of Q_x = 2xy + q1, and z := x - xi. The change
(x,y) -> (z,y) has Jacobian 1. With R := q0 - q1^2/(4y):

    Q = y z^2 + R,   P = y z^3 + alpha2 z^2 + alpha1 z + alpha0,
    alpha1 = P_x(xi, y) = A / y.                                        (3)

Comparing the coefficients of z^0 and z^2 in [P,Q] = J(xi + z, y)
(`check_polar_expansion.py`):

    J(xi, y)           = alpha1 R',                                     (4)
    J_xx(xi, y) / 2    = alpha1 + 3 y R' - 2 y alpha1'.                 (5)

Eliminating R' from (4), (5) with alpha1 = A/y:

    A (4 y A' - 6 A + y J_xx(xi, y)) = 6 y^3 J(xi, y),                  (6)

which is (3.8) term by term (`check_polar_identity.py`, A, A', q1 treated as
independent symbols). Here 16 y^3 J(xi, y) = q1^4 - 2 mu3 q1^3 + 4 mu2 y q1^2
- 8 mu1 y^2 q1 + 16 mu0 y^3, a polynomial in y.

## Results

- (6) states: on the curve Q_x = 0, J = P_x Q_y, and the polynomial
  y^3 J(xi, y) of degree 4 deg q1 factors as A times (4yA' - 6A +
  y J_xx(xi, y))/6. By (4), y^2 R' = y^3 J(xi, y)/A, and y^2 R' =
  q1^2/4 - y q1 q1'/2 + y^2 q0'. For mu3 != 0, comparing orders y^0 and
  y^1 gives: q0' is a polynomial if and only if A(0) = -mu3^2/4 and
  A'(0) = mu2, i.e. GGV's first two conditions (3.9). The sign A(0) = +mu3^2/4
  of GGV's example in section 3.1 gives q0' a pole y^-2.
- J is linear in y, so it is irreducible in K[x,y] if and only if
  gcd(x^4, mu3 x^3 + mu2 x^2 + mu1 x + mu0) = 1, i.e. mu0 != 0.
- In both solution families known for mu3 = 2 (see
  [kindS-certificate/result.md](../kindS-certificate/result.md)), A is the
  restriction of a factor of y^k J to the curve x = xi:
  - q1 = 2, A = -1 + mu2 y, mu1 = mu0 = 0: J = x^2 (x^2 y + 2x + mu2), and
    A = y (xi^2 y + 2 xi + mu2).
  - q1 = 2 + c y^3, A = -q1^2/4, mu2 = mu1 = mu0 = 0: J = x^3 (x y + 2), and
    A = -(y xi)^2.

- deg q1 = m >= 1 forces deg A = 2m by the top degree of (6): for
  deg A = d > 2m its left side has leading coefficient (4d - 6) a_d^2 != 0
  in degree 2d, and for d < 2m it has degree below 4m.
- deg q1 = 0 (q1 = mu3 = 2) is solved: (6) reads A (4yA' - 6A + 2 mu2 y) =
  6(-1 + mu2 y - mu1 y^2 + mu0 y^3), so deg A <= 1 by the top degree, and
  then A = -1 + mu2 y, mu1 = mu0 = 0.

## Open

- If A always comes from a factor of y^k J as above, then mu0 != 0 (J
  irreducible) leaves A = const * y^k or A = const * y^k J(xi, y). Both fail
  for m >= 1: A(0) = -mu3^2/4 != 0 forces k = 0, a constant A contradicts
  deg A = 2m, and deg y^3 J(xi, y) = 4m != 2m. With the case m = 0 above
  that would give B != 16 in every degree. There is no argument yet that A
  must come from a factor of J. This is the gap.
