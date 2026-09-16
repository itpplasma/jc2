# Global polynomial descent fixes the resonant constant of the ONE defect

Status: AUTHOR PROOF, independent review pending; universal H9 OPEN.
Decision: FOLLOW THROUGH on fallback B. This adds a genuinely GLOBAL mark
to the local source/defect equations of 002 and 005.
No ordinary cohomology nonvanishing is assumed. The polynomial primitive
used below is constructed explicitly.

## 1. A full-pair global residue identity

Let P,Q in A[x,y], for a commutative Q-algebra A, satisfy the COMPLETE
identity J_xy(P,Q)=kappa. Then

    omega=P*dQ-kappa*x*dy

is a closed polynomial one-form. It has a polynomial primitive R: writing
omega=a(x,y)dx+b(x,y)dy, define

    R=integral_0^x a(s,y)ds + integral_0^y b(0,s)ds.

Closedness is b_x=a_y, which directly verifies both partial derivatives
of R. Only positive integers are divided by. Thus

    P*dQ-kappa*x*dy=dR.                                 (1)

For ANY exact chart X(z,t),Y(z,t) in a bounded-above Laurent series ring
where coefficient differentiation and substitution are defined, pullback
of (1) gives

    [t^-1](F*G_t)=kappa*[t^-1](X*Y_t),                  (2)

with F=P(X,Y), G=Q(X,Y). The coefficient of t^-1 in a t derivative is
zero, including for infinite lower tails. Equation (2) is a consequence
of the original full polynomial pair, not merely Laurent regularity or
its leading contact faces.

For the actual R9-02/R10-03 radial polynomial-center interface

    X=A0(t)+z*t^R0, Y=t^-H0,
    R0>H0>=1,

all nonconstant exponents of A0 are greater than R0. Therefore

    [t^-1](X*Y_t)=-H0*[t^H0]A0=0,
    [t^-1](F*G_t)=0.                                    (3)

The constant source-scalar kappa and the exact inverse chart remain fixed.
For an angular or other adapter, use the actual right side of (2); do NOT
replace it by zero without computing it. This formula supplies transport
through such adapters without equating their coordinate fields.

## 2. Exact coupling to the resonant defect row

Use the contact notation of 002 and 005: m,n,D,E, C, B, M=mnD and
S=(m+n)D. Write

    F=sum_(i>=0) f_i(z)*t^(mD-i), f_0=h,
    G=sum_(j>=0) g_j(z)*t^(nD-j), g_0=k.

The original complete Delta is G^m-Lambda*F^n. At r=S, let d_S be its
prescribed coefficient at t^(M-S), MINUS every binomial contribution
already determined by the rows with index less than S, exactly as in
002 (14). Set the known lower-row expression

    R_old(z)=sum_(i=1)^(S-1) (nD-(S-i))*f_i*g_(S-i),
    V_chart(z)=[t^-1](X*Y_t).                           (4)

All these are polynomials in the terminal angular coordinate in the radial
interface. In a larger formal interface the same formulas require its
polynomial-angular terminal category, as proved in 002 section 5.

The COMPLETE coefficient on the left of (2) is

    [t^-1](F*G_t)=nD*k*f_S-mD*h*g_S+R_old
                       =C*u_S+R_old,                  (5)

where u_S is the tangent coordinate of 005 (2). Thus the global mark fixes
not just its derivative, but the entire polynomial

    u_S=(kappa*V_chart-R_old)/C.                        (6)

There is NO free integration constant remaining. It has not been discarded:
(1)--(5) prove its exact value from original polynomial descent.

**Theorem 9 (globally marked resonant defect condition).** The r=S defect
row and the marked source moment are simultaneously realizable if and only if

    B divides C*d_S+B'*R_old-kappa*B'*V_chart.           (7)

