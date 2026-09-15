R6-1: mixed-divisor moments and the full residual. GPT-6 Astra Pro, 15 September 2026.

**Hypotheses:** a FULL corrected normalized polynomial GGV solution over C,
c=0, b!=0, q monic of degree d>=3, deg A=2d, q(0)=m, q'(0)=0,
A(0)=-m^2/4, A'(0)=b, [y^2]A=0. Both leading roots and both m strata
are retained. Statements explicitly about a relaxation do NOT assume E=0.
New proved statements are **AUTHOR PROOF, unreviewed**. The requested
all-degree mixed-sector exclusion and (Res_j) remain OPEN at this checkpoint.

```text
TERMINAL: exclude all c=0, b!=0 mixed divisors with >=3 nonzero locations.
ESTABLISHED: reviewed C2 principal parts, origin jets, and infinity;
  reviewed C1 presentation (9)+Z=0. Section 1 gives an exact full-residual
  identity and a rational-kernel exclusion. Section 2 constructs uniform
  polynomiality-only counterfamilies; it does NOT close the terminal theorem.
FIRST GAP: rule out the full residual, not merely its local principal parts.
FALSIFIER: a failed syzygy, a nonzero rational homogeneous solution, or a
  full normalized solution with b!=0 in the target sector.
FORBIDDEN: replacing complex residues by positive measures; mistaking
  polynomiality/local data for E=0; dropping a root, multiplicity, or m=0.
CHECK: check_r6_mixed_moment.py, standalone SymPy, under 60 seconds.
```

## 0. Provenance and notation

Base main e9be8323ed3bb67fe252d08ab8d52ccb5c43e3a8. Read AGENTS.md,
packets/preamble.md, PLAN.md and docs/target.md. Paths below are relative to
research/general-pq-carry-20260911/.
[P] r3-resj-uniform-astra-20260914.md; [C1] its -c1- continuation,
sections 1 and 3-4; [C2] its -c2- continuation, sections 1 and 4.
Reviews: controller-uniform/reviews/r3-resj-uniform-astra-b-opus.md,
-b-c2-opus.md, and -b-r4-opus.md (the last covers presentation (9)+Z=0).
[R5] r5-mixed-contact-divisor-gpt-6-astra-pro-20260914.md and its review
controller-uniform/reviews/r5-mixed-contact-divisor-astra-opus.md.
[T9] t9-route-b-sector-cas-20260914.md, especially sections 3.4-3.5.
The announced t9-mixed-three-location-20260915.md was not on main when read.
No existing worker or controller file is changed. No independent review or
repository-wide gate is claimed.

Write B0=mq/4-by/6, C=q^2-2mq+4by, R=1-2yT and

 E=6(A-q^2/4+B0)^2-4yAA'-6B0^2+byq^2.

