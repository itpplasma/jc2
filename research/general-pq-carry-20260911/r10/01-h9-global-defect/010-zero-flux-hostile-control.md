# Hostile control: zero global-style flux and full local source still need descent

Status: AUTHOR PROOF of a falsifier; no H9 closure. Decision: FOLLOW THROUGH
with the complete inverse-image constraints of 008, not a weakened system.
The beta,h,k,C below are the R9-02 contact data independently replayed by
our two checkers, for EITHER quadratic root.

## 1. A completion passing every local source/defect obstruction

Take

    F=h(z)*t^3, G=k(z)*t^4,
    4*h'*k-3*h*k'=C=4*beta*e!=0,
    Delta=(k^3-h^4)*t^12.

This complete finite Laurent pair has the exact source C*t^6. Every lower
row of its prescribed defect and source is zero. Thus all the local
obstructions of 002 vanish, its unique reconstructed pair is itself, and
its residue [t^-1](F*G_t) is zero. It passes the strengthened resonant
condition of 006 with d_S=R_old=0. This does NOT make it an actual globally
marked H6 pair.

## 2. The exact original source inverse exposes the failure

Use the SAME positive polynomial-center chart as the descended control:

    x=1+t^16+z*t^11, y=t^-4.

Writing v=(x-1)*y^4-1, the unique inverse pair in C(x,y) is

    P_hom=y^-12*v^9+y^-7*v^5+beta*y^-2*v,
    Q_hom=y^-16*v^12+(4/3)*y^-11*v^8
                       +(2/9+4*beta/3)*y^-6*v^4+e*y^-1.   (1)

To verify (1), note v=z*t^-5 in this chart and substitute y=t^-4.
For example y^-12*v^9 becomes z^9*t^(48-45)=z^9*t^3;
all other terms similarly give exactly F,G. The formulas retain the
original inverse, not a locally substituted independent contact pair.

Since v=-1+O(y^4) at y=0, P_hom has leading pole -y^-12 and Q_hom
has leading pole y^-16. Their remaining summands have strictly smaller
pole orders and cannot cancel these leading terms. Neither is a source
polynomial. Their deck congruences are nevertheless correct, because
(1) already lies in C[x,y,y^-1]. Thus deck descent and a zero source
moment are BOTH insufficient for polynomial descent.

The rational pair even has a constant nonzero source:

    J_xy(P_hom,Q_hom)=-beta*e.

Indeed the chart determinant is -4*t^6 and its pullback Jacobian is C*t^6;
injectivity of this rational-field substitution gives the stated identity.
This use of injectivity is equality of rational functions, not an
associated-graded or polynomial-image argument. A direct coefficient
check is also possible using v,y and J_xy(v,y)=y^4.

## 3. Precisely what the control refutes

It refutes the implication

    complete local source + one full defect + all row obstructions
    + zero resonant moment + correct deck congruence
        => original polynomial descent / universal H9.

It does NOT refute Theorem 11, which includes the literal inverse support
and endpoint equations. Nor is it a JC2 counterexample: the poles in (1)
explicitly violate polynomiality. The condition that all original marks
be retained in GD-EMPTY is essential, not redundant bookkeeping.

This control explains why the current new moment cannot honestly be
announced as terminal closure. The remaining task is to exclude the
intersection with the COMPLETE marked source image, not to prove that
the unmarked local source/defect system is empty; the latter is false.

Predictions frozen before any direct replay of this new control: exact
pullback of (1) gives F,G; J_xy is -beta*e on both roots; all extra source
rows vanish; the poles have exact orders 12 and 16; and the Laurent flux
is zero. The proof above is symbolic and does not depend on a finite
parameter sweep.
