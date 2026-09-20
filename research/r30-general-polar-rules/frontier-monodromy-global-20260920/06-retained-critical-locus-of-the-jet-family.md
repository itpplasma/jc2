# A retained critical-point obstruction to completing the deep-jet family

20 September 2026. **AUTHOR-PROOF; independent review required.**
This continues note 04 in the SAME original polynomial ring. It identifies
an explicit finite affine failure of its non-Keller controls, independently
of the deliberately added high-degree term in the second component.
The critical-point method is elementary and is already used in the older
Poisson-family exclusions. No historical novelty is claimed.

## 1. A restriction for every invariant first component

Work in C[x,y] and set

    r=x^2 y^2-x,   w=x y^2,   s=2w-1.

For ANY polynomial f(R,Y) in C[R,Y], put P(x,y)=f(r,y). Consider the actual
source curve

    C: 2xy^2=1,
    y=t in C*,   x=1/(2t^2),   r=-1/(4t^2).

Define its Laurent restriction

    p_C(t)=f(-1/(4t^2),t) in C[t,t^-1].                  (1)

Since r_x=s, one has P_x=0 at every point of C. On C, the chain rule and
P_x=0 show

    P_y(1/(2t^2),t)=p_C'(t).                            (2)

Consequently a polynomial Jacobian mate for P requires p_C'(t) to be
nowhere zero on C*. The units in C[t,t^-1] are c t^k. Since a Laurent
polynomial derivative has zero t^-1 coefficient, integrating this unit
condition gives the necessary restriction

    p_C(t)=c_0+c_1 t^k,   c_1!=0,   k in Z minus {0}.  (3)

This conclusion uses neither a finite normalizer nor a bound on the
second component. If p_C is constant, every point of C is critical and
there is certainly no mate. If its derivative is not a unit, a nonzero
complex root t0 supplies the exact critical point (1/(2t0^2),t0) of P.

Condition (3) is NOT asserted sufficient. For example P=y satisfies it
and has a polynomial mate in the original plane; the mate need not
extend to the enlargement S from note 04. One must not silently replace
an original-plane statement by a no-mate statement only inside S.

## 2. All separated nonconstant potentials are excluded

**Theorem.** Let p and A be arbitrary nonconstant polynomials in one
variable. Then

    P(x,y)=p(x^2y^2-x)+A(y)                             (4)

has a critical point in the original affine plane. Therefore
J(P,Q) cannot be a nonzero constant for ANY polynomial Q in C[x,y].
No degree bound, source symmetry of Q, or extension to S is assumed.

Proof. Let d=deg p>=1 and a=deg A>=1. Restriction (1) is

    p_C(t)=p(-1/(4t^2))+A(t).

It has a genuine pole at t=0 and a genuine positive-degree polynomial
part at infinity. More explicitly

    t^(2d+1) p_C'(t)
      =t^(2d+1) A'(t)
        +(1/2)t^(2d-2) p'(-1/(4t^2))                  (5)

is a polynomial of degree 2d+a. Its constant coefficient is

    (d/2)*lc(p)*(-1/4)^(d-1),

which is nonzero. Its leading coefficient comes from A' and is nonzero.
It therefore has a complex root t0, and every root is nonzero. Equation
(2) now gives P_x=P_y=0 at (1/(2t0^2),t0). Evaluating J(P,Q) at that
point proves the no-mate conclusion for arbitrary Q. QED.

Counting with multiplicity, equation (5) records 2d+a critical parameters
on this retained curve. Distinctness is not claimed or needed. Multiple
roots are retained, and no generic coefficient assumption enters the
proof. Both nonconstancy hypotheses are material: p constant and A=y
would give a coordinate with an actual polynomial mate.

## 3. Exact application to every finite-depth control in note 04

Every constructed first component there is

    P_D=r^2+A_D(y),   A_D'(0)=1.

Thus the theorem applies to EVERY depth D. Its critical parameters are
precisely the nonzero roots, on the curve C, of

    4t^5 A_D'(t)-1=0.                                  (6)

For any such t0,

    (x0,y0)=(1/(2t0^2),t0),
    P_D,x(x0,y0)=P_D,y(x0,y0)=0.

These points are in the ORIGINAL affine source and lie off y=0. They
are not missing boundary points or artifacts of a localization. Therefore
neither deleting the high-degree term from Q nor replacing Q by an
arbitrarily high-degree polynomial can turn this fixed P_D into a
Keller pair.

For the explicit D=1 control, A_1(y)=y, so the five critical parameters
are the roots of 4t^5-1. At the same time the fixed source collision
F(1,0)=F(-1,0)=(1,0) and the exact Jacobian-one behavior along y=0 from
note 04 remain valid. The failure is genuinely outside the controlled
line, even when the chosen normal depth is arbitrarily large.

## 4. Consequence for further discovery

This closes the particular completion question for the note-04 family:

    keeping P_D fixed and improving its polynomial second component
    can NEVER produce a Keller map.

It does not close the entire Danielewski / nonmonic source algebra. A
candidate can leave the invariant subring C[r,y], or its invariant first
component can pass (3); neither possibility is excluded here. The
arbitrary-depth family remains a strong same-source counter-control to
finite-depth arguments, not a construction converging to a certified
polynomial Keller counterexample.

This is a whole-original-source exclusion of the fixed first-component
family, not an additional necessary boundary equation. It explains why
the correct continuation must change the first component as well as the
boundary approximation, or prove a theorem for the complete source class.
Independent review should check the original-coordinate derivative (2),
the nonzero constant and leading coefficients in (5), and the distinction
between no mate anywhere in C[x,y] and no mate merely in S. No gate or
independent review is claimed by this author proof.
