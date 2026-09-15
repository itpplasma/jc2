# H10: the canonical degree-5/7 subfield is itself Darboux

**AUTHOR PROOF; independent review pending. Full H10 A/B remains OPEN.**
GPT-5.6 Sol, 15 September 2026.
Branch: `worker/r7-h10-endpoint-finite-systems-gpt-6-astra-pro-20260915`.
This note consumes the corrected primitive and canonical-subfield theorem already
on this worker branch. It adds no hypothesis on a prospective marked pair.

## Working packet

TERMINAL CLAIM: exclude the exact R6 two-endpoint system on A and B.
ESTABLISHED HERE: the canonical prime-degree subfield has an explicit rational
constant-Jacobian coordinate pair. The full marked equation becomes one
constant Poisson-bracket equation in an explicit degree 5 or 7 extension.
FIRST GAP: prove that the two marked polynomial lattices cannot contain a pair
with that bracket. The field reduction itself is not an emptiness theorem.
FALSIFIER: a sign error in the two Jacobians, a different canonical field, or
an extension degree smaller than 5/7.
FORBIDDEN: rational Keller coordinates are polynomial coordinates; the prime
extension degree is the degree of the hypothetical polynomial Keller map;
trace of a product is product of traces; trace preserves the descended ring.
CHECK: `check_r7_h10_canonical_darboux.py` rebuilds all identities directly.

## 1. The primary chart and corrected primitive

Use the actual primary H5 chart

    x=(1+T^-1) z^2 T^6,        y=(z T^3)^-1.              (1)

It is birational: with u=x y^2,

    T=(u-1)^-1,                z=(u-1)^3/y.               (2)

Direct differentiation gives

    J_(z,T)(x,y)=-T.                                      (3)

For beta=1 the two surviving angular forms and their corrected primitives are

 A: H=z(z-1)^4(z-a),  2a^2-5a+5=0,
    R=z(z-1)(z-a)(z-(5-a)/3), C_R=-5(a+1)/6, L=5;
 B: H=z(z-1)^5,
    R=z(z-1)(9z^2-21z+14)/9, C_R=-14/9, L=7.

In both cases

    3R'-2(H'/H)R=C_R != 0,             L=2e-3.            (4)

Both roots of the A quadratic are retained. General nonzero beta is recovered
by H_beta(z)=beta^6 H(z/beta), R_beta(z)=beta^4 R(z/beta), which changes
C_R by beta^3 and none of the arguments below.

## 2. Canonical rational Darboux coordinates

Define in K=C(z,T)

    X=H(z) T^3,
    Y=R(z)/(H(z) T).                                     (5)

**Theorem 1.** These satisfy

    J_(z,T)(X,Y)=-C_R T,
    J_(x,y)(X,Y)=C_R in C*.                              (6)

Hence X,Y are algebraically independent and K0=C(X,Y) is a rational
symplectic subfield of K.

*Proof.* From (5),

 X_z=H'T^3, X_T=3HT^2,
 Y_T=-R/(HT^2), Y_z=(R'H-RH')/(H^2 T).

Thus

 J_(z,T)(X,Y)
 =T[-3R'+2(H'/H)R]
 =-C_R T

by (4). Divide by (3) to obtain the second identity. A nonzero Jacobian
precludes algebraic dependence. QED.

This is an exact rational Keller pair. It is deliberately NOT polynomial in
x,y, so it is a control against applying the polynomial Jacobian conjecture
to rational maps.

The coordinates agree with the previous canonical generators. If
U=H T^3 and V=R T^2, then

    X=U,                 Y=V/U,

so C(X,Y)=C(U,V). In particular all earlier intersection and trace results
concern this same field, not a new auxiliary construction.

## 3. One explicit prime-degree equation

Put gamma=(5-a)/3 and

    D_A=z(z-a)(z-gamma)^3,
    D_B=z(z^2-7z/3+14/9)^3.                              (7)

The corrected primitive identities give

    H^2/R^3=(z-1)^L/D(z).                                (8)

On the other hand (5) gives

    1/(X Y^3)=H^2/R^3.

Therefore z satisfies the single equation

    D(z)=X Y^3 (z-1)^L.                                  (9)

