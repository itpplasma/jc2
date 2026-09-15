# R7 H10: sourced contacts and a repaired global primitive

**AUTHOR PROOF; independent review pending. Full A/B H10 OPEN.**
GPT-6 Astra Pro, 15 September 2026.
Branch: worker/r7-h10-endpoint-finite-systems-gpt-6-astra-pro-20260915.
Base: main 4a7add6104d021c2f2f3b0e903f66d15096b56c9.
All paths cited below are relative to research/general-pq-carry-20260911/.

## Working packet

TERMINAL CLAIM: the exact R6 system (18), with the same full F,G at both
ends, both faces, common H,c, both source windows, negative modes,
polynomial descent and c*kappa!=0, is empty on A and B.
ESTABLISHED: R6 two-window equivalence and its independent review;
H9 (R4.9); the independent joint R7 family-C review. Family C is consumed
as closed, not claimed as new. The active R8 H10 branch is on composition
strata and full-source matrix ranks; this checkpoint does not duplicate it.
FIRST GAP: no theorem makes an arbitrary full marked solution a separated
rectification of its contact model. The contact equations are not (18).
FALSIFIER: the exact sourced contacts below already refute a contact-only
emptiness argument and a degree argument deleting the simple zero X=0.
FORBIDDEN: generic coefficient restrictions, independent endpoint germs,
finite checks as all-m proof, contact degree as Keller-sheet degree.
CHECK: check_r7_h10_contact_publication.py; symbolic identities and direct
Jacobian differentiation, independent triangular and ODE reconstruction.

Read AGENTS.md, PLAN.md H9/H10, packets/preamble.md, the R6 system and
controller-uniform/reviews/r6-h10-two-endpoints-astra-opus.md, H9 sections
10--12 and its third review, the H5 calibration, and
controller-uniform/reviews/r7-h10-family-c-three-notes-opus.md.
Current main still leaves A: n=4m-1 and B: 2n=5m-1 open.

## 1. An exhaustive contact system, not the global system

Put a=n-m and (r,d)=(1,4) on A, (2,5) on B. Then

    dm-rn=1, 1+ra=3m, 1+da=3n.

Let P,Q be monic of degrees r,d. The contact equation is

    Omega(P,Q)=P Q+n X P' Q-m X P Q'=C != 0.              (1)

At zero, C=P(0)Q(0), so both constants are units. A common root, or a
repeated root of either polynomial, would make (1) vanish there. Thus
P,Q have disjoint simple nonzero roots, without any genericity hypothesis.

The polynomial Q is uniquely forced by

    Q=[X^(1/m) P^(n/m)]_+ at X=infinity.                 (2)

Proof: the full series Y=X^(1/m)P^(n/m) is homogeneous for Omega and
has leading term X^d. At the highest polynomial coefficient X^j where
Q differs from Y, j<d, Omega has leading coefficient m(d-j) times that
difference, in degree r+j>=1. This cannot be a constant. Descend through
j=d-1,...,0. The omitted negative series contributes only degrees <r.
All pivots are nonzero rational constants; all other zero strata remain.

### Family A

P=X-alpha with alpha!=0. Rescale X=alpha Y and make P,Q monic. Then
P=X-1. With q=4-1/m,

    Q=sum_(k=0)^4 (-1)^k binom(q,k) X^(4-k),
    C=-binom(q,4) != 0.                                 (3)

The descending recurrence q_4=1,
q_(j-1)=-q_j(mj-1)/(m(5-j)) proves (1) directly for every m>=2.
Consequently there is exactly one normalized sourced contact in A.
At (2,7), Q=X^4-7X^3/2+35X^2/8-35X/16+35/128, C=-35/128.

### Family B

Begin with P=X^2+uX+v, allowing u=0. Formula (2) makes Q(0) the
coefficient of s^5 in (1+us+vs^2)^q. It vanishes at u=0, so (1) itself
forces u!=0. Rescale X=uY; P=X^2+X+b, b=v/u^2. Put

    C_k=[s^k](1+s+b s^2)^q,
    Q=sum_(k=0)^5 C_k X^(5-k), q=5/2-1/(2m),
    Omega=b C_5-6m C_6 X.                               (4)

Here m>=3 is odd. Let p=C_6/binom(q,3) and s=C_5/binom(q,3). Expansion gives

    p=b^3+3(q-3)b^2/2+(q-3)(q-4)b/4
                       +(q-3)(q-4)(q-5)/120,
    s=3b^2+(q-3)b+(q-3)(q-4)/20.

Exact polynomial identities are

    Res_b(p,s)=-(q-4)(q-3)^2(2q-3)^2(2q-1)/6000,
    Disc_b(p)=(q-4)(q-3)^2(2q-5)^2(2q-3)/400,
    p(0)=(q-3)(q-4)(q-5)/120,
    p(1/4)=(2q-5)(2q-3)(2q-1)/960.                       (5)

