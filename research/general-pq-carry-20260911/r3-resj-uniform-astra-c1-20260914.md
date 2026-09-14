Route (B), continuation C1: the separated-gcd sector is empty for every d.

14 September 2026. GPT-6 Astra Pro. **AUTHOR PROOF, unreviewed**, at the
explicit sector scope below. The full (Res_j)/(C_d) target remains OPEN.
This strengthens Theorem 4 of `r3-resj-uniform-astra-20260914.md` at parent
87e1f96ce7fd3994ef0da2cc602812892b676602; it does not replace its hypotheses.

```
TERMINAL CLAIM: mu2=0 for every corrected normalized polynomial GGV solution,
  d>=3, both leading roots. This checkpoint excludes only c=0, gcd(g,K)=1.
ESTABLISHED: parent note sections 1,3,4: polynomial reconstruction, g,K,
  W=0 equivalence, Z identity, and the necessary d=3r^2, r>=3, m!=0.
FIRST GAP: full bc!=0 exclusion and the c=0 shared-root/contact case.
FALSIFIER: a separated-sector full solution; a failure of identity (2).
FORBIDDEN INFERENCES: dividing by m without handling m=0; distinct-root
  vanishing as ideal divisibility; W=0 without its separated hypothesis;
  finite degree checks as the degree-independent proof.
CHECK: check_r3_resj_uniform_astra_c1.py; independently differentiate the
  eliminated identities; exact ideal division; leading-coefficient controls.
```

## 1. The new modulus

Use the parent's notation m=mu3, b=mu2!=0, c=[y^2]A=0,
q=gv, p1=gu, g monic, gcd(u,v)=1, r=deg g, K=p2*v-y*u.
Assume gcd(g,K)=1. The parent's Lemma 3 gives W=0. Its Theorem 4 gives
m!=0, d=3r^2, r>=3 and the negative leading root; the m=0 case is already
excluded there. These are necessary conditions, not existence statements.
Put D=g-2yg'. The exact parent identity (16) is

    Z=2gD(m-gv)v'+(g^2D'-3D^2g')v^2
                         -2m(gD)'v+4byD'=0.              (1)

**Theorem.** The separated-gcd sector has no polynomial solution at any
integer d>=3, retaining both leading roots and both m strata.

Proof. In C[y]/(q-m), g is a unit: q=gv and m!=0, so v/m is its inverse.
Consequently v=m/g in that quotient. Substitute in g^2 Z to obtain

    q-m divides F_g,
    F_g=g^2D'(4by-m^2)-m^2g'D(2g+3D).                    (2)

This is polynomial ideal divisibility, including multiplicities. Equivalently,
in the independent polynomial variables g,g',g'',v,v',y,m,b the expression
g^2 Z-F_g is divisible by gv-m. No assertion based only on the roots of q-m
is used. Since g is monic of degree r, D has leading term (1-2r)y^r.
The term 4by g^2D' is the unique contribution of degree 3r to F_g, and

    [y^(3r)] F_g=4br(1-2r)!=0.                           (3)

Thus deg F_g=3r, whereas deg(q-m)=d=3r^2>3r. This contradicts (2).
The parent's separate m=0 argument and leading-root calculation retained
both strata/roots before reducing to the m!=0 branch used here. QED.

In particular the previously surviving separated cases d=27,48,75,...
are excluded by one polynomial-degree argument, not by a finite computation.
The only remaining c=0 sector has gcd(g,K)!=1.

## 2. Independent algebra and prediction record

Before the computation, the prediction was (2) and the exact nonzero leading
coefficient (3). The checker starts with the parent's two eliminated equations
(15), differentiates their expression for K, reconstructs Z, and performs
polynomial division in v. All identities hold with independent jets. The
monic-g checks at r=1..7 are regressions; the proof of (3) is degree-independent.

The predecessor oracle was rerun: 122 PASS, 0 FAIL. The extension in the
combined local checker gave 145 PASS, 0 FAIL. C1's standalone oracle is also
run before publishing. No mathematical prediction failed. Two local edit-script
attempts failed to find the old delivery paragraph; they made no file changes
and were corrected before the successful test run. No repository-wide gate
was run: DNS blocks cloning, and only the packet's files are locally mounted.
No independent model review, graph registration or status promotion is claimed.

## First gap

For bc!=0 exclude the full normalized polynomial-solution locus. For c=0
exclude the remaining contact case (parent (9)--(13)). This checkpoint does
not establish either implication and does not claim a new complete degree
case. In particular d=7 is still undecided here.

## Controls

