# R5-1: mixed-contact divisors — exclusions and an exact limitation

14 September 2026. GPT-6 Astra Pro. **AUTHOR PROOF; not independently reviewed.**
Unless a statement explicitly concerns a control, assume the FULL corrected
normalized GGV equation, q monic of degree d>=3, b!=0, c=0, either leading
root, and either m stratum. Additional geometric hypotheses are stated in
Theorems 3–5. The unrestricted mixed-contact theorem is NOT proved here.

```text
TERMINAL CLAIM: b=0 for every corrected normalized polynomial solution;
  this packet attacks only c=0 with a mixed contact/noncontact divisor.
ESTABLISHED HERE (AUTHOR PROOF): exact origin data in both m strata;
  global principal-part reconstruction and strengthened multiplicity budgets;
  three uniform mixed-sector exclusions (Theorems 3–5); an exact degree-48
  control satisfying the stated divisor data, even with polynomial A;
  the additional linear differential identity needed when m=0.
FIRST GAP: exclude the other mixed configurations using the full equation,
  not only the principal parts, endpoint data, and degree budgets.
FALSIFIER: a FULL solution with b!=0, not the degree-48 control below.
FORBIDDEN: calling that control a GGV solution; ordering arbitrary complex
  coefficients; dropping simple-A/nonzero-A places, a root, or a zero mode;
  extrapolating finite checks; replacing the full equation by 4AR=C alone.
CHECK: check_r5_mixed_contact_divisor_astra2.py; exact arithmetic; <60 s; no GB.
```

## 0. Provenance and delivery

Base requested/read: main c9b3a901048750c4a06e1f9a63c4aaafbd90d10f.
Read AGENTS.md, packets/preamble.md, docs/target.md, PLAN, and the B16 proof.
All following relative paths are in research/general-pq-carry-20260911/.
[R0] r3-resj-uniform-astra-20260914.md, sections 1–4.
[R1] r3-resj-uniform-astra-c1-20260914.md, commit 4b02a537df0634977de28470999d7169d8f78335.
[R2] r3-resj-uniform-astra-c2-20260914.md, sections 1–4, worker branch
worker/r3-resj-uniform-astra-b-20260914; read blob
7b17339f5374807158b2e8a008d923e890ecb191 (section 4 is unreviewed).
Reviews: controller-uniform/reviews/r3-resj-uniform-astra-b-opus.md covers
R0 and R1; r3-resj-uniform-astra-b-c2-opus.md covers R2 through section 3.
The original square form was also checked directly against GGV,
“A differential equation for polynomials related to the Jacobian conjecture”,
arXiv:1310.8249v3, equation (3.8); the CORRECTED IC are from R0, not its (3.9).
Thus two review files cover the three deliveries. We do not promote R2's
later additions or use its subsequently appended support recurrence.

R2 section 4's Delta order, F' factor, exact origin coefficient, and
all-contact inequality were rederived below/from E, not assumed from its
unreviewed status. Its all-contact conclusion is not needed in Theorems 3–5.
The connector exposed 48 read actions and no commit/file-write action;
plugin discovery found no additional writer. Consequently NO branch or
remote commit was created. These complete files are the requested fallback.
Intended branch: worker/r5-mixed-contact-divisor-astra-20260914.
Suggested section commits: §§1–3; §§4–5; §§6–7, each with final trailer
Claude-Session: https://claude.ai/code/session_01VfzLkUZF391YGr3T9pj2VD

## 1. Equations, exact endpoints, and multiplicity budgets

Write
    B=mq/4-by/6,
    E=6(A-q²/4+B)²-4yAA'-6B²+byq²,
    C=q²-2mq+4by, L=3q²-3mq+2by,
    M=4yA'-6A+L.
Then E=(3/8)q²C-AM. The IC are q(0)=m, q'(0)=0,
A(0)=-m²/4, A'(0)=b, [y²]A=0. With a=[y^(2d)]A,
    f_d(a)=(6-8d)a²-3a+3/8=0.
Use the reviewed reconstruction
    T=q'/q-2yq0'/q², R=1-2yT, 4AR=C.