The two coefficient polynomials in the equivalent equation
q D(z)-(z-1)^L, q=1/(XY^3), are coprime and it is primitive and linear
in q. Hence it is irreducible over C(q), and therefore over C(X,Y) after
treating Y as an independent transcendental parameter. Consequently

    [K:C(X,Y)]=L = 5 on A, 7 on B.                       (10)

Equivalently, one can use the already proved degree-L canonical-subfield
theorem. Here (9) makes the extension visible directly. Since L is prime,
every marked component which is outside K0 and nonconstant over K0 is a
primitive element; the previous polar theorem proves exactly that for every
full marked component. This prime-degree statement is FIELD primitivity,
not non-compositeness of a plane polynomial.

## 4. The exact reformulation of the remaining Keller equation

Let partial_X,partial_Y be the two derivations of K0. Since K/K0 is finite
separable, they extend uniquely to K. Define

    {A,B}_0=A_X B_Y-A_Y B_X.                              (11)

By Theorem 1 and the chain rule, for every A,B in K,

    J_(x,y)(A,B)=C_R {A,B}_0.                             (12)

Thus a hypothetical full marked pair satisfies the original source equation
J_(x,y)(F,G)=kappa exactly when

    {F,G}_0 = kappa/C_R in C*.                            (13)

The H10 problem at this shape can therefore be phrased without either local
chart: find two members of the two fixed marked polynomial lattices inside
the explicit prime extension (9) whose canonical bracket is a nonzero
constant. The two endpoint systems are precisely the conditions selecting
those lattices inside K.

This reformulation does not solve (13): the rational field K certainly has
many Darboux pairs. The load-bearing input still has to be polynomial descent
plus both marked faces.

## 5. Trace commutes with the canonical derivations

**Lemma 2.** For any A in K and delta in {partial_X,partial_Y},

    delta Tr_(K/K0)(A) = Tr_(K/K0)(delta A).              (14)

*Proof.* Over an algebraic closure of K0, the separable extension has L
embeddings sigma_i. The derivation extends uniquely to that algebraic closure,
so uniqueness gives delta(sigma_i A)=sigma_i(delta A). Summing proves (14).
This is also immediate from the companion-matrix definition of trace after
implicit differentiation of (9). QED.

For any prospective F,G define the rational one-form on the base

    alpha=Tr_(K/K0)(F dG).                                (15)

Using (14) and (13),

    d alpha
      = Tr(dF wedge dG)
      = L*(kappa/C_R) dX wedge dY.                        (16)

Hence

    alpha-L*(kappa/C_R) X dY                              (17)

is a closed rational one-form on the (X,Y)-plane.

Equation (16) is an intrinsic source-cokernel identity. It is weaker than the
desired contradiction because rational closed one-forms can have logarithmic
residues, and the previous theorem shows raw traces of marked components acquire
poles on the base. In particular one must NOT replace alpha by
Tr(F)dTr(G), nor assert it is polynomial.

## 6. Where this reduces the next proof

The earlier coefficient formulation uses thousands of marked coefficients but
is affine-linear in G. The present theorem shows that its geometric content
lives in a fixed prime extension of degree only 5 or 7. A terminal argument can
therefore be sought in one of two equivalent forms:

1. expand F and G in the K0-basis 1,z,...,z^(L-1) using (9), impose (13), and
   prove the two marked lattices are incompatible with nonzero source; or
2. compute the polar divisor and residues of (17), subtract the forced polar
   principal parts supplied by the opposite face, and prove that the resulting
   closed form cannot have the required finite-end mark.

Both formulations automatically use the SAME global coefficients at both ends.
They are preferable to a fixed maximal-minor pivot because no coefficient
minor is inverted.

## First gap

Prove that the marked polynomial lattices selected by the finite H face and
opposite polar face contain no F,G satisfying (13) with kappa nonzero. Theorem
1 reduces the ambient function-field complexity to degree 5/7 but does not
supply that final lattice obstruction.

## Controls

The rational pair X,Y itself has nonzero constant plane Jacobian, so a theorem
excluding all rational degree-L Darboux pairs would be false. The zero-source
marked compositions S^m,S^n remain allowed. The full-marked sourced-contact
controls remain allowed because they fail the homogeneous windows, not the
field identity. The Abhyankar variable-source pair and triangular polynomial
automorphisms are untouched. No degree of this auxiliary extension is called
the geometric degree of a hypothetical counterexample.
