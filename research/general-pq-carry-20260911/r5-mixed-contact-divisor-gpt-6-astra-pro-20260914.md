R5-1 — mixed-contact divisor lane. GPT-6 Astra Pro, 14 September 2026.

**Hypotheses throughout:** a FULL corrected normalized polynomial GGV
solution, c=0, b!=0, monic q of degree d>=3, deg A=2d,
q(0)=m, q'(0)=0, A(0)=-m^2/4, A'(0)=b, [y^2]A=0.
Both leading roots and both m=mu3 strata are retained. New arguments are
**AUTHOR PROOF, unreviewed**. The mixed-divisor and B16 targets remain OPEN.

```text
TERMINAL: exclude every mixed contact/noncontact divisor under these hypotheses.
ESTABLISHED: the reviewed parent/C1/C2 inputs below, with no all-degree
  inference from a finite scan. This checkpoint proves source jets, a
  distinct-root budget and an exact weighted residue law.
FIRST GAP: a global contradiction for an arbitrary complex mixed divisor.
FALSIFIER: a complete normalized solution, or a failed displayed identity.
FORBIDDEN: ordinary residue counts that discard q-jets; assuming q real;
  dropping simple-A roots, a zero coefficient, m=0, or a leading root;
  promoting an equation-only profile; translating y; a GGV high-row scan.
CHECK: check_r5_mixed_contact_divisor.py, standalone SymPy, <60 seconds.
```

## 0. Provenance and the rational object

Base: main c9b3a901048750c4a06e1f9a63c4aaafbd90d10f. AGENTS.md,
packets/preamble.md and docs/target.md were read. Source paths below are
relative to research/general-pq-carry-20260911/.
[P] r3-resj-uniform-astra-20260914.md, sections 1,3,4;
[C1] r3-resj-uniform-astra-c1-20260914.md, Theorem;
[C2] r3-resj-uniform-astra-c2-20260914.md, sections 1,4, pinned to
32c0af2b7cd6ff5bf7ac2ba575806a1a704b47ae on the Route B worker branch.
The two review documents cover the three note scopes: controller-uniform/
reviews/r3-resj-uniform-astra-b-opus.md (parent and C1), and
r3-resj-uniform-astra-b-c2-opus.md (C2 sections 1--3, NOT its later section 4).
The last B16 statement/dictionary is docs/b16-proof/b16-proof.md section 1.
No controller files or another worker's files are changed.

Use the original square, not an assumed local solution:

    B=mq/4-by/6,
    E=6(A-q^2/4+B)^2-4yAA'-6B^2+byq^2=0.
    C=q^2-2mq+4by, T=(1-C/(4A))/(2y).

