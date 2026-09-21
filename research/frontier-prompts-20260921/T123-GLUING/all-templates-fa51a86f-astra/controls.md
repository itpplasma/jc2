# Exact controls and a repair of the integer-local-degree mechanism

21 September 2026. AUTHOR calculations; independent review PENDING.
This file is supplementary to the all-template consumer, not a competing
proof of the root owner's local-degree theorem. NOT PUSHED.

## 1. A genuine finite quotient germ of degree four

On C^2 with coordinates (s,t), put

    P=t^4+s t,
    Q=t^6+(3/2)s t^3+(3/8)s^2.

Both polynomials are invariant under simultaneous sign change. The quotient
Y=C^2/{+1,-1} has invariant coordinates U=s^2, V=st, W=t^2 and equation
`UW=V^2`. On Y the map is

    pi(U,V,W)=(W^2+V, W^3+(3/2)VW+(3/8)U).

This is a finite map, not just a proposed local permutation record.
Indeed set P=W^2+V and Q=W^3+(3/2)VW+(3/8)U, invert the triangular change
of variables, and obtain the exact presentation

    C[Y] = C[P,Q,W]/(W^4-6PW^2+8QW-3P^2).

The coefficient of W^4 is one. The ring is therefore free of rank four
over C[P,Q], with basis 1,W,W^2,W^3. This proves that pi is finite flat
of degree four. On setting P=Q=0 its fibre is W^4=0, so its only set-theoretic
point is the origin. The local degree there is also four.

The index-cover Jacobian and cusp pullback are

    J(P,Q)=-(3/4)s^2,
    Q^2-P^3=s^3(9s+8t^3)/64.

The simultaneous sign action is free away from the origin. Hence the only
critical prime on Y is the image M of s=0, with ramification index e=3.
On M, the coordinate W gives `W -> (W^2,W^3)`, so its degree to the cusp
normalization is one. The surface quotient order is H=2. The owner's LD
formula gives `3*2*2*3/(2*(2+3)-1)=4` and retained defect r=1, exactly.
Dropping H instead gives 9/2, an incorrect local degree.

The index cover has degree EIGHT, not four. This is another distinct degree
which must not be confused with e=3, H=2, or the target branch orders 2,3.
The smooth retained branch on the index cover is 9s+8t^3=0. Its quotient
normalization has coordinate W and target normalization parameter -W/3;
therefore its normalized degree on Y is one.

There is no Keller counterexample here. Removing M from Y leaves U!=0,
which is C* x C, with coordinates (U,V) and W=V^2/U. Its Euler
characteristic is zero and its fundamental group is Z, so it fails the
plane-source tests. Its local Euler ledger is `4-3-1=0`. It does not
supply the (3,7) actual cap equation: e=3 does not divide 10H-1=19.
This control validates the LOCAL quotient-degree interface, not source
realization, cap gluing, or T1/T2.

## 2. Why integer LD and a canonical cap equation do not suffice

Here is an exact false positive for that proposed implication, not an
actual finite source germ. Take target branch (a,b)=(3,5), H=2, e=19,
a_cap=1, S=10. Then

    e*a_cap=SH-1=19,
    LD=eHab/(H(a+b)-1)=38.

Both the cap identity and the integer local-degree test pass.
Assume additionally that an index-cover realization has positive coprime
integer source weights (w,h) and target weights (aHh,bHh), with critical
Jacobian a unit times s^(e-1). Comparing weights gives

    e w = (H(a+b)-1)h.

Thus (w,h)=(15,19) and the target weights would be 114 and 190.
A weighted homogeneous coordinate polynomial can be nonzero on t=0 only
if its target weight is divisible by w. Neither 114 nor 190 is divisible
by 15. Therefore BOTH coordinate polynomials vanish on the entire s-axis,
and the map cannot be finite. This proves the finite-axis lemma in this
weighted category.

The first invalid implication was

    integral local degree + canonical cap equation => finite germ.

