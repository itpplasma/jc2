# R7-6 checkpoint 3: nonlinear K=3 source-congruence exclusion

15 September 2026. AUTHOR PROOF, unreviewed, at the EXACT SCOPE below.
Terminal all-K/all-Q nonsparse completion emptiness remains OPEN.
This is not just a fixed-profile-transport exclusion: the b=4 proof
retains, solves, and then obstructs a genuine shape-deforming second jet.

## Working packet

TERMINAL CLAIM: all nonsparse K>=3 full-source completions are empty.
ESTABLISHED: reviewed R4-6 sections 5,6,8; checkpoints 1 and 2 above.
FIRST GAP on entry: mixed positive deficits in the full nonlinear system.
FALSIFIER: a polynomial third jet satisfying the stated congruence condition.
FORBIDDEN: average a nonlinear Jacobian equation; drop the k=2 resonance;
call this an exclusion of either entire K=3 label; select a generic profile.
CHECK: check_r7_6_k3_source_jets.py, direct Laurent Jacobians plus exact
rational scalar calculations. No Groebner bases or finite-degree inference.

## 1. Exact scope

Let a datum of reviewed R_b have K=3, with EVERY allowed profile root and
zero middle-coefficient stratum retained. Normalize epsilon=1 as in
checkpoint 2 and write R=bQ+P, D=R+Q. There are only the two types in
checkpoint 1. Consider a completion with alpha=0 and the additional condition

    all coefficients of positive deficit <=3D whose deficit is
    not a multiple of D are zero.                         (S)

**Theorem.** No such completion exists, at either K=3 type, for every
allowed Q and every profile. In fact its Jacobian equations through deficit
3D already contradict polynomiality. This excludes, in particular, the
whole source-congruence sector: all positive deficits multiples of D.
Equivalently that sector consists of polynomials whose ordinary degrees
are (b+1)m, respectively (b+1)n, modulo D, since gcd(Q,D)=1.

Condition (S) is additional, NOT a theorem about arbitrary completions.
For alpha!=0 a source term of deficit R is present and this proof does
not apply. For alpha=0, the theorem forces an actual solution, if any,
to retain a non-source-congruent coefficient at deficit <=3D, even after
any target normalization that would otherwise place it in (S).

## 2. All first three coefficients, not an ansatz

Use t,u,z,A,B,N,gamma,chi of checkpoint 2, with N=11. Its positive grading
and (S) give, up to deficit 3D,

    F=t^m sum_(k=0)^3 sigma^k z^k A_k(u),
    G=t^n sum_(k=0)^3 sigma^k z^k B_k(u),
    J(F,G)=chi*(r+sigma*v)^(b-2) mod sigma^4.               (4)

Here A_0=A, B_0=B; all A_k(0),B_k(0) vanish for k>0. The degree bounds
are <=3,<=8. At b=8, A_3 has degree <=2. At b=4, A_2,A_3 have degree
<=2 and B_3 degree <=7. These follow from the actual r exponent
m-k-hQ or n-k-hQ; Q=1 at b=8 and Q=2 at b=4 are included. The upper
v bound excludes h<=0 and the lower v bound excludes h>3 or h>8.
Higher-deficit coefficients cannot enter these rows.

For comparison, an exact rational-coefficient formal solution of the
source equation is obtained from

    T_b(z)=sum_(j=0)^(b-2) C/(C-(b+1)j)*binom(b-2,j)*z^j,
    Fcan=t^m A(u*T_b(sigma*z)^(1/11)),
    Gcan=t^n B(u*T_b(sigma*z)^(1/11)).                     (5)

Indeed C T_b-(b+1)z T_b'=C(1+z)^(b-2); substituting and differentiating
(4)'s face identity proves its entire Jacobian. Thus

    A_k^can=sum_h x_h*u^h [z^k]T_b(z)^(h/11),              (6)