They follow by expanding the 5 by 5 Sylvester determinant and the cubic
discriminant; the checker computes both independently. None vanishes
for 2<q<5/2. Therefore p has exactly three distinct complex roots,
each with b C_5!=0. The b=0, b=1/4 and u=0 strata were decided from
the equations, not deleted. At (3,7), p=0 is
162b^3-162b^2+45b-4=0. These are three contacts, not three global solutions.

## 2. Exact degree accounting and non-descending controls

For every sourced solution of (1), define Phi=X P^n/Q^m. Then

    Phi'=C P^(n-1)/Q^(m+1), deg Phi=dm=rn+1.              (6)

Both numerator and denominator are monic of degree dm and coprime.
The fibers over 0, infinity and 1 have respective partitions

    (n repeated r times,1), (m repeated d times),
    (r+d,1 repeated dm-r-d times).                       (7)

Indeed (6) lists every finite critical point. Its order at infinity is
-1-r-d, so Phi-1 has order r+d with nonzero leading coefficient. The
ramification sum r(n-1)+d(m-1)+(r+d-1)=2dm-2 accounts for all points.
At (2,7) the degree is 8, at (3,7) it is 15. The incorrect equality
rn=dm omits the simple zero X=0; it is not a global obstruction.

The explicit contact pair

    F_0=eta T P(eta^n T^a), G_0=T Q(eta^n T^a)

has J_(eta,T)=C T, by direct differentiation and (1). In canonical
coordinates U=eta T,V=T it becomes

    F_c=U P(U^n V^(-m)), G_c=V Q(U^n V^(-m)), J_(U,V)=C.

Its deepest V powers are -mr and 1-md, with nonzero monic coefficients.
Thus it is Laurent but not polynomial in U,V. No plane Keller
counterexample or supported solution of (18) has been constructed.

## 3. Correction of the previously local primitive formulas

Normalize beta=1 only for this isolated angular calculation. Put

    H_A=z(z-1)^4(z-alpha), 2alpha^2-5alpha+5=0;
    H_B=z(z-1)^5.

The unique monic quartic R with R(0)=0 and

    3H R'-2H'R=C_R H                                   (8)

is

    R_A=z^4-2(alpha+4)z^3/3+(3alpha+5)z^2/2-5(alpha+1)z/6,
    C_RA=-5(alpha+1)/6;
    R_B=z^4-10z^3/3+35z^2/9-14z/9, C_RB=-14/9.          (9)

Proof: substitute z^4+r3 z^3+r2 z^2+r1 z into (8) and compare all
coefficients. The linear equations have the unique solution (9).
For A work in Q[alpha]/(2alpha^2-5alpha+5), so both roots are retained.
Uniqueness also follows because a rational homogeneous difference is
c H^(2/3), impossible unless c=0 by the simple zero of H at zero.

The old LOCAL note printed r3=-(alpha+4) in A and r3=-5 in B and
correspondingly wrong lower coefficients. These do not solve (8).
Its original checker nevertheless passed because it reconstructed R
without comparing to those printed formulas. The present checker does
both, and explicitly rejects both old formulas. This is a real error
correction, not a change of normalization. The old rationality
obstruction used only the simple zero and is unaffected.

## 4. The rational separated-rectification obstruction

Let e=4 in A, e=5 in B, L=2e-3. No rational phi,psi can satisfy

    H=phi^e psi^3, phi' psi^2=c0 in C*.                  (10)

Proof: let k=ord_0 phi, l=ord_0 psi. If k!=0, then ord_0 phi'=k-1;
thus ek+3l=1 and k-1+2l=0, giving Lk=-1. This is impossible in Z.
If k=0, the first equation instead gives 3l=1, also impossible.

A canonical algebraic solution is

    phi=(H^2/R^3)^(1/L), psi=H/(phi^(e-1)R),
    phi psi^2=R, phi'psi^2=-C_R/L.                       (11)

Because H and R both have a simple zero at zero, H^2/R^3 has order -1.
The extension generated by phi has degree exactly L, by that valuation;
psi lies in the same extension. This does not yet classify the solutions
obtained by retaining an algebraic homogeneous term proportional to
H^(2/3) in R. In particular (10) does not exclude an arbitrary full pair.

## First gap

Neither full system (2,7) nor (3,7) is decided. A full solution has not
been proved to arise from a separated rectification (10); the mixed-order
coefficients and both shared endpoint windows cannot be discarded.
There is no characteristic-zero unit-ideal certificate for either full
system in this checkpoint. Family C is closed only by the prior review.

## Controls and execution

The same contact models retain C!=0 and defeat local-only exclusion.
Both A roots and all three B roots are kept algebraically. The cylinder
models fail polynomial descent explicitly. Jacobian-zero compositions
fail C!=0; triangular automorphisms have different marked faces. The
Abhyankar control has nonconstant bracket and is not used in a leading-
coefficient power inference. Completion, finite-row, near-Keller and
extreme-row controls cannot be promoted by the insufficient contact data.
The universal proofs are symbolic; the fixed checks are regressions.
Run: 36 checks PASS, 1.194 seconds, SymPy, cap 45 seconds. No Groebner
basis, independent review or repository-wide integration gate claimed.
Only this new note and checker are published; main/max remain unchanged.
