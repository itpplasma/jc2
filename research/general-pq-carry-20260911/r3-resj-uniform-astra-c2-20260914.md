Route (B), continuation C2: contact principal parts and binomial profiles.

14 September 2026. GPT-6 Astra Pro. **AUTHOR PROOF, unreviewed**, at the
scopes stated below. The terminal (Res_j)/(C_d) theorem remains OPEN.
Parent checkpoint: C1, 4b02a537df0634977de28470999d7169d8f78335.

```
TERMINAL CLAIM: mu2=0 for every corrected normalized polynomial GGV solution,
  all d>=3, both leading roots. This checkpoint excludes an unbounded profile
  family with m=c=0 and derives contact principal parts for every c=0 solution.
ESTABLISHED: original worker note sections 1,3,4 and C1; reviewed [L] section 1
  for the high-row recurrence (the b support argument itself is repeated below).
FIRST GAP: arbitrary q on bc!=0 and arbitrary q in the remaining c=0 contacts.
FALSIFIER: a full normalized b!=0 solution in the stated binomial family, or a
  contact violating the full principal-part formula (not just its top pole).
FORBIDDEN INFERENCES: simple-root tests as multiplicity proofs; finite ell as
  a universal proof; y translation; omission of m=0 or a leading root; confusing
  the principal-part equations with polynomial reconstruction of A.
CHECK: check_r3_resj_uniform_astra_c2.py, independently differentiated bracket,
  local series computed from the original square equation, symbolic resultant.
```

## 1. A rational function encoding the contacts

Use the original note's notation q,A,m,b,c, with b!=0,c=0, and its polynomial
reconstruction P=X^3y+X^2p+Xr+p0, Q=X^2y+Xq+q0. Put

    T=q'/q-2y q0'/q^2,  R=1-2yT,  C=q^2-2mq+4by.

Then

    4AR=C,                 T=(1-C/(4A))/(2y).              (1)

This follows from the four bracket rows, not an asserted rational inverse.
For a direct identity, denote Ji=[X^i][P,Q]. With A=yr-qp+3q^2/4,

 q^2(4AR-C)=8y^2(2yJ0-qJ1)+4yq^2(J2-b)-2q^3(J3-m).

Thus T has no finite poles outside the roots of q. At infinity,

    T=theta/y+O(y^-2), theta=1/2-1/(8a), theta^2=d/3!=0,    (2)

where a=[y^(2d)]A and f_d(a)=(6-8d)a^2-3a+3/8=0. Indeed
 theta^2-d/3=f_d(a)/(24a^2). Both leading roots are retained.