and similarly for B. These are comparison jets, not assumed polynomial.
The difference between two kth-order solutions with the same lower jets
is precisely the normalized rational kernel of checkpoint 2, Lemma 3.
This is why shape-deforming alternatives can be checked exhaustively here.

## 3. The b=8 type: a nonresonant third-order pole

Here a=2,c=5,P=5, (m,n)=(3Q+2,8Q+5), 5 does not divide Q.
For k=1,2,3 the resonance indices are 9k/5, never integers. Also
Omega_k=5(m+n)-kD!=0. Consequently A_k=A_k^can, B_k=B_k^can successively
for these three orders. The first two comparison jets are polynomial,
since their smallest r exponents are 2-k and 5-k.

At order three the coefficient of u^3 in A_3 is

    x3 * [z^3] T_8(z)^(3/11)
       = (215925/3151253)*x3 != 0.                        (7)

This exact rational follows by using T_8's first coefficients
165/23, 825/37, 275/7 in the binomial expansion. In r,v the offending
term is sigma^3*(215925/3151253)*x3*r^(-1)*v^4. It violates polynomiality
and the necessary degree <=2 of A_3. No middle coefficient was divided
out. The scalar and x3 are nonzero at every profile. This proves this case.

## 4. The b=4 type: retain and obstruct the shape repair

Here Q is positive and even, a=1,c=2,P=1, (m,n)=(3Q+1,8Q+2),
D=n-m, nu=n/m, theta=3-nu=(Q+1)/m, d0=8-3nu=2/m. Both theta,d0 are
nonzero. Put g=chi/m. In this case

    T_4=1+(11/3)z+11z^2,
    A_1^can=u A'/3, B_1^can=u B'/3.                       (8)

At order 1 the only normalized kernel has potential T1=u^5 A^2.
Since t^D*z*u^5=1, this is the target shear G -> G+constant*F.
Apply that shear to the entire pair, preserving the unmarked bounds,
source, ties, and (S), so that its first jet is exactly (8). This is a
normalization of a larger unmarked system, not a deletion of a marked stratum.

At order 2 the normalized kernel has T2=u^10(1+theta*x1*u). Use the
polynomial Hamiltonian and rational vector field

    H2=g*t^(m+n)*z^2*T2
      =g*(r^(Q+1)*v^(4Q+4)+theta*x1*r*v^3),
    V2(f)={f,H2}/(chi*r^2).

Writing V2(F0)=t^m z^2 K_A, V2(G0)=t^n z^2 K_B gives exactly

    K_A=[10 A T2+theta*u A'T2-u A T2']/u^11,
    K_B=[10nu B T2+theta*u B'T2-nu*u B T2']/u^11.          (9)

These are polynomials in u with zero constant term. Their leading
coefficients are respectively d0*theta*x1*x3 and
3*d0*theta*x1*beta8. The canonical coefficient [u^3]A_2^can is 5*x3/3.
If x1=0 it cannot be repaired, so there is no polynomial second jet.
If x1!=0, the necessary cancellation uniquely fixes

    lambda2=-5/(3*d0*theta*x1),
    F2=F2can+lambda2*V2(F0), G2=G2can+lambda2*V2(G0).      (10)

This is a genuine non-fixed-profile deformation; it is retained, not
assumed to vanish. With (10), both second-order coefficients are polynomial.

For order 3, a particular rational solution with these lower jets is

    F3raw=F3can+lambda2*(V2(F1can)-2z*V2(F0)),             (11)

and likewise for G. To verify this without an integrability assumption,
use the field V_sigma(f)={f,H2}/(chi*(r+sigma*v)^2). Its first variation
of the Jacobian vanishes identically. The pair Fcan+lambda2*sigma^2*
V_sigma(Fcan), Gcan+lambda2*sigma^2*V_sigma(Gcan) therefore has the desired
Jacobian through order three: its quadratic defect starts at order four.
Expansion of the denominator gives exactly (11).

