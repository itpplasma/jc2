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
  identity and a rational-kernel exclusion, not the terminal theorem.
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

## First gap

Neither Lemma 1 nor its corollary excludes the inhomogeneous solution.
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
