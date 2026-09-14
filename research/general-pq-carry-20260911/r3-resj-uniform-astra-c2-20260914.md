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

## 4. Round 4: a global contact budget and all-contact exclusion

**AUTHOR PROOF, unreviewed.** Assume the FULL corrected normalized system,
q monic of degree d>=3, b!=0, c=0, and either leading root. The following
claims retain both m strata. This is not a solution of the mixed-contact
problem. The original sections above are unchanged from 6cb3e20.

**Lemma 4.1 (exact contact order).** Write Delta=A-3q^2/4. At a nonzero
contact alpha with e=ord_alpha q, if m=0 then

 Delta=-9q^3 q'/(4b)+O((y-alpha)^(4e)),
 ord_alpha Delta=4e-1.                                  (8)

If m!=0, ord_alpha Delta>=3e. Proof: use the expansion of E in section 1.
Its previously proved Delta formula has remainder of order >=4e. For m=0,
the q^4 term has order 4e and q^3 q' has exact order 4e-1 with nonzero
leading coefficient. This gives (8) including e=1. The m!=0 bound is the
already proved local bound; cancellations can increase it and are retained.

**Lemma 4.2 (mixed-contact budget).** Suppose m=0 and factor
q=y^k H J, k>=2, with H,J monic, H(0)J(0)!=0, gcd(H,J)=1, and H consisting
of exactly the nonzero contact roots with their full q multiplicities.
Let h=deg H, j=deg J and t=deg rad(H), with rad(1)=1. Then

 h-t<=j,     2h+s>=2k-1,                                (9)

where s is the number of distinct J roots at which A has a simple zero.
More precisely, F=Delta/y is polynomial, deg F=2d-1, and

 F'=y^(2k-2) H^4/rad(H)^2 * B0,
 deg B0=2(j-h+t).                                       (10)

Proof. Both roots a of f_d obey -1/4<=a<=1/12: f_d is concave,
f_d(0)=3/8>0, f_d(-1/4)=(3-d)/2<=0 and f_d(1/12)=(3-d)/18<=0.
Thus the leading coefficient lambda=a-3/4 of F is nonzero. At zero,
section 1 gives F=b+O(y^(2k-1)), so F' has order at least 2k-2.
At a contact of multiplicity e, (8) gives ord F'=4e-2. These are disjoint
places. Their product divides F', proving (10) and the first inequality.
For the second, section 1 says the only poles of T are the contacts
(order 2e) and the s simple-A places (order 1). At zero T has order
at least 2k-2, and at infinity T~theta/y with theta!=0. The denominator
of T therefore has degree 2h+s, and its numerator degree 2h+s-1.
Its zero at the marked origin proves 2h+s-1>=2k-2. No J root is dropped:
A!=0 there is the regular case, and a simple A zero contributes to s.

**Theorem 4.3 (all-contact sector empty).** For c=0, b!=0, at every d>=3
and both leading roots, it is impossible that EVERY nonzero root of q
is a contact. Consequently every surviving solution has a noncontact
nonzero root as well as a contact root (the latter by the reviewed C1
separated-sector exclusion).

Proof for m!=0. All q roots are nonzero. Lemma 4.1 would give q^3|Delta,
whereas deg Delta=2d and Delta(0)=-m^2!=0. This is impossible. More generally,
the total multiplicity of the contact factor is at most floor(2d/3).

Proof for m=0. In Lemma 4.2 take J=1. If H=1, T has no finite poles and
vanishes at infinity, contradicting theta!=0. Otherwise (9) forces h=t,
so every root of H is simple. Formula (10) becomes

 F'=kappa q^2/y^2,   kappa=(2d-1)(a-3/4).                (11)

All contact poles of T now have order 2, and (9) gives 2h>=2k-1,
hence h>=k and d=k+h>=2k. Compute one MORE marked-origin coefficient,
not merely the vanishing order. Write q=y^k H, H(0)=h0, U=A/y, n=2k-1.
The coefficient of y^n in E/y^2 (section 1) is

 (2-4n)b [y^n]U-(3/2)b h0^2=0.

Therefore [y^n]U=-3h0^2/(4(4k-3)). Subtracting 3q^2/(4y) and differentiating
in (11) gives the exact equality

 kappa=-3(2k-1)^2/(2(4k-3)).                             (12)

But a-3/4<=-2/3 and d>=2k imply
 -kappa>=(2/3)(2d-1)>=(2/3)(4k-1).
This contradicts (12), since for every integer k>=2

 4(4k-1)(4k-3)-9(2k-1)^2=28k(k-1)+3>0.

Only the two real roots of f_d were ordered; q, b and all other coefficients
remain complex. No positivity of their coefficients was assumed. QED.

### Round-4 checks, scope, and first gap

