# E checkpoint: literal Jacobian one is not the missing plane hypothesis

20 September 2026. **AUTHOR-PROOF; fresh Luna review pending.**
Authoring route: GPT-6 Astra Pro. Novelty: **NOVELTY-UNRESOLVED**. No CAS,
repository gate, Lean run, or independent review is asserted for this note.

Continuation initial main: `cc46c7fbacfe8883fdf34857dca2f3637542cc21`.
Checkpoint main: `d5a7c2025ce352f6c821dca47cccdfea2b12b47d`.
Pre-write ref: `eb411d67e7ce7e0c0bf0b397c77ff9cdd0d77e77`.
The new scoped Luna pass of this directory's finite-monodromy consumer was
read, as was E-GENERIC/03. The last comparison modifies PLAN and the route
ledger, not the mathematical inputs used here. No shared file is overwritten.

## 0. Claim and purpose

For EVERY integer k>=3, the formulas below give a smooth localized source
with all fibers of its selected first component irreducible, exact
J(P,Q)=1 in source coordinates, arbitrarily high generic genus, a singular
rational nonproper curve, and BOTH retained and missing sheets over a generic
point of that curve. Its complete generic E obstruction is nevertheless
nonzero.

Thus a source adapter using only exact Jacobian one, commuting lifts,
irreducible fibers, high genus, rational missing curves, or the existence of
retained sheets cannot prove E-GENERIC. The decisive difference remains the
WHOLE polynomial plane. This is not a polynomial Keller counterexample and
not a refutation of the reviewed E-SPECIAL consumer.

## 1. Source, finite normalization, and Darboux coordinates

Start with Y=A^2_(u,w) and

    p0=u+w^2,       q0=u*w+(2/3)*w^3.

Direct differentiation gives

    J_(u,w)(p0,q0)=u,
    w^3-3*p0*w+3*q0=0,      u=p0-w^2.                  (1)

The second line presents C[u,w] as the free rank-three algebra
C[p0,q0][w]/(w^3-3*p0*w+3*q0). Its generic degree really is three: over
C(p0), q0=p0*w-w^3/3 is a degree-three polynomial in the transcendental w.
The surface Y is normal and is the full finite normalization of the target
ring in its field. Its only ramification divisor is E={u=0}.

Keep U=Y minus E, NOT all of Y. On U put

    x=u,       y=u*w,       w=y/x.

These identify U with Spec C[x,x^(-1),y], and

    dx wedge dy = u du wedge dw = dp0 wedge dq0.       (2)

Apply the polynomial TARGET shear

    P=p0+q0^k,       Q=q0.                              (3)

Its inverse is p0=P-Q^k, q0=Q. Hence (2) proves the literal identity

    J_(x,y)(P,Q)=1                                     (4)

on this source, not just a nonconstant-unit Jacobian. The actual functions are

    Q=y+(2/3)*y^3/x^3,
    P=x+y^2/x^2+Q^k.                                  (5)

They are regular on U but NOT polynomials on the whole (x,y)-plane. The pole
of Q along x=0 is explicit; no cancellation or coordinate omission is hidden.
Also U has the nonconstant unit x and chi_c(U)=0.

## 2. Every closed P-fiber is irreducible and smooth on U

Writing q for Q, the full fiber in Y has the plane-curve presentation

    w^3+3*(q^k-t)*w+3*q=0.                            (6)

The maps between this curve and {P=t} in Y are w=w and
u=t-q^k-w^2, with inverse q=q0(u,w). Formula (6) checks both compositions.

Fix ANY t in C. A reducible monic cubic (6) over C[q] has a root in C[q]:
a root in C(q) is integral over C[q], and that ring is integrally closed.
Every polynomial root r divides the constant coefficient 3q. Thus a nonzero
root is either a constant a or a*q. The former leaves the uncancelled term
3a*q^k; the latter leaves 3a*q^(k+1), whose degree is greater than three
because k>=3. Neither vanishes identically. The zero polynomial is not a
root. Hence (6) is irreducible for every t.

Its removal of E is nonempty: (6) has infinitely many points and its
intersection with E is finite, since P|E is a nonconstant polynomial.
Consequently every closed P-fiber in U is irreducible. It is smooth because
(4) makes dP nowhere zero on U. Notice the distinction: critical points on
E have been removed, not disproved on the whole plane.

## 3. The complete nonproper curve has retained sheets

On E the map is parametrized by

    p=w^2+(2/3)^k*w^(3k),       q=(2/3)*w^3.

The complete nonproper locus of F|U is its image D, with monic reduced equation

    Delta(t,q)=(q^k-t)^3+(9/4)*q^2
             =q^(3k)-3t*q^(2k)+3t^2*q^k-t^3+(9/4)*q^2. (7)

This follows either from the parametrization or by target-shearing the cusp
p0^3-(9/4)q0^2=0. It is reduced and irreducible, being the image of that cusp
under an automorphism. Projection D->A^1_t is finite of degree 3k.

There is no other nonproper locus. Away from pi(E), the restriction of the
finite map Y->A^2 is still finite and its full preimage lies in U. Conversely,
at a point of E the omission destroys properness: a curve transverse to E
supplies, by the valuative criterion, a source point approaching E with finite
target limit. Equivalently the finite normalization is Y and its entire
missing locus is E.

At w=a!=0 on E, the cubic over its target point factors as

    w^3-3a^2*w+2a^3=(w-a)^2*(w+2a).

