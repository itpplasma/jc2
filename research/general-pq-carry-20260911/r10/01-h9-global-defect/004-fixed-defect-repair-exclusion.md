# Fixed-global-defect repair exclusion, with exact execution record

Status: AUTHOR PROOF, independent review pending. Universal H9 remains OPEN.
Decision: FOLLOW THROUGH on the full-source/one-defect route.

## 1. Execution and reproducibility

The corrected `check_002_defect_source.py` at commit
`d66fcf1541a92376ea34419969c6c11913a391b6` ran in 1.817 seconds:

    status=PASS, checks=402, exact_arithmetic=true,
    both_quadratic_roots=true, universal_H9=OPEN.

Its local bytes equal the connector-committed blob:

    git blob SHA1: 8208f7cfa00fd9d962fa26f72579f7c39f01cf31
    SHA256: 7ac7be7bd11d9acbe31f267b9eb1ad21338e31ea00b53675c2ddbf6aa7ead73f

The first run and its failure remain in 003 and Git history. Diagnosis:
ordinary multiplication by the algebraic source scalar promoted the right
side from QQ<sqrt(6)> to SymPy's EX polynomial domain, while the left side
stayed in QQ<sqrt(6)>. Raw Poly equality was false; their difference converted
to QQ<sqrt(6)> was exactly zero. Using `mul_ground` preserves the coefficient
field. No mathematical assertion, formula or test was weakened or removed.

The universal results below rest on the written proofs in 002, not on 402
finite checks. No independent referee, global integration gate, or Lean
kernel check is claimed.

## 2. Exact source-polynomial control and its full defect

This control belongs to R9-02, not to this lane. Exact source:
`r9/02-h9-contact/003-marked-contact-source-control.md` at
`7faefa21ac7f823ac82b38911da2a33fc925cd85`, blob
`fa63cc5372934f5df80abea28b817a670cb25226`.
Its formulas are retained rather than replaced by an arbitrary local contact.

For EITHER root beta of 54*beta^2-36*beta+5=0 set

    c=4/3, d=2/9+4*beta/3, e=4*beta/9-4/81,
    q=x*y^4-1,
    P0=x^3*q^9+x^2*y*q^5+beta*x*y^2*q,
    Q0=x^4*q^12+c*x^3*y*q^8+d*x^2*y^2*q^4+e*x*y^3.

Use the SAME fixed original-source pullback

    x=1+t^16+z*t^11, y=t^-4,
    F0=P0(x(z,t),y(z,t)), G0=Q0(x(z,t),y(z,t)).

Its terminal contact has m=3,n=4,D=1,E=3,L=5,M=12,S=7,I=16,

    h=z^9+z^5+beta*z,
    k=z^12+c*z^8+d*z^4+e,
    C=4*beta*e!=0, Lambda=1,
    F0=h*t^3+lower, G0=k*t^4+lower.

The complete source is

    J(F0,G0)=C*(t^6+z*t+t^-10).                         (1)

Independently of the R9 symbolic derivation, (1) follows by its original
identity J_xy(P0,Q0)=-beta*e*x*y^4 and the chart determinant -4*t^6.
The checker reconstructed the contact and beta-unit identities on both
quadratic roots. The original source identity will receive its own direct
polynomial replay rather than be called an independently reviewed input.
The theorem in section 3 can also be read conditional on the explicit
identity (1), with no dependence on how F0,G0 were obtained.

Freeze the ENTIRE original polynomial and its entire pullback

    Delta0=Q0^3-P0^4, delta0=G0^3-F0^4.

All its low rows are part of this choice. Its leading row alone is not
what is frozen in the next theorem.

## 3. No coupled lower-row repair can keep this global defect

**Theorem 6.** There are no F,G in C[z]((t^-1)) with the same contact faces
h*t^3,k*t^4 and BOTH

    G^3-F^4=delta0,
    J(F,G)=C*t^6.                                       (2)

This holds for both beta roots and permits arbitrary coupled corrections
in F and G, infinitely many negative radial rows and every polynomial
angular coefficient. In particular there is no polynomial-source repair
with this SAME complete original Delta0 and these terminal faces.

Proof. Compare a putative (F,G) with (F0,G0). Their defects agree at every
row. Their sources agree at all relative drops r<5, measured from t^6.
If the first pair difference were at r<5, 002 Theorem 1 would write it
as an isodefect kernel vector and 002 Theorem 2 would force it to be zero,
because the corresponding source difference vanishes. This is impossible.
Thus all pair rows at drops 1,...,4 agree.

At relative drop 5, the required source difference from (1) is -C*z.
The defect difference remains zero. The exact linearized equations are
therefore

    T_5(q)=-C*z,
    T_5(q)=12*B*q'+10*B'*q,
    B=k^3-h^4, deg B=16, lc B=beta*e/5!=0.

Every nonzero polynomial q has

    deg T_5(q)=deg q+15>=15,

by 002 Theorem 2. Its canonical remainder of -C*z is exactly -C*z!=0.
Thus there is no fifth row, irrespective of all later rows. This contradicts
(2). QED.

The final negative source row t^-10 is NOT dropped: it belongs to the full
source identity. Contradiction at an earlier forced row makes solving it
unnecessary, not optional in the hypotheses.

## 4. More general first-mismatch exclusion

**Theorem 7.** Let a complete polynomial-angular formal pair F0,G0 have a
contact as in 002 and defect Delta0. Let a different prescribed source J_*
have the same contact-leading source as J(F0,G0). Suppose the first source
difference is s(z)*t^(S-r-1), r>=1, with

    0<=deg s<I-1, s!=0.

There is no complete pair with the same contact faces, same ENTIRE Delta0,
and source J_*. More generally it is enough that rem_r(s)!=0.

Proof. Before r, equal source and defect rows force equality of the pairs
by the first-difference argument of 002. At r, the simultaneous row system
is Dlt=0 and Src_r=s. Its solvability is exactly rem_r(s)=0. The low-degree
condition forces rem_r(s)=s. QED.

This is a uniform exclusion mechanism for fixed global-defect fibres, not
another contact-root classification. It applies over the coefficient bases
of 002 when the stated nonzero remainder remains nonzero.

## 5. Exact limitation and next target

The R9-02 source-polynomial lift showed that rectangle, pure highest-y face,
strict successor, exact inverse descent and the nonlinear binomial defect
can all coexist with the forced contact row. Theorem 6 now proves that this
particular descended defect cannot belong to ANY correctly sourced pair
with those faces, even after arbitrary coupled formal repairs. This extends
R9-02's no-one-variable-additive-repair statement at a DIFFERENT explicit
scope: arbitrary corrections but a fixed complete defect.

The condition that Delta0 is fixed is essential. An unknown actual H6 pair
could have another globally permitted defect with the same contact row B.
It remains to prove a nonzero obstruction for EVERY such defect, or to
show that each compatible reconstructed pair violates an original mark.
No statement here promotes this single-defect exclusion to UniversalCollapse.

The next action is to couple 002's exact remainder map to the full original
marked defect image and analyze its first source-sensitive row. The R10-02
split-image theorem and R10-05 marked primitive quotient are complementary;
their image construction/nonvanishing boundaries are not silently assumed
closed. Both beta=0 and beta!=0 global endpoint strata remain subject to
their actual marks, not generic cancellation assumptions.