The original oracle still preserves both leading roots, the homogeneous and
d=3 families, the mu3=0 stratum, all reconstructed constants, GGV's equation-only
non-normalized example, the dense high-row non-solution, and the Abhyankar and
Jacobian-zero controls. The parent's explicit contact control has
 g=y-1, K=(y-1)^2/2, so gcd(g,K)!=1: it is not removed by this theorem.
All other chart controls retain the exact upstream exclusions recorded in the
parent Controls section; no untracked map to the scalar ODE is introduced.
No perfect-power inference is used. The proof never translates y.


## 3. Round 4: exact global reconstruction of every mixed-contact sector

**AUTHOR PROOF, unreviewed.** Assume c=0, b!=0, q monic of degree d>=3,
q(0)=m and q'(0)=0. Both leading roots and both m strata are retained.
This section uses C2's contact lemma, now independently CONDITIONAL-PASS:
`controller-uniform/reviews/r3-resj-uniform-astra-b-c2-opus.md` at
6cb3e20, integrated at c09e592. That review requires no mathematical repair.
For clarity, its presentational repair is included: if g and K share a root,
then g(0)!=0 makes it nonzero, q vanishes there, and both 3q^2/4 and gK
vanish to order at least two. Hence A=3q^2/4-gK has order at least two and
is a contact by C2's trichotomy. No simple-root assumption is involved.

Factor q=y^k H J, where H contains exactly the nonzero contact roots with
their FULL q multiplicities and J the noncontact roots with their FULL
multiplicities. H,J are monic, H(0)J(0)!=0, gcd(H,J)=1; k=0 if m!=0 and
k>=2 if m=0. Let S be the monic squarefree factor of J consisting of exactly
the roots where A has a simple zero. Repeated roots of J are permitted,
including at S: NO condition gcd(S,J/S)=1 is imposed. Put h=deg H, j=deg J,
s=deg S, ell=2h+s, v=q/H. On the remaining contact sector h>=1.
Define the unique polynomial U of degree <2h by the ideal congruence

 (3y v^2) U = -2by+3mq  (mod H^2),                       (4)

which is defined because gcd(yv,H)=1. Set

 P=H^2 S,  N=H^2 S'-2HH'S+US,  D=P-2yN,
 C=q^2-2mq+4by,  L=3q^2-3mq+2by.                       (5)

These names are local to sections 3--4, not section 1's D or the parent
reconstructed polynomial P(X,y).

**Theorem 3.1 (global reconstruction and compressed residual).** Every full
normalized c=0 solution has

 T=N/P,  theta=[y^(ell-1)]N,  theta^2=d/3,
 D divides C,  B=C/D,  A=BP/4.                          (6)

Here gcd(D,yP)=1, deg D=ell, and the divisibility includes multiplicities.
The marked condition on N is y^rho | N, with rho=2k-2 for m=0 and rho=2
for m!=0. Conversely, start with the factors above, impose (4)--(6), this
marked condition, and theta^2=d/3. The resulting polynomial A has every
corrected initial condition and the prescribed contact/simple/regular root
types. Define

 K0=2yP(BP)'-3BP^2+2LP-3q^2D,
 Z=K0/(y^nu H^4 S^2),  nu=2k (m=0),  nu=4 (m!=0).      (7)

Then Z is a POLYNOMIAL and the exact remaining equation is

 E=-(B/8)y^nu H^4 S^2 Z=0  iff Z=0,
 deg Z <= 2j-s-1  (m=0),  deg Z <= 2j-s-5  (m!=0).      (8)

A negative upper bound means Z is identically zero. This is an equivalence
on (4)--(6) and the marked locus, not an exclusion of that locus.

Proof. At every H root the principal part of U/H^2 is that of
-2b/(3q^2)+m/(yq). Thus S'/S-2H'/H+U/H^2 has exactly C2's full principal
parts at contacts, residue 1 at the S roots, and no other poles. Both it
and T vanish at infinity, so they agree identically. This proves T=N/P
without any restriction on the number of q monomials. At zero, m=0 is
C2's estimate. For m!=0, use C=(q-m)^2-m^2+4by and
4A=-m^2+4by+O(y^3): T=(1-C/(4A))/(2y)=O(y^2).

