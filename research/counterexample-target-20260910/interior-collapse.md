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

## 5. CORRECTION: Section 2 is WRONG. The collapse is 7 -> 4, not 7 -> 2

Reported by the user with the explicit counterexample P=x^2y^4+y, which
satisfies every support condition of Section 2 and has nowhere-vanishing
gradient, yet is not of the form x^2y^4+ax+b. Verified here.

THE ERROR. Section 2 asserts "a critical point on y=0 is avoided only if
c10!=0". False. P_x(x,0)=c10, so if c10=0 then P_x vanishes on the WHOLE line
y=0, and one instead needs P_y(x,0)=c11*x+c01 to be nowhere zero, i.e.

    c11=0  and  c01!=0.

That branch is admissible and Section 2 dropped it, then ran a cascade that
silently presupposed c10!=0.

THE CORRECTED CLASSIFICATION. With g=c13y^3+c12y^2+c11y+c10, eliminating x on
y!=0 gives, after clearing, E(y) of y-degrees 0..6 with [y^0]=2c10^2. There are
exactly two branches.

BRANCH A, c10!=0. The lowest term of E is the constant 2c10^2, so every higher
coefficient must vanish, and the cascade of Section 2 is then valid:
c11=c12=c13=c01=c02=0 and

    P = x^2y^4 + a x + b,   a!=0.                          (two parameters)

BRANCH B, c10=0, hence c11=0 and c01!=0. Then g=c13y^3+c12y^2 and

    E = y^5 [ (4c02-c13^2) y + (2c01-c12c13) ].

E has no root with y!=0 exactly when precisely ONE of the two brackets
vanishes; if both vanish then E is identically zero, P_x and P_y share a
component, and critical points exist. So branch B is

    P = x^2y^4 + c13 x y^3 + c12 x y^2 + c02 y^2 + c01 y + c00,  c01!=0,
    with exactly one of  4c02=c13^2,  2c01=c12c13.             (four parameters)

Verified: P=x^2y^4+y lies in the first case with 4c02-c13^2=0 and
2c01-c12c13=2, and has zero critical points; two further generic members of
each case were checked and also have none.

CONSEQUENCE. The reduction is from seven free interior coefficients to a union
of a two-parameter and a FOUR-parameter family, not to two parameters. The
constraint is real but far weaker than Section 2 claimed, and the phrase
"collapses almost completely" in the surrounding commit message is wrong.
Section 3's honest verdict is unaffected: sector (1,2,3) remains open, and
whether the constraint strengthens as alpha*p grows is still the decisive
question. Section 2's caveat that the linear-in-x structure makes this sector
special now cuts even harder, since even there the collapse is partial.
