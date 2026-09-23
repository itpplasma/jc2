# A larger row-8c exclusion box from both actual output degrees

23 September 2026. **AUTHOR-PROOF; independent review required.**
Parent: proof.md at a32dbf0f4cc9a7f5121f711a84bf6ce9b108c2d2.
Read live through 909790c3039399437512cf29fc29402292e48d5a.
Mechanism: compose the parent degree-transfer lemma with the published
108 lower bound. This is not a general cubic-fibre argument.
Carrier: the SAME original whole plane C[f,u], in the normalized marked
bb2 chart. Universal production of that chart is not asserted.
No authoritative graph status is changed and no unrestricted JC2 is claimed.

## 1. Exact source and external input

Retain all the parent's source hypotheses, including deg beta<=4 and

    f=z^(-1), u=z^3 lambda-z^5 beta(z^(-1)),
    p1=2, q1=3.

For each output S, let a be its E1 pole, p its N pole, m=ord_M S>=0,
and z1,z2,z3>=0 the complete horizontal intersection numbers. The reviewed
twig identities used as explicit hypotheses are

    deg_u S=a+m+z1,
    p=3a+7m+7z1+4z2+z3.

Thus the parent lemma gives, with no bound on the other output,

    deg S <= D_a(p):=a+4 floor((p+4a)/7).                 (1)

External input H108: a noninvertible complex plane Keller pair has
max(deg P,deg Q)>=108. Source: J.A. Guccione, J.J. Guccione,
R. Horruitiner and C. Valqui, *Increasing the degree of a possible
counterexample to the Jacobian Conjecture from 100 to 108*,
arXiv:2204.14178v1, Theorem 2.1, printed p.2.
Primary PDF: https://arxiv.org/pdf/2204.14178v1
The abstract, introduction and theorem statement were read; the theorem's
page was visually checked. This is a theorem import, NOT a new independent
audit of its whole proof or its dependency chain.

Only the lower bound H108 is imported. In particular, this note does NOT
transfer the paper's finer exceptional degree-pair list to an unverified
normalization of our marked pair. Ordinary polynomial degrees in (1) are
measured in the displayed original-plane coordinates, after the lawful
polynomial source scaling/shear described in proof.md. H108 is applied to
that actual pair. No Laurent chart map is asserted to have constant Jacobian.

## 2. Two-output exclusion

**Theorem.** Under the displayed source/chart/twig hypotheses, a hypothetical
noninvertible Keller pair cannot satisfy BOTH

    pN<=180 and qN<=176.                                (2)

Proof. Formula (1) is monotone in p, and

    D_2(180)=2+4*26=106,
    D_3(176)=3+4*26=107.

Therefore (2) forces max(deg P,deg Q)<=107, contradicting H108.
Equivalently, any noninvertible source at this exact contract must satisfy

    pN>=181 OR qN>=177.                                 (3)

A version independent of the twig equations is also immediate: the E1
chart and deg_u P<=26, deg_u Q<=26 already imply degrees<=106,107.
These are simultaneous conditions, not separate universal one-output
thresholds. The one-output theorem in proof.md uses H16 instead of H108
and continues to apply without any bound on the mate degree.

## 3. Explicit proportional subfamilies

Suppose additionally that the actual N poles satisfy

    (pN,qN)=(2h,3h), h a positive integer.               (4)

This is an EXTRA hypothesis, not a claim about all row-8c sources. Every
such source with h<=58 is excluded by (2). At the endpoint h=58,
formula (1) gives

    deg P<=D_2(116)=70,
    deg Q<=D_3(174)=107.

For h=59 it gives only (74,111); H108 alone does not exclude that case.
We do not extrapolate beyond the displayed bound. Excluding all small
h in (4) does not produce a bound on h for arbitrary sources.

In particular h=19 is the previous pN=38, qN=57 AM-stuck family:
its degree bounds are (26,39). The parent proof already excludes it
using only H16 and the P side; it does NOT depend on H108 or on the
extra equality qN=57. This extension strictly enlarges the two-output
region rather than replacing that earlier argument.

## 4. Controls, computation and handoff

The incoming coordinator control at db1029596207a2493d96494080a7836065458beb
uses P=f+u^3+u,Q=u, a genuine polynomial automorphism whose cubic
u-discriminant is nonsquare. It correctly refutes a general discriminant-
square producer. Neither (1) nor H108 needs that producer; this note
makes no square-discriminant claim. The control also supplies no
noninvertible marked row-8c source and is consistent with our conclusion.

check_degree_transfer.py was executed in Python 3.13.5 / SymPy 1.14.0.
Its 40 exact rational kernel cases directly impose the E1 coefficient
constraints. It also checks the four box endpoints, h=3..58 and h=59,
arbitrary-mate-degree positive examples and the incoming cubic control.
check-summary.json records its digest and actual output. These tests are
diagnostic only. Equations (1)-(4), not finite enumeration, prove the claims.

Independent review should separately check the actual whole-plane source
hypothesis, the corrected beta-dependent substitution, the twig equations
with all nonnegative defects, and the scope of the H108 import. No reviewer
has been invented or supplied by this author. Source production, sources
outside (2), general higher-depth row 8c and unrestricted JC2 remain OPEN.