At a contact alpha, U(alpha)=-2b/(3v(alpha)^2)!=0. At a root beta of S,
N(beta)=H(beta)^2 S'(beta)!=0. Since neither root is zero, D=P-2yN is
nonzero at every root of P; also D(0)=P(0)!=0. Its leading coefficient
is 1-2theta, nonzero for theta^2=d/3, d>=3. Identity 4A(1-2yT)=C gives
A=CP/(4D), and coprimality proves polynomiality iff D|C. This argument
retains multiple roots of D or C. It does NOT assume such roots are simple.
The same estimates in reverse prove the initial conditions for the
constructed A; its leading coefficient is a=1/[4(1-2theta)], so f_d(a)=0.
At an H root of multiplicity e it has order 2e, at an S root order 1 and
derivative -b/2, and at every other J root it is nonzero.

Direct expansion of the ORIGINAL square equation gives the polynomial
syzygy 8E+B K0=3q^2(C-BD). Thus (6) gives the first identity in (8).
At an H root, the full principal part in (4)--(5), expanded backwards in
A=C/(4(1-2yT)), gives

 A=3q^2/4 + 3q^3(m+q-3yq')/(4by) + O((y-alpha)^(4e)).

Substitution into C2's exact delta expansion gives ord_alpha E>=4e.
At an S root, A'=-b/2 makes M=4yA'-6A+L vanish, so E=V-AM has order at
least two, even when q has multiplicity >1. B is nonzero at these roots.
At zero, m=0 gives A=by+O(y^(2k)), hence E=O(y^(2k+1)) while ord B=1.
For m!=0 the first four E coefficients vanish with A=-m^2/4+by+O(y^3)
and q=m+O(y^2); here B(0)!=0. These disjoint places prove the divisibility
in (7). Finally deg B=2d-ell. The possible top coefficient of K0, at degree
2d+ell, equals 4(d-3theta^2)/(1-2theta)=0. Subtract the degree of
 y^nu H^4 S^2 from 2d+ell-1, using d=k+h+j, to get (8). QED.

## 4. Exact computation request and limits of the reduction

For the controller's cluster, the following is an exact finite polynomial
system for each integer tuple (k,h,j,s), not a rational Groebner request
for this checker. It retains every factor-multiplicity stratum.
Use monic H,J,S and write J=S J1, WITHOUT requiring gcd(S,J1)=1. Use U of
degree <2h, W of degree <=2(k+j), B of degree 2d-ell, and theta. Impose
q=y^k HJ, q(0)=m, q'(0)=0, and the coefficients of

 (3y(q/H)^2)U+2by-3mq-H^2W=0,
 DB-C=0,  theta-[y^(ell-1)]N=0,  3theta^2-d=0,
 [y^i]N=0 (0<=i<rho),                                  (9)

with P,N,D,C as in (5). Saturate ONLY by
b H(0) J(0) Res(H,J) disc(S), and by m in the m!=0 stratum. Use disc(1)=1.
Set m=0,k>=2 or k=0,m!=0 explicitly; retain every zero coefficient not
excluded by these hypotheses. Impose the remaining Z=0 of (7)--(8).
Equivalently use K0=0 if implementing quotient reduction modulo (9) is
inconvenient, but then the compression is not exploited. No solutions
are assumed for (9), and no cluster calculation is claimed here.

Priority is the m=0, j=1, s=1 mixed sector: AFTER (9), the full ODE is a
single constant residual Z=0, uniformly in k,h. The j=1,s=0 case has at
most two residual coefficients. This does not make (9) degree-independent
or solve it: H still has h unknown coefficients and D|C is load-bearing.
The exact c=0 first gap is incompatibility of (9) WITH Z=0 for arbitrary
k,h,j,s, rather than an unspecified collection of local principal parts.
The aperiodic bc!=0 sector remains outside this reduction.

Predictions frozen before the appended checker: the syzygy in the proof,
contact orders at least 4e, order at least two at S roots, both origin
orders, and both degree bounds in (8). The checker derives the syzygy
from the square equation with independent jets and builds U by exact
polynomial inversion for repeated-root tests. No coefficient field is
assumed real. A discarded residue shortcut wrongly required simple roots
of A away from q=0; the theorem explicitly keeps all roots of D and C
and uses ideal divisibility instead. This shortcut was not committed as
a theorem and does not affect sections 1--2 or C2's pushed proofs.

The append-only C2 checker checks this section as well as C2 sections 1--5.
All claims in sections 3--4 are AUTHOR PROOF, unreviewed; the status of the
reviewed earlier sections is unchanged. The full terminal theorem has NOT
been proved, and no obstruction to proving it from the ODE alone is claimed.

The extended checker run gave 129 PASS, 0 FAIL in 5.286 seconds, including
all previous C2 checks. No prediction in the compression oracle failed.
No repository-wide gate, cluster run, or independent review of this append
is claimed. Existing reviewed sections were preserved byte-for-byte.
