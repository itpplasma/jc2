# Imposing nowhere-vanishing gradient on the normal form: first computations

10 September 2026. CONTROLLER COMPUTATION, exact. Partial: one sector fully
resolved, the next not. No JC2 claim, no exclusion of any sector.

## 1. Method

For sector shape (alpha,beta,p) build the general P with support in the
rectangle [0,alpha*p]x[0,beta*p], corner coefficient 1, pure top row
[y^(beta p)]P=x^(alpha p), pure right column [x^(alpha p)]P=y^(beta p), and the
signed strip j-i<=(beta-alpha)p. Then impose the Keller-necessary condition

    grad P vanishes nowhere on C^2,

which follows from P_x Q_y - P_y Q_x = c != 0 and is a condition on P ALONE.
This acts on exactly the interior coefficients that both boundary lanes
identified as the load-bearing free data.

## 2. Sector (alpha,beta,p)=(1,2,2): the interior collapses to two parameters

Seven free interior coefficients. Since alpha*p=2, P_x is linear in x, so
P_x=0 gives x=-g(y)/(2y^4) with g=c10+c11 y+c12 y^2+c13 y^3, and substituting
into P_y and clearing denominators gives a polynomial in y with y-degrees 3..9
and coefficients

    [y^9]=2(4c02-c13^2), [y^8]=2(2c01-c12c13), [y^6]=2(c10c13+c11c12),
    [y^5]=2(2c10c12+c11^2), [y^4]=6c10c11, [y^3]=4c10^2.

A critical point on y=0 is avoided only if c10!=0. Then the lowest term is
y^3, so every higher coefficient must vanish, and the cascade forces in order
c11=0, c12=0, c13=0, c01=0, c02=0. Hence

    P = x^2 y^4 + a x + b,   a != 0,

and this really does have nowhere-vanishing gradient: P_y=4x^2y^3 vanishes only
on x=0 or y=0, where P_x=a!=0. It satisfies the corner, both pure rows and the
strip. So a SEVEN-parameter interior collapses to TWO parameters, and the
surviving shape is essentially unique.

This is a genuinely new kind of reduction here: it is not a leading-data
statement, and it is not one of the four shapes refuted earlier today.

## 3. Sector (alpha,beta,p)=(1,2,3): NOT resolved

Fifteen free interior coefficients. Now alpha*p=3, so P_x is quadratic in x and
the elimination is a genuine resultant. Res_x(P_x,P_y) has y-degrees 5..22, so
the requirement that it be a nonzero constant times a power of y is an
overdetermined system of about eighteen equations in fifteen unknowns. Its top
coefficient is

    9(4c14^3 c3 - c14^2 c8^2 - 18 c14 c3 c8 + 27 c3^2 + 4 c8^3),

the discriminant of a cubic, so unlike the previous sector there is no cascade:
the system has nontrivial components and its solvability is OPEN.

HONEST STATUS. The dramatic collapse in Section 2 is partly an artifact of
alpha*p=2 making P_x linear in x. Whether the constraint stays as strong when
alpha*p grows is exactly what is not yet known, and it is the question that
decides whether this route is a producer or another dead end. Do not report
Section 2 as evidence that the route works.

## 4. Next step and tooling

python-flint 0.9.0 is now installed for exact polynomial arithmetic at the
sizes needed. The decisive computation is whether the overdetermined system of
Section 3, and its analogues for larger alpha*p, has solutions with the corner
and row normalizations intact. If the systems become inconsistent as alpha*p
grows, that is a producer acting on the interior; if they stay solvable, this
route joins the refuted list and should be reported as such.

NON-CLAIMS: no sector is excluded here; Section 2's sector has total degrees
(6,9) and is already classically excluded, so it is a method demonstration and
not a new exclusion; no independent review.