When they are realizable, their unique row is

    u_S=(kappa*V_chart-R_old)/C,
    v_S=(d_S-B'*u_S)/(M*B),
    f_S=h'*u_S+mD*h*v_S,
    g_S=k'*u_S+nD*k*v_S.                               (8)

The full source row is then also satisfied, provided the preceding rows
and desired chart source were correctly fixed.

Proof. Substitute (6) in the first identity (3) of 005. Divisibility by
the unit-leading B is equivalent to polynomial v_S in (8). For the source,
the known Jacobian coefficient at t^-1 is R_old': when i+j=S,
mD-i=-(nD-j), so its two derivative terms combine to the derivative of
each summand of (4). Also

    derivative_z V_chart=[t^-1]J(X,Y),

because the omitted term is a t derivative. The desired complete source
is kappa*J(X,Y). Hence C*u_S'=(kappa*V_chart-R_old)' is exactly the
remaining source equation. The invertible matrix in 005 gives uniqueness.
QED.

For the actual radial interface, (7) simplifies to

    B divides C*d_S+B'*R_old.                           (9)

Equivalently the class of C*(B')^-1*d_S+R_old in A[z]/(B) is ZERO,
not merely a constant. The local condition of 005 allowed a common
constant on the I roots; the global mark fixes that constant. This is
I exact coefficient equations in the finite free binomial algebra,
with no chosen root, generic-rank claim, or discriminant localization.

The source exponent t^-1 is a resonance of the COMPLETE radial system.
This note does not identify it by name with a differently normalized
U1/H10 moment unless its precise normalization has also been checked.

## 3. Uniform exclusion of the nonzero-residue shear completions

Here is a source-exact hostile control AND a genuine globally marked
exclusion, for every contact h,k of 002. Over C take c!=0 and put

    F_c=h(z+c*t^-S)*t^(mD),
    G_c=k(z+c*t^-S)*t^(nD).                              (10)

These are finite Laurent polynomials with polynomial angular coefficients,
the SAME contact faces, and the exact source C*t^(S-1), since the shear
has determinant one. However

    [t^-1](F_c*(G_c)_t)=C*c!=0.                         (11)

Proof. In (5), all intermediate rows 1,...,S-1 vanish. The new S-th rows
are f_S=c*h',g_S=c*k', so nD*k*f_S-mD*h*g_S=C*c. Higher shear terms have
relative drop at least 2S and cannot affect this coefficient. QED.

**Corollary 10.** No pair (10) with c!=0 can be the pullback of a polynomial
Keller pair through an actual radial polynomial-center chart satisfying
(3). More generally any complete candidate violating (2) is excluded,
regardless of whether its local source and contact identities hold.

This is a uniform full-source exclusion from a GLOBAL polynomial mark;
it is not a local contact classification. Its complete defect changes at
row S by c*B', exactly the constant class erroneously lost by dropping
005's resonant kernel. Thus the control also proves that the local source
alone does NOT fix the constant in (6).

## 4. Scope, all strata and first remaining gap

The proof works for arbitrary coprime 1<m<n and every actual radial contact;
C is the actual nonzero source coefficient, and B's unit leading coefficient
is forced by that source. Both opposite-face beta strata of the original
global Delta remain present: no use was made of beta!=0 or beta=0. All
negative modes enter the complete coefficient formulas; no primitive
root quotient or rational whole-contact factorization was used.

This condition is necessary, and its isolated r=S row criterion is sufficient
for THAT row plus the global moment. It is NOT sufficient for polynomial
source descent of every other row, nor for the full original mark system.
The earlier/later obstruction equations of 002 and all inverse/source
support equations remain. To close H9 one must prove that no complete
marked candidate can satisfy all of them. No such universal nonvanishing
or unit-ideal certificate is yet asserted.

Predictions for the next exact checker: compute (1)--(3) directly for a
polynomial automorphism, verify (5)--(9) by exact row arithmetic, and verify
(10)--(11) for unequal scales, both quadratic R9 contact roots, and nonzero
c. The c=0 stratum must be retained and accepted at this single moment.
No checker execution for this note is claimed at commit time.