The numbers above refute sufficiency in the explicit weighted category.
They do not prove that an arbitrary unweighted germ has these coordinates;
that requires the compact-action/source producer. The main proof does NOT
use this extra weighted producer. It lets the E8 case pass the arithmetic
and excludes its global assemblies by their ACTUAL signed determinants.
The weighted argument is a diagnostic and calibration, not a covert new
premise in Theorem A.

## 3. A numerical record which needs the signed determinant

Take c=16, e_j=19, alpha_j=2, a_j=1 for every cap, and

    mu=609, M=304, d=305, Delta=304, A=B=0.

The local E8 arithmetic has n_j=38 and r_j=19. The source-looking Euler
ledger is `609-304-304=1`; the half-degree condition is `304<=609/2`.
The proposed cycle counts are 203 for x, 87 for y, and 321 for m, so
`203+87+321-609=2`, the planar Euler value. All added caps are regular.

This is only a NUMERICAL record: no transitive permutation representation,
actual exterior, actual target curve, or algebraic cap realization is
asserted. It must not be called a T123 counterexample. Nevertheless it
exposes the precise information lost on deleting the signed filling test:
with the actual proposed slopes m_j-2h, its filling coefficient is
`609/21-32=-3`, and its first-homology order would be 3, not 1.
The other two numerical residues have orders 5 and 9; see proof.md.

## 4. Preserve the fixed-cusp unbounded-defect control

For every integer k>=1, the existing control in
T123/retention-separation/03-fixed-cusp-ramification-control.md is

    P=t^2+s^(2k),
    Q=t^3+(3/2)s^(2k)t.

The exact identities are

    J=3k s^(4k-1),
    Q^2-P^3=-(1/4)s^(4k)(3t^2+4s^(2k)).

Its finite degree is 6k, its single missing critical axis has e=4k,
normalized residue degree one, and retained defect 2k. These assertions
hold for arbitrary k, not only for a computed range. For finiteness use
the triangular monic presentation

    t^3-3Pt+2Q=0,
    s^(2k)+t^2-P=0.

It is an exact presentation of C[s,t] over C[P,Q], obtained by eliminating
s^(2k) from the defining equations, and gives free rank 3*(2k). The two
retained branches have equations t=c s^k with c^2=-4/3; their target
normalization parameter is (-c/2)s^k. Their normalized degrees are k,
not one. The root LD formula gives `4k*6/4=6k`, exactly as required.

The defect 2k is unbounded while the target cusp remains fixed. In
particular k=2 defeats a putative bound by the cusp Milnor number 2.
Orevkov's full-bijectivity hypothesis does not hold on these retained
branches for k>1. The etale open source is C* x C, not A^2; its Euler
ledger is `6k-4k-2k=0`. No part of our consumer may reject this valid local
family by assuming retained normalized degrees are one.

## 5. Additional local positive checks

Two simple smooth-source germs used to calibrate the all-empty-tail case
are

    A4: P=t^2+s,
        Q=t^5+(5/2)s t^3+(15/8)s^2 t,
        J=(15/8)s^2, e=3, degree=5;

    E6: P=t^3+s t,
        Q=t^4+(4/3)s t^2+(2/9)s^2,
        J=-(4/9)s^2, e=3, degree=6.

For weights (2,1) and (2,1), their respective weighted target degrees
are (2,5) and (3,4). The specialized resultants at s=1 are nonzero and
s=0 gives only the origin, so the maps are finite. The weighted complete
intersection lengths are 5 and 6. They calibrate the local defect values
2 and 3. Again they do not provide global Keller source data.

## 6. Actual verification

The two scripts record versions, exact outputs, and their own SHA-256
hashes. `check_germs.py` differentiates and expands the displayed
polynomials, verifies the triangular quotient presentation both ways,
and treats k symbolically. `check_all_templates.py` uses exact fractions
and divisor lists whose exhaustion was proved. The mutation controls erase
one hypothesis at a time; their passing means a bad simplification was
DETECTED, not that a mutated record is a valid source.
