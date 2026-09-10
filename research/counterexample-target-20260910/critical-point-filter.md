# The critical-point filter kills the template family outright, and points at the interior

10 September 2026. CONTROLLER PROOF plus exact checks. Supersedes the weaker
telescoping result of template-obstruction.md for this family. No JC2 claim.

## 1. The filter

For a Keller pair, P_x Q_y - P_y Q_x = c != 0 forces (P_x,P_y) != (0,0)
EVERYWHERE. So:

    if P has a complex critical point, NO polynomial Q of ANY degree is a
    Keller partner for it.

Classical and elementary. Its force here is as a cheap filter on candidate P.

## 2. Theorem: the whole template family fails the filter

Let a>=1, p>=2 and F in C[y] with deg F=d>=2, and put

    H=y+x^a F(y),      P=H^p+x.

Then P has a complex critical point, so no Keller partner exists for it.

Proof. P_y=p H^(p-1) H_y with H_y=1+x^a F'. If H=0 then P_x=1, so a critical
point needs H_y=0, i.e. x^a=-1/F'. Then

    H=y-F/F'.

Since deg F=d>=2, F/F' has degree one with leading coefficient y/d, so H has
degree one with leading coefficient (d-1)/d != 0; H is NONCONSTANT precisely
because d>=2. Next P_x=p H^(p-1) a x^(a-1) F+1=0 with x^(a-1)=x^a/x gives
x=p a H^(p-1) F/F'. Substituting into x^a=-1/F' gives the single consistency
equation in y

    R(y) = (p a H^(p-1) F/F')^a F' + 1 = 0.                       (R)

Its numerator has degree a*p+d-1 >= 2 in y by the leading-term count
H^(p-1) ~ y^(p-1), F/F' ~ y/d, F' ~ y^(d-1). A nonconstant polynomial over C
has a root; roots meeting F'=0 or the denominator are finitely many and are
excluded by the degree count. Any remaining root supplies y_0, then x_0 from
x^a=-1/F'(y_0), and (x_0,y_0) is a critical point of P. QED

Verified exactly: for (a,p,F) equal to (2,6,y^3+y), (2,6,y^2), (1,2,y^2),
(2,2,y^2+1), (1,3,y^2+y), (3,4,y^3), (2,3,y^2+y+1) and (2,6,y^4+y^2), the
numerator of (R) has degree 36, 13, 3, 8, 6, 14, 12, 37 in y and every root is
usable, so a critical point exists in all eight.

## 3. Consequence for the arbitrary-jets family

That family is exactly P=H^6+x with H=y+x^(K+1)(y^(K+2)+y^K), so F=y^(K+2)+y^K
has degree K+2>=3. It therefore fails the filter for every K. This is STRICTLY
STRONGER than template-obstruction.md, which showed only that its particular Q
fails: here NO Q of any degree can work. The telescoping identity remains
correct and remains useful as the closed form of the truncation boundary term,
but as an exclusion of that family it is subsumed.

Credit: the critical-point shortcut for this family was supplied by the user;
the proof and the checks above are written here.

## 4. Why this matters for the search, and where it points

A Keller P is a polynomial with NOWHERE-VANISHING gradient. That is a severe
condition and it is cheap to test, so it should be the FIRST filter applied to
any candidate in the (72,108) sector before any bracket computation.

More importantly it meets the dictionary lane's finding head on. That lane
proved (its Theorem N) that neither chart end is a dicritical place, for every
admissible sector, and concluded that every boundary component is an
infinitely-near place INVISIBLE to the toric picture, because the rectangle and
aligned-row theorems deliberately leave the interior coefficients free and
those interior coefficients carry the entire Puiseux data of the boundary.

The critical-point condition constrains exactly those interior coefficients.
The Newton polygon and the leading rows say nothing about whether grad P
vanishes somewhere; that is decided in the interior. So the two findings point
at the same object from opposite sides:

    the boundary theory needs the interior coefficients;
    the nowhere-vanishing gradient constrains the interior coefficients;
    the normal form currently leaves them free.

PROPOSED PRODUCER. Impose nowhere-vanishing grad P on the two-line normal form
and determine what it forces on the interior coefficients, then feed that into
the boundary budget. This is the first candidate this session that acts on the
free part of the normal form rather than on its leading data, and it is not any
of the four refuted shapes. It is a proposal, not a result.

NON-CLAIMS: no exclusion of any sector; no statement that a nowhere-vanishing
gradient is achievable or not in the sector; no independent review.