[P] section 3 and [C2] section 1 identify this with
T=q'/q-2yq0'/q^2. Therefore its only finite poles are at nonzero roots
of q. At a root alpha of multiplicity e, the reviewed alternatives are:
contact (ord A=2e, pole order 2e); simple A (A'=-b/2, residue 1 and
pole order 1); or A(alpha)!=0 (T regular). The full contact principal part is

    PP_alpha T=PP_alpha(-2b/(3q^2)+m/(yq)-2q'/q).          (0.1)

At infinity T=theta/y+O(y^-2), where a=[y^(2d)]A satisfies

    (6-8d)a^2-3a+3/8=0,
    theta=1/2-1/(8a), theta^2=d/3.                       (0.2)

In particular theta is real and nonzero at BOTH roots. This does not say
that q, A, b, or any root locations are real.

## 1. Exact source jets (AUTHOR PROOF)

If m=0 write q=y^k h, k>=2, eta=h(0)!=0, and A=yU.
Dividing the original square by y^2 gives exactly

    2U^2-4yUU'-2bU-3(q^2/y)U+3q^4/(8y^2)
                                      +3bq^2/(2y)=0.

For 1<=n<2k-1 its new coefficient [y^n]U has multiplier (2-4n)b!=0;
thus U=b+O(y^(2k-1)). At n=2k-1 the equation is
(2-4n)b[y^n]U-3b eta^2/2=0. Consequently

    U=b-3eta^2 y^(2k-1)/(4(4k-3))+O(y^(2k)),
    T=-k eta^2 y^(2k-2)/(2b(4k-3))+O(y^(2k-1)).         (1.1)

The second coefficient follows directly from (4A-C)/(8yA), and is NONZERO.
Thus ord_0 T=2k-2, strengthening the upstream lower bound to an equality.

If m!=0, q=m+O(y^2) and A=-m^2/4+by+O(y^3), so
4A-C=O(y^3) and A(0)!=0. Hence T=O(y^2). Its first possible coefficient
is -2[y^3]A/m^2; that coefficient is allowed to vanish. Since theta!=0,
T is not identically zero; its actual source order is some finite nu>=2.
No division by [y^3]A is used. QED.

## 2. A distinct-root budget and a weighted residue law (AUTHOR PROOF)

For m=0 write q=y^k HJ, where H contains every contact with its full
multiplicity, J every noncontact, and S is the squarefree product of the
simple-A noncontacts. Put h=deg H, j=deg J, t=deg rad H, u=deg rad J,
s=deg S. All these are counts of NONZERO roots; H,J,S are units at 0.
The reduced denominator of T is exactly H^2 S. Thus 2h+s>=2k-1.

The latest C2 order calculation also checks directly: for
Delta=A-3q^2/4, the original square at a contact of multiplicity e gives
Delta=-9q^3q'/(4b)+O((y-alpha)^(4e)) when m=0, hence ord Delta=4e-1.
F=Delta/y has F(0)=b, ord_0 F'>=2k-2, and contact orders ord F'=4e-2.
Since deg F'=2d-2 (a!=3/4 by (0.2)), counting its zeros gives h-t<=j.
These verify the later, unreviewed C2 budget before using it; we do not
promote its review status and do not need its all-contact theorem below.

A stronger DISTINCT-root obstruction comes from the polynomial Z=q^2 T.
Its degree is 2d-1 with leading coefficient theta. At 0, (1.1) gives
ord Z=4k-2. At a contact of multiplicity e, (0.1) gives

    Z+2b/3=-2qq'+O((y-alpha)^(2e)),
    ord_alpha(Z+2b/3)=2e-1.                              (2.1)

At a noncontact of multiplicity f, ord Z>=2f in the regular case,
and ord Z=2f-1 with leading coefficient q_f^2 in the simple-A case.
Consequently the disjoint forced zeros of Z' have total multiplicity
(4k-3)+(2h-2t)+(2j-s-u). This cannot exceed deg Z'=2d-2. Therefore

    2k-1 <= 2t+u+s.                                      (2.2)

This is not a finite-degree extrapolation. It can cut profiles which satisfy
both older budgets. If t=u=1, it forces k=2, for BOTH noncontact types.

More exactly, with delta_beta=1 for simple A and 0 for regular A,

 Z'=(2d-1)theta y^(4k-3)
       prod_contacts(y-alpha)^(2e_alpha-2)
       prod_noncontacts(y-beta)^(2f_beta-delta_beta-1) L(y),
 deg L=2t+u+s-2k+1.                                      (2.5)

L is monic, nonzero at 0, at contacts, and at simple-A noncontacts.
It MAY vanish at regular noncontacts; that zero stratum is retained.
All assertions follow from the exact orders above, not a squarefree assumption.

There is also a jet-free residue identity, but it must not be misused.
The rational function Phi=Z(Z+2b/3)/q^2=q^2 T^2+(2b/3)T has ONLY simple
finite poles: residue 4be/3 at a contact of multiplicity e and 2b/3 at
a simple-A noncontact. It is regular at all other finite points, including 0.
Hence Phi-(2b/3)(2H'/H+S'/S) is a polynomial and

    [y^-1]_infinity Phi=(2b/3)(2h+s).                     (2.3)

Proof: (2.1) supplies the contact residues; T's residue 1 supplies the
simple-A residues. Subtracting them leaves a rational function without
finite poles. This proves (2.3), including every multiplicity. QED.
The polynomial part of Phi has degree 2d-2. Its y^-1 coefficient is NOT
determined by theta alone; (2.3) is not an integer-value theorem for theta.
For comparison, the ordinary residue identity, valid also for m!=0, is

 theta=s-2h-(2b/3) sum_contacts Res(1/q^2)
                         +m sum_contacts Res(1/(yq)).    (2.4)

It retains rather than cancels the unrestricted complex contact jets.

## First gap

An arbitrary mixed divisor has not been excluded at this checkpoint.
No statement here closes bc!=0 or the terminal equivalence (Res_j).

## Controls and computation record

Predictions were recorded in the checker before execution. The square
itself supplies the origin rows; the checker does not insert the claimed
coefficient. Both leading roots are handled by the symbolic identity (0.2).
The b=0 homogeneous d=3 family, a false divisibility-only input,
Abhyankar's non-power control, the triangular automorphism and the
Jacobian-zero composition are checked. Other chart-only controls remain
outside the normalized ODE input exactly as [P]'s Controls explains:
completion f+alpha*w, finite-row leading-form failure, (32,48)'s J_11,
and extreme-row row 2 are not silently transported into this lane.
No heavy CAS, full GGV coefficient recurrence, repository gate, or
independent referee run is claimed. New results remain AUTHOR PROOF.