The double point w=a is MISSING, with generic index e=2. The third point
w=-2a has u=a^2-4a^2=-3a^2!=0 and is RETAINED and unramified. At a=0 the
cubic is w^3 and the sole point lies on E. Thus this control does not evade
retained-sheet conditions by deleting every sheet over a generic branch
value. Its singular cusp and retained/missing distinction are exact.

## 4. Full generic genus and boundary

For a generic t, the degree-three map q on the compactified curve (6) has
3k simple finite branch values: its discriminant is

    -108*(q^k-t)^3-243*q^2 = -108*Delta(t,q).           (8)

Generic simplicity follows also from the finite map
P|E=w^2+(2/3)^k*w^(3k): away from its finite critical values its 3k roots
are simple; two different such roots with equal q would differ by a cube
root of unity, and equality of p then forces that root to be one unless
w=0. The generic t excludes w=0.

At q=infinity the three branches have leading terms

    w ~ -q^(1-k),       w ~ +/-sqrt(-3)*q^(k/2).

These are obtained by balancing the terms of (6); their nonzero leading
roots are simple after the indicated q^(1/2) extension, so the usual formal
implicit-function recursion supplies the branches. If k is even all three
are unramified and distinct. If k is odd the two large branches comprise
one place of index two; the small branch is unramified. Put epsilon=0 for
k even and epsilon=1 for k odd. There are n_inf=3-epsilon infinity points,
and their ramification contribution is epsilon.

Riemann--Hurwitz now gives

    2g-2 = -6+3k+epsilon,
    g=(3k+epsilon-4)/2 >= 3.                           (9)

The full affine boundary consists of the 3k MISSING finite points, each with
e=2 for q, and these n_inf infinity points. The unramified retained sheet
at each finite branch value is not a puncture. Therefore

    s=3k+3-epsilon,
    chi_c(U_generic)=2-2g-s=3-6k.                     (10)

Equations (9)--(10) keep both ramification and omitted-point multiplicities.
They are not calculations on the discriminant normalization in place of the
source fiber.

## 5. The full logarithmic-lift obstruction is NONZERO

Use the full-space affine-exhaustion theorem in E-GENERIC/01 as an explicitly
AUTHOR-PROOF dependency, with the reviewed E1 lift equivalence as its consumer.
It states that the entire constant-jet system, not just a guessed subspace,
is solvable exactly when some a(t),b(t) in C(t) satisfy

    Delta_t+(a*q+b)*Delta_q=(3k)*a*Delta.              (11)

No q^(3k-1) term occurs in (7), so its center is zero and (11) forces b=0.
In centered-coefficient notation c_i'=i*a*c_i, (7) has

    c_k=-3t,       c_(3k-2)=9/4.

The indices k and 3k-2 are different for k>=3; moreover 3k-2 is different
from 2k and 3k. The first equation gives a=1/(kt), whereas the second gives
0=(3k-2)*a*(9/4), hence a=0. Contradiction. Thus the full generic obstruction
is nonzero for every k>=3.

For independence of the imported formulation, the sole completeness step
needed here can be checked directly: a prospective h in L(E_q) with constant
e-jets at every finite marked point has dh/dq regular there; it is regular
at unmarked points because dq is nonzero, and regular at poles by the E_q
bound. On the projective curve dh/dq is constant. Hence h=a*q+b, exactly
the condition tested in (11). This check uses EVERY actual marked point.

## 6. What this kills, and what it does not

The following proposed implication is false:

    exact J(P,Q)=1 in regular coordinates on a smooth affine source,
    all P-fibers irreducible, high genus, a finite rational singular
    nonproper curve and retained sheets
       => generic boundary-preserving lift.

The example satisfies every premise on U and violates the conclusion.
It is also factorial, has exact source volume dx wedge dy=d(x dy), and
has commuting regular target-translation lifts. None of these additional
properties repairs that implication.

The missing plane hypotheses are visible, not merely nominal: x is a unit,
chi_c(U)=0, and (5) has genuine poles along the omitted x=0 line. Restoring
that line does not preserve a polynomial pair or the asserted source map.
No conclusion about the actual polynomial plane follows from this control.

The original mandatory isotrivial control t=y^2-x^n, q=x on y!=0 remains a
separate test: it has zero generic class and a nonremovable t=0 pole. This
new family tests the OTHER source arrow, generic vanishing. It does not
invalidate the reviewed finite-monodromy consumer or clear its last input.

## 7. Finite Luna obligations and integration proposal

1. Reconstruct (1)--(5), the rank-three normalization, and the precise source
   U; verify literal J_(x,y)=1 without treating Laurent functions as plane
   polynomials.
2. Rebuild the all-t cubic irreducibility proof, including k=3 and t=0.
3. Check the complete cusp image and double-missing/single-retained
   factorization, including the triple point at the cusp.
4. Check the infinity Puiseux orders, (9)--(10), and every boundary point.
5. Rebuild the two incompatible coefficient equations in (11) from the full
   lift criterion. Keep the affine-exhaustion dependency at its actual status.
6. Confirm that this is a negative SOURCE-ADAPTER control, not a refutation of
   E-SPECIAL/FM and not a characteristic-zero polynomial counterexample.

Proposed ledger entry: retire any E-GENERIC closer based only on literal
Jacobian-one/coframe/exact-volume/retained-sheet conditions after localization.
The red parent remains actual WHOLE-plane Keller source => generic lift, or
an alternative source-global contradiction. This file does not modify the
canonical graph, PLAN, route ledger, or shared literature records.

The calculations are written all-degree proofs, not claimed CAS receipts.
Riemann--Hurwitz and the projective regular-function principle are the
classical curve inputs already used by the reviewed E1 package. No priority
claim is made for the cubic cusp map or this family.