At a nonzero q-root of multiplicity e: A is nonzero (T regular), or A has
one simple zero with A'=-b/2 (T has residue 1), or ord A=2e (a contact).
At a contact, every negative Laurent coefficient is prescribed by
    PP T=PP(-2b/(3q²)+m/(yq)-2q'/q).                 (1)
In particular its pole has exact order 2e. At infinity
    T=theta/y+O(y^-2), theta=1/2-1/(8a), theta²=d/3. (2)
Thus theta is nonzero and real at BOTH leading roots.

**Lemma 1 (stronger endpoints).** If m=0, write q=y^k V, k>=2,
v0=V(0)!=0. Then, with n=2k-1 and U=A/y,
    U=b-3v0² y^n/[4(4k-3)]+O(y^(n+1)),
    T=-k v0² y^(2k-2)/[2b(4k-3)]+O(y^(2k-1)).    (3)
The indicated orders are exact. If m!=0, write A=-m²/4+by+A3 y³+...;
then
    T=-2A3 y²/m²+O(y³), in particular T=O(y²).     (4)
A3=0 is retained; exact order 2 is NOT asserted in this stratum.

Proof. For m=0 put Z=q²/y. Directly from the original E,
    E/y²=2U²-4yUU'-2bU-3ZU+3Z²/8+3bZ/2.
The coefficient multiplying a new U_i before n is (2-4i)b, nonzero
for every positive integer i. At n the equation is
(2-4n)b U_n-(3/2)b v0²=0. Expand T=(1-(4b+Z)/(4U))/(2y) to get (3).
For m!=0, C=-m²+4by+(q-m)²=-m²+4by+O(y⁴), whereas
4A=-m²+4by+4A3 y³+O(y⁴). Their quotient gives (4). No row scan is used.

Let H contain all contact roots with their full multiplicities, h=deg H,
t=deg rad(H). Let S be the squarefree product of those noncontact roots
at which A has a simple zero, s=deg S. Let J contain ALL noncontact roots
with their full q multiplicities, j=deg J; thus S|J and gcd(H,J)=1.
If m=0, q=y^k HJ. If m!=0, q=HJ. Constants and empty S are allowed.
At each contact alpha set ell_alpha=ord_alpha(m+q-3yq'), and ell=sum ell_alpha.

**Lemma 2 (budgets, including resonant simple contacts).**
For m=0,
    h-t<=j,  2h+s>=2k-1,  1+4h-t+s<=2d,
    F' = y^(2k-2) H⁴/rad(H)² * B0,
    F=(A-3q²/4)/y, deg B0=2(j-h+t).              (5)
For m!=0,
    2h+s>=3,  3h+ell+s<=2d,
    equivalently h+ell+s<=2j.                    (6)
For e>=2 in the latter stratum ell_alpha=0. At a simple contact,
ell_alpha may be positive; no resonance stratum is discarded.

Proof. Set Delta=A-3q²/4. Expansion of the original E gives
    E=-2byDelta+(3/2)q³(m+q-3yq')+6Delta²-4yDelta Delta'
      +(3mq+6q²-6yqq')Delta-3yq²Delta'.
The reviewed local result gives ord Delta>=3e. Every term involving
Delta other than -2byDelta has strictly greater order than ord Delta.
Consequently ord Delta=3e+ell_alpha EXACTLY. When m=0 this is 4e-1,
and its leading term is -9q³q'/(4b). When m!=0, e>=2 gives ell_alpha=0.
At a simple noncontact A-zero, Delta has order 1. At the origin for m=0,
Delta has order 1 and (3) gives ord F'=2k-2. Counting these disjoint
zeros gives (5),(6); differentiating the contact zeros gives the F' factor.
Its leading coefficient is (2d-1)(a-3/4)!=0: f_d(3/4)!=0 for d>=3.
Finally T's reduced denominator is H²S, its numerator has degree 2h+s-1,
and (3),(4) prove the two pole budgets. These are necessary, not sufficient.

## 2. Complete principal-part reconstruction

For a rational f let [f]_H be the sum of its principal parts at the roots
of H only. Define D=[1/q²]_H and G=[1/(yq)]_H. Then
    T=-(2b/3)D+mG-2H'/H+S'/S.                    (7)
Proof: the difference has no finite pole, including at zero, and tends
to zero at infinity. It is therefore the zero rational function.
In particular, writing rho(f)=sum_(H roots) Res(f dy),
    theta=s-2h-(2b/3)rho(1/q²)+m rho(1/(yq)).      (8)
All noncontact regular roots remain in q in D,G; they are not omitted.

The COMPLETE endpoint moment test is [y^r] of (7): it vanishes for
0<=r<2k-2 when m=0 and for r=0,1 when m!=0. In the former stratum
the next coefficient equals (3). For implementing these tests,
    [y^r](y-alpha)^(-n)=(-1)^n binom(n+r-1,r)/alpha^(n+r).
These identities do not yield a finite exceptional list uniformly in d;
section 6 gives a precise reason not to claim that they do.

## 3. One contact on the opposite ray (m=0)

**Theorem 3.** No full solution with m=0 has exactly one distinct contact
alpha, with every other nonzero q-root beta satisfying beta/alpha<0 real.
All contact/noncontact multiplicities, both A-types at the noncontacts,
and both leading roots are included. The assertion is geometric, NOT a
claim that arbitrary complex roots can be ordered.

Proof. Rescale y=alpha x, q->alpha^(-d)q(alpha x),
A->alpha^(-2d)A(alpha x), b->alpha^(1-2d)b. This preserves the full
system and all marked data; no translation is made. Now alpha=1 and
q=y^k(y-1)^h product_i(y+r_i)^(e_i), r_i>0.
With x=1-y the coefficients d_n of
    (1-x)^(-2k) product_i(1+r_i-x)^(-2e_i)
are positive. Therefore D(0)=sum_(n<2h)d_n>0 and
D'(0)=sum_(n<2h)(2h-n)d_n>D(0).
Put I={i: the noncontact A-zero is simple}. From (7), T(0)=0 gives
    (2b/3)D(0)=2h+sum_I 1/r_i>0.
But then T'(0)=-(2b/3)D'(0)+2h-sum_I 1/r_i²<0,
contrary to (3), since k>=2. This proof also permits I empty. QED.

## 4. Every two-root mixed configuration when m!=0

**Theorem 4.** For m!=0, no full mixed solution has q with exactly two
distinct roots, with arbitrary positive multiplicities.

Proof. Denote the contact multiplicity by h and the other by e. After the
same legitimate rescaling, q=(y-1)^h(y+r)^e. The marked condition q'(0)=0
forces r=e/h>0. The other root contributes s/(y+r) to T, s in {0,1}.
Put L=1+r and define positive sequences
    f_n=binom(e+n-1,n)L^(-e-n),
    d_n=binom(2e+n-1,n)L^(-2e-n), c_n=sum_(j=0)^n f_j.
Expansion at the contact, with x=1-y, gives
    D0=D(0)=sum_(n<2h)d_n, D1=D'(0)=sum_(n<2h)(2h-n)d_n,
    M0=(mG)(0)=r^e sum_(n<h)c_n,
    M1=(mG)'(0)=r^e sum_(n<h)(h-n)c_n.            (9)
The sign in m=(-1)^h r^e cancels the sign from the contact pole.

Here is the needed inequality, proved for ALL h,e, not inferred from tests:
    lambda=D1/D0>max(1,M1/M0).                    (10)
The first strict inequality follows from d_0>0. To prove the second, let
    a_n=d_(h+n+1)/d_(h+n), v_n=f_(n+1)/f_n.
Since f_(n+1)/f_n decreases with n, c_(n+1)/c_n>max(1,v_n).
Indeed c_(n+1)-f_0=sum_(j=0)^n f_(j+1)>=v_n c_n.
Writing X=e(h-n-1)-h, direct subtraction gives
    a_n-1=X/[h(h+n+1)L],
    a_n-v_n=-X/[(h+n+1)(n+1)L].
Thus a_n lies between 1 and v_n, so a_n<c_(n+1)/c_n.
It follows that d_(2h-u)/c_(h-u) increases with u for 1<=u<=h.
Consequently the probability weights proportional to d_(2h-u) on
1<=u<=h have mean at least that of c_(h-u). This elementary implication
follows by expanding the covariance as a sum over pairs u<v of
(v-u)(weight-ratio(v)-weight-ratio(u)), with positive factors.
The d-distribution also has positive mass at h<u<=2h, so its full mean
is strictly larger. These means are exactly D1/D0 and M1/M0.
For h=1 the overlap has one point and the extra mass proves the claim.

Now T(0)=0 forces (2b/3)D0=M0+2h+s/r. Equation (7) then gives
    T'(0)=M1+2h-s/r²-lambda(M0+2h+s/r)<0,
contradicting (4). No value of theta or sign of a was selected. QED.

## 5. A simple contact and one other nonzero root when m=0

**Theorem 5.** No full solution with m=0 has
    q=y^k(y-alpha)(y-beta)^e,
    k>=2,e>=1, alpha beta (alpha-beta)!=0,
where alpha is the contact and beta is noncontact. The coefficients and
root positions here are arbitrary complex numbers, not a real-ray case.

Proof. If beta is regular for A, the pole budget gives 2>=2k-1, impossible.
Otherwise s=1, and the same budget forces k=2. The exact denominator,
origin zero and infinity degree force
    T=theta y²/((y-alpha)²(y-beta)).
Its residue at beta is 1, so with z=alpha/beta,
    theta=(1-z)².                                (11)
At alpha its double coefficient is t2=theta alpha²/(alpha-beta), and its
residue is theta-1. Formula (1) at a simple contact says
    theta-1=-t2*q''(alpha)/q'(alpha)-2.
Here q''(alpha)/q'(alpha)=4/alpha+2e/(alpha-beta). Combining with (11) gives
    (2e+5)z²-6z+2=0.                             (12)
The discriminant is -4(4e+1)<0; both roots have real part 3/(2e+5)<1
and nonzero imaginary part. Thus (1-z)² is not real, contrary to (2).
This excludes both real values of theta simultaneously. QED.

## 6. An exact mixed-divisor control, EVEN with polynomial A

This is NOT a full GGV solution. It shows that (1)–(8), the polynomial
cofactor identity, the q/A/q0 degrees, and the audited F' budget alone
cannot prove that a mixed divisor is impossible.

Take d=48, m=0, b=-3, theta=4, a=-1/28, and
    K=(y-1)²(y+1), D0=K-8y³=1-y-y²-7y³,
    T=4y²/K, R=D0/K.
D0 is squarefree and has no root at 0,1,-1. Choose any polynomial u of
degree <3 with u²=12y modulo D0. Such a u exists: at each of the three
distinct complex roots rho of D0 choose a square root of 12rho and
interpolate. This is an exact algebraic construction, not a numerical fit.

Let q_* be the unique polynomial of degree <12 satisfying the four CRT data
    q_*=2 sqrt(15)y² (mod y⁴),
    q_*=(y-1)-(5/4)(y-1)² (mod (y-1)³),
    q_*=y+1 (mod (y+1)²),
    q_*=u (mod D0).
The moduli are pairwise coprime. Let M0=y⁴(y-1)³(y+1)²(-D0/7), monic of
degree 12, and set q=q_*+M0*y^36. Finally set
    A=(q²-12y)K/(4D0).                            (13)
The CRT condition makes A POLYNOMIAL of degree 96, with leading a=-1/28.
It has A(0)=0, A'(0)=-3, [y²]A=0 and 4AR=q²+4by exactly.
The origin has ord q=2, q_2=2sqrt(15), q_3=0, and
    U=-3-9y³+O(y⁴), T=4y²+O(y³), agreeing with (3).
At y=1, q'=1, q''=-5/2 and T has double coefficient 2 and residue 3,
exactly (1). A has a double zero there, Delta has exact order 3.
At y=-1, q'=1; T has residue 1 and A'=-b/2=3/2.
Every remaining nonzero q-root is regular for A: q is coprime to D0 and
at such a root q²-12y=-12y!=0. Hence the configuration is genuinely mixed.
The counts are k=2,h=t=s=1,j=45: all (5) hold, including
    F'=y²(y-1)² B0 with deg B0=90.
Both sides of the global residue formula give theta=3+1=4, and f_48(a)=0.
Also q0'=(q q'-q²T)/(2y) is a polynomial of exact degree 94, so the
rational definition of T can be satisfied with polynomial q0.

Nevertheless direct substitution into the ORIGINAL E gives
    [y⁶]E=-1008 !=0.                              (14)
Indeed for q=2sqrt(15)y²+q_3 y³+..., (13) gives
[y⁶]E=60sqrt(15)q_3-1008. The CRT fixes q_3=0.
Thus this control cannot be mistaken for a counterexample to B16, and
cannot pass the full bracket reconstruction. Its failure is explicitly local.

## 7. What remains beyond the divisor data; a linear test

**Lemma 6.** On 4AR=C with m=0, the original full equation is equivalent to
    A'=6yT² A+b(1+3yT).                            (15)
Indeed substituting q²=4A(1-2yT)-4by into E gives exactly
    E=4Ay*(6yT²A-A'+b(1+3yT)).
A is not the zero polynomial, so cancellation in C(y) is legitimate.
For a fixed rational T having a nonzero contact, (15) has AT MOST ONE
rational A for fixed b: the difference of two solutions would satisfy
(A1-A2)'/(A1-A2)=6yT². A nonzero rational function's logarithmic derivative
has only simple finite poles, whereas 6yT² has a pole of order >=4 at
each nonzero contact. This is impossible. No existence is inferred.

This is a useful linear rational-reconstruction test rather than the full
GGV coefficient recurrence. One must still impose that
4A(1-2yT)-4by is the square of a monic polynomial q with the prescribed
multiplicities. The degree-48 control fails (15), as it must.

**Controller computation request (not run here).** Apply (15), not just
(7)–(8), to the d=7, m=0, k=2, h=1 divisor ansatz. Here j=4;
Theorem 5 removes the one-root J profile, leaving partitions
(3,1),(2,2),(2,1,1),(1,1,1,1), with every nonempty subset S retained.
Set the contact to 1 by scaling, keep theta=+/-sqrt(7/3), and use
T=y² N/((y-1)²S), deg N=s-1, leading coefficient theta.
Enforce every simple-pole residue 1, (15), polynomiality and the square
condition. Keep all coefficient-zero and resonant strata. This can be an
independent reduced oracle for the controller's existing fixed-d job,
not another full coefficient search. These are a finite list at d=7 ONLY.

## First gap

Theorems 3–5 do not exclude arbitrary mixed divisors: multiple contacts,
or one contact with sufficiently many noncontact roots outside the stated
geometry, remain. Equations (5)–(8) leave infinitely many degree profiles;
no uniform finite exceptional list was obtained. The exact remaining step
is to rule out rational solutions of (15) with the required polynomial
square and contact pattern when m=0, and the full E when m!=0. Section 6
proves that omitting this extra differential information is invalid.
The bc!=0 stratum is outside this packet and is not decided.

## Controls

The standalone checker derives E identities from the original square form;
checks both signs of theta algebraically, origin and contact jets, random
principal-part/residue profiles, and the symbolic inequality behind (10).
Finite multiplicity loops are regression checks, not all-degree proofs.
The CRT control is audited by congruences and its explicit failed full row.
The b=0 family q=y³+m,A=-q²/4 survives. A|V alone is tested on a nonsolution.
Simple-A and regular-A cases are separate throughout; no lower coefficient
is silently assumed nonzero. The separated-gcd assumption is never made.
Abhyankar's bracket=C pair, zero-Jacobian compositions and triangular
automorphisms are tested as out-of-class controls, not falsely excluded.
Completion, finite-row, (32,48) and extreme-row chart controls have no
supplied map into this normalized system; no claim about them is inferred.
Final standalone replay: **155 PASS, 0 FAIL, 3.480 seconds**. No mathematical
prediction failed. Resonant simple contacts ell=1,2 and both leading
branches at d=3,4,7 are explicitly included in the regression checks.
No rational Groebner basis, cluster computation, full repository gate,
independent referee verdict, or remote commit is claimed.