On a full solution T=q'/q-2yq0'/q^2 and 4AR=C. It has a pole of order
2e at each contact alpha of q-multiplicity e, a residue-1 simple pole
at each simple-A noncontact, and no other finite poles. Here

 PP_alpha T=PP_alpha(-2b/(3q^2)+m/(yq)-2q'/q),
 T=theta/y+O(y^-2), theta^2=d/3,
 a=[y^(2d)]A=1/(4(1-2theta)).

At zero T=O(y^2) for m!=0. For m=0, q=y^k h, k>=2, h(0)=eta!=0,
T= -k eta^2 y^(2k-2)/(2b(4k-3))+O(y^(2k-1)). All are reviewed inputs.

## 1. A full-residual operator, not a principal-part condition

**Lemma 1 (AUTHOR PROOF).** Define

 F_T(A,q)=A'-6yT^2 A-b(1+3yT)+(3/2)mqT,
 K=C-4AR.

The following identity holds with independent q,A,A',T,y,m,b:

 E+4Ay F_T(A,q)=[(3/8)q^2+(3/2)A(R-2)] K.              (1)

Consequently, on the polynomiality/reconstruction locus 4AR=C,
E=0 iff F_T(A,q)=0. No division by m, by a jet of q, or by a root
multiplicity occurs. This retains the WHOLE residual, including the
regular noncontacts where the contact equations carry no full ODE data.

Proof. Write E=(3/8)q^2 C-A(4yA'-6A+3q^2-3mq+2by), then replace
q^2 by K+4AR+2mq-4by in the remaining bracket. Its part independent
of K is -4y F_T, using R-1=-2yT. This proves (1). On K=0, A and y
are nonzero rational functions, so the claimed equivalence follows. QED.

**Corollary 1.1 (rational-kernel exclusion, AUTHOR PROOF).** If T has at
least one contact pole at a nonzero alpha, the operator

 L_T(H)=H'-6yT^2 H

has zero kernel on C(y). Hence for fixed T,q,m,b, (1)'s inhomogeneous
equation has at most one rational A. At m=0 its forcing is independent
of q, so uniqueness holds for fixed T,b alone.

Proof. A nonzero rational H would satisfy H'/H=6yT^2. The left side
has at most simple finite poles. At a contact of multiplicity e the
right side has pole order 4e, with nonzero top coefficient
6 alpha ([ (y-alpha)^(-2e) ]T)^2. Since alpha!=0 and e>=1, this is
impossible. QED. This is uniqueness, NOT nonexistence of a particular A.

## 2. Polynomiality-only rigidity is false: uniform CRT families

**Theorem 2 (AUTHOR PROOF; a relaxation, NOT a GGV solution).** For every
integer d>=11, EACH theta with theta^2=d/3, each b!=0, and either m=0
or any fixed m!=0, there exist one-parameter families satisfying all
coefficient equations of [C1] (9), its saturation, and polynomiality of
A. They have one simple contact, one simple-A noncontact, and arbitrarily
many regular noncontacts as d grows. At m=0 they also satisfy the EXACT
first nonzero origin coefficient from [R5], with k=2. Apart from finitely
many parameters, E!=0. Thus [T9] section 3.5's P-rigidity conjecture is
false at high degree. This is not a counterexample to (Res_j): (9)+Z=0,
not (9) alone, is the full reviewed system.

Here T is an INDEPENDENT profile rational function. We do not equate it
to the rational function reconstructed from q0' unless the full residual
vanishes. In particular, no all-order solution of the ODE at zero is
asserted: only the specified marked-origin jet and contact principal parts.

Proof. Choose either square root sigma of theta, and set

 beta=1/(1+sigma), H=y-1, S=y-beta, P=H^2 S,
 N=theta y^2, D=P-2yN, T=N/P, U=(theta+1)y+(theta-1)beta.       (2)

Since theta^2=d/3 and d>=11, theta!=0,1,1/2, and beta!=0,1.
The identity theta beta^2=(beta-1)^2 gives
N=H^2 S'-2HH'S+US and Res_beta T=1. At the contact 1,
write t2=[(y-1)^(-2)]T=theta/(1-beta), t1=theta-1.
The discriminant is

 disc_y D=-4(theta)(2 beta^3+27 beta^2 theta-6 beta^2+6 beta-2)
         =-4(beta-1)^4(2beta+25)/beta^2.                       (3)

Its only additional zero beta=-25/2 would give theta=729/625 and
3theta^2=1594323/390625, not an integer. Thus D is squarefree; also
D(0)=-beta, D(1)=-2theta, D(beta)=-2theta beta^3 are nonzero.
Choose any t satisfying t^2=-2b/(3t2), and set

 r=(m-(theta+1)t)/t2.                                       (4)

Impose q(1)=0, q'(1)=t, q''(1)=r, and q(beta)=0. These are EXACTLY
the two required contact principal-part coefficients: the double pole
is -2b/(3t^2)=t2, and the residue is
2br/(3t^3)+m/t-2=t1. Equivalently, they give
3y(q/H)^2 U+2by-3mq=0 modulo H^2, the first equation of (9).

In the reduced algebra C[y]/(D), choose v with

 v^2=m^2-4by (mod D),  and impose q=m+v (mod D).              (5)

Such a v exists: at each of the three distinct D-roots choose a square
root, then interpolate. None of the resulting values of q is zero:
q(xi)=0 would imply 4b xi=0. This also retains possible zero values of
v; there is no division by v or by m. Equation (5) gives D|C.

For m!=0 impose q=m (mod y^2). For m=0 choose
eta^2=5b theta/beta and impose q=eta y^2 (mod y^3).
Let delta=2 in the first case and delta=3 in the second. All four
moduli y^delta, (y-1)^3, y-beta, D are pairwise coprime. The polynomial
Chinese remainder theorem therefore gives q_* of degree <n, n=delta+7,
with all the preceding congruences. Put

 M0=y^delta (y-1)^3(y-beta)D,
 q_lambda=q_*+M0(y^(d-n)/(1-2theta)+lambda),
 A_lambda=(q_lambda^2-2m q_lambda+4by)P/(4D).                 (6)

These are polynomials, q_lambda is monic of degree d, and A_lambda has
degree 2d and leading coefficient 1/(4(1-2theta)). Thus BOTH leading
roots are covered. The formula A=C/(4R), with T=O(y^2), gives
A(0)=-m^2/4, A'(0)=b, [y^2]A=0. At m=0, k=2 and
[y^2]T=-theta/beta=-eta^2/(5b), exactly the reviewed source coefficient.
In particular A=by-3eta^2 y^4/20+O(y^5), not an arbitrary origin jet.
At 1, A has order 2 with A/q^2=3/4 there. At beta, A has order 1
and A'(beta)=-b/2. Any other nonzero root gamma of q has A(gamma)!=0,
since C(gamma)=4b gamma!=0 and D(gamma)!=0. Hence the asserted types.

For all but finitely many lambda, q/y^k is squarefree (k=0 if m!=0).
Indeed the fixed contact derivative is t!=0, the fixed origin jet is
nonzero, and the derivative at beta is a nonconstant affine function
of lambda. An additional repeated root must be a zero of
q_bar' M0-q_bar M0', where q_bar=q_*+M0 y^(d-n)/(1-2theta).
This polynomial is nonzero, since q_bar/M0 has a pole at 1. There are
only finitely many such roots and hence exceptional lambda. No root
can occur at a D-root, and all other fixed base points were addressed.
Thus the saturation of (9) holds. The unused quotients B=C/D and
W=(3y(q/H)^2U+2by-3mq)/H^2 have exactly the allowed degree bounds.

Finally the coefficient of lambda^2 in F_T(A_lambda,q_lambda) is

 L_T(M0^2 P/(4D)),                                         (7)

which is nonzero by Corollary 1.1. Consequently at most two lambda can
make the full residual vanish identically. Remove these and the finite
degeneracy set. Infinitely many asserted NON-solutions remain. QED.
For m=0 uniqueness in Corollary 1.1 and monicity improve “at most two”
to “at most one”; neither statement proves that this exceptional set is empty.

### Exact hostile controls, no numerical root solving

The checker constructs q_* by the congruences in (6), so a list of hundreds
of expanded coefficients is unnecessary. Take lambda=0 in these examples:

* m!=0: d=48, theta=4, beta=-1, b=-2, m=2sqrt(-10)/7,
  t=sqrt(6)/3, r=m/2-5t/2, v=7y^2+3/7.
  D=-7y^3-y^2-y+1 and v^2-m^2+4by=D(-7y+1).
  M0=y^2(y-1)^3(y+1)D; q=q_*-M0 y^39/7.
* m=0: d=243, theta=9, beta=1/4, b=17/16,
  t=sqrt(-34)/24, r=-5t/6, eta=3sqrt(85)/2,
  v=17y^2+9y/4-3/4. Here v^2+4by=D(-17y-9/4),
  M0=y^3(y-1)^3(y-1/4)D; q=q_*-M0 y^233/17.

All congruences, IC, leading coefficients, contact coefficients and D|C
are checked over degree-four number fields. E(2)!=0 is checked directly
from the original square in characteristic zero. Squarefreeness of q
respectively q/y^2 has good-prime witnesses modulo 241 and 167; their
nonzero leading coefficients and invertible denominators make these
certificates of characteristic-zero squarefreeness, not modular-only
claims of ideal emptiness. These are explicit controls against BOTH
“moments imply impossibility” and “adding polynomiality suffices.”

## First gap

Theorem 2 disproves P-rigidity, not the full target. In particular no
contradiction can follow from the listed moment and polynomiality conditions
alone. Lemma 1 and its corollary do not exclude the inhomogeneous solution.
For the target it remains necessary to exclude F_T(A,q)=0 under the
complete normalized reconstruction; the full mixed-divisor theorem is OPEN.

## Controls and prediction record

Before execution the predictions were identity (1) with its displayed
signs and the order 4e in the homogeneous equation. The checker derives
E directly from the original square with independent jets; it preserves
both roots of f_d and both m strata, and checks homogeneous b=0 solutions.
The q=y^3, A=y^6, b=m=0 control has A dividing q^4 but E!=0: divisibility
alone must not pass the full residual. Abhyankar's non-power example,
a triangular automorphism, and a Jacobian-zero composition are checked;
no chart-to-ODE image is asserted for these controls. The completion,
finite-row, (32,48), and extreme-row chart controls remain outside this
scalar input exactly as [P]'s Controls explains. There is no perfect-power
or chart-transfer inference here. No rational Groebner basis was used.