Prediction before computation: (8), the marked-origin coefficient (12), and
the positive difference 28k(k-1)+3. The appended oracle derives the origin
rows and contact jets from the original square equation, not from (11).
The proof of (9)--(12) is by arbitrary integer multiplicities and degrees;
finite jet checks are regressions, not its justification. The extended checker
gave 71 PASS, 0 FAIL (under four seconds); no prediction failed. No cluster run,
repository-wide gate or independent model review is claimed here.

The terminal theorem still requires excluding bc!=0 and the c=0 MIXED
contact/noncontact sector. Formula (10) is a necessary condition, not a
replacement for the full equation. The previous controls still apply:
b=0 families survive; both m strata and both leading roots were explicitly
handled; simple-A and regular-A roots were kept separately. No translation,
perfect-power claim, or transfer from an equation-only control was used.

## 5. Round 4: the coupled sector requires aperiodic support

**AUTHOR PROOF, unreviewed.** Here c is arbitrary. Assume the full normalized
system, d>=3, b!=0, both leading roots, and write q=sum(q_i y^i), q_d=1.
Suppose an integer ell>=2 divides every deficit d-i for which q_i!=0.
Then

 ell | (2d-1),   m=c=0,   A(omega y)=omega A(y)           (13)

for every ell-th root of unity omega. In particular, bc!=0 requires the
nonempty set of nonzero support deficits of q to have gcd 1. Monomial q
is also excluded when b!=0 (take ell=2). This is a S1 exclusion, not an
exclusion of the aperiodic S1 sector.

Proof. The coefficient rows of E in degrees 4d-1 down to 2d+1 determine
A_i for i=2d-1 down to 1. The new coefficient in row 4d-j is
 alpha_j=4a(j+3-4d)-3.
None vanishes: Res_a(f_d,alpha_j)=6((4d-j)^2-12d), positive for
1<=j<=2d-1 and d>=3. Indeed (4d-j)^2-12d>=(2d+1)^2-12d>0.
The c-dependent terms of E are mc y^2 q+2bc y^3, both below these rows.
The b-dependent terms first enter at degree 2d+1. Consequently A_i, i>=2,
are weighted-homogeneous polynomials in the q coefficients alone, with
weight 2d-i when q_i has weight d-i (m=q_0 has weight d). Denominators
are only the nonzero alpha_j, depending on a and d, not on the q_i.
At the last row

 A_1=gamma b+F_(2d-1)(q_i),
 gamma=(2a-3/2)/alpha_(2d-1),                            (14)

where F has weight 2d-1. Here gamma!=1, because gamma=1 would give
((6-8d)a-3/2)^2=0, whereas f_d=0 gives that square equal to 3d.
All nonzero input weights are multiples of ell. Thus A_1=b!=0 in (14)
forces ell|(2d-1). Weight 2d-2 is not a multiple of ell, so A_2=c=0.
If m!=0 then ell|d, contradicting ell|(2d-1); hence m=0. All positive
A exponents are 2d modulo ell, namely 1; A_0=-m^2/4=0 finishes (13).
This proof includes every coefficient zero stratum and uses no y translation.

**Corollary 5.1 (arbitrary multiplicity, one orbit).** With c=0 and b!=0,
there is no normalized solution with

 q=y^k(y^ell+h)^e,  k>=2, ell>=1, e>=1, h!=0.            (15)

For ell>1 this profile is excluded also when c!=0, by (13). At c=0,
ell>1, equation (13) makes every nonzero q root have the same A-vanishing
type. If none is a contact the reviewed C1 theorem applies; if all are
contacts Theorem 4.3 applies. For ell=1 there is just one nonzero q root,
so the same dichotomy holds without any symmetry argument. Multiplicity
e is arbitrary, not inferred from finitely many e. The ell=1, c!=0
profile is NOT excluded by this corollary.

### Support oracle and deliberately surviving high-row control

Predictions frozen before computation: the displayed symbolic resultant;
c=0 on the cyclic high-row profile q=y^2(y^3+1)^2; and nonzero b,c are
allowed by the HIGH ROWS alone for the aperiodic q=y^2(y+1)^7. The appended
checker solves the high rows in an exact quadratic number field, for both
leading roots, then independently recomputes the original square equation.
The latter profile has nonzero low rows and is NOT a full solution. It is a
hostile control against promoting support primitivity to S1 emptiness.
The extended checker gives 91 PASS, 0 FAIL in under four seconds. All
predictions matched. Neither fixed-degree unit ideals nor rational Groebner
bases are recomputed.

Updated first gap: aperiodic bc!=0, and c=0 with genuinely mixed contact and
noncontact roots. Sections 4--5 remove entire uniform sectors, but do not
supply the missing global incompatibility for either surviving sector.