In profile notation put

    X_A=[-5(nu-1) A1 T2+theta*u A1'T2+(nu-2)u A1 T2']/u^11,
    X_B=[ 5(nu-1) B1 T2+theta*u B1'T2-       u B1 T2']/u^11.

Thus the raw third profiles are A3can+lambda2*(X_A-2K_A) and its B
analogue. Their constants are respectively
-4lambda2*theta*x1/3 and -4nu*lambda2*theta*x1/3.
The unnormalized kernel T3=u^11 has profiles

    K3A=4A+(4-2nu)uA', K3B=4nu*B+(4-2nu)uB'.             (12)

Add lambda3 times (12), where lambda3=lambda2*theta*x1/3. This cancels
both constants. The normalized rational third jet is UNIQUE: there is
no resonance at k=3 (its candidate index is 15>N), and Omega_3=-4Q!=0.

Its two offending endpoint coefficients are

    [u^3]A3=-35*x3/27,
    [u^8]B3=-70*beta8/27.                                (13)

For a transparent check of the first value, its canonical contribution
is -140*x3/27; lambda2*(X_A-2K_A) contributes +5*x3; and lambda3*K3A
contributes -10*x3/9. Their sum is -35*x3/27. The second value follows
from the same three contributions -160/27, 50/9, -20/9 times beta8.
The endpoint conditions make both nonzero. They represent respectively
r^(-2)v^4 and r^(-1)v^3 and violate the actual central polynomiality
bounds. This proves the b=4 case and the theorem. QED.

## 5. The mixed-weight obstruction to promoting the theorem

At either e=1 K=3 type, the permitted untied monomials

    delta F=r^a*v^2, delta G=r^(c-1)

have deficits Q and R, both outside D*Z. Their Jacobian is

    {delta F,delta G}=-2(c-1)*r^(b-3)*v,                   (14)

exactly the first lower-source monomial, at deficit Q+R=D. Both perturbations
respect (8.1), but neither is asserted to survive its individual earlier
Jacobian equations. This is a coefficient-space hostile control, NOT a
completion or a new Keller counterexample. It proves that projection to
the source-congruence sector does not commute with the nonlinear equations.
A proof that the earlier rows eliminate or control ALL such mixed modes
is essential before (13) can exclude either full label family.

## First gap and controller handoff

The first gap toward the requested full theorem is (S): no producer of
this condition, or substitute control of mixed contributions, is proved.
Alpha!=0 and K>=4 completions are also not excluded. No K=3 type is
identified with (C_d); both share only the cubic (3,8) leading profile.
T1's primaryity data cannot fill this gap. T3's warning that low/local
conditions do not imply the full residual equation is respected.

Useful next computation, not run here: at the two K=3 types, build the
full deficit-graded linearized kernel through 3D, quotient only explicit
target gauges, and carry the resulting mixed-weight products into these
three source grades. Return exact characteristic-zero pivots or a named
surviving kernel, never an extrapolated all-Q verdict. No heavy CAS requested
for the proved theorem itself; its obstructions are the rational scalars (7),(13).

## Controls and validation

The checker independently differentiates actual Laurent jets over F_103
at b=4,Q=2 and b=8,Q=1 with all displayed profile equations verified from
the binomial definition. All Jacobian rows through order three pass; both
forced negative-power terms are nonzero. These are regressions only; the
proof above carries all Q and every profile. Exact rational arithmetic
checks (7),(13) separately. Both b=3 roots remain controls, not new B16 work.
Abhyankar, zero-Jacobian composition, and the constant-Jacobian automorphism
are differentiated independently. The archived completion, finite-row,
extreme-row, (32,48), and Route B d=48 controls are hypothesis audits only:
no archived full coefficient list is claimed to have been replayed.

No mathematical identity prediction failed. An exploratory search at p=101
found no F_p-rational profile at the chosen b=4,Q=2 normalization; p=103
supplied both calibration profiles. This is not evidence of characteristic-
zero emptiness. No repository-wide gate or independent referee pass is claimed.