**Contact lemma.** At a nonzero root alpha of q of multiplicity k, either
A(alpha)!=0, or A has a simple root there with A'(alpha)=-b/2, or
ord_alpha A=2k (a contact). In the contact case

 PP_alpha T = PP_alpha(-2b/(3q^2)+m/(yq)-2q'/q).           (3)

Here PP includes EVERY negative Laurent coefficient. At a simple A root,
T has residue 1; where A(alpha)!=0 it is regular.

Proof. In the c=0 equation A M=(3/8)q^2 C, C(alpha)=4b alpha!=0 and
L(alpha)=2b alpha. If ord A>=2 then M(alpha)=L(alpha)!=0, so ord A=2k.
If ord A=1, vanishing of M(alpha) is necessary since ord V=2k>=2, giving
the stated derivative. The regularity and residue claims follow from (1).
At a contact write A=3q^2/4+delta. Expansion of the original E gives

 E=-2by delta+(3/2)q^3(m+q-3yq')
   +6delta^2-4y delta delta'+(3mq+6q^2-6yqq')delta-3yq^2delta'.

First the coefficient of order 2k gives A/q^2=3/4 at alpha. Valuations in
this identity then give ord delta>=3k and
 delta=3q^3(m+q-3yq')/(4by)+O((y-alpha)^(4k)).
For the latter, every other term has order at least 4k; this also holds at
k=1. Expanding C/(3q^2+4delta), the squared delta correction and the displayed
error are regular. Its principal part is
 4by/(3q^2)-2m/q+4yq'/q.
Equation (3) follows from (1). No simple-root assumption was used. QED.

If m=0, write q=y^k H, H(0)!=0, k>=2. The origin condition is stronger:

    T=O(y^(2k-2)).                                        (4)

To prove it, set A=y U. With c=0 the original equation divided by y^2 is
 2U^2-4yUU'-2bU-3(q^2/y)U+3q^4/(8y^2)+3bq^2/(2y)=0.
The coefficient of a new [y^n]U before n=2k-1 is (2-4n)b, nonzero for
integer n>=1. Hence U=b+O(y^(2k-1)); now (1) proves (4).

## 2. An unbounded family, not a finite-degree decision

**Theorem.** Let k>=2, ell>=1 be integers and h!=0 a complex number.
No corrected normalized solution with m=c=0, b!=0 has

    q=y^k(y^ell+h),               d=k+ell.                 (5)

All parameters and both leading roots are covered. No translation of y is used.

Proof. First b!=0 forces ell | (2d-1), hence ell | (2k-1). Here is the
high-row justification: assign weight ell to h and weight 2d-1 to b.
The rows descending from y^(4d-1) to y^(2d+1) determine every positive-degree
coefficient of A; their new-coefficient factors
 alpha_j=12(a-1/4)-4a(4d-j), 1<=j<=2d-1,
are nonzero at both roots (reviewed [L], section 2). The coefficient a1 is
 gamma*b+F_(2d-1)(h), with gamma=(2a-3/2)/alpha_(2d-1).
The polynomial F is homogeneous of weight 2d-1. Moreover gamma!=1 because
 ((6-8d)a-3/2)^2=3d!=0. Imposing a1=b proves the divisibility assertion.
All other positive coefficients vanish unless their exponent is 1 modulo ell;
A(0)=0 handles the only possible remaining resonance. Thus

    s=(2k-1)/ell is a positive odd integer, A=y U(y^ell).

With z=y^ell, the same symmetry gives T=y^(ell-1) tau(z). The rational tau
has no finite pole except possibly z=-h, of order at most two: q has simple
nonzero roots, T has denominator q^2, and (4) removes the origin. By (2),
 tau=theta/z+O(z^-2), theta!=0.
Thus tau has numerator of degree at most one over (z+h)^2. But (4) says
 tau=O(z^(s-1)) at zero, so s<=2. Oddness gives s=1.

Consequently k=(ell+1)/2, d=(3ell+1)/2 and ell>=3. The cyclic symmetry
makes all nonzero q roots have the same A-vanishing type. There must be a
pole of T, so they cannot all be regular. If all are simple A roots, there
is no contact and the separated-gcd exclusion C1 applies: in the original
notation K=(3q^2/4-A)/g, g=gcd(r,q), so no contact means gcd(g,K)=1.
Therefore all are contacts. Degree and their multiplicity force

 U(z)=(z+h)^2(a z+t0), t0=h(a-3/4), b=h^3(a-3/4).          (6)

The value of t0 follows from A/q^2=3/4 at each contact; U(0)=b gives the last
identity. Substitute (6) into the ORIGINAL square equation. After division
by y^2 it is

 -z(z+h)^3 (h^2 P0+h z P1+z^2 P2)/8=0,
 P1=3(64a^2 ell-16a^2-40a ell+24a-7),
 P2=96a^2 ell-16a^2+24a-3.

The top and middle coefficients must both vanish. Exact elimination in a gives

 Res_a(P2,P1)=-18432(3ell+1)(75ell^2-30ell-2)!=0.           (7)

Indeed the last factor is 43+120(ell-1)+75(ell-1)^2>0 for every real ell>=1.
This contradicts simultaneous vanishing, including both leading roots. QED.

[L] is `ggv-ode-all-d-astra-20260914.md`, sections 1--2. Its use here is the
reviewed recurrence, not extrapolation of its fixed-degree tests.

## 3. Checks and prediction record

The standalone checker gave 48 PASS, 0 FAIL in 2.062 seconds. It differentiates
P,Q with independent jets for (1), solves the contact branch from E for k=1,2,3
and m=0,2 before comparing the entire principal part, checks the origin and
infinity identities symbolically, and derives (7) from the square equation.
Tests at ell=1,3,5,7,9 are controls; (7) and its positivity proof are uniform.
All predictions matched. No Groebner computation, independent model review,
repository-wide gate, or evidence promotion is claimed. The predecessor's gate
limitation remains: no local clone is accessible through DNS.

## First gap

This does not exclude arbitrary complex q on the remaining c=0 contact locus,
and it does not exclude bc!=0. The full theorem is OPEN. Principal parts,
origin regularity and the leading root must not be substituted for polynomial
reconstruction and every row of E; they are necessary conditions only.

## Controls

b=0 homogeneous solutions, the d=3 GGV family, and h=0 are outside the forbidden
profile assumptions and are not removed. Both roots and all constants are kept
by the original reconstruction; m=0 is treated explicitly, not divided away.
The original low-row/contact non-solution remains a control, not a full solution.
The degree-zero arbitrary-b family remains outside d>=3. The original note's
Abhyankar, Jacobian-zero, triangular, high-row-only, equation-only and chart
controls retain their exact scopes. No perfect-power or new chart-transfer
inference is made. Neither (3) nor the pole bound is claimed sufficient for E=0.
